import { checkSimpleRequest, TOPIC_THEME, toRequestBriefMd, type SimpleRequestDraft } from '@/lib/scriptCheck';
import { creditKeysFor, creditsFor, type VideoRequestRecord } from '@/lib/requestTypes';
import { currentAccount, sameOrigin } from '@/lib/server/accounts';
import { getStore, reviewRequired } from '@/lib/server/store';
import { triggerRequestWorker } from '@/lib/server/worker';
import { publicView, studioInfo, withEta } from '@/lib/server/requests';

/**
 * Student video requests.
 *
 * POST /api/video-requests  { title, topicId?, script?, author? }
 *   -> validates topic/script + safety, then queues it (or holds it for team review when the app is public).
 * GET  /api/video-requests?ids=a,b    -> status, queue position and estimated time for those requests
 * GET  /api/video-requests?published=1 -> published student videos (for the feeds), with their credits
 */

const MAX_BODY = 20_000;

function asDraft(body: unknown): (SimpleRequestDraft & { author: string }) | null {
  if (!body || typeof body !== 'object') return null;
  const b = body as Record<string, unknown>;
  const title = typeof b.title === 'string' ? b.title.slice(0, 120) : '';
  const script = typeof b.script === 'string' ? b.script.slice(0, 8000) : '';
  const topicId = typeof b.topicId === 'string' ? b.topicId : '';
  if (!title && !script) return null;
  return { title, topicId, script, author: typeof b.author === 'string' ? b.author.slice(0, 40) : '' };
}

export async function POST(request: Request) {
  if (!sameOrigin(request)) return Response.json({ errors: ['Cross-site request blocked.'] }, { status: 403 });
  const me = await currentAccount(request);
  if (!me) return Response.json({ errors: ['Create an account or sign in to request a lesson.'] }, { status: 401 });
  const raw = await request.text();
  if (raw.length > MAX_BODY) return Response.json({ errors: ['That request is too long.'] }, { status: 413 });
  let parsed: unknown;
  try {
    parsed = JSON.parse(raw);
  } catch {
    return Response.json({ errors: ['Could not read the request.'] }, { status: 400 });
  }
  const draft = asDraft(parsed);
  if (!draft) return Response.json({ errors: ['Enter a topic or paste a full script.'] }, { status: 400 });

  const result = checkSimpleRequest(draft);
  if (!result.ok) return Response.json({ errors: result.errors }, { status: 422 });

  const theme = TOPIC_THEME[draft.topicId] ?? 'custom';
  const id = `clip-${theme}-s${Date.now().toString(36)}`;
  const submittedAt = new Date().toISOString();
  const record: VideoRequestRecord = {
    id,
    title: draft.title.trim() || draft.script.trim().split(/\r?\n/)[0].slice(0, 80),
    topicId: draft.topicId || 'custom',
    author: me.name,
    authorId: me.id,
    submittedAt,
    status: reviewRequired() ? 'pending_review' : 'queued',
    kind: 'solo',
  };

  await getStore().createRequest(record, toRequestBriefMd(draft, id, record.author, submittedAt));
  if (record.status === 'queued') triggerRequestWorker();

  return Response.json({ request: publicView(record) }, { status: 201 });
}

export async function GET(request: Request) {
  const params = new URL(request.url).searchParams;
  const all = await getStore().listRequests();
  if (params.get('published')) {
    const published = all
      .filter((r) => r.status === 'published')
      .map((r) => ({ ...publicView(r), credits: creditsFor(r), creditIds: creditKeysFor(r) }));
    return Response.json({ requests: published });
  }
  const ids = new Set((params.get('ids') ?? '').split(',').filter(Boolean).slice(0, 50));
  const info = await studioInfo(all);
  const mine = all.filter((r) => ids.has(r.id)).map(publicView);
  return Response.json({ requests: withEta(mine, all, info), studio: info });
}
