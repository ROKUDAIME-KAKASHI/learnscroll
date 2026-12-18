'use client';

import { getTodayDateString } from '@/lib/feedEngine';

import React, { useMemo, useState } from 'react';
import { Bell, CheckCheck, Flame, MessageCircle, Plus, Sparkles } from 'lucide-react';
import { useApp } from '@/lib/store';
import { rankAndSearchClips } from '@/lib/clipDiscovery';
import { COMMUNITY_TOPIC, handleFor, useCatalog } from '@/lib/catalog';
import { shareClip } from '@/lib/share';
import type { TabKey } from '@/lib/nav';
import { TopicIcon } from '@/lib/topicIcons';
import { ReelCommentsSheet } from '@/components/ReelCommentsSheet';
import { useOpenProfile } from '@/lib/profileNav';
import { useNeedAccount, useSocial } from '@/lib/social';
import { Avatar } from '@/components/ui/Avatar';
import { PostCard } from '@/components/ui/PostCard';
import { ActionSheet } from '@/components/ui/Sheet';
import { useToast } from '@/components/ui/Toast';
import { AppMark, Wordmark } from '@/components/ui/Wordmark';
import type { Clip, Topic } from '@/types/learnscroll';

interface ForYouViewProps {
  onOpenReels?: (clipId?: string) => void;
  onNavigate?: (tab: TabKey) => void;
}

