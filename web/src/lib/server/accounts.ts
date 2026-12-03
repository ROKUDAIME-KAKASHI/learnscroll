import 'server-only';
import { createHash, randomBytes, randomUUID, scrypt as scryptCb, timingSafeEqual } from 'crypto';
import { mkdir, readFile, rm, writeFile } from 'fs/promises';
import path from 'path';
import { promisify } from 'util';
import { neon } from '@neondatabase/serverless';

/**
 * Real accounts: email + password (scrypt-hashed), server-side sessions in an httpOnly cookie,
 * and each account's learning progress stored on the server so it follows the person across devices.
 *
 * Same two backends as the rest of the app: Neon Postgres when DATABASE_URL is set, otherwise JSON files
 * under web/scripts/requests/accounts/ (git-ignored) on the studio PC.
 */

const scrypt = promisify(scryptCb) as (pw: string, salt: Buffer, len: number, opts: object) => Promise<Buffer>;

export interface Account {
  id: string;
  email: string;
  name: string;
  createdAt: string;
  passwordHash: string;
}

export type PublicAccount = Omit<Account, 'passwordHash'> & { isAdmin: boolean };

interface SessionRow {
  userId: string;
  expiresAt: string;
}

const SESSION_DAYS = 30;
export const SESSION_COOKIE = 'ls_session';
const MAX_STATE_BYTES = 600_000;

/* ---------------------------------------------------------------- passwords */

const SCRYPT = { N: 16384, r: 8, p: 1, maxmem: 64 * 1024 * 1024 };

export async function hashPassword(password: string): Promise<string> {
  const salt = randomBytes(16);
  const hash = await scrypt(password.normalize('NFKC'), salt, 64, SCRYPT);
  return `scrypt$${SCRYPT.N}$${SCRYPT.r}$${SCRYPT.p}$${salt.toString('base64')}$${hash.toString('base64')}`;
}

export async function verifyPassword(password: string, stored: string): Promise<boolean> {
  const [kind, n, r, p, saltB64, hashB64] = stored.split('$');
  if (kind !== 'scrypt' || !saltB64 || !hashB64) return false;
  const expected = Buffer.from(hashB64, 'base64');
  const got = await scrypt(password.normalize('NFKC'), Buffer.from(saltB64, 'base64'), expected.length, {
    N: Number(n),
    r: Number(r),
    p: Number(p),
    maxmem: SCRYPT.maxmem,
  });
  return got.length === expected.length && timingSafeEqual(got, expected);
}

const sha256 = (s: string) => createHash('sha256').update(s).digest('hex');

/* ---------------------------------------------------------------- storage backends */

interface AccountsBackend {
  create(a: Account): Promise<boolean>; // false if the email is taken
  byEmail(email: string): Promise<Account | null>;
  byId(id: string): Promise<Account | null>;
  update(id: string, patch: Partial<Pick<Account, 'name' | 'passwordHash'>>): Promise<Account | null>;
  remove(id: string): Promise<void>;
  addSession(tokenHash: string, row: SessionRow): Promise<void>;
  session(tokenHash: string): Promise<SessionRow | null>;
  dropSession(tokenHash: string): Promise<void>;
  getState(userId: string): Promise<{ state: unknown; updatedAt: string } | null>;
  putState(userId: string, state: unknown): Promise<string>;
}

const DIR = path.join(process.cwd(), 'scripts', 'requests', 'accounts');
const USERS = path.join(DIR, 'users.json');
const SESSIONS = path.join(DIR, 'sessions.json');
const stateFile = (id: string) => path.join(DIR, 'state', `${id.replace(/[^a-z0-9-]/gi, '')}.json`);

async function readJson<T>(file: string, fallback: T): Promise<T> {
  try {
    return JSON.parse(await readFile(file, 'utf-8')) as T;
  } catch {
    return fallback;
  }
}
async function writeJson(file: string, value: unknown) {
  await mkdir(path.dirname(file), { recursive: true });
  await writeFile(file, JSON.stringify(value, null, 2) + '\n', 'utf-8');
}
let chain: Promise<unknown> = Promise.resolve();
function locked<T>(fn: () => Promise<T>): Promise<T> {
  const next = chain.then(fn, fn);
  chain = next.catch(() => undefined);
  return next;
}

