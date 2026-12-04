'use client';

import React, { useState } from 'react';
import { Lightbulb, MessagesSquare, SendHorizontal } from 'lucide-react';
import { timeAgo } from '@/lib/catalog';
import { useOpenProfile } from '@/lib/profileNav';
import { Avatar } from '@/components/ui/Avatar';
import { Sheet } from '@/components/ui/Sheet';
import type { ReelComment } from '@/types/learnscroll';

interface ReelCommentsSheetProps {
  clipTitle: string;
  comments: ReelComment[];
  userDisplayName: string;
  onAddComment: (text: string) => void;
  onToggleCommentLike: (commentId: string) => void;
  onClose: () => void;
}

/** Comments bottom sheet: list, quick-reaction row and a "Post" input. */
export function ReelCommentsSheet({
  clipTitle,
  comments,
  userDisplayName,
  onAddComment,
  onToggleCommentLike,
  onClose,
}: ReelCommentsSheetProps) {
  const [draft, setDraft] = useState('');
  const openProfile = useOpenProfile();
  const openAuthor = (name: string) => {
    onClose();
    openProfile(name);
  };

  const submit = (e?: React.FormEvent) => {
    e?.preventDefault();
    const text = draft.trim();
    if (!text) return;
    onAddComment(text);
    setDraft('');
  };

  return (
    <Sheet
      title="Discussion"
      label={`Discussion on ${clipTitle}`}
      onClose={onClose}
      height="min(72dvh, 620px)"
      footer={
        <div className="shrink-0 border-t border-ls-line bg-ls-surface pb-[max(8px,env(safe-area-inset-bottom))]">
          <form onSubmit={submit} className="flex items-center gap-3 px-4 pt-2.5">
            <Avatar name={userDisplayName} size={34} />
            <input
              type="text"
              value={draft}
              onChange={(e) => setDraft(e.target.value)}
              placeholder="Ask or add something…"
              maxLength={400}
              aria-label="Add to the discussion"
              className="flex-1 h-10 rounded-full border border-ls-line bg-ls-bg px-4 text-sm text-ls-text placeholder:text-ls-muted outline-none focus:border-ls-accent/70"
            />
            <button type="submit" disabled={!draft.trim()} className="h-10 w-10 rounded-full bg-ls-accent text-ls-ink flex items-center justify-center disabled:opacity-35 cursor-pointer disabled:cursor-default" aria-label="Send">
              <SendHorizontal size={18} />
            </button>
          </form>
        </div>
      }
    >
      {comments.length === 0 ? (
        <div className="h-full flex flex-col items-center justify-center text-center px-8 py-12">
          <MessagesSquare size={36} strokeWidth={1.6} className="text-ls-accent" />
          <p className="mt-3 font-display text-xl font-bold">No discussion yet</p>
          <p className="text-sm text-ls-muted mt-1">Ask a question or share what clicked.</p>
        </div>
      ) : (
        <ul className="px-4 py-3 space-y-5">
          {comments.map((c) => (
            <li key={c.id} className="flex items-start gap-3">
              <button type="button" onClick={() => openAuthor(c.authorName)} className="shrink-0 cursor-pointer" aria-label={`Open ${c.authorName}'s profile`}>
                <Avatar name={c.authorName} size={34} />
              </button>
              <div className="flex-1 min-w-0 text-sm">
                <p className="text-xs">
                  <button type="button" onClick={() => openAuthor(c.authorName)} className="font-semibold cursor-pointer">{c.authorHandle}</button>
                  <span className="ml-2 text-ls-muted">{timeAgo(c.createdAt)}</span>
                </p>
                <p className="mt-0.5 leading-snug break-words">{c.text}</p>
                <button type="button" onClick={() => setDraft(`@${c.authorHandle} `)} className="mt-1 text-xs font-semibold text-ls-muted cursor-pointer">
                  Reply
                </button>
              </div>
              <button
                type="button"
                onClick={() => onToggleCommentLike(c.id)}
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
