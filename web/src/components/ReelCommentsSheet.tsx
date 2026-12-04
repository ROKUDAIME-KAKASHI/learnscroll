'use client';

import React, { useCallback, useEffect, useRef, useState } from 'react';
import { Lightbulb, MessagesSquare, SendHorizontal, Trash2 } from 'lucide-react';
import { handleFor, timeAgo } from '@/lib/catalog';
import { track } from '@/lib/engagement';
import { useOpenProfile } from '@/lib/profileNav';
import { api, useNeedAccount, useSocial } from '@/lib/social';
import { useApp } from '@/lib/store';
import { Avatar } from '@/components/ui/Avatar';
import { Sheet } from '@/components/ui/Sheet';
import type { ReelComment } from '@/types/learnscroll';

interface ReelCommentsSheetProps {
  clipId: string;
  clipTitle: string;
  /** on-device comments from before comments were shared; only shown if the server can't be reached */
  comments: ReelComment[];
  userDisplayName: string;
  onAddComment: (text: string) => void;
  onToggleCommentLike: (commentId: string) => void;
  onClose: () => void;
}

interface ServerComment {
  id: string;
  clipId: string;
  userId: string;
  authorName: string;
  text: string;
  createdAt: string;
  likes: number;
  likedByMe: boolean;
}

