import { clipOwners, limited, notify, rateLimited, writer } from '@/lib/server/social';

/**
 * POST /api/likes { clipId, on } -> tells the lesson's credited creators someone clicked with it.
 * The like itself lives on the learner's device; this only creates the notification (once per person and lesson).
 */
export async function POST(request: Request) {
  const w = await writer(request);
  if ('error' in w) return w.error;
  const body = (await request.json().catch(() => ({}))) as { clipId?: unknown; on?: unknown };
  const clipId = typeof body.clipId === 'string' ? body.clipId : '';
  if (!/^clip-[a-z0-9-]{1,80}$/i.test(clipId)) return Response.json({ error: 'bad clipId' }, { status: 400 });
  if (limited(w.me.id, 'like', 60, 60_000)) return rateLimited();
  if (body.on === true) {
    const owners = await clipOwners(clipId);
    await notify(owners.ids, w.me, 'like', { clipId, dedupe: true });
  }
  return Response.json({ ok: true });
}
