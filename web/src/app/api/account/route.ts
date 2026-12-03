import {
  accounts,
  clearCookie,
  currentAccount,
  hashPassword,
  sameOrigin,
  toPublic,
  verifyPassword,
} from '@/lib/server/accounts';

/**
 * The signed-in account.
 * GET                                        -> { user, state, stateUpdatedAt } or 401
 * PATCH { name? , currentPassword?, newPassword? } -> rename (used for credits) or change password
 * DELETE { password }                        -> delete the account, its sessions and saved progress
 */
export async function GET(request: Request) {
  const me = await currentAccount(request);
  if (!me) return Response.json({ user: null }, { status: 401 });
  const saved = await accounts().getState(me.id);
  return Response.json({ user: toPublic(me), state: saved?.state ?? null, stateUpdatedAt: saved?.updatedAt ?? null });
}

export async function PATCH(request: Request) {
  if (!sameOrigin(request)) return Response.json({ error: 'Cross-site request blocked.' }, { status: 403 });
  const me = await currentAccount(request);
  if (!me) return Response.json({ error: 'Sign in first.' }, { status: 401 });
  const b = (await request.json().catch(() => ({}))) as Record<string, unknown>;

  if (typeof b.newPassword === 'string') {
    if (typeof b.currentPassword !== 'string' || !(await verifyPassword(b.currentPassword, me.passwordHash))) {
      return Response.json({ error: 'Your current password is wrong.' }, { status: 401 });
    }
    if (b.newPassword.length < 8 || b.newPassword.length > 200) {
      return Response.json({ error: 'Use a new password with at least 8 characters.' }, { status: 422 });
    }
    await accounts().update(me.id, { passwordHash: await hashPassword(b.newPassword) });
  }

  if (typeof b.name === 'string') {
    const name = b.name.trim().replace(/\s+/g, ' ').slice(0, 40);
    if (name.length < 2) return Response.json({ error: 'Names need at least 2 letters.' }, { status: 422 });
    await accounts().update(me.id, { name });
  }

  const fresh = await accounts().byId(me.id);
  return Response.json({ user: fresh ? toPublic(fresh) : null });
}

export async function DELETE(request: Request) {
  if (!sameOrigin(request)) return Response.json({ error: 'Cross-site request blocked.' }, { status: 403 });
  const me = await currentAccount(request);
  if (!me) return Response.json({ error: 'Sign in first.' }, { status: 401 });
  const b = (await request.json().catch(() => ({}))) as Record<string, unknown>;
  if (typeof b.password !== 'string' || !(await verifyPassword(b.password, me.passwordHash))) {
    return Response.json({ error: 'Enter your password to delete the account.' }, { status: 401 });
  }
  await accounts().remove(me.id);
  return Response.json({ ok: true }, { headers: { 'Set-Cookie': clearCookie(request) } });
}
