import { checkContribution } from '@/lib/scriptCheck';
import { COLLAB_PARTS, type CollabPart, type Contribution } from '@/lib/requestTypes';
import { collabBriefMd, publicView } from '@/lib/server/requests';
import { getStore, reviewRequired } from '@/lib/server/store';
import { triggerRequestWorker } from '@/lib/server/worker';
import { currentAccount, sameOrigin } from '@/lib/server/accounts';

const MAX_PARTS_TOTAL = 30;
const MAX_PARTS_PER_PERSON = 5;

/**
 * POST /api/collabs/:id
 *   { action: "contribute", part, text }  -> add a part as the signed-in account while it is open
 *   { action: "send" }                    -> the starter sends it to the studio (or to team review)
 */
export async function POST(request: Request, { params }: { params: Promise<{ id: string }> }) {
  const { id } = await params;
  if (!sameOrigin(request)) return Response.json({ errors: ['Cross-site request blocked.'] }, { status: 403 });
  const me = await currentAccount(request);
  if (!me) return Response.json({ errors: ['Create an account or sign in to join in.'] }, { status: 401 });
  const store = getStore();
  const rec = await store.getRequest(id);
  if (!rec || rec.kind !== 'collab') return Response.json({ errors: ['Collaboration not found.'] }, { status: 404 });

  let b: Record<string, unknown>;
  try {
    b = JSON.parse((await request.text()).slice(0, 4000));
  } catch {
    return Response.json({ errors: ['Could not read the request.'] }, { status: 400 });
  }
  const name = me.name;
  const isMe = (c: { userId?: string; name: string }) => (c.userId ? c.userId === me.id : false);

  if (b.action === 'contribute') {
    if (rec.status !== 'open') return Response.json({ errors: ['This collaboration is closed: it has gone to the studio.'] }, { status: 409 });
    const part = COLLAB_PARTS.find((p) => p.key === b.part)?.key as CollabPart | undefined;
    if (!part) return Response.json({ errors: ['Pick which part you are adding.'] }, { status: 400 });
    const text = typeof b.text === 'string' ? b.text : '';
    const check = checkContribution(text);
    if (!check.ok) return Response.json({ errors: check.errors }, { status: 422 });
    const parts = rec.contributions ?? [];
    if (parts.length >= MAX_PARTS_TOTAL) return Response.json({ errors: ['This collaboration has all the parts it can take.'] }, { status: 409 });
    if (parts.filter(isMe).length >= MAX_PARTS_PER_PERSON) {
      return Response.json({ errors: [`You can add up to ${MAX_PARTS_PER_PERSON} parts to one collaboration.`] }, { status: 409 });
    }
    const contribution: Contribution = { name, userId: me.id, part, text: text.trim(), at: new Date().toISOString() };
    const next = { ...rec, contributions: [...parts, contribution] };
    const saved = await store.updateRequest(id, { contributions: next.contributions }, collabBriefMd(next));
    return Response.json({ collab: publicView(saved ?? next) });
  }

  if (b.action === 'send') {
    const starter = rec.authorId ? rec.authorId === me.id : rec.author.trim().toLowerCase() === name.toLowerCase();
    if (!starter) {
      return Response.json({ errors: ['Only the person who started this collaboration can send it.'] }, { status: 403 });
    }
    if (rec.status !== 'open') return Response.json({ errors: ['It has already been sent.'] }, { status: 409 });
    // someone else = a different account (or, for parts from before accounts, a different name)
    const someoneElse = (c: { userId?: string; name: string }) =>
      c.userId ? c.userId !== me.id : c.name.toLowerCase() !== name.toLowerCase();
    if (!(rec.contributions ?? []).some(someoneElse)) {
      return Response.json({ errors: ['Wait until at least one other person adds a part.'] }, { status: 409 });
    }
    const status = reviewRequired() ? 'pending_review' : 'queued';
    const saved = await store.updateRequest(id, { status }, collabBriefMd(rec));
    if (status === 'queued') triggerRequestWorker();
    return Response.json({ collab: publicView(saved ?? { ...rec, status }) });
  }

  return Response.json({ errors: ['Unknown action.'] }, { status: 400 });
}
