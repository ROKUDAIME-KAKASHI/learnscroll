import { authorized, getStore } from '@/lib/server/store';
import { studioInfo } from '@/lib/server/requests';

/**
 * GET  /api/studio                              -> public: is the studio online, queue length, typical build time
 * POST /api/studio { action: "beat", busyWith? } -> studio PC heartbeat (Authorization: Bearer STUDIO_TOKEN)
 */
export async function GET() {
  return Response.json({ studio: await studioInfo() });
}

export async function POST(request: Request) {
  if (!authorized(request, 'STUDIO_TOKEN')) return Response.json({ error: 'unauthorized' }, { status: 401 });
  const b = (await request.json().catch(() => ({}))) as { action?: string; busyWith?: string };
  if (b.action !== 'beat') return Response.json({ error: 'unknown action' }, { status: 400 });
  await getStore().beat({ lastSeen: new Date().toISOString(), busyWith: typeof b.busyWith === 'string' ? b.busyWith.slice(0, 80) : undefined });
  return Response.json({ ok: true });
}