const files: AccountsBackend = {
  create: (a) =>
    locked(async () => {
      const users = await readJson<Account[]>(USERS, []);
      if (users.some((u) => u.email === a.email)) return false;
      users.push(a);
      await writeJson(USERS, users);
      return true;
    }),
  async byEmail(email) {
    return (await readJson<Account[]>(USERS, [])).find((u) => u.email === email) ?? null;
  },
  async byId(id) {
    return (await readJson<Account[]>(USERS, [])).find((u) => u.id === id) ?? null;
  },
  update: (id, patch) =>
    locked(async () => {
      const users = await readJson<Account[]>(USERS, []);
      const i = users.findIndex((u) => u.id === id);
      if (i < 0) return null;
      users[i] = { ...users[i], ...patch };
      await writeJson(USERS, users);
      return users[i];
    }),
  remove: (id) =>
    locked(async () => {
      await writeJson(USERS, (await readJson<Account[]>(USERS, [])).filter((u) => u.id !== id));
      const sessions = await readJson<Record<string, SessionRow>>(SESSIONS, {});
      for (const [k, v] of Object.entries(sessions)) if (v.userId === id) delete sessions[k];
      await writeJson(SESSIONS, sessions);
      await rm(stateFile(id), { force: true });
    }),
  addSession: (h, row) =>
    locked(async () => {
      const sessions = await readJson<Record<string, SessionRow>>(SESSIONS, {});
      const now = Date.now();
      for (const [k, v] of Object.entries(sessions)) if (new Date(v.expiresAt).getTime() < now) delete sessions[k];
      sessions[h] = row;
      await writeJson(SESSIONS, sessions);
    }),
  async session(h) {
    return (await readJson<Record<string, SessionRow>>(SESSIONS, {}))[h] ?? null;
  },
  dropSession: (h) =>
    locked(async () => {
      const sessions = await readJson<Record<string, SessionRow>>(SESSIONS, {});
      delete sessions[h];
      await writeJson(SESSIONS, sessions);
    }),
  async getState(id) {
    return readJson<{ state: unknown; updatedAt: string } | null>(stateFile(id), null);
  },
  async putState(id, state) {
    const updatedAt = new Date().toISOString();
    await writeJson(stateFile(id), { state, updatedAt });
    return updatedAt;
  },
};

function neonBackend(url: string): AccountsBackend {
  const sql = neon(url);
  let ready: Promise<void> | null = null;
  const schema = () =>
    (ready ??= (async () => {
      await sql`create table if not exists ls_users (
        id text primary key,
        email text not null unique,
        name text not null,
        password_hash text not null,
        created_at timestamptz not null default now()
      )`;
      await sql`create table if not exists ls_sessions (
        token_hash text primary key,
        user_id text not null references ls_users(id) on delete cascade,
        expires_at timestamptz not null
      )`;
      await sql`create table if not exists ls_user_state (
        user_id text primary key references ls_users(id) on delete cascade,
        state jsonb not null,
        updated_at timestamptz not null default now()
      )`;
    })());
  type Row = { id: string; email: string; name: string; password_hash: string; created_at: string };
  const toAccount = (r: Row): Account => ({
    id: r.id,
    email: r.email,
    name: r.name,
    passwordHash: r.password_hash,
    createdAt: new Date(r.created_at).toISOString(),
  });
  return {
    async create(a) {
      await schema();
      const rows = (await sql`insert into ls_users (id, email, name, password_hash, created_at)
        values (${a.id}, ${a.email}, ${a.name}, ${a.passwordHash}, ${a.createdAt})
        on conflict (email) do nothing returning id`) as { id: string }[];
      return rows.length === 1;
    },
    async byEmail(email) {
      await schema();
      const rows = (await sql`select * from ls_users where email = ${email}`) as Row[];
      return rows[0] ? toAccount(rows[0]) : null;
    },
    async byId(id) {
      await schema();
      const rows = (await sql`select * from ls_users where id = ${id}`) as Row[];
      return rows[0] ? toAccount(rows[0]) : null;
    },
    async update(id, patch) {
      await schema();
      const rows = (await sql`update ls_users set
          name = coalesce(${patch.name ?? null}, name),
          password_hash = coalesce(${patch.passwordHash ?? null}, password_hash)
        where id = ${id} returning *`) as Row[];
      return rows[0] ? toAccount(rows[0]) : null;
    },
    async remove(id) {
      await schema();
      await sql`delete from ls_users where id = ${id}`;
    },
    async addSession(h, row) {
      await schema();
      await sql`delete from ls_sessions where expires_at < now()`;
      await sql`insert into ls_sessions (token_hash, user_id, expires_at) values (${h}, ${row.userId}, ${row.expiresAt})`;
    },
    async session(h) {
      await schema();
      const rows = (await sql`select user_id, expires_at from ls_sessions where token_hash = ${h}`) as {
        user_id: string;
        expires_at: string;
      }[];
      return rows[0] ? { userId: rows[0].user_id, expiresAt: new Date(rows[0].expires_at).toISOString() } : null;
    },
    async dropSession(h) {
      await schema();
      await sql`delete from ls_sessions where token_hash = ${h}`;
    },
    async getState(id) {
      await schema();
      const rows = (await sql`select state, updated_at from ls_user_state where user_id = ${id}`) as {
        state: unknown;
        updated_at: string;
      }[];
      return rows[0] ? { state: rows[0].state, updatedAt: new Date(rows[0].updated_at).toISOString() } : null;
    },
    async putState(id, state) {
      await schema();
      const rows = (await sql`insert into ls_user_state (user_id, state, updated_at)
        values (${id}, ${JSON.stringify(state)}::jsonb, now())
        on conflict (user_id) do update set state = excluded.state, updated_at = now()
        returning updated_at`) as { updated_at: string }[];
      return new Date(rows[0].updated_at).toISOString();
    },
  };
}

