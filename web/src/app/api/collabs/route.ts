import { checkCollabStart, TOPIC_THEME } from '@/lib/scriptCheck';
import type { VideoRequestRecord } from '@/lib/requestTypes';
import { collabBriefMd, publicView } from '@/lib/server/requests';
import { getStore } from '@/lib/server/store';
import { currentAccount, sameOrigin } from '@/lib/server/accounts';

/**
 * Collaborations: someone proposes a lesson topic, others add parts (hook, explanation, example, facts,
 * visual idea), then the starter sends it to the studio. The finished video credits everyone.
 *
 * GET  /api/collabs                       -> every collaboration that isn't declined, newest first
 * POST /api/collabs { title, topicId?, notes? }  -> start one as the signed-in account (status "open")
 */

export async function GET() {
  const all = await getStore().listRequests();
  const collabs = all
    .filter((r) => r.kind === 'collab' && r.status !== 'declined')
    .map(publicView)
    .sort((a, b) => b.submittedAt.localeCompare(a.submittedAt));
  return Response.json({ collabs });
}

export async function POST(request: Request) {
  if (!sameOrigin(request)) return Response.json({ errors: ['Cross-site request blocked.'] }, { status: 403 });
  const me = await currentAccount(request);
  if (!me) return Response.json({ errors: ['Create an account or sign in to start a collaboration.'] }, { status: 401 });
  const raw = await request.text();
  if (raw.length > 6000) return Response.json({ errors: ['That is too long.'] }, { status: 413 });
  let b: Record<string, unknown>;
  try {
    b = JSON.parse(raw);
  } catch {
    return Response.json({ errors: ['Could not read the request.'] }, { status: 400 });
  }
  const title = typeof b.title === 'string' ? b.title.trim().slice(0, 120) : '';
  const notes = typeof b.notes === 'string' ? b.notes.trim().slice(0, 1200) : '';
  const topicId = typeof b.topicId === 'string' ? b.topicId : '';

  const check = checkCollabStart(title, notes);
  if (!check.ok) return Response.json({ errors: check.errors }, { status: 422 });

  const theme = TOPIC_THEME[topicId] ?? 'custom';
  const rec: VideoRequestRecord = {
    id: `clip-${theme}-c${Date.now().toString(36)}`,
    title,
    topicId: topicId || 'custom',
    author: me.name,
    authorId: me.id,
    submittedAt: new Date().toISOString(),
    status: 'open',
    kind: 'collab',
    brief: notes,
    contributions: [],
  };
  await getStore().createRequest(rec, collabBriefMd(rec));
  return Response.json({ collab: publicView(rec) }, { status: 201 });
}
