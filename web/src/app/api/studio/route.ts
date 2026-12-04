import { authorized, getStore } from '@/lib/server/store';
import { studioInfo } from '@/lib/server/requests';

/**
 * GET  /api/studio                              -> public: is the studio online, queue length, typical build time
 * POST /api/studio { action: "beat", busy?: string[], busyWith? } -> studio PC heartbeat (Authorization: Bearer STUDIO_TOKEN)
 */
export async function GET() {
  return Response.json({ studio: await studioInfo() });
}

export async function POST(request: Request) {
  if (!authorized(request, 'STUDIO_TOKEN')) return Response.json({ error: 'unauthorized' }, { status: 401 });
  const b = (await request.json().catch(() => ({}))) as { action?: string; busyWith?: string; busy?: unknown };
  if (b.action !== 'beat') return Response.json({ error: 'unknown action' }, { status: 400 });
  // newer workers send busy: string[]; older ones only busyWith (a single id, or ids joined by commas)
  let busy: string[] | undefined;
  if (Array.isArray(b.busy)) busy = b.busy.filter((x): x is string => typeof x === 'string' && x.length > 0).slice(0, 5).map((x) => x.slice(0, 80));
  else if (typeof b.busyWith === 'string' && b.busyWith) busy = b.busyWith.split(',').map((x) => x.trim().slice(0, 80)).filter(Boolean).slice(0, 5);
  await getStore().beat({
    lastSeen: new Date().toISOString(),
    busyWith: busy?.length ? busy.join(',').slice(0, 200) : undefined,
    busy: busy?.length ? busy : undefined,
  });
  return Response.json({ ok: true });
}
