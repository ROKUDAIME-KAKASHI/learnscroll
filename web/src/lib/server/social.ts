import 'server-only';
import { randomUUID } from 'crypto';
import { mkdir, readFile, writeFile } from 'fs/promises';
import path from 'path';
import { neon } from '@neondatabase/serverless';
import type { VideoRequestRecord } from '@/lib/requestTypes';
import { accounts, currentAccount, sameOrigin, type Account } from '@/lib/server/accounts';
import { getStore } from '@/lib/server/store';

/**
 * Shared social data: public comments, follows, notifications and direct messages.
 * Same two backends as everything else: Neon Postgres tables when DATABASE_URL is set,
 * otherwise one JSON file (web/scripts/requests/social.json) on the studio PC.
 */

export type NotificationType = 'like' | 'comment' | 'follow' | 'message' | 'published';

export interface Notification {
  id: string;
  userId: string;
  type: NotificationType;
  actorId: string;
  actorName: string;
  clipId?: string;
  text?: string;
  at: string;
  read: boolean;
}

export interface CommentOut {
  id: string;
  clipId: string;
  userId: string;
  authorName: string;
  text: string;
  createdAt: string;
  likes: number;
  likedByMe: boolean;
}

export interface MessageOut {
  id: string;
  fromId: string;
  toId: string;
  text: string;
  at: string;
  read: boolean;
}

export interface ConversationOut {
  withId: string;
  withName: string;
  lastText: string;
  lastAt: string;
  lastFromMe: boolean;
  unread: number;
}

interface CommentRow {
  id: string;
  clipId: string;
  userId: string;
  authorName: string;
  text: string;
  createdAt: string;
}

interface SocialBackend {
  listComments(clipId: string, me: string | null): Promise<CommentOut[]>;
  addComment(c: CommentRow): Promise<void>;
  deleteComment(id: string, userId: string): Promise<boolean>;
  toggleCommentLike(id: string, userId: string): Promise<{ likes: number; liked: boolean } | null>;
  commentCounts(): Promise<Record<string, number>>;
  /** returns false when the dedupe key was already used */
  addNotification(n: Notification, dedupeKey?: string): Promise<boolean>;
  listNotifications(userId: string, limit: number): Promise<Notification[]>;
  unreadCount(userId: string): Promise<number>;
  markRead(userId: string, ids?: string[]): Promise<void>;
  /** true when the follow state actually changed */
  setFollow(followerId: string, followeeKey: string, on: boolean): Promise<boolean>;
  followerCount(keys: string[]): Promise<number>;
  isFollowing(followerId: string, keys: string[]): Promise<boolean>;
  addMessage(m: MessageOut): Promise<void>;
  conversations(userId: string): Promise<{ withId: string; lastText: string; lastAt: string; lastFromMe: boolean; unread: number }[]>;
  thread(userId: string, otherId: string, limit: number): Promise<MessageOut[]>;
  markThreadRead(userId: string, otherId: string): Promise<void>;
  unreadMessages(userId: string): Promise<number>;
}

/* ---------------------------------------------------------------- files */

interface FileDb {
  comments: CommentRow[];
  commentLikes: { commentId: string; userId: string }[];
  notifications: (Notification & { dedupe?: string })[];
  follows: { followerId: string; followeeKey: string }[];
  messages: MessageOut[];
}

const FILE = path.join(process.cwd(), 'scripts', 'requests', 'social.json');
const emptyDb = (): FileDb => ({ comments: [], commentLikes: [], notifications: [], follows: [], messages: [] });

async function readDb(): Promise<FileDb> {
  try {
    return { ...emptyDb(), ...(JSON.parse(await readFile(FILE, 'utf-8')) as Partial<FileDb>) };
  } catch {
    return emptyDb();
  }
}

let chain: Promise<unknown> = Promise.resolve();
function locked<T>(fn: () => Promise<T>): Promise<T> {
  const next = chain.then(fn, fn);
  chain = next.catch(() => undefined);
  return next;
}
function mutate<T>(fn: (db: FileDb) => T): Promise<T> {
  return locked(async () => {
    const db = await readDb();
    const out = fn(db);
    await mkdir(path.dirname(FILE), { recursive: true });
    await writeFile(FILE, JSON.stringify(db) + '\n', 'utf-8');
    return out;
  });
}

