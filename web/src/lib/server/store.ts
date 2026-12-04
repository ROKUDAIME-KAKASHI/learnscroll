import 'server-only';
import { mkdir, readFile, unlink, writeFile } from 'fs/promises';
import path from 'path';
import { neon } from '@neondatabase/serverless';
import type { ClipCounters, EngagementType, VideoRequestRecord } from '@/lib/requestTypes';
// requests published while the app ran locally, shipped with the code so hosted mode still credits them
import localRequests from '../../../scripts/requests/requests.json';

/**
 * Shared data for everyone using the app: requests and collaborations, per-lesson quality counters,
 * and the studio heartbeat.
 *
 * - DATABASE_URL set (e.g. a Neon connection string): Postgres. Works on Vercel, shared by all users.
 * - Not set: JSON files under web/scripts/requests/ (the original local setup on the studio PC).
 */

export interface StudioBeat {
  lastSeen: string;
  busyWith?: string;
  /** all requests being made at once (busyWith is the comma-joined form for older readers) */
  busy?: string[];
}

export interface Store {
  kind: 'neon' | 'files';
  listRequests(): Promise<VideoRequestRecord[]>;
  getRequest(id: string): Promise<VideoRequestRecord | null>;
  /** brief = the private markdown the studio works from */
  createRequest(rec: VideoRequestRecord, brief: string): Promise<void>;
  updateRequest(id: string, patch: Partial<VideoRequestRecord>, brief?: string): Promise<VideoRequestRecord | null>;
  getBrief(id: string): Promise<string>;
  /** removes the request and its brief for good */
  deleteRequest(id: string): Promise<boolean>;
  /** small shared JSON values (hidden lessons, reports, ...) */
  getKv<T>(key: string): Promise<T | null>;
  setKv(key: string, value: unknown): Promise<void>;
  addCounters(events: { clipId: string; type: EngagementType }[]): Promise<void>;
  getCounters(): Promise<Record<string, ClipCounters>>;
  beat(b: StudioBeat): Promise<void>;
  lastBeat(): Promise<StudioBeat | null>;
}

const COUNTER_DELTA: Record<EngagementType, [keyof ClipCounters, number]> = {
  view: ['view', 1],
  complete: ['complete', 1],
  click: ['click', 1],
  unclick: ['click', -1],
  save: ['save', 1],
  unsave: ['save', -1],
  boost: ['boost', 1],
  unboost: ['boost', -1],
  comment: ['comment', 1],
  quiz_right: ['quiz_right', 1],
  quiz_wrong: ['quiz_wrong', 1],
};

/* ---------------------------------------------------------------- files */

const REQ_DIR = path.join(process.cwd(), 'scripts', 'requests');
const QUEUE_DIR = path.join(REQ_DIR, 'queue');
const INDEX = path.join(REQ_DIR, 'requests.json');
const COUNTERS = path.join(REQ_DIR, 'clip-stats.json');
const STUDIO = path.join(REQ_DIR, 'studio.json');

function kvFile(key: string): string {
  return path.join(REQ_DIR, `kv-${key.replace(/[^a-z0-9_-]/gi, '_')}.json`);
}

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

// serialize read-modify-write on the JSON files within this server process
let chain: Promise<unknown> = Promise.resolve();
function locked<T>(fn: () => Promise<T>): Promise<T> {
  const next = chain.then(fn, fn);
  chain = next.catch(() => undefined);
  return next;
}

const fileStore: Store = {
  kind: 'files',
  listRequests: () => readJson<VideoRequestRecord[]>(INDEX, []),
  async getRequest(id) {
    return (await readJson<VideoRequestRecord[]>(INDEX, [])).find((r) => r.id === id) ?? null;
  },
  createRequest: (rec, brief) =>
    locked(async () => {
      await mkdir(QUEUE_DIR, { recursive: true });
      await writeFile(path.join(QUEUE_DIR, `${rec.id}.md`), brief, 'utf-8');
      const index = await readJson<VideoRequestRecord[]>(INDEX, []);
      index.push(rec);
      await writeJson(INDEX, index);
    }),
  updateRequest: (id, patch, brief) =>
    locked(async () => {
      const index = await readJson<VideoRequestRecord[]>(INDEX, []);
      const i = index.findIndex((r) => r.id === id);
      if (i < 0) return null;
      index[i] = { ...index[i], ...patch };
      await writeJson(INDEX, index);
      if (brief !== undefined) await writeFile(path.join(QUEUE_DIR, `${id}.md`), brief, 'utf-8');
      return index[i];
    }),
  async getBrief(id) {
    try {
      return await readFile(path.join(QUEUE_DIR, `${id}.md`), 'utf-8');
    } catch {
      return '';
    }
  },
  deleteRequest: (id) =>
    locked(async () => {
      const index = await readJson<VideoRequestRecord[]>(INDEX, []);
      const next = index.filter((r) => r.id !== id);
      if (next.length === index.length) return false;
      await writeJson(INDEX, next);
      await unlink(path.join(QUEUE_DIR, `${id}.md`)).catch(() => undefined);
      return true;
    }),
  getKv: <T>(key: string) => readJson<T | null>(kvFile(key), null),
  setKv: (key, value) => writeJson(kvFile(key), value),
  addCounters: (events) =>
    locked(async () => {
      const all = await readJson<Record<string, ClipCounters>>(COUNTERS, {});
      for (const e of events) {
        const [key, d] = COUNTER_DELTA[e.type];
        const row = (all[e.clipId] ??= {});
        row[key] = Math.max(0, (row[key] ?? 0) + d);
      }
      await writeJson(COUNTERS, all);
    }),
  getCounters: () => readJson<Record<string, ClipCounters>>(COUNTERS, {}),
  beat: (b) => writeJson(STUDIO, b),
  lastBeat: () => readJson<StudioBeat | null>(STUDIO, null),
};

