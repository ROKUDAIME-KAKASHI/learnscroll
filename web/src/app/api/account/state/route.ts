import { currentAccount, sameOrigin, saveState } from '@/lib/server/accounts';

/** PUT /api/account/state { state } -> saves this account's learning progress (streak, XP, saves, topics...). */
export async function PUT(request: Request) {
  if (!sameOrigin(request)) return Response.json({ error: 'Cross-site request blocked.' }, { status: 403 });
  const me = await currentAccount(request);
  if (!me) return Response.json({ error: 'Sign in first.' }, { status: 401 });
  const raw = await request.text();
  if (raw.length > 650_000) return Response.json({ error: 'Progress is too large to save.' }, { status: 413 });
  let body: { state?: unknown };
  try {
    body = JSON.parse(raw);
  } catch {
    return Response.json({ error: 'Could not read the request.' }, { status: 400 });
  }
  if (!body.state || typeof body.state !== 'object') return Response.json({ error: 'Missing state.' }, { status: 400 });
  const updatedAt = await saveState(me.id, body.state);
  if (!updatedAt) return Response.json({ error: 'Progress is too large to save.' }, { status: 413 });
  return Response.json({ ok: true, updatedAt });
}