function summarize(db: FileDb, userId: string) {
  const byOther = new Map<string, MessageOut[]>();
  for (const m of db.messages) {
    if (m.fromId !== userId && m.toId !== userId) continue;
    const other = m.fromId === userId ? m.toId : m.fromId;
    const list = byOther.get(other) ?? [];
    list.push(m);
    byOther.set(other, list);
  }
  return [...byOther.entries()]
    .map(([withId, list]) => {
      const last = list.reduce((a, b) => (a.at >= b.at ? a : b));
      return {
        withId,
        lastText: last.text,
        lastAt: last.at,
        lastFromMe: last.fromId === userId,
        unread: list.filter((m) => m.toId === userId && !m.read).length,
      };
    })
    .sort((a, b) => b.lastAt.localeCompare(a.lastAt));
}

const files: SocialBackend = {
  async listComments(clipId, me) {
    const db = await readDb();
    return db.comments
      .filter((c) => c.clipId === clipId)
      .sort((a, b) => b.createdAt.localeCompare(a.createdAt))
      .slice(0, 200)
      .map((c) => ({
        ...c,
        likes: db.commentLikes.filter((l) => l.commentId === c.id).length,
        likedByMe: Boolean(me && db.commentLikes.some((l) => l.commentId === c.id && l.userId === me)),
      }));
  },
  addComment: (c) => mutate((db) => void db.comments.push(c)),
  deleteComment: (id, userId) =>
    mutate((db) => {
      const before = db.comments.length;
      db.comments = db.comments.filter((c) => !(c.id === id && c.userId === userId));
      db.commentLikes = db.commentLikes.filter((l) => db.comments.some((c) => c.id === l.commentId));
      return db.comments.length < before;
    }),
  toggleCommentLike: (id, userId) =>
    mutate((db) => {
      if (!db.comments.some((c) => c.id === id)) return null;
      const i = db.commentLikes.findIndex((l) => l.commentId === id && l.userId === userId);
      if (i >= 0) db.commentLikes.splice(i, 1);
      else db.commentLikes.push({ commentId: id, userId });
      return { likes: db.commentLikes.filter((l) => l.commentId === id).length, liked: i < 0 };
    }),
  async commentCounts() {
    const out: Record<string, number> = {};
    for (const c of (await readDb()).comments) out[c.clipId] = (out[c.clipId] ?? 0) + 1;
    return out;
  },
  addNotification: (n, dedupeKey) =>
    mutate((db) => {
      if (dedupeKey && db.notifications.some((x) => x.dedupe === dedupeKey)) return false;
      db.notifications.push({ ...n, dedupe: dedupeKey });
      if (db.notifications.length > 5000) db.notifications = db.notifications.slice(-4000);
      return true;
    }),
  async listNotifications(userId, limit) {
    return (await readDb()).notifications
      .filter((n) => n.userId === userId)
      .sort((a, b) => b.at.localeCompare(a.at))
      .slice(0, limit)
      .map((n) => {
        const { dedupe, ...rest } = n;
        void dedupe;
        return rest;
      });
  },
  async unreadCount(userId) {
    return (await readDb()).notifications.filter((n) => n.userId === userId && !n.read).length;
  },
  markRead: (userId, ids) =>
    mutate((db) => {
      for (const n of db.notifications) if (n.userId === userId && (!ids || ids.includes(n.id))) n.read = true;
    }),
  setFollow: (followerId, followeeKey, on) =>
    mutate((db) => {
      const i = db.follows.findIndex((f) => f.followerId === followerId && f.followeeKey === followeeKey);
      if (on && i < 0) {
        db.follows.push({ followerId, followeeKey });
        return true;
      }
      if (!on && i >= 0) {
        db.follows.splice(i, 1);
        return true;
      }
      return false;
    }),
  async followerCount(keys) {
    const set = new Set<string>();
    for (const f of (await readDb()).follows) if (keys.includes(f.followeeKey)) set.add(f.followerId);
    return set.size;
  },
  async isFollowing(followerId, keys) {
    return (await readDb()).follows.some((f) => f.followerId === followerId && keys.includes(f.followeeKey));
  },
  addMessage: (m) => mutate((db) => void db.messages.push(m)),
  async conversations(userId) {
    return summarize(await readDb(), userId);
  },
  async thread(userId, otherId, limit) {
    return (await readDb()).messages
      .filter((m) => (m.fromId === userId && m.toId === otherId) || (m.fromId === otherId && m.toId === userId))
      .sort((a, b) => a.at.localeCompare(b.at))
      .slice(-limit);
  },
  markThreadRead: (userId, otherId) =>
    mutate((db) => {
      for (const m of db.messages) if (m.toId === userId && m.fromId === otherId) m.read = true;
    }),
  async unreadMessages(userId) {
    return (await readDb()).messages.filter((m) => m.toId === userId && !m.read).length;
  },
};