/** Today: topic decks on top, then a finite stack of lesson cards that ends with "Today's set is done". */
export function ForYouView({ onOpenReels, onNavigate }: ForYouViewProps) {
  const openProfile = useOpenProfile();
  const {
    state,
    topics,
    toggleLikeClip,
    toggleReshareClip,
    toggleSaveClip,
    toggleFollowCreator,
    addComment,
    toggleCommentLike,
    submitReport,
  } = useApp();
  const { clips, posters, ready } = useCatalog();
  const { toast, show } = useToast();
  const { unread, unreadMessages, openInbox, commentCounts } = useSocial();
  const needAccount = useNeedAccount();
  const isGuest = Boolean(state.user?.guest);

  const [mode, setMode] = useState<'for_you' | 'following'>('for_you');
  const [muted, setMuted] = useState(true);
  const [commentClip, setCommentClip] = useState<Clip | null>(null);
  const [menuClip, setMenuClip] = useState<{ clip: Clip; creator: string } | null>(null);

  const user = state.user!;
  const followingSet = useMemo(
    () => new Set((state.followingCreators ?? []).map((c) => c.toLowerCase())),
    [state.followingCreators],
  );
  const watchedSet = useMemo(() => new Set(state.watchedClipIds), [state.watchedClipIds]);
  const likedSet = useMemo(() => new Set(state.likedClipIds ?? []), [state.likedClipIds]);
  const resharedSet = useMemo(() => new Set(state.resharedClipIds ?? []), [state.resharedClipIds]);
  const savedSet = useMemo(() => new Set(state.savedClips.map((s) => s.clipId)), [state.savedClips]);
  const masteredClipIds = useMemo(() => {
    const correct = new Set(state.quizAttempts.filter((a) => a.isCorrect).map((a) => a.quizId));
    return new Set(state.quizzes.filter((q) => correct.has(q.id)).map((q) => q.clipId));
  }, [state.quizAttempts, state.quizzes]);
  const quizClipIds = useMemo(() => new Set(state.quizzes.map((q) => q.clipId)), [state.quizzes]);
  const commentsByClip = state.commentsByClip ?? {};

  const ranked = useMemo(() => {
    const all = rankAndSearchClips({
      clips,
      topics,
      sources: state.sources,
      quizzes: state.quizzes,
      likedIds: state.likedClipIds ?? [],
      resharedIds: state.resharedClipIds ?? [],
      savedIds: state.savedClips.map((s) => s.clipId),
      watchedIds: state.watchedClipIds,
      commentsByClip: state.commentsByClip ?? {},
    });
    // unseen first, keeping the ranking inside each group
    const sorted = [...all.filter((r) => !watchedSet.has(r.clip.id)), ...all.filter((r) => watchedSet.has(r.clip.id))];
    if (mode === 'following') return sorted.filter((r) => followingSet.has(r.creatorName.toLowerCase()));
    return sorted;
  }, [clips, topics, state.sources, state.quizzes, state.likedClipIds, state.resharedClipIds, state.savedClips, state.watchedClipIds, state.commentsByClip, mode, followingSet, watchedSet]);

  // topic decks: one per topic with videos, showing how much of it you've watched
  const decks = useMemo(() => {
    const byTopic = new Map<string, Clip[]>();
    for (const c of clips) byTopic.set(c.topicId, [...(byTopic.get(c.topicId) ?? []), c]);
    const topicList: Topic[] = [...topics, COMMUNITY_TOPIC];
    return topicList
      .filter((t) => byTopic.has(t.id))
      .map((t) => {
        const list = byTopic.get(t.id)!;
        const seen = list.filter((c) => watchedSet.has(c.id)).length;
        const next = list.find((c) => !watchedSet.has(c.id));
        return { topic: t, next: next ?? list[0], seen, total: list.length };
      })
      .sort((a, b) => Number(b.seen < b.total) - Number(a.seen < a.total));
  }, [clips, topics, watchedSet]);

  const suggestions = useMemo(() => {
    const counts = new Map<string, number>();
    for (const r of ranked) counts.set(r.creatorName, (counts.get(r.creatorName) ?? 0) + 1);
    return [...counts.entries()]
      .filter(([name]) => !followingSet.has(name.toLowerCase()) && name.toLowerCase() !== user.displayName.toLowerCase())
      .sort((a, b) => b[1] - a[1])
      .slice(0, 5);
  }, [ranked, followingSet, user.displayName]);

  const goal = Math.min(user.dailyGoal ?? 10, ranked.length);
  const todayStr = getTodayDateString();
  // lessons actually finished today (any screen), not just ones watched at some point
  const doneToday = Math.min(goal, state.finishedToday?.date === todayStr ? state.finishedToday.ids.length : 0);
  const follow = (name: string) => {
    const was = followingSet.has(name.toLowerCase());
    toggleFollowCreator(name);
    show(was ? `Unfollowed ${name}` : `Following ${name}`);
  };

  return (
    <div className="flex justify-center gap-12 lg:pr-6">
      <div className="w-full max-w-[520px] md:pt-6">
        {/* phone top bar */}
        <header className="md:hidden sticky top-0 z-30 bg-ls-bg/90 backdrop-blur h-14 px-4 flex items-center justify-between">
          <span className="flex items-center gap-2">
            <AppMark size={28} />
            <Wordmark className="text-[22px]" />
          </span>
          <div className="flex items-center gap-2">
            <button
              type="button"
              onClick={() => onNavigate?.('activity')}
              className="h-9 px-3 rounded-full bg-ls-raised inline-flex items-center gap-1.5 text-sm font-bold cursor-pointer"
              aria-label={`${state.streak.currentStreak} day streak`}
            >
              <Flame size={16} className={state.streak.currentStreak > 0 ? 'text-ls-spark fill-ls-spark/30' : 'text-ls-muted'} />
              <span className="tabular-nums">{state.streak.currentStreak}</span>
            </button>
            <button
              type="button"
              onClick={() => (isGuest ? needAccount() : openInbox())}
              className="relative h-9 w-9 rounded-full bg-ls-raised flex items-center justify-center cursor-pointer"
              aria-label="Messages"
            >
              <MessageCircle size={18} />
              {unreadMessages > 0 && <span className="absolute top-0 right-0 h-2.5 w-2.5 rounded-full bg-ls-accent ring-2 ring-ls-bg" aria-label="New" />}
            </button>
            <button type="button" onClick={() => onNavigate?.('activity')} className="relative h-9 w-9 rounded-full bg-ls-raised flex items-center justify-center cursor-pointer" aria-label="Updates">
              <Bell size={18} />
              {unread > 0 && <span className="absolute top-0 right-0 h-2.5 w-2.5 rounded-full bg-ls-accent ring-2 ring-ls-bg" aria-label="New" />}
            </button>
          </div>
        </header>

        {/* greeting + daily progress */}
        <section className="px-4 md:px-0 pt-2 pb-4">
          <p className="text-sm text-ls-muted">Hi {user.displayName.split(' ')[0]}</p>
          <div className="mt-1 flex items-end justify-between gap-4">
            <h1 className="font-display text-[26px] md:text-[30px] font-extrabold leading-[1.05] tracking-[-0.02em]">
              {doneToday >= goal && goal > 0 ? "Today's set is done." : `${goal - doneToday} lessons left today`}
            </h1>
            <span className="font-display text-sm font-bold text-ls-muted tabular-nums shrink-0">
              {doneToday}/{goal}
            </span>
          </div>
          <div className="mt-3 flex gap-1">
            {Array.from({ length: goal }).map((_, i) => (
              <span key={i} className={`h-1.5 flex-1 rounded-full ${i < doneToday ? 'bg-ls-accent' : 'bg-ls-raised'}`} />
            ))}
          </div>
        </section>

        {/* topic decks */}
        <div className="flex gap-2.5 overflow-x-auto no-scrollbar px-4 md:px-0 pb-4">
          <button
            type="button"
            onClick={() => onNavigate?.('create')}
            className="w-[84px] h-[112px] shrink-0 rounded-[20px] border-2 border-dashed border-ls-line hover:border-ls-accent/60 flex flex-col items-center justify-center gap-2 text-ls-muted hover:text-ls-accent cursor-pointer transition-colors"
          >
            <Plus size={24} />
            <span className="text-xs font-semibold">Request</span>
          </button>
          {decks.map(({ topic, next, seen, total }) => {
            const fresh = seen < total;
            return (
              <button
                key={topic.id}
                type="button"
                onClick={() => onOpenReels?.(next.id)}
                className={`w-[84px] h-[112px] shrink-0 rounded-[20px] p-[2px] cursor-pointer ${fresh ? 'deck-ring' : 'bg-ls-line'}`}
                aria-label={`${topic.name}: ${seen} of ${total} watched`}
              >
                <span className="h-full w-full rounded-[18px] bg-ls-surface flex flex-col items-start justify-between p-2.5 text-left">
                  <span
                    className="h-9 w-9 rounded-[12px] flex items-center justify-center"
                    style={{ background: `${topic.accentColor}26`, color: topic.accentColor }}
                  >
                    <TopicIcon name={topic.icon} className="h-5 w-5" />
                  </span>
                  <span className="w-full">
                    <span className="block text-[11px] font-semibold leading-tight line-clamp-2">{topic.name}</span>
                    <span className="mt-1.5 block h-1 rounded-full bg-ls-raised overflow-hidden">
                      <span className="block h-full rounded-full" style={{ width: `${(seen / total) * 100}%`, background: topic.accentColor }} />
                    </span>
                  </span>
                </span>
              </button>
            );
          })}
        </div>

        {/* feed switch */}
        <div className="px-4 md:px-0 pb-3">
          <div className="inline-flex rounded-full bg-ls-surface border border-ls-line p-1" role="tablist" aria-label="Feed">
            {(['for_you', 'following'] as const).map((m) => (
              <button
                key={m}
                type="button"
                role="tab"
                aria-selected={mode === m}
                onClick={() => setMode(m)}
                className={`h-8 px-4 rounded-full text-[13px] font-semibold cursor-pointer transition-colors ${
                  mode === m ? 'bg-ls-text text-ls-ink' : 'text-ls-muted hover:text-ls-text'
                }`}
              >
                {m === 'for_you' ? 'For you' : 'Following'}
              </button>
            ))}
          </div>
        </div>

        {/* lessons */}
        {!ready ? (
          <FeedSkeleton />
        ) : ranked.length === 0 ? (
          <div className="mx-4 md:mx-0 rounded-[22px] border border-ls-line ls-dots py-16 px-8 text-center">
            <Sparkles size={30} className="mx-auto text-ls-accent" />
            <p className="mt-3 font-display text-xl font-bold">{mode === 'following' ? 'Follow a few creators' : 'No lessons yet'}</p>
            <p className="text-sm text-ls-muted mt-1.5">
              {mode === 'following' ? 'Tap Follow on any lesson and their new ones land here.' : 'New lessons appear here as soon as they are published.'}
            </p>
            {mode === 'following' && (
              <button type="button" onClick={() => setMode('for_you')} className="mt-5 h-9 px-4 rounded-full bg-ls-accent text-ls-ink text-sm font-semibold cursor-pointer">
                Back to For you
              </button>
            )}
          </div>
        ) : (
          <div>
            {ranked.map((item, i) => (
              <React.Fragment key={item.clip.id}>
                {i === goal && goal > 0 && <SetDone count={goal} streak={state.streak.currentStreak} />}
                <PostCard
                  clip={item.clip}
                  topic={item.topic}
                  creatorName={item.creatorName}
                  poster={posters[item.clip.id]}
                  liked={likedSet.has(item.clip.id)}
                  saved={savedSet.has(item.clip.id)}
                  reshared={resharedSet.has(item.clip.id)}
                  watched={watchedSet.has(item.clip.id)}
                  following={followingSet.has(item.creatorName.toLowerCase())}
                  isOwn={item.creatorName.toLowerCase() === user.displayName.trim().toLowerCase()}
                  commentCount={commentCounts[item.clip.id] ?? item.commentsCount}
                  hasQuiz={quizClipIds.has(item.clip.id) && !masteredClipIds.has(item.clip.id)}
                  muted={muted}
                  onToggleMute={() => setMuted((m) => !m)}
                  onLike={() => {
                    const was = likedSet.has(item.clip.id);
                    toggleLikeClip(item.clip.id);
                    if (!was) show('Marked as clicked');
                  }}
                  onSave={() => {
                    const was = savedSet.has(item.clip.id);
                    toggleSaveClip(item.clip.id);
                    show(was ? 'Removed from your notebook' : 'Saved to your notebook');
                  }}
                  onReshare={() => {
                    const was = resharedSet.has(item.clip.id);
                    toggleReshareClip(item.clip.id);
                    show(was ? 'Boost removed' : 'Boosted to your profile');
                  }}
                  onShare={() => shareClip(item.clip).then((m) => m && show(m))}
                  onComments={() => setCommentClip(item.clip)}
                  onFollow={() => follow(item.creatorName)}
                  onOpenReel={() => onOpenReels?.(item.clip.id)}
                  onMore={() => setMenuClip({ clip: item.clip, creator: item.creatorName })}
                />
              </React.Fragment>
            ))}
            <p className="py-10 text-center text-sm text-ls-muted">That&apos;s every lesson for now. New ones land as they&apos;re made.</p>
          </div>
        )}
      </div>

      {/* desktop right rail */}
      <aside className="hidden lg:block w-[300px] shrink-0 pt-8">
        <div className="rounded-[22px] bg-ls-surface border border-ls-line p-4">
          <div className="flex items-center gap-3">
            <Avatar name={user.displayName} size={44} />
            <div className="min-w-0 flex-1 leading-tight">
              <p className="font-semibold truncate">{user.displayName}</p>
              <p className="text-sm text-ls-muted truncate">@{user.username || handleFor(user.displayName)}</p>
            </div>
          </div>
          <div className="mt-4 grid grid-cols-2 gap-2">
            <Metric value={state.streak.currentStreak} label="day streak" />
            <Metric value={state.xp ?? 0} label="XP" />
          </div>
          <button type="button" onClick={() => onNavigate?.('profile')} className="mt-3 w-full h-9 rounded-xl bg-ls-raised hover:bg-[#262a35] text-sm font-semibold cursor-pointer">
            View profile
          </button>
        </div>
        {suggestions.length > 0 && (
          <div className="mt-4 rounded-[22px] bg-ls-surface border border-ls-line p-4">
            <p className="font-display font-bold">Creators to learn from</p>
            <ul className="mt-3 space-y-3">
              {suggestions.map(([name, count]) => (
                <li key={name} className="flex items-center gap-3">
                  <button type="button" onClick={() => openProfile(name)} className="flex min-w-0 flex-1 items-center gap-3 text-left cursor-pointer" aria-label={`Open ${name}'s profile`}>
                    <Avatar name={name} size={38} />
                    <div className="min-w-0 flex-1 leading-tight">
                      <p className="text-sm font-semibold truncate">{name}</p>
                      <p className="text-xs text-ls-muted">{count} lesson{count === 1 ? '' : 's'}</p>
                    </div>
                  </button>
                  <button type="button" onClick={() => follow(name)} className="h-8 px-3 rounded-full border border-ls-accent/60 text-ls-accent text-xs font-semibold hover:bg-ls-accent/10 cursor-pointer">
                    Follow
                  </button>
                </li>
              ))}
            </ul>
          </div>
        )}
      </aside>

      {toast}

      {menuClip && (
        <ActionSheet
          onClose={() => setMenuClip(null)}
          items={[
            { label: 'Watch full screen', onClick: () => onOpenReels?.(menuClip.clip.id) },
            { label: followingSet.has(menuClip.creator.toLowerCase()) ? `Unfollow ${menuClip.creator}` : `Follow ${menuClip.creator}`, onClick: () => follow(menuClip.creator) },
            { label: savedSet.has(menuClip.clip.id) ? 'Remove from notebook' : 'Save to notebook', onClick: () => toggleSaveClip(menuClip.clip.id) },
            { label: 'Share link', onClick: () => shareClip(menuClip.clip).then((m) => m && show(m)) },
            { label: 'Report a problem', tone: 'danger', onClick: () => { submitReport(menuClip.clip.id, 'Inaccurate information', 'Reported from Today'); show('Thanks. We will review this lesson.'); } },
          ]}
        />
      )}

      {commentClip && (
        <ReelCommentsSheet
          clipId={commentClip.id}
          clipTitle={commentClip.title}
          comments={commentsByClip[commentClip.id] ?? []}
          userDisplayName={user.displayName}
          onAddComment={(text) => addComment(commentClip.id, text)}
          onToggleCommentLike={(commentId) => toggleCommentLike(commentClip.id, commentId)}
          onClose={() => setCommentClip(null)}
        />
      )}
    </div>
  );
}

