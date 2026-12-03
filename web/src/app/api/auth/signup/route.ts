import {
  accounts,
  hashPassword,
  newAccountId,
  sameOrigin,
  startSession,
  toPublic,
  validEmail,
  type Account,
} from '@/lib/server/accounts';

/** POST /api/auth/signup { name, email, password } -> creates the account and signs it in. */
export async function POST(request: Request) {
  if (!sameOrigin(request)) return Response.json({ error: 'Cross-site request blocked.' }, { status: 403 });
  const b = (await request.json().catch(() => ({}))) as Record<string, unknown>;
  const name = typeof b.name === 'string' ? b.name.trim().replace(/\s+/g, ' ').slice(0, 40) : '';
  const email = typeof b.email === 'string' ? b.email.trim().toLowerCase() : '';
  const password = typeof b.password === 'string' ? b.password : '';

  if (name.length < 2) return Response.json({ error: 'Add your name (at least 2 letters).' }, { status: 422 });
  if (!validEmail(email)) return Response.json({ error: 'That email address does not look right.' }, { status: 422 });
  if (password.length < 8) return Response.json({ error: 'Use a password with at least 8 characters.' }, { status: 422 });
  if (password.length > 200) return Response.json({ error: 'That password is too long.' }, { status: 422 });

  const account: Account = {
    id: newAccountId(),
    email,
    name,
    createdAt: new Date().toISOString(),
    passwordHash: await hashPassword(password),
  };
  if (!(await accounts().create(account))) {
    return Response.json({ error: 'An account with this email already exists. Sign in instead.' }, { status: 409 });
  }
  const setCookie = await startSession(account.id, request);
  return Response.json({ user: toPublic(account), state: null }, { status: 201, headers: { 'Set-Cookie': setCookie } });
}