/* ---------------------------------------------------------------- neon */

function neonBackend(url: string): SocialBackend {
  const sql = neon(url);
  let ready: Promise<void> | null = null;
  const schema = () =>
    (ready ??= (async () => {
      await sql`create table if not exists ls_comments (
        id text primary key,
        clip_id text not null,
        user_id text not null,
        author_name text not null,
        text text not null,
        created_at timestamptz not null default now()
      )`;
      await sql`create index if not exists ls_comments_clip on ls_comments (clip_id, created_at desc)`;
      await sql`create table if not exists ls_comment_likes (
        comment_id text not null,
        user_id text not null,
        primary key (comment_id, user_id)
      )`;
      await sql`create table if not exists ls_notifications (
        id text primary key,
        user_id text not null,
        type text not null,
        actor_id text not null,
        actor_name text not null,
        clip_id text,
        text text,
        at timestamptz not null default now(),
        read boolean not null default false,
        dedupe_key text unique
      )`;
      await sql`create index if not exists ls_notifications_user on ls_notifications (user_id, at desc)`;
      await sql`create table if not exists ls_follows (
        follower_id text not null,
        followee_key text not null,
        created_at timestamptz not null default now(),
        primary key (follower_id, followee_key)
      )`;
      await sql`create table if not exists ls_messages (
        id text primary key,
        from_id text not null,
        to_id text not null,
        text text not null,
        at timestamptz not null default now(),
        read boolean not null default false
      )`;
      await sql`create index if not exists ls_messages_to on ls_messages (to_id, at desc)`;
      await sql`create index if not exists ls_messages_from on ls_messages (from_id, at desc)`;
    })());
  const iso = (v: string | Date) => new Date(v).toISOString();
  type NRow = { id: string; user_id: string; type: NotificationType; actor_id: string; actor_name: string; clip_id: string | null; text: string | null; at: string; read: boolean };
  type MRow = { id: string; from_id: string; to_id: string; text: string; at: string; read: boolean };
  const toMsg = (r: MRow): MessageOut => ({ id: r.id, fromId: r.from_id, toId: r.to_id, text: r.text, at: iso(r.at), read: r.read });

  return {
    async listComments(clipId, me) {
      await schema();
      const rows = (await sql`
        select c.id, c.clip_id, c.user_id, c.author_name, c.text, c.created_at,
          (select count(*) from ls_comment_likes l where l.comment_id = c.id)::int as likes,
          exists(select 1 from ls_comment_likes l where l.comment_id = c.id and l.user_id = ${me ?? ''}) as liked
        from ls_comments c where c.clip_id = ${clipId} order by c.created_at desc limit 200`) as {
        id: string; clip_id: string; user_id: string; author_name: string; text: string; created_at: string; likes: number; liked: boolean;
      }[];
      return rows.map((r) => ({
        id: r.id,
        clipId: r.clip_id,
        userId: r.user_id,
        authorName: r.author_name,
        text: r.text,
        createdAt: iso(r.created_at),
        likes: r.likes,
        likedByMe: r.liked,
      }));
    },
    async addComment(c) {
      await schema();
      await sql`insert into ls_comments (id, clip_id, user_id, author_name, text, created_at)
        values (${c.id}, ${c.clipId}, ${c.userId}, ${c.authorName}, ${c.text}, ${c.createdAt})`;
    },
    async deleteComment(id, userId) {
      await schema();
      const rows = (await sql`delete from ls_comments where id = ${id} and user_id = ${userId} returning id`) as { id: string }[];
      if (rows.length) await sql`delete from ls_comment_likes where comment_id = ${id}`;
      return rows.length > 0;
    },
    async toggleCommentLike(id, userId) {
      await schema();
      const exists = (await sql`select 1 as x from ls_comments where id = ${id}`) as unknown[];
      if (!exists.length) return null;
      const removed = (await sql`delete from ls_comment_likes where comment_id = ${id} and user_id = ${userId} returning user_id`) as unknown[];
      if (!removed.length) await sql`insert into ls_comment_likes (comment_id, user_id) values (${id}, ${userId}) on conflict do nothing`;
      const n = (await sql`select count(*)::int as n from ls_comment_likes where comment_id = ${id}`) as { n: number }[];
      return { likes: n[0]?.n ?? 0, liked: removed.length === 0 };
    },
    async commentCounts() {
      await schema();
      const rows = (await sql`select clip_id, count(*)::int as n from ls_comments group by clip_id`) as { clip_id: string; n: number }[];
      return Object.fromEntries(rows.map((r) => [r.clip_id, r.n]));
    },
    async addNotification(n, dedupeKey) {
      await schema();
      const rows = (await sql`insert into ls_notifications (id, user_id, type, actor_id, actor_name, clip_id, text, at, read, dedupe_key)
        values (${n.id}, ${n.userId}, ${n.type}, ${n.actorId}, ${n.actorName}, ${n.clipId ?? null}, ${n.text ?? null}, ${n.at}, false, ${dedupeKey ?? null})
        on conflict do nothing returning id`) as unknown[];
      return rows.length > 0;
    },
    async listNotifications(userId, limit) {
      await schema();
      const rows = (await sql`select id, user_id, type, actor_id, actor_name, clip_id, text, at, read
        from ls_notifications where user_id = ${userId} order by at desc limit ${limit}`) as NRow[];
      return rows.map((r) => ({
        id: r.id,
        userId: r.user_id,
        type: r.type,
        actorId: r.actor_id,
        actorName: r.actor_name,
        clipId: r.clip_id ?? undefined,
        text: r.text ?? undefined,
        at: iso(r.at),
        read: r.read,
      }));
    },
    async unreadCount(userId) {
      await schema();
      const rows = (await sql`select count(*)::int as n from ls_notifications where user_id = ${userId} and read = false`) as { n: number }[];
      return rows[0]?.n ?? 0;
    },
    async markRead(userId, ids) {
      await schema();
      if (ids) await sql`update ls_notifications set read = true where user_id = ${userId} and id = any(${ids}::text[])`;
      else await sql`update ls_notifications set read = true where user_id = ${userId} and read = false`;
    },
    async setFollow(followerId, followeeKey, on) {
      await schema();
      const rows = on
        ? ((await sql`insert into ls_follows (follower_id, followee_key) values (${followerId}, ${followeeKey})
            on conflict do nothing returning follower_id`) as unknown[])
        : ((await sql`delete from ls_follows where follower_id = ${followerId} and followee_key = ${followeeKey}
            returning follower_id`) as unknown[]);
      return rows.length > 0;
    },
    async followerCount(keys) {
      await schema();
      const rows = (await sql`select count(distinct follower_id)::int as n from ls_follows where followee_key = any(${keys}::text[])`) as { n: number }[];
      return rows[0]?.n ?? 0;
    },
    async isFollowing(followerId, keys) {
      await schema();
      const rows = (await sql`select 1 as x from ls_follows where follower_id = ${followerId} and followee_key = any(${keys}::text[]) limit 1`) as unknown[];
      return rows.length > 0;
    },
    async addMessage(m) {
      await schema();
      await sql`insert into ls_messages (id, from_id, to_id, text, at, read) values (${m.id}, ${m.fromId}, ${m.toId}, ${m.text}, ${m.at}, false)`;
    },
    async conversations(userId) {
      await schema();
      const rows = (await sql`
        select distinct on (other) other, text, at, from_id from (
          select case when from_id = ${userId} then to_id else from_id end as other, text, at, from_id
          from ls_messages where from_id = ${userId} or to_id = ${userId}
        ) t order by other, at desc`) as { other: string; text: string; at: string; from_id: string }[];
      const unread = (await sql`select from_id, count(*)::int as n from ls_messages where to_id = ${userId} and read = false group by from_id`) as { from_id: string; n: number }[];
      const un = new Map(unread.map((u) => [u.from_id, u.n]));
      return rows
        .map((r) => ({ withId: r.other, lastText: r.text, lastAt: iso(r.at), lastFromMe: r.from_id === userId, unread: un.get(r.other) ?? 0 }))
        .sort((a, b) => b.lastAt.localeCompare(a.lastAt));
    },
    async thread(userId, otherId, limit) {
      await schema();
      const rows = (await sql`select id, from_id, to_id, text, at, read from (
          select * from ls_messages
          where (from_id = ${userId} and to_id = ${otherId}) or (from_id = ${otherId} and to_id = ${userId})
          order by at desc limit ${limit}
        ) t order by at asc`) as MRow[];
      return rows.map(toMsg);
    },
    async markThreadRead(userId, otherId) {
      await schema();
      await sql`update ls_messages set read = true where to_id = ${userId} and from_id = ${otherId} and read = false`;
    },
    async unreadMessages(userId) {
      await schema();
      const rows = (await sql`select count(*)::int as n from ls_messages where to_id = ${userId} and read = false`) as { n: number }[];
      return rows[0]?.n ?? 0;
    },
  };
}

