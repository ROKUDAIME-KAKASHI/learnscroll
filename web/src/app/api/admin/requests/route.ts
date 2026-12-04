import { getStore } from '@/lib/server/store';
import { isAdmin, studioInfo } from '@/lib/server/requests';
import { triggerRequestWorker } from '@/lib/server/worker';

/**
 * Team review of requests and collaborations. When hosted, needs an account listed in ADMIN_EMAILS
 * or Authorization: Bearer ADMIN_TOKEN.
 *
 * GET                                          -> every request with its status, plus studio info
 * POST { id, action: "approve" }               -> pending_review -> queued (the studio picks it up)
 * POST { id, action: "decline", note }         -> declined, with the reason the student sees
 * GET ?brief=<id>                            -> { brief } the private brief the studio works from
 * POST { id, action: "delete" }                -> removes the request for good
 * POST { id, action: "requeue" }               -> declined or stuck in_production -> queued again
 */
export async function GET(request: Request) {
  if (!(await isAdmin(request))) return Response.json({ error: 'unauthorized' }, { status: 401 });
  const briefId = new URL(request.url).searchParams.get('brief');
  if (briefId) return Response.json({ brief: await getStore().getBrief(briefId) });
  const all = await getStore().listRequests();
  return Response.json({ requests: [...all].reverse(), studio: await studioInfo(all) });
}

export async function POST(request: Request) {
  if (!(await isAdmin(request))) return Response.json({ error: 'unauthorized' }, { status: 401 });
  const b = (await request.json().catch(() => ({}))) as Record<string, unknown>;
  const id = typeof b.id === 'string' ? b.id : '';
  const store = getStore();
  const rec = id ? await store.getRequest(id) : null;
  if (!rec) return Response.json({ error: 'not found' }, { status: 404 });

  if (b.action === 'approve' || b.action === 'requeue') {
    const saved = await store.updateRequest(id, { status: 'queued', note: undefined, startedAt: undefined, finishedAt: undefined, stage: undefined });
    triggerRequestWorker();
    return Response.json({ request: saved });
  }
  if (b.action === 'delete') {
    await store.deleteRequest(id);
    return Response.json({ ok: true });
  }
  if (b.action === 'decline') {
    const note = typeof b.note === 'string' && b.note.trim() ? b.note.trim().slice(0, 120) : 'Not a fit for LearnScroll right now.';
    const saved = await store.updateRequest(id, { status: 'declined', note, finishedAt: new Date().toISOString(), stage: undefined });
    return Response.json({ request: saved });
  }
  return Response.json({ error: 'unknown action' }, { status: 400 });
}
