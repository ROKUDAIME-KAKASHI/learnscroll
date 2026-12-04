import { currentAccount } from '@/lib/server/accounts';
import { accountIdForName, limited, nameKey, notify, rateLimited, social, writer } from '@/lib/server/social';

async function keysFor(name: string): Promise<{ keys: string[]; accountId: string | null }> {
  const accountId = await accountIdForName(name);
  return { keys: [...(accountId ? [accountId] : []), nameKey(name)], accountId };
}

/** GET /api/follows?name=Riya -> { count, following } (public count; "following" only when signed in) */
export async function GET(request: Request) {
  const name = new URL(request.url).searchParams.get('name')?.trim().slice(0, 80) ?? '';
  if (!name) return Response.json({ error: 'missing name' }, { status: 400 });
  const { keys } = await keysFor(name);
  const me = await currentAccount(request);
  const [count, following] = await Promise.all([social().followerCount(keys), me ? social().isFollowing(me.id, keys) : false]);
  return Response.json({ count, following });
}

/** POST /api/follows { name, on } -> follow or unfollow a person (by display name); notifies them once. */
export async function POST(request: Request) {
  const w = await writer(request);
  if ('error' in w) return w.error;
  const body = (await request.json().catch(() => ({}))) as { name?: unknown; on?: unknown };
  const name = typeof body.name === 'string' ? body.name.trim().slice(0, 80) : '';
  if (!name) return Response.json({ error: 'bad request' }, { status: 400 });
  if (limited(w.me.id, 'follow', 30, 60_000)) return rateLimited();
  const { keys, accountId } = await keysFor(name);
  if (accountId === w.me.id || name.toLowerCase() === w.me.name.trim().toLowerCase()) return Response.json({ error: 'cannot follow yourself' }, { status: 400 });
  const on = body.on === true;
  const target = keys[0]; // account id when known, else name key
  const changed = await social().setFollow(w.me.id, target, on);
  if (on && changed && accountId) await notify([accountId], w.me, 'follow', { dedupe: true });
  const count = await social().followerCount(keys);
  return Response.json({ ok: true, count });
}
