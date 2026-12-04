import { randomUUID } from 'crypto';
import { currentAccount } from '@/lib/server/accounts';
import { clipOwners, cleanText, limited, notify, rateLimited, social, writer } from '@/lib/server/social';

const CLIP_ID = /^clip-[a-z0-9-]{1,80}$/i;

/**
 * GET    /api/comments?clipId=...        -> everyone's comments on a lesson, newest first (public)
 * POST   /api/comments { clipId, text }  -> add a comment (signed in, 500 chars max)
 * PATCH  /api/comments { id }            -> toggle "helpful" on a comment (signed in)
 * DELETE /api/comments?id=...            -> delete your own comment
 */
export async function GET(request: Request) {
  const clipId = new URL(request.url).searchParams.get('clipId') ?? '';
  if (!CLIP_ID.test(clipId)) return Response.json({ error: 'bad clipId' }, { status: 400 });
  const me = await currentAccount(request);
  const comments = await social().listComments(clipId, me?.id ?? null);
  return Response.json({ comments, meId: me?.id ?? null });
}

export async function POST(request: Request) {
  const w = await writer(request);
  if ('error' in w) return w.error;
  const body = (await request.json().catch(() => ({}))) as { clipId?: unknown; text?: unknown };
  const clipId = typeof body.clipId === 'string' ? body.clipId : '';
  const text = cleanText(body.text, 500);
  if (!CLIP_ID.test(clipId) || !text) return Response.json({ error: 'bad request' }, { status: 400 });
  if (limited(w.me.id, 'comment', 8, 60_000)) return rateLimited();
  const comment = {
    id: `c_${randomUUID().replace(/-/g, '').slice(0, 16)}`,
    clipId,
    userId: w.me.id,
    authorName: w.me.name.slice(0, 60),
    text,
    createdAt: new Date().toISOString(),
  };
  await social().addComment(comment);
  const owners = await clipOwners(clipId);
  await notify(owners.ids, w.me, 'comment', { clipId, text: text.slice(0, 120) });
  return Response.json({ comment: { ...comment, likes: 0, likedByMe: false } });
}

export async function PATCH(request: Request) {
  const w = await writer(request);
  if ('error' in w) return w.error;
  const body = (await request.json().catch(() => ({}))) as { id?: unknown };
  const id = typeof body.id === 'string' ? body.id.slice(0, 40) : '';
  if (!id) return Response.json({ error: 'bad request' }, { status: 400 });
  if (limited(w.me.id, 'commentlike', 40, 60_000)) return rateLimited();
  const r = await social().toggleCommentLike(id, w.me.id);
  return r ? Response.json(r) : Response.json({ error: 'not found' }, { status: 404 });
}

export async function DELETE(request: Request) {
  const w = await writer(request);
  if ('error' in w) return w.error;
  const id = new URL(request.url).searchParams.get('id')?.slice(0, 40) ?? '';
  if (!id) return Response.json({ error: 'bad request' }, { status: 400 });
  const ok = await social().deleteComment(id, w.me.id);
  return ok ? Response.json({ ok: true }) : Response.json({ error: 'not found' }, { status: 404 });
}
