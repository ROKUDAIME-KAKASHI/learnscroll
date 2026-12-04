'use client';

import React, { useCallback, useEffect, useMemo, useRef, useState } from 'react';
import { Heart, MessageCircle, MessageSquare, PartyPopper, UserPlus } from 'lucide-react';
import { timeAgo, useCatalog } from '@/lib/catalog';
import { useOpenProfile } from '@/lib/profileNav';
import { api, useSocial } from '@/lib/social';
import { useApp } from '@/lib/store';
import { Avatar } from '@/components/ui/Avatar';

interface Note {
  id: string;
  type: 'like' | 'comment' | 'follow' | 'message' | 'published';
  actorId: string;
  actorName: string;
  clipId?: string;
  text?: string;
  at: string;
  read: boolean;
}

const SHOWN = 8;

/** "Activity": who clicked, commented, followed or wrote to you, and when your lessons go live. */
export function NotificationsList({ onOpenReels }: { onOpenReels?: (clipId?: string) => void }) {
  const { isGuest } = useApp();
  const { refresh, openInbox } = useSocial();
  const { clips } = useCatalog();
  const openProfile = useOpenProfile();
  const [notes, setNotes] = useState<Note[] | null>(null);
  const [all, setAll] = useState(false);
  const seen = useRef(new Set<string>());
  const [fresh, setFresh] = useState<Set<string>>(() => new Set());
  const titleById = useMemo(() => new Map(clips.map((c) => [c.id, c.title])), [clips]);

  const load = useCallback(async () => {
    const d = await api<{ notifications: Note[]; unread: number }>('/api/notifications');
    if (!d) return;
    setNotes(d.notifications);
    // viewing them marks them read; the rows keep their highlight for this visit
    const unseen = d.notifications.filter((n) => !n.read && !seen.current.has(n.id));
    if (unseen.length) {
      unseen.forEach((n) => seen.current.add(n.id));
      setFresh((f) => new Set([...f, ...unseen.map((n) => n.id)]));
      window.setTimeout(() => {
        api('/api/notifications', { body: { ids: unseen.map((n) => n.id) } }).then(() => refresh());
      }, 1200);
    }
  }, [refresh]);

  useEffect(() => {
    if (isGuest) return;
    // eslint-disable-next-line react-hooks/set-state-in-effect -- initial fetch on mount
    load();
    const t = window.setInterval(() => document.visibilityState === 'visible' && load(), 30_000);
    return () => window.clearInterval(t);
  }, [isGuest, load]);

  if (isGuest) return null;

  const title = (n: Note) => `“${(n.clipId && titleById.get(n.clipId)) || n.text || 'your lesson'}”`;
  const describe = (n: Note): React.ReactNode => {
    switch (n.type) {
      case 'like':
        return <><b>{n.actorName}</b> clicked with your lesson {title(n)}</>;
      case 'comment':
        return <><b>{n.actorName}</b> commented{n.text ? `: ${n.text}` : ''}</>;
      case 'follow':
        return <><b>{n.actorName}</b> started following you</>;
      case 'message':
        return <><b>{n.actorName}</b> sent you a message{n.text ? `: ${n.text}` : ''}</>;
      case 'published':
        return <>Your lesson {title(n)} is live</>;
    }
  };
  const badge = (t: Note['type']) => {
    const cls = 'absolute -bottom-1 -right-1 h-[18px] w-[18px] rounded-full flex items-center justify-center ring-2 ring-ls-bg';
    switch (t) {
      case 'like':
        return <span className={`${cls} bg-ls-danger text-white`}><Heart size={10} fill="currentColor" /></span>;
      case 'comment':
        return <span className={`${cls} bg-ls-violet text-white`}><MessageSquare size={10} fill="currentColor" /></span>;
      case 'follow':
        return <span className={`${cls} bg-ls-accent text-ls-ink`}><UserPlus size={10} /></span>;
      case 'message':
        return <span className={`${cls} bg-ls-accent text-ls-ink`}><MessageCircle size={10} /></span>;
      case 'published':
        return <span className={`${cls} bg-ls-spark text-ls-ink`}><PartyPopper size={10} /></span>;
    }
  };
  const open = (n: Note) => {
    if (n.type === 'follow') openProfile(n.actorName);
    else if (n.type === 'message') openInbox(n.actorId, n.actorName);
    else if (n.clipId) onOpenReels?.(n.clipId);
  };

  const list = notes ?? [];
  const shown = all ? list : list.slice(0, SHOWN);

  return (
    <section className="pt-2 pb-2">
      <h2 className="px-4 pb-1 font-display text-lg font-bold">Activity</h2>
      {notes === null ? (
        <p className="px-4 pb-3 text-sm text-ls-muted">Loading…</p>
      ) : list.length === 0 ? (
        <p className="px-4 pb-3 text-sm text-ls-muted">When someone clicks with, comments on or follows you, it shows up here.</p>
      ) : (
        <>
          <ul>
            {shown.map((n) => (
              <li key={n.id}>
                <button
                  type="button"
                  onClick={() => open(n)}
                  className={`w-full flex items-center gap-3 px-4 py-2.5 text-left cursor-pointer hover:bg-white/5 ${fresh.has(n.id) ? 'bg-ls-accent/[0.06]' : ''}`}
                >
                  <span className="relative shrink-0">
                    <Avatar name={n.type === 'published' ? 'LearnScroll' : n.actorName} size={40} />
                    {badge(n.type)}
                  </span>
                  <span className="flex-1 min-w-0 text-sm leading-snug line-clamp-2 break-words">{describe(n)}</span>
                  <span className="shrink-0 text-xs text-ls-muted">{timeAgo(n.at)}</span>
                </button>
              </li>
            ))}
          </ul>
          {list.length > SHOWN && (
            <button type="button" onClick={() => setAll((a) => !a)} className="px-4 pt-1 text-sm font-semibold text-ls-muted hover:text-ls-text cursor-pointer">
              {all ? 'Show less' : `Show all ${list.length}`}
            </button>
          )}
        </>
      )}
      <div className="h-px bg-ls-line mt-3" />
    </section>
  );
}