let backend: SocialBackend | null = null;
export function social(): SocialBackend {
  if (!backend) backend = process.env.DATABASE_URL ? neonBackend(process.env.DATABASE_URL) : files;
  return backend;
}

/* ---------------------------------------------------------------- helpers shared by the routes */

/** Signed-in account for a write request (CSRF-checked), or a ready error response. */
export async function writer(request: Request): Promise<{ me: Account } | { error: Response }> {
  if (!sameOrigin(request)) return { error: Response.json({ error: 'forbidden' }, { status: 403 }) };
  const me = await currentAccount(request);
  if (!me) return { error: Response.json({ error: 'sign in first' }, { status: 401 }) };
  return { me };
}

/* simple per-instance rate limit: `max` actions per `windowMs` for one user and action */
const hits = new Map<string, number[]>();
export function limited(userId: string, action: string, max: number, windowMs: number): boolean {
  const k = `${action}|${userId}`;
  const now = Date.now();
  const list = (hits.get(k) ?? []).filter((t) => now - t < windowMs);
  if (list.length >= max) {
    hits.set(k, list);
    return true;
  }
  list.push(now);
  hits.set(k, list);
  if (hits.size > 5000) for (const [key, v] of hits) if (!v.some((t) => now - t < windowMs)) hits.delete(key);
  return false;
}

