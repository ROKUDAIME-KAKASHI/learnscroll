import { authorized, getStore } from '@/lib/server/store';
import { notifyPublished } from '@/lib/server/social';

/**
 * Studio PC job queue (hosted mode). All calls need Authorization: Bearer STUDIO_TOKEN.
 *
 * POST { action: "claim" }                                   -> oldest queued request + its brief, marked in_production
 * POST { action: "done", id, videoUrl, posterUrl? }          -> published
 * POST { action: "failed", id, note }                        -> declined, with a short reason the student sees
 */
export async function POST(request: Request) {
  if (!authorized(request, 'STUDIO_TOKEN')) return Response.json({ error: 'unauthorized' }, { status: 401 });
  const store = getStore();
  const b = (await request.json().catch(() => ({}))) as Record<string, unknown>;
  const now = new Date().toISOString();

  if (b.action === 'claim') {
    const queued = (await store.listRequests())
      .filter((r) => r.status === 'queued')
      .sort((a, c) => a.submittedAt.localeCompare(c.submittedAt));
    const next = queued[0];
    if (!next) return Response.json({ job: null });
    const claimed = await store.updateRequest(next.id, { status: 'in_production', startedAt: now });
    await store.beat({ lastSeen: now, busyWith: next.id });
    return Response.json({ job: claimed, brief: await store.getBrief(next.id) });
  }

  const id = typeof b.id === 'string' ? b.id : '';
  if (!id) return Response.json({ error: 'missing id' }, { status: 400 });

  if (b.action === 'done') {
    const videoUrl = typeof b.videoUrl === 'string' ? b.videoUrl : '';
    if (!/^https:\/\//.test(videoUrl)) return Response.json({ error: 'videoUrl must be an https URL' }, { status: 400 });
    const posterUrl = typeof b.posterUrl === 'string' && /^https:\/\//.test(b.posterUrl) ? b.posterUrl : undefined;
    const saved = await store.updateRequest(id, { status: 'published', finishedAt: now, videoUrl, posterUrl, note: undefined });
    // tell the credited students their lesson is live (never blocks the studio's upload)
    if (saved) await notifyPublished(saved).catch(() => undefined);
    return Response.json({ request: saved });
  }

  if (b.action === 'failed') {
    const note = typeof b.note === 'string' ? b.note.slice(0, 120) : 'The studio could not finish this one.';
    const saved = await store.updateRequest(id, { status: 'declined', finishedAt: now, note });
    return Response.json({ request: saved });
  }

  return Response.json({ error: 'unknown action' }, { status: 400 });
}
