import { authorized, getStore } from '@/lib/server/store';
import { notifyPublished } from '@/lib/server/social';
import { isStudioStage, sanitizeTags, sanitizeTimings, sanitizeTokens } from '@/lib/requestTypes';

/**
 * Studio PC job queue (hosted mode). All calls need Authorization: Bearer STUDIO_TOKEN.
 *
 * POST { action: "claim" }                                   -> oldest queued request + its brief, marked in_production
 * POST { action: "progress", id, stage }                      -> current step shown to the student (only while in_production)
 * POST { action: "done", id, videoUrl, posterUrl?, timings?, tags? } -> published (timings: stage -> seconds; tags: concept words)
 * POST { action: "failed", id, note, timings?, tokens? }     -> declined, with a short reason the student sees
 * (tokens: the agent's use for this video, {fresh, cached, output, calls}; shown on the admin page)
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
    const claimed = await store.updateRequest(next.id, { status: 'in_production', startedAt: now, stage: undefined });
    // several jobs can be in flight: show every request currently in production (the heartbeat refines it)
    const busy = [...new Set([...(await store.listRequests()).filter((r) => r.status === 'in_production').map((r) => r.id), next.id])].slice(0, 5);
    await store.beat({ lastSeen: now, busyWith: busy.join(','), busy });
    return Response.json({ job: claimed, brief: await store.getBrief(next.id) });
  }

  const id = typeof b.id === 'string' ? b.id : '';
  if (!id) return Response.json({ error: 'missing id' }, { status: 400 });

  const timings = sanitizeTimings(b.timings);
  const tokens = sanitizeTokens(b.tokens);

  if (b.action === 'done') {
    const videoUrl = typeof b.videoUrl === 'string' ? b.videoUrl : '';
    if (!/^https:\/\//.test(videoUrl)) return Response.json({ error: 'videoUrl must be an https URL' }, { status: 400 });
    const posterUrl = typeof b.posterUrl === 'string' && /^https:\/\//.test(b.posterUrl) ? b.posterUrl : undefined;
    const tags = sanitizeTags(b.tags);
    const saved = await store.updateRequest(id, { status: 'published', finishedAt: now, videoUrl, posterUrl, note: undefined, stage: undefined, ...(timings ? { timings } : {}), ...(tags ? { tags } : {}), ...(tokens ? { tokens } : {}) });
    // tell the credited students their lesson is live (never blocks the studio's upload)
    if (saved) await notifyPublished(saved).catch(() => undefined);
    return Response.json({ request: saved });
  }

  if (b.action === 'failed') {
    const note = typeof b.note === 'string' ? b.note.slice(0, 120) : 'The studio could not finish this one.';
    const saved = await store.updateRequest(id, { status: 'declined', finishedAt: now, note, stage: undefined, ...(timings ? { timings } : {}), ...(tokens ? { tokens } : {}) });
    return Response.json({ request: saved });
  }

  if (b.action === 'progress') {
    if (!isStudioStage(b.stage)) return Response.json({ error: 'unknown stage' }, { status: 400 });
    const current = await store.getRequest(id);
    if (!current) return Response.json({ error: 'not found' }, { status: 404 });
    // only a request that is being made has a stage (a late update must not revive a finished one)
    if (current.status !== 'in_production') return Response.json({ error: 'not in production' }, { status: 409 });
    if (current.stage === b.stage) return Response.json({ request: current });
    return Response.json({ request: await store.updateRequest(id, { stage: b.stage }) });
  }

  return Response.json({ error: 'unknown action' }, { status: 400 });
}
