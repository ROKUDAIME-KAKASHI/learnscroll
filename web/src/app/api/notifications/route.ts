import { currentAccount } from '@/lib/server/accounts';
import { getStore } from '@/lib/server/store';
import { notifyPublished, social, writer } from '@/lib/server/social';

const DAY = 86400_000;

/**
 * GET  /api/notifications            -> my notifications (newest first) + unread count + unread messages
 * GET  /api/notifications?count=1    -> just the counts (cheap poll)
 * POST /api/notifications { ids? }   -> mark some (or all) as read
 */
export async function GET(request: Request) {
  const me = await currentAccount(request);
  if (!me) return Response.json({ notifications: [], unread: 0, unreadMessages: 0 });
  const countOnly = new URL(request.url).searchParams.get('count') === '1';

  // catch-up: lessons of mine published recently (by any route, including the local studio) get their "live" note once
  const recent = (await getStore().listRequests().catch(() => [])).filter(
    (r) =>
      r.status === 'published' &&
      (r.authorId === me.id || (r.contributions ?? []).some((c) => c.userId === me.id)) &&
      Date.now() - new Date(r.finishedAt ?? r.submittedAt).getTime() < 14 * DAY,
  );
  for (const r of recent) await notifyPublished(r);

  const [unread, unreadMessages] = await Promise.all([social().unreadCount(me.id), social().unreadMessages(me.id)]);
  if (countOnly) return Response.json({ unread, unreadMessages });
  const notifications = await social().listNotifications(me.id, 60);
  return Response.json({ notifications, unread, unreadMessages });
}

export async function POST(request: Request) {
  const w = await writer(request);
  if ('error' in w) return w.error;
  const body = (await request.json().catch(() => ({}))) as { ids?: unknown };
  const ids = Array.isArray(body.ids) ? body.ids.filter((x): x is string => typeof x === 'string').slice(0, 100) : undefined;
  await social().markRead(w.me.id, ids);
  return Response.json({ ok: true });
}
