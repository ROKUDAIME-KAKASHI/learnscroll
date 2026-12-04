'use client';

import React, { useEffect, useMemo, useState } from 'react';
import { ArrowLeft, Clapperboard, Share, Users } from 'lucide-react';
import { useApp } from '@/lib/store';
import { api, useNeedAccount, useSocial } from '@/lib/social';
import { getCreatorName, sortNewestFirst } from '@/lib/clipDiscovery';
import { COMMUNITY_TOPIC, handleFor, useCatalog } from '@/lib/catalog';
import { shareProfileLink } from '@/lib/share';
import { Avatar } from '@/components/ui/Avatar';
import { ClipTile } from '@/components/ui/ClipTile';
import { ProfileButton, Stat } from '@/components/ui/ProfileBits';
import { useToast } from '@/components/ui/Toast';
import type { Clip } from '@/types/learnscroll';

type PersonTab = 'made' | 'together';

interface PersonProfileViewProps {
  name: string;
  onBack: () => void;
  onOpenReels: (clipId?: string) => void;
}

/** Someone else's profile: header, real numbers, and a grid of what they made alone and together. */
export function PersonProfileView({ name, onBack, onOpenReels }: PersonProfileViewProps) {
  const { state, topics, toggleFollowCreator, isGuest } = useApp();
  const { openInbox } = useSocial();
  const needAccount = useNeedAccount();
  const [accountId, setAccountId] = useState<string | null>(null);
  const [followers, setFollowers] = useState<number | null>(null);
  const { clips, posters, quality, published, ready } = useCatalog();
  const { toast, show } = useToast();
  const [tab, setTab] = useState<PersonTab>('made');

  const key = name.trim().toLowerCase();
  const handle = handleFor(name);
  const isFollowing = (state.followingCreators ?? []).some((n) => n.trim().toLowerCase() === key);
  const commentsByClip = state.commentsByClip ?? {};
  const watchedSet = useMemo(() => new Set(state.watchedClipIds), [state.watchedClipIds]);
  const sourceById = useMemo(() => new Map(state.sources.map((s) => [s.id, s])), [state.sources]);
  const topicById = useMemo(() => new Map([...topics, COMMUNITY_TOPIC].map((t) => [t.id, t])), [topics]);

  const { made, together } = useMemo(() => {
    const crediting = new Set(
      published
        .filter((r) => r.kind === 'collab' && (r.credits ?? []).some((n) => n.trim().toLowerCase() === key))
        .map((r) => r.id),
    );
    const madeList: Clip[] = [];
    const togetherList: Clip[] = [];
    for (const c of clips) {
      if (getCreatorName(c, sourceById.get(c.sourceId)).trim().toLowerCase() === key) madeList.push(c);
      if (crediting.has(c.id) || (c.coCreators ?? []).some((n) => n.trim().toLowerCase() === key)) togetherList.push(c);
    }
    return { made: sortNewestFirst(madeList, published), together: sortNewestFirst(togetherList, published) };
  }, [clips, published, sourceById, key]);

  const { totalViews, avgQuality } = useMemo(() => {
    const seen = new Set<string>();
    let views = 0;
    for (const c of [...made, ...together]) {
      if (seen.has(c.id)) continue;
      seen.add(c.id);
      views += quality[c.id]?.views ?? 0;
    }
    const scored = made.map((c) => quality[c.id]?.score).filter((s): s is number => typeof s === 'number');
    return {
      totalViews: views,
      avgQuality: scored.length ? Math.round(scored.reduce((a, b) => a + b, 0) / scored.length) : null,
    };
  }, [made, together, quality]);

  const topTopic = useMemo(() => {
    const counts = new Map<string, number>();
    for (const c of [...made, ...together]) counts.set(c.topicId, (counts.get(c.topicId) ?? 0) + 1);
    const best = [...counts.entries()].sort((a, b) => b[1] - a[1])[0]?.[0];
    return best ? topicById.get(best)?.name : undefined;
  }, [made, together, topicById]);

  // their account (if they have one) and real follower count come from the server
  useEffect(() => {
    let live = true;
    api<{ accountId?: string; followers?: number }>(`/api/people?name=${encodeURIComponent(name)}`).then((d) => {
      if (!live || !d) return;
      setAccountId(d.accountId ?? null);
      if (typeof d.followers === 'number') setFollowers(d.followers);
    });
    return () => {
      live = false;
    };
  }, [name]);
  const canMessage = Boolean(accountId) && accountId !== state.user?.id;
  const message = () => {
    if (isGuest) needAccount();
    else if (accountId) openInbox(accountId, name);
  };

  const grid = tab === 'made' ? made : together;
  const tabs: { key: PersonTab; label: string; icon: React.ReactNode }[] = [
    { key: 'made', label: 'Made', icon: <Clapperboard size={16} /> },
    { key: 'together', label: 'Together', icon: <Users size={16} /> },
  ];

  const share = () => {
    shareProfileLink(name).then((m) => m && show(m));
  };
  const follow = () => {
    toggleFollowCreator(name);
    setFollowers((n) => (n === null ? n : Math.max(0, n + (isFollowing ? -1 : 1))));
    show(isFollowing ? `Unfollowed ${name}` : `Following ${name}`);
  };

  return (
    <div className="mx-auto w-full max-w-[880px] md:px-6 md:pt-6">
      <header className="sticky top-0 z-30 bg-ls-bg/90 backdrop-blur h-14 px-3 md:px-0 flex items-center justify-between gap-2">
        <button type="button" onClick={onBack} className="h-9 w-9 rounded-full bg-ls-raised flex items-center justify-center cursor-pointer" aria-label="Back">
          <ArrowLeft size={18} />
        </button>
        <span className="min-w-0 flex-1 text-sm font-semibold text-ls-muted truncate text-center">@{handle}</span>
        <button type="button" onClick={share} className="h-9 w-9 rounded-full bg-ls-raised flex items-center justify-center cursor-pointer" aria-label="Share profile">
          <Share size={17} />
        </button>
      </header>

      <section className="mx-3 md:mx-0 rounded-[26px] bg-ls-surface border border-ls-line p-5 md:p-7">
        <div className="flex items-start gap-4 md:gap-6">
          <Avatar name={name} size={76} ring={made.length > 0 ? 'story' : 'none'} />
          <div className="min-w-0 flex-1">
            <h1 className="font-display text-[26px] md:text-[32px] font-extrabold leading-tight tracking-[-0.02em] break-words">{name}</h1>
            <p className="text-sm text-ls-muted truncate">
              @{handle}
              {followers !== null && <> · <span className="tabular-nums">{followers}</span> {followers === 1 ? 'follower' : 'followers'}</>}
            </p>
            <p className="mt-2 text-sm leading-snug">
              {topTopic ? `Makes lessons about ${topTopic} on LearnScroll` : 'Makes lessons on LearnScroll'}
            </p>
          </div>
          <div className="hidden md:flex gap-2">
            <ProfileButton primary={!isFollowing} onClick={follow}>{isFollowing ? 'Following' : 'Follow'}</ProfileButton>
            {canMessage && <ProfileButton onClick={message}>Message</ProfileButton>}
            <ProfileButton onClick={share}>Share</ProfileButton>
          </div>
        </div>

        <div className="mt-5 grid grid-cols-2 sm:grid-cols-4 gap-2">
          <Stat n={made.length} label="lessons" />
          <Stat n={together.length} label="made together" />
          <Stat n={totalViews} label="views" />
          <Stat n={avgQuality ?? '–'} label="avg quality" />
        </div>

        <div className={`mt-4 grid gap-2 md:hidden ${canMessage ? 'grid-cols-3' : 'grid-cols-2'}`}>
          <ProfileButton wide primary={!isFollowing} onClick={follow}>{isFollowing ? 'Following' : 'Follow'}</ProfileButton>
          {canMessage && <ProfileButton wide onClick={message}>Message</ProfileButton>}
          <ProfileButton wide onClick={share}>Share</ProfileButton>
        </div>
      </section>

      <div className="mx-3 md:mx-0 mt-5 mb-3 grid grid-cols-2 rounded-full bg-ls-surface border border-ls-line p-1">
        {tabs.map((t) => (
          <button
            key={t.key}
            type="button"
            onClick={() => setTab(t.key)}
            aria-pressed={tab === t.key}
            className={`h-9 rounded-full inline-flex items-center justify-center gap-1.5 text-[13px] font-semibold cursor-pointer transition-colors ${
              tab === t.key ? 'bg-ls-text text-ls-ink' : 'text-ls-muted hover:text-ls-text'
            }`}
          >
            {t.icon}
            {t.label}
          </button>
        ))}
      </div>

      {grid.length === 0 ? (
        <div className="mx-3 md:mx-0 rounded-[22px] border border-ls-line ls-dots py-14 px-8 text-center">
          <div className="mx-auto h-14 w-14 rounded-[30%] bg-ls-raised text-ls-accent flex items-center justify-center">
            {tabs.find((t) => t.key === tab)?.icon}
          </div>
          <p className="mt-4 font-display text-2xl font-extrabold">
            {!ready ? 'Loading…' : tab === 'made' ? 'No lessons yet' : 'Nothing made together yet'}
          </p>
          <p className="mt-2 text-sm text-ls-muted max-w-xs mx-auto">
            {!ready
              ? 'Getting their lessons.'
              : tab === 'made'
                ? `Lessons ${name} makes will show up here.`
                : `Lessons ${name} makes with other people will show up here.`}
          </p>
        </div>
      ) : (
        <div className="grid grid-cols-2 sm:grid-cols-3 gap-2.5 px-3 md:px-0 pb-6">
          {grid.map((clip) => (
            <ClipTile
              key={`${tab}-${clip.id}`}
              clip={clip}
              poster={posters[clip.id]}
              accent={topicById.get(clip.topicId)?.accentColor}
              commentCount={(commentsByClip[clip.id] ?? []).length}
              watched={watchedSet.has(clip.id)}
              onOpen={() => onOpenReels(clip.id)}
            />
          ))}
        </div>
      )}

      {toast}
    </div>
  );
}