function Metric({ value, label }: { value: number; label: string }) {
  return (
    <div className="rounded-xl bg-ls-raised px-3 py-2.5">
      <p className="font-display text-xl font-extrabold tabular-nums leading-none">{value}</p>
      <p className="mt-1 text-xs text-ls-muted">{label}</p>
    </div>
  );
}

function SetDone({ count, streak }: { count: number; streak: number }) {
  return (
    <div className="mx-3 md:mx-0 mb-4 rounded-[22px] bg-ls-accent text-ls-ink p-5 flex items-center gap-4">
      <span className="h-12 w-12 rounded-[30%] bg-ls-ink text-ls-accent flex items-center justify-center shrink-0">
        <CheckCheck size={26} />
      </span>
      <div>
        <p className="font-display text-lg font-extrabold leading-tight">Today&apos;s {count} lessons, done</p>
        <p className="text-sm font-medium opacity-75">
          {streak > 0 ? `${streak}-day streak kept. ` : ''}Everything below is extra credit.
        </p>
      </div>
    </div>
  );
}

function FeedSkeleton() {
  return (
    <div className="space-y-4 animate-pulse px-3 md:px-0" aria-hidden="true">
      {[0, 1].map((i) => (
        <div key={i} className="rounded-[22px] bg-ls-surface border border-ls-line p-3.5">
          <div className="flex items-center gap-3">
            <div className="h-9 w-9 rounded-[32%] bg-ls-raised" />
            <div className="h-3 w-32 rounded bg-ls-raised" />
          </div>
          <div className="mt-3 aspect-[4/5] rounded-2xl bg-ls-raised" />
        </div>
      ))}
    </div>
  );
}