/** Public discussion on a lesson: everyone's comments, newest first, refreshed while open. */
export function ReelCommentsSheet({
  clipId,
  clipTitle,
  comments: localComments,
  userDisplayName,
  onAddComment,
  onToggleCommentLike,
  onClose,
}: ReelCommentsSheetProps) {
  const { isGuest } = useApp();
  const { bumpComments } = useSocial();
  const needAccount = useNeedAccount();
  const [draft, setDraft] = useState('');
  const [items, setItems] = useState<ServerComment[] | null>(null);
  const [offline, setOffline] = useState(false);
  const [meId, setMeId] = useState<string | null>(null);
  const [error, setError] = useState('');
  const pending = useRef(0);
  const openProfile = useOpenProfile();
  const openAuthor = (name: string) => {
    onClose();
    openProfile(name);
  };

  const load = useCallback(async () => {
    const d = await api<{ comments: ServerComment[]; meId: string | null }>(`/api/comments?clipId=${encodeURIComponent(clipId)}`);
    if (!d) {
      setOffline(true);
      return;
    }
    setOffline(false);
    setMeId(d.meId);
    // don't clobber an optimistic post that is still on its way to the server
    if (pending.current === 0) setItems(d.comments);
  }, [clipId]);

  useEffect(() => {
    // eslint-disable-next-line react-hooks/set-state-in-effect -- initial fetch on mount
    load();
    const t = window.setInterval(() => document.visibilityState === 'visible' && load(), 10_000);
    return () => window.clearInterval(t);
  }, [load]);

  const useLocal = offline && items === null;

  const submit = async (e?: React.FormEvent) => {
    e?.preventDefault();
    const text = draft.trim();
    if (!text) return;
    if (useLocal) {
      onAddComment(text);
      setDraft('');
      return;
    }
    if (isGuest) return needAccount();
    setError('');
    const temp: ServerComment = {
      id: `tmp-${Date.now()}`,
      clipId,
      userId: meId ?? 'me',
      authorName: userDisplayName,
      text,
      createdAt: new Date().toISOString(),
      likes: 0,
      likedByMe: false,
    };
    setItems((cur) => [temp, ...(cur ?? [])]);
    setDraft('');
    pending.current += 1;
    const res = await api<{ comment: ServerComment }>('/api/comments', { body: { clipId, text } });
    pending.current -= 1;
    if (res) {
      setItems((cur) => (cur ?? []).map((c) => (c.id === temp.id ? res.comment : c)));
      setMeId(res.comment.userId);
      bumpComments(clipId, 1);
      track(clipId, 'comment');
    } else {
      setItems((cur) => (cur ?? []).filter((c) => c.id !== temp.id));
      setDraft(text);
      setError("Couldn't post that. Check your connection and try again.");
    }
  };

  const toggleLike = async (c: ServerComment) => {
    if (isGuest) return needAccount();
    const apply = (liked: boolean, likes: number) =>
      setItems((cur) => (cur ?? []).map((x) => (x.id === c.id ? { ...x, likedByMe: liked, likes } : x)));
    apply(!c.likedByMe, Math.max(0, c.likes + (c.likedByMe ? -1 : 1)));
    const res = await api<{ likes: number; liked: boolean }>('/api/comments', { method: 'PATCH', body: { id: c.id } });
    if (res) apply(res.liked, res.likes);
    else apply(c.likedByMe, c.likes);
  };

  const remove = async (c: ServerComment) => {
    setItems((cur) => (cur ?? []).filter((x) => x.id !== c.id));
    const res = await api<{ ok: boolean }>(`/api/comments?id=${encodeURIComponent(c.id)}`, { method: 'DELETE' });
    if (res) bumpComments(clipId, -1);
    else load();
  };

  // one list shape for both modes
  const rows: (ServerComment & { handle: string; mine: boolean })[] = useLocal
    ? localComments.map((c) => ({
        id: c.id,
        clipId,
        userId: '',
        authorName: c.authorName,
        text: c.text,
        createdAt: c.createdAt,
        likes: c.likes,
        likedByMe: Boolean(c.likedByMe),
        handle: c.authorHandle,
        mine: false,
      }))
    : (items ?? []).map((c) => ({ ...c, handle: handleFor(c.authorName), mine: Boolean(meId) && c.userId === meId }));

  return (
    <Sheet
      title="Discussion"
      label={`Discussion on ${clipTitle}`}
      onClose={onClose}
      height="min(72dvh, 620px)"
      footer={
        <div className="shrink-0 border-t border-ls-line bg-ls-surface pb-[max(8px,env(safe-area-inset-bottom))]">
          {error && <p className="px-4 pt-2 text-xs text-ls-danger">{error}</p>}
          {isGuest && !useLocal ? (
            <div className="px-4 pt-3">
              <button type="button" onClick={needAccount} className="w-full h-10 rounded-full bg-ls-accent text-ls-ink text-sm font-bold cursor-pointer">
                Sign in to join the discussion
              </button>
            </div>
          ) : (
            <form onSubmit={submit} className="flex items-center gap-3 px-4 pt-2.5">
              <Avatar name={userDisplayName} size={34} />
              <input
                type="text"
                value={draft}
                onChange={(e) => setDraft(e.target.value)}
                placeholder="Ask or add something…"
                maxLength={500}
                aria-label="Add to the discussion"
                className="flex-1 h-10 rounded-full border border-ls-line bg-ls-bg px-4 text-sm text-ls-text placeholder:text-ls-muted outline-none focus:border-ls-accent/70"
              />
              <button type="submit" disabled={!draft.trim()} className="h-10 w-10 rounded-full bg-ls-accent text-ls-ink flex items-center justify-center disabled:opacity-35 cursor-pointer disabled:cursor-default" aria-label="Send">
                <SendHorizontal size={18} />
              </button>
            </form>
          )}
        </div>
      }
    >
      {!useLocal && items === null ? (
        <p className="px-5 py-10 text-center text-sm text-ls-muted">Loading…</p>
      ) : rows.length === 0 ? (
        <div className="h-full flex flex-col items-center justify-center text-center px-8 py-12">
          <MessagesSquare size={36} strokeWidth={1.6} className="text-ls-accent" />
          <p className="mt-3 font-display text-xl font-bold">No discussion yet</p>
          <p className="text-sm text-ls-muted mt-1">Ask a question or share what clicked.</p>
        </div>
      ) : (
        <ul className="px-4 py-3 space-y-5">
          {rows.map((c) => (
            <li key={c.id} className="flex items-start gap-3">
              <button type="button" onClick={() => openAuthor(c.authorName)} className="shrink-0 cursor-pointer" aria-label={`Open ${c.authorName}'s profile`}>
                <Avatar name={c.authorName} size={34} />
              </button>
              <div className="flex-1 min-w-0 text-sm">
                <p className="text-xs">
                  <button type="button" onClick={() => openAuthor(c.authorName)} className="font-semibold cursor-pointer">{c.handle}</button>
                  <span className="ml-2 text-ls-muted">{timeAgo(c.createdAt)}</span>
                </p>
                <p className="mt-0.5 leading-snug break-words whitespace-pre-wrap">{c.text}</p>
                <div className="mt-1 flex items-center gap-4">
                  <button type="button" onClick={() => setDraft(`@${c.handle} `)} className="text-xs font-semibold text-ls-muted cursor-pointer">
                    Reply
                  </button>
                  {c.mine && !c.id.startsWith('tmp-') && (
                    <button type="button" onClick={() => remove(c)} className="inline-flex items-center gap-1 text-xs font-semibold text-ls-muted hover:text-ls-danger cursor-pointer" aria-label="Delete your comment">
                      <Trash2 size={12} /> Delete
                    </button>
                  )}
                </div>
              </div>
              <button
                type="button"
                onClick={() => (useLocal ? onToggleCommentLike(c.id) : toggleLike(c))}
                disabled={c.id.startsWith('tmp-')}
                className="flex flex-col items-center gap-0.5 pt-2 text-ls-muted hover:text-ls-text cursor-pointer shrink-0"
                aria-label={c.likedByMe ? 'Remove helpful mark' : 'Mark as helpful'}
                aria-pressed={c.likedByMe}
              >
                <Lightbulb size={15} className={c.likedByMe ? 'text-ls-spark' : ''} />
                {c.likes > 0 && <span className="text-[11px] tabular-nums">{c.likes}</span>}
              </button>
            </li>
          ))}
        </ul>
      )}
    </Sheet>
  );
}
