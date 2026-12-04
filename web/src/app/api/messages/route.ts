import { randomUUID } from 'crypto';
import { accounts, currentAccount } from '@/lib/server/accounts';
import { cleanText, limited, notify, rateLimited, social, writer } from '@/lib/server/social';

/**
 * GET  /api/messages                    -> my conversations (other person's name, last message, unread count)
 * GET  /api/messages?with=<accountId>   -> the thread with that person, oldest first; opening it marks it read
 * POST /api/messages { to, text }       -> send a message (signed in, 1000 chars max)
 * Only the two people in a conversation can read it.
 */
export async function GET(request: Request) {
  const me = await currentAccount(request);
  if (!me) return Response.json({ error: 'sign in first' }, { status: 401 });
  const other = new URL(request.url).searchParams.get('with')?.slice(0, 60);
  if (other) {
    const person = await accounts().byId(other);
    if (!person) return Response.json({ error: 'not found' }, { status: 404 });
    const messages = await social().thread(me.id, other, 200);
    if (messages.some((m) => m.toId === me.id && !m.read)) await social().markThreadRead(me.id, other);
    return Response.json({ with: { id: person.id, name: person.name }, messages, meId: me.id });
  }
  const list = await social().conversations(me.id);
  const conversations = [];
  for (const c of list.slice(0, 100)) {
    const p = await accounts().byId(c.withId);
    if (p) conversations.push({ ...c, withName: p.name });
  }
  return Response.json({ conversations, meId: me.id });
}

export async function POST(request: Request) {
  const w = await writer(request);
  if ('error' in w) return w.error;
  const body = (await request.json().catch(() => ({}))) as { to?: unknown; text?: unknown };
  const to = typeof body.to === 'string' ? body.to.slice(0, 60) : '';
  const text = cleanText(body.text, 1000);
  if (!to || !text) return Response.json({ error: 'bad request' }, { status: 400 });
  if (to === w.me.id) return Response.json({ error: 'you cannot message yourself' }, { status: 400 });
  if (limited(w.me.id, 'message', 20, 60_000)) return rateLimited();
  const person = await accounts().byId(to);
  if (!person) return Response.json({ error: 'person not found' }, { status: 404 });
  const message = { id: `m_${randomUUID().replace(/-/g, '').slice(0, 16)}`, fromId: w.me.id, toId: to, text, at: new Date().toISOString(), read: false };
  await social().addMessage(message);
  // one "sent you a message" note per person until they read it (the badge on the inbox covers the rest)
  const unreadFromMe = (await social().conversations(to)).find((c) => c.withId === w.me.id)?.unread ?? 0;
  if (unreadFromMe <= 1) await notify([to], w.me, 'message', { text: text.slice(0, 120) });
  return Response.json({ message });
}