export function rateLimited(): Response {
  return Response.json({ error: 'slow down a little' }, { status: 429 });
}

/** Account ids credited on a lesson (the request's starter and contributors). Seed lessons have none. */
export function creditedAccountIds(r: VideoRequestRecord | null | undefined): string[] {
  if (!r) return [];
  const ids = [r.authorId, ...(r.contributions ?? []).map((c) => c.userId)].filter((x): x is string => Boolean(x));
  return [...new Set(ids)];
}

export async function clipOwners(clipId: string): Promise<{ ids: string[]; title?: string }> {
  const r = await getStore().getRequest(clipId).catch(() => null);
  if (r) return { ids: creditedAccountIds(r), title: r.title };
  const found = (await getStore().listRequests().catch(() => [])).find((x) => x.id === clipId);
  return { ids: creditedAccountIds(found), title: found?.title };
}

/** Create a notification for each recipient (never the actor). */
export async function notify(
  recipients: string[],
  actor: Pick<Account, 'id' | 'name'>,
  type: NotificationType,
  extra: { clipId?: string; text?: string; dedupe?: boolean } = {},
): Promise<void> {
  const at = new Date().toISOString();
  for (const userId of new Set(recipients)) {
    if (userId === actor.id) continue;
    const key = extra.dedupe ? `${type}:${actor.id}:${userId}:${extra.clipId ?? ''}` : undefined;
    await social()
      .addNotification(
        { id: `n_${randomUUID().replace(/-/g, '').slice(0, 16)}`, userId, type, actorId: actor.id, actorName: actor.name, clipId: extra.clipId, text: extra.text, at, read: false },
        key,
      )
      .catch(() => false);
  }
}

/** "Your lesson is live" for everyone credited on a request that was just published. */
export async function notifyPublished(r: VideoRequestRecord): Promise<void> {
  const at = r.finishedAt ?? new Date().toISOString();
  for (const userId of creditedAccountIds(r)) {
    await social()
      .addNotification(
        { id: `n_${randomUUID().replace(/-/g, '').slice(0, 16)}`, userId, type: 'published', actorId: userId, actorName: 'LearnScroll', clipId: r.id, text: r.title.slice(0, 120), at, read: false },
        `published:${r.id}:${userId}`,
      )
      .catch(() => false);
  }
}

/** Follow target key: the account id when we know it, else "name:<lowercase name>". */
export function nameKey(name: string): string {
  return `name:${name.trim().toLowerCase()}`;
}

/** Account id for a display name, learned from published and pending requests (the people who made lessons). */
export async function accountIdForName(name: string): Promise<string | null> {
  const key = name.trim().toLowerCase();
  if (!key) return null;
  const all = await getStore().listRequests().catch(() => []);
  for (const r of all) {
    if (r.authorId && r.author.trim().toLowerCase() === key) return r.authorId;
    for (const c of r.contributions ?? []) if (c.userId && c.name.trim().toLowerCase() === key) return c.userId;
  }
  return null;
}

export async function publicName(userId: string): Promise<string | null> {
  const a = await accounts().byId(userId);
  return a ? a.name : null;
}

export function cleanText(v: unknown, max: number): string {
  return typeof v === 'string' ? v.replace(/\r\n/g, '\n').replace(/\n{3,}/g, '\n\n').trim().slice(0, max) : '';
}