let backend: AccountsBackend | null = null;
export function accounts(): AccountsBackend {
  if (!backend) backend = process.env.DATABASE_URL ? neonBackend(process.env.DATABASE_URL) : files;
  return backend;
}

/* ---------------------------------------------------------------- sessions + helpers */

export function adminEmails(): string[] {
  return (process.env.ADMIN_EMAILS ?? '')
    .split(',')
    .map((e) => e.trim().toLowerCase())
    .filter(Boolean);
}

export function toPublic(a: Account): PublicAccount {
  return { id: a.id, email: a.email, name: a.name, createdAt: a.createdAt, isAdmin: adminEmails().includes(a.email) };
}

export function newAccountId(): string {
  return `u_${randomUUID().replace(/-/g, '').slice(0, 20)}`;
}

/** Creates a session and returns the Set-Cookie header value. */
export async function startSession(userId: string, request: Request): Promise<string> {
  const token = randomBytes(32).toString('base64url');
  const expiresAt = new Date(Date.now() + SESSION_DAYS * 86400_000).toISOString();
  await accounts().addSession(sha256(token), { userId, expiresAt });
  return cookie(token, SESSION_DAYS * 86400, request);
}

function cookie(value: string, maxAge: number, request: Request): string {
  const https = new URL(request.url).protocol === 'https:' || request.headers.get('x-forwarded-proto') === 'https';
  return `${SESSION_COOKIE}=${value}; Path=/; HttpOnly; SameSite=Lax; Max-Age=${maxAge}${https ? '; Secure' : ''}`;
}

export function clearCookie(request: Request): string {
  return cookie('', 0, request);
}

function tokenFrom(request: Request): string | null {
  const raw = request.headers.get('cookie') ?? '';
  for (const part of raw.split(';')) {
    const [k, ...v] = part.trim().split('=');
    if (k === SESSION_COOKIE) return v.join('=') || null;
  }
  return null;
}

/** The signed-in account for this request, or null. */
export async function currentAccount(request: Request): Promise<Account | null> {
  const token = tokenFrom(request);
  if (!token || token.length > 100) return null;
  const s = await accounts().session(sha256(token));
  if (!s || new Date(s.expiresAt).getTime() < Date.now()) return null;
  return accounts().byId(s.userId);
}

export async function endSession(request: Request): Promise<void> {
  const token = tokenFrom(request);
  if (token) await accounts().dropSession(sha256(token));
}

/** Blocks cross-site form posts: state-changing requests must come from this site. */
export function sameOrigin(request: Request): boolean {
  const origin = request.headers.get('origin');
  if (!origin) return true; // same-origin fetches from older browsers and server tools
  try {
    const host = request.headers.get('x-forwarded-host') ?? request.headers.get('host');
    return new URL(origin).host === host;
  } catch {
    return false;
  }
}

/* naive per-instance throttle for sign-in attempts: 8 tries per 15 minutes per email + IP */
const attempts = new Map<string, { n: number; until: number }>();
export function throttled(request: Request, email: string): boolean {
  const ip = request.headers.get('x-forwarded-for')?.split(',')[0]?.trim() ?? 'local';
  const k = `${email}|${ip}`;
  const now = Date.now();
  const a = attempts.get(k);
  if (!a || a.until < now) {
    attempts.set(k, { n: 1, until: now + 15 * 60_000 });
    return false;
  }
  a.n += 1;
  return a.n > 8;
}

export function clearThrottle(request: Request, email: string) {
  const ip = request.headers.get('x-forwarded-for')?.split(',')[0]?.trim() ?? 'local';
  attempts.delete(`${email}|${ip}`);
}

export async function saveState(userId: string, state: unknown): Promise<string | null> {
  const size = JSON.stringify(state).length;
  if (size > MAX_STATE_BYTES) return null;
  return accounts().putState(userId, state);
}

export function validEmail(email: string): boolean {
  return email.length <= 254 && /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email);
}
