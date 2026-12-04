'use client';

import React, { useCallback, useEffect, useMemo, useState } from 'react';
import { useApp } from '@/lib/store';
import { api, SocialContext, type SocialValue } from '@/lib/social';
import { MessagesPanel } from '@/components/MessagesPanel';

/** Polls unread counts and comment counts, and hosts the inbox overlay. Mount once inside the app shell. */
export function SocialProvider({ children }: { children: React.ReactNode }) {
  const { isGuest } = useApp();
  const [unread, setUnread] = useState(0);
  const [unreadMessages, setUnreadMessages] = useState(0);
  const [commentCounts, setCommentCounts] = useState<Record<string, number>>({});
  const [inbox, setInbox] = useState<{ withId?: string; withName?: string } | null>(null);

  const refresh = useCallback(() => {
    if (isGuest) return;
    api<{ unread: number; unreadMessages: number }>('/api/notifications?count=1').then((d) => {
      if (!d) return;
      setUnread(d.unread);
      setUnreadMessages(d.unreadMessages);
    });
  }, [isGuest]);

  const loadCounts = useCallback(() => {
    api<{ counts: Record<string, number> }>('/api/comments/counts').then((d) => {
      if (d?.counts) setCommentCounts(d.counts);
    });
  }, []);

  useEffect(() => {
    loadCounts();
    refresh();
    const t1 = window.setInterval(() => document.visibilityState === 'visible' && refresh(), 30_000);
    const t2 = window.setInterval(() => document.visibilityState === 'visible' && loadCounts(), 45_000);
    return () => {
      window.clearInterval(t1);
      window.clearInterval(t2);
    };
  }, [refresh, loadCounts]);

  const bumpComments = useCallback((clipId: string, delta: number) => {
    setCommentCounts((c) => ({ ...c, [clipId]: Math.max(0, (c[clipId] ?? 0) + delta) }));
  }, []);

  const value = useMemo<SocialValue>(
    () => ({
      unread: isGuest ? 0 : unread,
      unreadMessages: isGuest ? 0 : unreadMessages,
      refresh,
      openInbox: (withId, withName) => setInbox({ withId, withName }),
      commentCounts,
      bumpComments,
    }),
    [isGuest, unread, unreadMessages, refresh, commentCounts, bumpComments],
  );

  return (
    <SocialContext.Provider value={value}>
      {children}
      {inbox && !isGuest && <MessagesPanel initial={inbox} onClose={() => { setInbox(null); refresh(); }} onChanged={refresh} />}
    </SocialContext.Provider>
  );
}
