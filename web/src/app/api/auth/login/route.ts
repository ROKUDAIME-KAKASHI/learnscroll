import {
  accounts,
  clearThrottle,
  hashPassword,
  sameOrigin,
  startSession,
  throttled,
  toPublic,
  verifyPassword,
} from '@/lib/server/accounts';

// verified against when the email is unknown, so a wrong email takes as long as a wrong password
let decoyHash: Promise<string> | null = null;

/** POST /api/auth/login { email, password } -> signs in and returns the account plus its saved progress. */
export async function POST(request: Request) {
  if (!sameOrigin(request)) return Response.json({ error: 'Cross-site request blocked.' }, { status: 403 });
  const b = (await request.json().catch(() => ({}))) as Record<string, unknown>;
  const email = typeof b.email === 'string' ? b.email.trim().toLowerCase() : '';
  const password = typeof b.password === 'string' ? b.password.slice(0, 200) : '';
  if (!email || !password) return Response.json({ error: 'Enter your email and password.' }, { status: 400 });
  if (throttled(request, email)) {
    return Response.json({ error: 'Too many tries. Wait 15 minutes and try again.' }, { status: 429 });
  }

  const account = await accounts().byEmail(email);
  const ok = account
    ? await verifyPassword(password, account.passwordHash)
    : (await verifyPassword(password, await (decoyHash ??= hashPassword('decoy-password'))), false);
  if (!account || !ok) return Response.json({ error: 'Email or password is wrong.' }, { status: 401 });

  clearThrottle(request, email);
  const setCookie = await startSession(account.id, request);
  const saved = await accounts().getState(account.id);
  return Response.json(
    { user: toPublic(account), state: saved?.state ?? null, stateUpdatedAt: saved?.updatedAt ?? null },
    { headers: { 'Set-Cookie': setCookie } },
  );
}