/* ---------------------------------------------------------------- neon / postgres */

function neonStore(url: string): Store {
  const sql = neon(url);
  let ready: Promise<void> | null = null;
  const schema = () =>
    (ready ??= (async () => {
      await sql`create table if not exists ls_requests (
        id text primary key,
        data jsonb not null,
        brief text not null default '',
        created_at timestamptz not null default now()
      )`;
      await sql`create table if not exists ls_clip_counters (
        clip_id text not null,
        metric text not null,
        n integer not null default 0,
        primary key (clip_id, metric)
      )`;
      await sql`create table if not exists ls_kv (
        key text primary key,
        value jsonb not null,
        updated_at timestamptz not null default now()
      )`;
    })());

  return {
    kind: 'neon',
    async listRequests() {
      await schema();
      const rows = (await sql`select data from ls_requests order by created_at asc`) as { data: VideoRequestRecord }[];
      const live = rows.map((r) => r.data);
      const known = new Set(live.map((r) => r.id));
      const seeded = (localRequests as VideoRequestRecord[]).filter((r) => r.status === 'published' && !known.has(r.id));
      return [...seeded, ...live];
    },
    async getRequest(id) {
      await schema();
      const rows = (await sql`select data from ls_requests where id = ${id}`) as { data: VideoRequestRecord }[];
      return rows[0]?.data ?? null;
    },
    async createRequest(rec, brief) {
      await schema();
      await sql`insert into ls_requests (id, data, brief) values (${rec.id}, ${JSON.stringify(rec)}::jsonb, ${brief})`;
    },
    async updateRequest(id, patch, brief) {
      await schema();
      // keys set to undefined in the patch are removed (JSON would silently drop them otherwise)
      const removed = Object.entries(patch).filter(([, v]) => v === undefined).map(([k]) => k);
      const rows = (await sql`
        update ls_requests
        set data = (data - ${removed}::text[]) || ${JSON.stringify(patch)}::jsonb,
            brief = coalesce(${brief ?? null}, brief)
        where id = ${id}
        returning data`) as { data: VideoRequestRecord }[];
      return rows[0]?.data ?? null;
    },
    async getBrief(id) {
      await schema();
      const rows = (await sql`select brief from ls_requests where id = ${id}`) as { brief: string }[];
      return rows[0]?.brief ?? '';
    },
    async deleteRequest(id) {
      await schema();
      const rows = (await sql`delete from ls_requests where id = ${id} returning id`) as { id: string }[];
      return rows.length > 0;
    },
    async getKv<T>(key: string) {
      await schema();
      const rows = (await sql`select value from ls_kv where key = ${key}`) as { value: T }[];
      return rows[0]?.value ?? null;
    },
    async setKv(key, value) {
      await schema();
      await sql`insert into ls_kv (key, value) values (${key}, ${JSON.stringify(value)}::jsonb)
        on conflict (key) do update set value = excluded.value, updated_at = now()`;
    },
    async addCounters(events) {
      await schema();
      // fold the batch first so each (clip, metric) is one statement
      const folded = new Map<string, number>();
      for (const e of events) {
        const [metric, d] = COUNTER_DELTA[e.type];
        const k = `${e.clipId}\u0000${metric}`;
        folded.set(k, (folded.get(k) ?? 0) + d);
      }
      for (const [k, d] of folded) {
        const [clipId, metric] = k.split('\u0000');
        await sql`
          insert into ls_clip_counters (clip_id, metric, n) values (${clipId}, ${metric}, greatest(${d}, 0))
          on conflict (clip_id, metric) do update set n = greatest(ls_clip_counters.n + ${d}, 0)`;
      }
    },
    async getCounters() {
      await schema();
      const rows = (await sql`select clip_id, metric, n from ls_clip_counters`) as { clip_id: string; metric: string; n: number }[];
      const out: Record<string, ClipCounters> = {};
      for (const r of rows) (out[r.clip_id] ??= {})[r.metric as keyof ClipCounters] = r.n;
      return out;
    },
    async beat(b) {
      await schema();
      await sql`insert into ls_kv (key, value) values ('studio', ${JSON.stringify(b)}::jsonb)
        on conflict (key) do update set value = excluded.value, updated_at = now()`;
    },
    async lastBeat() {
      await schema();
      const rows = (await sql`select value from ls_kv where key = 'studio'`) as { value: StudioBeat }[];
      return rows[0]?.value ?? null;
    },
  };
}

let store: Store | null = null;
export function getStore(): Store {
  if (!store) store = process.env.DATABASE_URL ? neonStore(process.env.DATABASE_URL) : fileStore;
  return store;
}

/** Hosted mode: the app runs online and a separate studio PC does the rendering. */
export function isRemoteStudio(): boolean {
  return getStore().kind === 'neon' || Boolean(process.env.STUDIO_TOKEN);
}

/** New requests wait for a team member to approve them before the studio picks them up. */
export function reviewRequired(): boolean {
  const v = process.env.LS_REVIEW_REQUESTS;
  if (v === '1' || v === 'true') return true;
  if (v === '0' || v === 'false') return false;
  return isRemoteStudio(); // on by default once the app is public
}

/** Shared-secret check for studio and admin endpoints. With no token configured (local mode) they are open. */
export function authorized(request: Request, envName: 'STUDIO_TOKEN' | 'ADMIN_TOKEN'): boolean {
  const expected = process.env[envName];
  if (!expected) return !isRemoteStudio();
  const got = request.headers.get('authorization')?.replace(/^Bearer\s+/i, '') ?? '';
  return got.length === expected.length && got === expected;
}
