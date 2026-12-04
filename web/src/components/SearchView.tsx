'use client';

import React, { useMemo, useState } from 'react';
import { ArrowLeft, Award, Search, Users, X } from 'lucide-react';
import { useApp } from '@/lib/store';
import { rankAndSearchClips } from '@/lib/clipDiscovery';
import { COMMUNITY_TOPIC, handleFor, useCatalog } from '@/lib/catalog';
import { usePeople } from '@/lib/people';
import { useOpenProfile } from '@/lib/profileNav';
import { TopicIcon } from '@/lib/topicIcons';
import { Avatar } from '@/components/ui/Avatar';
import { ClipTile } from '@/components/ui/ClipTile';
import { useToast } from '@/components/ui/Toast';
import type { Topic } from '@/types/learnscroll';

interface SearchViewProps {
  onOpenReels?: (clipId?: string) => void;
}

type ResultTab = 'top' | 'accounts' | 'topics';

/** Explore: search bar, topic chips and a mosaic grid; typing switches to Top / Accounts / Topics results. */
export function SearchView({ onOpenReels }: SearchViewProps) {
  const { state, topics, toggleFollowCreator } = useApp();
  const { clips, posters, ready, quality } = useCatalog();
  const people = usePeople();
  const openProfile = useOpenProfile();
  const { toast, show } = useToast();
  const [query, setQuery] = useState('');
  const [focused, setFocused] = useState(false);
  const [tab, setTab] = useState<ResultTab>('top');
  const [topicFilter, setTopicFilter] = useState<string | null>(null);
  const [topRated, setTopRated] = useState(false);

  const allTopics: Topic[] = useMemo(() => [...topics, COMMUNITY_TOPIC], [topics]);
  const followingSet = useMemo(
    () => new Set((state.followingCreators ?? []).map((c) => c.toLowerCase())),
    [state.followingCreators],
  );
  const watchedSet = useMemo(() => new Set(state.watchedClipIds), [state.watchedClipIds]);
  const commentsByClip = state.commentsByClip ?? {};

  const rankArgs = {
    clips,
    topics,
    sources: state.sources,
    quizzes: state.quizzes,
    likedIds: state.likedClipIds ?? [],
    resharedIds: state.resharedClipIds ?? [],
    savedIds: state.savedClips.map((s) => s.clipId),
    watchedIds: state.watchedClipIds,
    commentsByClip,
    sharedQuality: quality,
  };

  const q = query.trim();
  const explore = useMemo(() => {
    const all = rankAndSearchClips(rankArgs);
    const inTopic = topicFilter ? all.filter((r) => r.clip.topicId === topicFilter) : all;
    return topRated ? [...inTopic].sort((a, b) => b.qualityScore - a.qualityScore) : inTopic;
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [clips, state, topics, topicFilter, topRated, quality]);

  // top 10% by quality (at least the best 3) get a "Top rated" badge
  const topRatedIds = useMemo(() => {
    const ranked = rankAndSearchClips(rankArgs).sort((a, b) => b.qualityScore - a.qualityScore);
    return new Set(ranked.slice(0, Math.max(3, Math.ceil(ranked.length / 10))).map((r) => r.clip.id));
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [clips, state, topics, quality]);

  const topResults = useMemo(
    () => (q ? rankAndSearchClips({ ...rankArgs, query: q }) : []),
    // eslint-disable-next-line react-hooks/exhaustive-deps
    [q, clips, state, topics, quality],
  );

  const creators = useMemo(() => {
    const agg = new Map<string, { name: string; lessons: number; qualitySum: number }>();
    for (const r of rankAndSearchClips(rankArgs)) {
      for (const n of [r.creatorName, ...(r.clip.coCreators ?? [])]) {
        const k = n.toLowerCase();
        const a = agg.get(k) ?? { name: n, lessons: 0, qualitySum: 0 };
        a.lessons += 1;
        a.qualitySum += r.qualityScore;
        agg.set(k, a);
      }
    }
    for (const p of people) {
      if (!agg.has(p.name.toLowerCase()) && (p.collabsStarted || p.collabsJoined)) agg.set(p.name.toLowerCase(), { name: p.name, lessons: 0, qualitySum: 0 });
    }
    const lower = q.toLowerCase();
    return [...agg.values()]
      .map((a) => {
        const p = people.find((x) => x.name.toLowerCase() === a.name.toLowerCase());
        return { ...a, avgQuality: a.lessons ? Math.round(a.qualitySum / a.lessons) : 0, collabs: (p?.collabsStarted ?? 0) + (p?.collabsJoined ?? 0) };
      })
      .filter((a) => !lower || a.name.toLowerCase().includes(lower) || handleFor(a.name).includes(lower.replace(/\s+/g, '')))
      .sort((a, b) => b.avgQuality - a.avgQuality || b.lessons - a.lessons);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [q, clips, state, topics, quality, people]);

  const topicCounts = useMemo(() => {
    const m = new Map<string, number>();
    for (const c of clips) m.set(c.topicId, (m.get(c.topicId) ?? 0) + 1);
    return m;
  }, [clips]);

  const topicResults = useMemo(() => {
    const lower = q.toLowerCase();
    return allTopics.filter(
      (t) => topicCounts.has(t.id) && (!lower || t.name.toLowerCase().includes(lower) || t.description.toLowerCase().includes(lower)),
    );
  }, [q, allTopics, topicCounts]);

  const searching = focused || q.length > 0;

  const follow = (name: string) => {
    const was = followingSet.has(name.toLowerCase());
    toggleFollowCreator(name);
    show(was ? `Unfollowed ${name}` : `Following ${name}`);
  };

  return (
    <div className="mx-auto w-full max-w-[935px] md:px-5 md:pt-6">
      <h1 className="px-4 md:px-0 pt-4 md:pt-0 pb-1 font-display text-[28px] font-extrabold tracking-[-0.02em]">Explore</h1>
      {/* search bar */}
      <div className="sticky top-0 md:static z-30 bg-ls-bg px-3 md:px-0 pt-2 pb-2 md:pb-4 flex items-center gap-3">
        {searching && (
          <button
            type="button"
            onClick={() => {
              setQuery('');
              setFocused(false);
            }}
            className="cursor-pointer"
            aria-label="Back to Explore"
          >
            <ArrowLeft size={24} />
          </button>
        )}
        <label className="relative flex-1">
          <Search size={17} className="absolute left-3.5 top-1/2 -translate-y-1/2 text-ls-muted pointer-events-none" />
          <input
            type="search"
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            onFocus={() => setFocused(true)}
            placeholder="Search lessons, creators, topics"
            aria-label="Search reels, creators and topics"
            className="w-full h-11 rounded-2xl bg-ls-surface border border-ls-line pl-10 pr-9 text-[15px] text-ls-text placeholder:text-ls-muted outline-none focus:border-ls-accent/70 [&::-webkit-search-cancel-button]:hidden"
          />
          {query && (
            <button
              type="button"
              onClick={() => setQuery('')}
              className="absolute right-2.5 top-1/2 -translate-y-1/2 h-4 w-4 rounded-full bg-ls-muted text-ls-raised flex items-center justify-center cursor-pointer"
              aria-label="Clear search"
            >
              <X size={11} strokeWidth={3} />
            </button>
          )}
        </label>
      </div>

      {searching ? (
        <div>
          <div className="mx-3 md:mx-0 mb-3 grid grid-cols-3 rounded-full bg-ls-surface border border-ls-line p-1 text-[13px] font-semibold">
            {(
              [
                ['top', 'Lessons'],
                ['accounts', 'Creators'],
                ['topics', 'Topics'],
              ] as const
            ).map(([key, label]) => (
              <button
                key={key}
                type="button"
                onClick={() => setTab(key)}
                className={`h-8 rounded-full cursor-pointer transition-colors ${tab === key ? 'bg-ls-text text-ls-ink' : 'text-ls-muted hover:text-ls-text'}`}
              >
                {label}
              </button>
            ))}
          </div>

          {tab === 'top' &&
            (!q ? (
              <Hint text="Search for a reel, a creator, or a topic." />
            ) : topResults.length === 0 ? (
              <Hint text={`No results for "${q}".`} />
            ) : (
              <div className="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-4 gap-2.5 px-3 md:px-0">
                {topResults.map((r) => (
                  <ClipTile
                    key={r.clip.id}
                    accent={r.topic?.accentColor}
                    clip={r.clip}
                    poster={posters[r.clip.id]}
                    commentCount={r.commentsCount}
                    watched={watchedSet.has(r.clip.id)}
                    topRated={topRatedIds.has(r.clip.id)}
                    onOpen={() => onOpenReels?.(r.clip.id)}
                  />
                ))}
              </div>
            ))}

          {tab === 'accounts' && (
            <ul className="py-2">
              {creators.length === 0 && <Hint text="No accounts found." />}
              {creators.map(({ name, lessons, avgQuality, collabs }) => {
                const isFollowing = followingSet.has(name.toLowerCase());
                return (
                  <li key={name} className="flex items-center gap-3 px-4 py-2">
                    <button type="button" onClick={() => openProfile(name)} className="flex min-w-0 flex-1 items-center gap-3 text-left cursor-pointer" aria-label={`Open ${name}'s profile`}>
                    <Avatar name={name} size={44} />
                    <div className="min-w-0 flex-1 leading-tight">
                      <p className="text-sm font-semibold truncate">{name}</p>
                      <p className="text-[13px] text-ls-muted truncate flex items-center gap-1.5">
                        <span>{lessons} lesson{lessons === 1 ? '' : 's'}</span>
                        {lessons > 0 && (
                          <span className="inline-flex items-center gap-0.5 text-ls-accent font-semibold">
                            <Award size={12} /> {avgQuality}
                          </span>
                        )}
                        {collabs > 0 && (
                          <span className="inline-flex items-center gap-0.5 text-ls-violet font-semibold">
                            <Users size={12} /> {collabs}
                          </span>
                        )}
                      </p>
                    </div>
                    </button>
                    <button
                      type="button"
                      onClick={() => follow(name)}
                      className={`h-8 px-4 rounded-full text-[13px] font-semibold cursor-pointer ${
                        isFollowing ? 'bg-ls-raised text-ls-muted' : 'border border-ls-accent/60 text-ls-accent hover:bg-ls-accent/10'
                      }`}
                    >
                      {isFollowing ? 'Following' : 'Follow'}
                    </button>
                  </li>
                );
              })}
            </ul>
          )}

          {tab === 'topics' && (
            <ul className="py-2">
              {topicResults.length === 0 && <Hint text="No topics found." />}
              {topicResults.map((t) => (
                <li key={t.id}>
                  <button
                    type="button"
                    onClick={() => {
                      setTopicFilter(t.id);
                      setQuery('');
                      setFocused(false);
                    }}
                    className="w-full flex items-center gap-3 px-4 py-2 hover:bg-white/5 text-left cursor-pointer"
                  >
                    <span
                      className="h-11 w-11 rounded-[14px] flex items-center justify-center"
                      style={{ color: t.accentColor, background: `${t.accentColor}22` }}
                    >
                      <TopicIcon name={t.icon} className="h-5 w-5" />
                    </span>
                    <span className="min-w-0 flex-1 leading-tight">
                      <span className="block text-sm font-semibold">{t.name}</span>
                      <span className="block text-sm text-ls-muted truncate">{topicCounts.get(t.id)} lessons · {t.description}</span>
                    </span>
                  </button>
                </li>
              ))}
            </ul>
          )}
        </div>
      ) : (
        <>
          {/* topic chips */}
          <div className="flex gap-2 overflow-x-auto no-scrollbar px-3 md:px-0 pb-3">
            <Chip on={topRated} onClick={() => setTopRated((v) => !v)}>
              <Award className="h-3.5 w-3.5" />
              Top rated
            </Chip>
            <Chip on={topicFilter === null} onClick={() => setTopicFilter(null)}>
              All topics
            </Chip>
            {allTopics
              .filter((t) => topicCounts.has(t.id))
              .map((t) => (
                <Chip key={t.id} on={topicFilter === t.id} onClick={() => setTopicFilter((cur) => (cur === t.id ? null : t.id))}>
                  <TopicIcon name={t.icon} className="h-3.5 w-3.5" />
                  {t.name}
                </Chip>
              ))}
          </div>

          {!ready ? (
            <div className="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-4 gap-2.5 px-3 md:px-0 animate-pulse" aria-hidden="true">
              {Array.from({ length: 8 }).map((_, i) => (
                <div key={i} className="aspect-[3/4] rounded-2xl bg-ls-surface" />
              ))}
            </div>
          ) : explore.length === 0 ? (
            <Hint text="No lessons in this topic yet." />
          ) : (
            <div className="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-4 gap-2.5 px-3 md:px-0 [grid-auto-flow:dense]">
              {explore.map((r, i) => {
                // every fifth lesson gets a tall feature tile
                const tall = explore.length >= 6 && i % 5 === 0;
                return (
                  <div key={r.clip.id} className={tall ? 'row-span-2' : ''}>
                    <ClipTile
                      clip={r.clip}
                      poster={posters[r.clip.id]}
                      accent={r.topic?.accentColor}
                      shape={tall ? 'tall' : 'portrait'}
                      commentCount={r.commentsCount}
                      watched={watchedSet.has(r.clip.id)}
                      topRated={topRatedIds.has(r.clip.id)}
                      onOpen={() => onOpenReels?.(r.clip.id)}
                    />
                  </div>
                );
              })}
            </div>
          )}
        </>
      )}
      {toast}
    </div>
  );
}

function Chip({ on, onClick, children }: { on: boolean; onClick: () => void; children: React.ReactNode }) {
  return (
    <button
      type="button"
      onClick={onClick}
      aria-pressed={on}
      className={`shrink-0 h-9 px-3.5 rounded-full text-[13px] font-semibold inline-flex items-center gap-1.5 cursor-pointer transition-colors ${
        on ? 'bg-ls-accent text-ls-ink' : 'bg-ls-surface border border-ls-line text-ls-text hover:border-ls-faint'
      }`}
    >
      {children}
    </button>
  );
}

function Hint({ text }: { text: string }) {
  return <p className="px-4 py-10 text-center text-sm text-ls-muted">{text}</p>;
}
