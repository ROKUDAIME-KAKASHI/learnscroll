import { clearCookie, endSession } from '@/lib/server/accounts';

/** POST /api/auth/logout -> ends this device's session. */
export async function POST(request: Request) {
  await endSession(request);
  return Response.json({ ok: true }, { headers: { 'Set-Cookie': clearCookie(request) } });
}
