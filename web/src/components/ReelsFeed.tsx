'use client';

import React, { useCallback, useEffect, useMemo, useRef, useState } from 'react';
import {
  Ellipsis,
  Lightbulb,
  MessagesSquare,
  Mic,
  Rocket,
  Share,
  Target,
  Plus,
  Check,
  ChevronDown,
  Pause,
  Shuffle,
  Volume2,
  VolumeX,
} from 'lucide-react';
import { profileOf, useApp } from '@/lib/store';
import { getCreatorName } from '@/lib/clipDiscovery';
import { COMMUNITY_TOPIC, narratorFor, useCatalog } from '@/lib/catalog';
import { getClipRetentionScore, recordClipRetention } from '@/lib/retentionEngine';
import { mixFeed, type InterestProfile, type InterestSignal } from '@/lib/interests';
import { track } from '@/lib/engagement';
import { shareClip } from '@/lib/share';
import { useOpenProfile } from '@/lib/profileNav';
import { useSocial } from '@/lib/social';
import { TopicIcon } from '@/lib/topicIcons';
import { ReelQuiz } from '@/components/ReelQuiz';
import { ReelCommentsSheet } from '@/components/ReelCommentsSheet';
import { Avatar } from '@/components/ui/Avatar';
import { ActionSheet, Sheet } from '@/components/ui/Sheet';
import { useToast } from '@/components/ui/Toast';
import type { Clip, Quiz, Topic } from '@/types/learnscroll';

const TOPICS_KEY = 'learnscroll_reels_topics';
const MIN_ENDLESS = 3;

/**
 * One cycle of the feed, ordered by the learner's interest profile (lib/interests.ts): ~70% lessons
 * related to what they save, finish and rewatch, ~30% well-rated discovery. Quality blends the shared
 * score from all learners with this device's watch-time score. Never repeats the boundary clip.
 */
function nextCycle(
  pool: Clip[],
  profile: InterestProfile | undefined,
  shared: Record<string, { score: number; views: number }>,
  lastId?: string,
): Clip[] {
  const quality = (c: Clip) => {
    const local = Math.max(0, Math.min(100, getClipRetentionScore(c) * 0.6));
    const s = shared[c.id];
    return s ? 0.5 * s.score + 0.5 * local : local;
  };
  const cycle = mixFeed(pool, profile, { quality });
  if (cycle.length > 1 && cycle[0].id === lastId) {
    [cycle[0], cycle[1]] = [cycle[1], cycle[0]];
  }
  return cycle;
}

function readSavedTopics(): string[] {
  try {
    const raw = localStorage.getItem(TOPICS_KEY);
    const parsed = raw ? JSON.parse(raw) : [];
    return Array.isArray(parsed) ? parsed.filter((x) => typeof x === 'string') : [];
  } catch {
    return [];
  }
}

function writeSavedTopics(ids: string[]) {
  try {
    localStorage.setItem(TOPICS_KEY, JSON.stringify(ids));
  } catch {
    /* private mode / blocked storage: selection just won't persist */
  }
}

interface FeedItem {
  key: string;
  clip: Clip;
}

/**
 * Full-screen vertical reels with snap scrolling and autoplay.
 * No topics selected -> every video, shuffled and endless. Topics selected -> only those.
 * Tap = sound on/off, hold = pause, double tap = like.
 */
export function ReelsFeed({ onCreate }: { onCreate?: () => void }) {
  const {
    state,
    topics,
    toggleSaveClip,
    toggleLikeClip,
    toggleReshareClip,
    recordInterest,
    markNotInterested,
    toggleFollowCreator,
    addComment,
    toggleCommentLike,
    markClipWatched,
    submitReport,
    submitQuizAttempt,
  } = useApp();
  const { clips: videoClips, posters, ready, quality: sharedQuality } = useCatalog();
  // latest profile and shared scores for building cycles, without rebuilding the feed on every like
  const profileRef = useRef<InterestProfile>(profileOf(state));
  const qualityRef = useRef(sharedQuality);
  useEffect(() => {
    profileRef.current = profileOf(state);
    qualityRef.current = sharedQuality;
  });
  const hiddenKey = (state.interests?.hidden ?? []).join(',');
  const { toast, show } = useToast();

  const [openQuiz, setOpenQuiz] = useState<string | null>(null);
  const [commentClip, setCommentClip] = useState<Clip | null>(null);
  const [menuClip, setMenuClip] = useState<Clip | null>(null);
  const quizByClip = useMemo(() => new Map<string, Quiz>(state.quizzes.map((q) => [q.clipId, q])), [state.quizzes]);
  const masteredQuizIds = useMemo(
    () => new Set(state.quizAttempts.filter((a) => a.isCorrect === true).map((a) => a.quizId)),
    [state.quizAttempts],
  );
  const [selected, setSelected] = useState<string[]>(() => (typeof window === 'undefined' ? [] : readSavedTopics()));
  const [feed, setFeed] = useState<FeedItem[]>([]);
  const [active, setActive] = useState(0);
  const activeRef = useRef(0);
  useEffect(() => {
    activeRef.current = active;
  }, [active]);
  // sound is on by default; `userMuted` is the viewer's explicit choice (kept for the session).
  // `soundBlocked` = the browser refused unmuted autoplay, so reels play muted until the first gesture.
  const [userMuted, setUserMuted] = useState(false);
  const [soundBlocked, setSoundBlocked] = useState(false);
  const muted = userMuted || soundBlocked;
  const unblockedAt = useRef(0);
  const toggleMute = useCallback(() => {
    // the gesture that lifted the autoplay block must not also count as a mute toggle
    if (Date.now() - unblockedAt.current < 700) return;
    setUserMuted((m) => !m);
  }, []);
  useEffect(() => {
    if (!soundBlocked) return;
    const lift = () => {
      unblockedAt.current = Date.now();
      setSoundBlocked(false);
    };
    window.addEventListener('pointerdown', lift, true);
    window.addEventListener('keydown', lift, true);
    return () => {
      window.removeEventListener('pointerdown', lift, true);
      window.removeEventListener('keydown', lift, true);
    };
  }, [soundBlocked]);
  const [sheetOpen, setSheetOpen] = useState(false);
  const scrollerRef = useRef<HTMLDivElement | null>(null);
  const cycleCounter = useRef(0);

  const topicById = useMemo(() => {
    const map = new Map<string, Topic>(topics.map((t) => [t.id, t]));
    map.set('custom', COMMUNITY_TOPIC);
    return map;
  }, [topics]);

  const topicsWithVideos = useMemo(() => {
    const counts = new Map<string, number>();
    for (const c of videoClips) counts.set(c.topicId, (counts.get(c.topicId) ?? 0) + 1);
    return [...topics, COMMUNITY_TOPIC]
      .filter((t) => counts.has(t.id))
      .map((t) => ({ topic: t, count: counts.get(t.id) ?? 0 }));
  }, [topics, videoClips]);

  const activeSelection = useMemo(
    () => selected.filter((id) => topicsWithVideos.some((t) => t.topic.id === id)),
    [selected, topicsWithVideos],
  );
  const isMixedUp = activeSelection.length === 0 || (topicsWithVideos.length > 0 && activeSelection.length >= topicsWithVideos.length);

  const pool = useMemo(() => {
    const hidden = new Set(hiddenKey ? hiddenKey.split(',') : []);
    const visible = videoClips.filter((c) => !hidden.has(c.id));
    return isMixedUp ? visible : visible.filter((c) => activeSelection.includes(c.topicId));
  }, [videoClips, activeSelection, isMixedUp, hiddenKey]);

  // (re)build the feed when the topic choice changes; a ?clip=<id> deep link goes first.
  // A background catalog refresh with the same topics only slots new lessons in after the current reel.
  const builtFor = useRef<string | null>(null);
  const selectionKey = isMixedUp ? 'all' : [...activeSelection].sort().join(',');
  useEffect(() => {
    if (!ready) return;
    if (builtFor.current === selectionKey) {
      setFeed((prev) => {
        const have = new Set(prev.map((f) => f.clip.id));
        const fresh = pool.filter((c) => !have.has(c.id));
        if (fresh.length === 0) return prev;
        const at = activeRef.current + 1;
        const added = fresh.map((clip) => ({ key: `${cycleCounter.current}-${clip.id}`, clip }));
        cycleCounter.current += 1;
        return [...prev.slice(0, at), ...added, ...prev.slice(at)];
      });
      return;
    }
    builtFor.current = selectionKey;
    let first: Clip | undefined;
    try {
      const wanted = new URLSearchParams(window.location.search).get('clip');
      first = videoClips.find((c) => c.id === wanted);
    } catch {
      first = undefined;
    }
    const cycle = nextCycle(pool.filter((c) => c.id !== first?.id), profileRef.current, qualityRef.current);
    const items = (first ? [first, ...cycle] : cycle).map((clip) => ({ key: `${cycleCounter.current}-${clip.id}`, clip }));
    cycleCounter.current += 1;
    setFeed(items);
    setActive(0);
    scrollerRef.current?.scrollTo({ top: 0 });
  }, [pool, ready, videoClips, selectionKey]);

  // "Not interested": drop that lesson from what's still to come
  useEffect(() => {
    if (!hiddenKey) return;
    const hidden = new Set(hiddenKey.split(','));
    setFeed((prev) => {
      const at = activeRef.current;
      const next = prev.filter((f, i) => i <= at || !hidden.has(f.clip.id));
      return next.length === prev.length ? prev : next;
    });
  }, [hiddenKey]);

  // endless: append another shuffled cycle when getting close to the end
  const endless = pool.length >= MIN_ENDLESS;
  useEffect(() => {
    if (!endless || pool.length === 0 || feed.length === 0) return;
    if (active >= feed.length - 3) {
      const last = feed[feed.length - 1]?.clip.id;
      const n = cycleCounter.current++;
      setFeed((prev) => [...prev, ...nextCycle(pool, profileRef.current, qualityRef.current, last).map((clip) => ({ key: `${n}-${clip.id}`, clip }))]);
    }
  }, [active, feed, pool, endless]);

  const replay = () => {
    const n = cycleCounter.current++;
    setFeed(nextCycle(pool, profileRef.current, qualityRef.current).map((clip) => ({ key: `${n}-${clip.id}`, clip })));
    setActive(0);
    scrollerRef.current?.scrollTo({ top: 0 });
  };

  // the reel that is >= 60% on screen is the active one
  useEffect(() => {
    const root = scrollerRef.current;
    if (!root) return;
    const io = new IntersectionObserver(
      (entries) => {
        for (const e of entries) {
          if (e.isIntersecting && e.intersectionRatio >= 0.6) {
            const el = e.target as HTMLElement;
            setActive(Number(el.dataset.index));
            setOpenQuiz((open) => (open && open !== el.dataset.key ? null : open));
          }
        }
      },
      { root, threshold: [0.6] },
    );
    root.querySelectorAll('[data-reel]').forEach((el) => io.observe(el));
    return () => io.disconnect();
  }, [feed.length]);

  const goTo = useCallback((idx: number) => {
    const root = scrollerRef.current;
    if (!root) return;
    root.scrollTo({ top: Math.max(0, idx) * root.clientHeight, behavior: 'smooth' });
  }, []);

  // keyboard: arrows / j k to move, space to pause, m to mute
  useEffect(() => {
    const onKey = (e: KeyboardEvent) => {
      if (sheetOpen || commentClip || menuClip || (e.target as HTMLElement)?.closest('input,textarea,select')) return;
      if (openQuiz && e.key === ' ') return;
      if (e.key === 'ArrowDown' || e.key === 'j') {
        e.preventDefault();
        goTo(active + 1);
      } else if (e.key === 'ArrowUp' || e.key === 'k') {
        e.preventDefault();
        goTo(active - 1);
      } else if (e.key === 'm') {
        toggleMute();
      } else if (e.key === ' ') {
        e.preventDefault();
        const v = scrollerRef.current?.querySelector<HTMLVideoElement>('[data-active="true"] video');
        if (v) (v.paused ? v.play() : v.pause())?.catch?.(() => {});
      }
    };
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, [active, goTo, toggleMute, sheetOpen, openQuiz, commentClip, menuClip]);

  const toggleTopic = (id: string) => {
    setSelected((prev) => {
      const next = prev.includes(id) ? prev.filter((x) => x !== id) : [...prev, id];
      writeSavedTopics(next);
      return next;
    });
  };

  const clearTopics = () => {
    setSelected([]);
    writeSavedTopics([]);
  };

  const savedIds = useMemo(() => new Set(state.savedClips.map((s) => s.clipId)), [state.savedClips]);
  const likedIds = useMemo(() => new Set(state.likedClipIds ?? []), [state.likedClipIds]);
  const resharedIds = useMemo(() => new Set(state.resharedClipIds ?? []), [state.resharedClipIds]);
  const followingSet = useMemo(
    () => new Set((state.followingCreators ?? []).map((c) => c.toLowerCase())),
    [state.followingCreators],
  );
  const sourceById = useMemo(() => new Map(state.sources.map((s) => [s.id, s])), [state.sources]);
  const commentsByClip = state.commentsByClip ?? {};
  const { commentCounts } = useSocial();
  const mixLabel = isMixedUp
    ? 'Mixed'
    : activeSelection.length === 1
      ? topicById.get(activeSelection[0])?.name ?? '1 topic'
      : `${activeSelection.length} topics`;

  return (
    <div className="relative h-full w-full bg-ls-bg text-white overflow-hidden">
      {/* top bar */}
      <div className="absolute top-0 inset-x-0 z-30 pointer-events-none">
        <div className="mx-auto max-w-[min(100vw,calc(100dvh*9/16))] px-4 pt-[max(14px,env(safe-area-inset-top))] pb-6 bg-gradient-to-b from-black/50 to-transparent flex items-center justify-between pointer-events-auto">
          <button type="button" onClick={() => setSheetOpen(true)} className="flex items-center gap-1 font-display text-[24px] font-extrabold tracking-[-0.02em] drop-shadow cursor-pointer" aria-label={`Watch: ${mixLabel}. Choose topics`}>
            Watch
            <ChevronDown size={20} className="mt-0.5" />
            {!isMixedUp && <span className="ml-1.5 text-sm font-semibold text-white/80">{mixLabel}</span>}
          </button>
          <button type="button" onClick={onCreate} className="h-9 w-9 rounded-[12px] bg-ls-accent text-ls-ink flex items-center justify-center cursor-pointer" aria-label="Request a lesson">
            <Plus size={20} strokeWidth={2.6} />
          </button>
        </div>
      </div>

      <div ref={scrollerRef} className="h-full w-full overflow-y-scroll snap-y snap-mandatory no-scrollbar overscroll-contain">
        {!ready && <CenterMessage title="Loading reels…" />}
        {ready && pool.length === 0 && (
          <CenterMessage
            title={videoClips.length === 0 ? 'No reels yet' : 'No reels for these topics yet'}
            body={videoClips.length === 0 ? 'Rendered videos appear here as soon as they are published.' : 'Pick other topics, or watch everything mixed.'}
            action={videoClips.length > 0 ? { label: 'Watch everything', onClick: clearTopics } : undefined}
          />
        )}
        {feed.map((item, idx) => {
          const quiz = quizByClip.get(item.clip.id);
          const creatorName = getCreatorName(item.clip, sourceById.get(item.clip.sourceId));
          const isOwnPost =
            Boolean(state.user?.displayName) && creatorName.toLowerCase() === state.user!.displayName.trim().toLowerCase();
          const isFollowing = followingSet.has(creatorName.toLowerCase());
          return (
            <Reel
              key={item.key}
              feedKey={item.key}
              index={idx}
              quiz={quiz}
              quizMastered={quiz ? masteredQuizIds.has(quiz.id) : true}
              quizOpen={openQuiz === item.key && idx === active}
              onOpenQuiz={() => setOpenQuiz(item.key)}
              onCloseQuiz={() => setOpenQuiz(null)}
              onAnswer={(choice) => quiz && submitQuizAttempt(quiz, item.clip.id, item.clip.topicId, choice)}
              onNext={() => {
                setOpenQuiz(null);
                goTo(idx + 1);
              }}
              clip={item.clip}
              poster={posters[item.clip.id]}
              topic={topicById.get(item.clip.topicId)}
              creatorName={creatorName}
              isOwnPost={isOwnPost}
              isFollowing={isFollowing}
              onToggleFollow={() => {
                toggleFollowCreator(creatorName);
                show(isFollowing ? `Unfollowed ${creatorName}` : `Following ${creatorName}`);
              }}
              isActive={idx === active}
              isNear={Math.abs(idx - active) <= 2}
              muted={muted}
              liked={likedIds.has(item.clip.id)}
              reshared={resharedIds.has(item.clip.id)}
              commentCount={commentCounts[item.clip.id] ?? (commentsByClip[item.clip.id] ?? []).length}
              onToggleMute={toggleMute}
              onSoundBlocked={() => setSoundBlocked(true)}
              onLike={() => toggleLikeClip(item.clip.id)}
              onOpenComments={() => setCommentClip(item.clip)}
              onReshare={() => {
                const was = resharedIds.has(item.clip.id);
                toggleReshareClip(item.clip.id);
                show(was ? 'Removed from your reshares' : 'Reshared to your profile');
              }}
              onShare={() => shareClip(item.clip).then((m) => m && show(m))}
              onMore={() => setMenuClip(item.clip)}
              onTopic={() => setSheetOpen(true)}
              onWatched={() => markClipWatched(item.clip.id)}
              onInterest={(signal) => recordInterest(item.clip.id, signal)}
              saved={savedIds.has(item.clip.id)}
            />
          );
        })}
        {!endless && feed.length > 0 && (
          <section data-reel data-index={feed.length} className="h-full w-full snap-start snap-always">
            <CenterMessage
              title="You're all caught up"
              body={`You've watched every reel in ${mixLabel}. Watch them again, or switch to everything (${videoClips.length} reels).`}
              action={{ label: 'Watch everything', onClick: clearTopics }}
              secondary={{ label: 'Watch again', onClick: replay }}
            />
          </section>
        )}
      </div>

      {toast}

      {soundBlocked && (
        <div className="pointer-events-none fixed inset-x-0 top-16 z-40 flex justify-center">
          <span className="flex items-center gap-1.5 rounded-full bg-black/65 px-3 py-1.5 text-xs font-semibold text-white backdrop-blur">
            <VolumeX size={14} aria-hidden="true" /> Tap for sound
          </span>
        </div>
      )}

      {menuClip && (
        <ActionSheet
          onClose={() => setMenuClip(null)}
          items={[
            {
              label: savedIds.has(menuClip.id) ? 'Remove from saved' : 'Save',
              onClick: () => {
                const was = savedIds.has(menuClip.id);
                toggleSaveClip(menuClip.id);
                show(was ? 'Removed from saved' : 'Saved');
              },
            },
            {
              label: 'Not interested',
              onClick: () => {
                markNotInterested(menuClip.id);
                show("Got it. You'll see less like this.");
                const idx = feed.findIndex((f, i) => i >= active && f.clip.id === menuClip.id);
                if (idx === active) goTo(active + 1);
              },
            },
            { label: muted ? 'Turn sound on' : 'Turn sound off', onClick: () => { setSoundBlocked(false); setUserMuted(muted ? false : true); } },
            { label: 'Choose topics', onClick: () => setSheetOpen(true) },
            {
              label: 'Report',
              tone: 'danger',
              onClick: () => {
                submitReport(menuClip.id, 'Inaccurate information', 'Reported from Reels');
                show('Thanks. We will review this reel.');
              },
            },
            { label: 'Cancel', onClick: () => {} },
          ]}
        />
      )}

      {sheetOpen && (
        <TopicSheet
          topics={topicsWithVideos}
          selected={activeSelection}
          isMixedUp={isMixedUp}
          onToggle={toggleTopic}
          onClear={clearTopics}
          onClose={() => setSheetOpen(false)}
          total={videoClips.length}
        />
      )}

      {commentClip && (
        <ReelCommentsSheet
          clipId={commentClip.id}
          clipTitle={commentClip.title}
          comments={commentsByClip[commentClip.id] ?? []}
          userDisplayName={state.user?.displayName ?? 'Learner'}
          onAddComment={(text) => addComment(commentClip.id, text)}
          onToggleCommentLike={(commentId) => toggleCommentLike(commentClip.id, commentId)}
          onClose={() => setCommentClip(null)}
        />
      )}
    </div>
  );
}

function CenterMessage({
  title,
  body,
  action,
  secondary,
}: {
  title: string;
  body?: string;
  action?: { label: string; onClick: () => void };
  secondary?: { label: string; onClick: () => void };
}) {
  return (
    <div className="h-full flex flex-col items-center justify-center text-center px-8 gap-3">
      <p className="text-xl font-bold">{title}</p>
      {body && <p className="text-sm text-ls-muted max-w-xs">{body}</p>}
      <div className="mt-2 flex gap-2">
        {secondary && (
          <button type="button" onClick={secondary.onClick} className="h-9 rounded-lg bg-ls-raised px-4 text-sm font-semibold cursor-pointer hover:bg-[#363636]">
            {secondary.label}
          </button>
        )}
        {action && (
          <button type="button" onClick={action.onClick} className="h-9 rounded-lg bg-ls-accent text-ls-ink px-4 text-sm font-semibold cursor-pointer hover:bg-ls-accent-hover">
            {action.label}
          </button>
        )}
      </div>
    </div>
  );
}

interface ReelProps {
  feedKey: string;
  index: number;
  quiz?: Quiz;
  quizMastered: boolean;
  quizOpen: boolean;
  onOpenQuiz: () => void;
  onCloseQuiz: () => void;
  onAnswer: (choice: number | null) => void;
  onNext: () => void;
  clip: Clip;
  poster?: string;
  topic?: Topic;
  creatorName: string;
  isOwnPost: boolean;
  isFollowing: boolean;
  onToggleFollow: () => void;
  isActive: boolean;
  isNear: boolean;
  muted: boolean;
  liked: boolean;
  reshared: boolean;
  saved: boolean;
  commentCount: number;
  onToggleMute: () => void;
  onSoundBlocked: () => void;
  onLike: () => void;
  onOpenComments: () => void;
  onReshare: () => void;
  onShare: () => void;
  onMore: () => void;
  onTopic: () => void;
  onWatched: () => void;
  /** an early skip or a rewatch, for the interest profile */
  onInterest: (signal: InterestSignal) => void;
}

function Reel({
  feedKey, index, quiz, quizMastered, quizOpen, onOpenQuiz, onCloseQuiz, onAnswer, onNext,
  clip, poster, topic, creatorName, isOwnPost, isFollowing, onToggleFollow, isActive, isNear, muted, liked, reshared, saved, commentCount,
  onToggleMute, onSoundBlocked, onLike, onOpenComments, onReshare, onShare, onMore, onTopic, onWatched, onInterest,
}: ReelProps) {
  const openProfile = useOpenProfile();
  const videoRef = useRef<HTMLVideoElement | null>(null);
  const mutedRef = useRef(muted);
  const onSoundBlockedRef = useRef(onSoundBlocked);
  const onInterestRef = useRef(onInterest);
  // this reel's quiz answer: undefined = not answered yet, null = skipped
  const [picked, setPicked] = useState<number | null | undefined>(undefined);
  const quizShownRef = useRef(false);
  const [held, setHeld] = useState(false);
  const [progress, setProgress] = useState(0);
  const [burst, setBurst] = useState(0);
  const [soundFlash, setSoundFlash] = useState(0);
  const [expanded, setExpanded] = useState(false);
  const watchedRef = useRef(false);
  const lastTimeRef = useRef(0);
  const watchSecRef = useRef(0);
  const loopsRef = useRef(0);
  const tapTimer = useRef<number | null>(null);
  const holdTimer = useRef<number | null>(null);
  const holding = useRef(false);
  const lastTap = useRef(0);

  // autoplay only the active reel; rewind the ones you scroll away from & record passive retention.
  useEffect(() => {
    const v = videoRef.current;
    if (!v) return;
    if (isActive) {
      track(clip.id, 'view');
      lastTimeRef.current = 0;
      watchSecRef.current = 0;
      loopsRef.current = 0;
      quizShownRef.current = false;
      v.muted = mutedRef.current;
      v.play().catch((err: unknown) => {
        // unmuted autoplay blocked before any user gesture: play muted and offer "Tap for sound"
        if (!v.muted && (err as { name?: string })?.name === 'NotAllowedError') {
          v.muted = true;
          v.play().catch(() => {});
          onSoundBlockedRef.current();
        }
      });
    } else {
      v.muted = true;
      if (watchSecRef.current > 0.25) {
        recordClipRetention({
          clipId: clip.id,
          topicId: clip.topicId,
          watchSec: watchSecRef.current,
          durationSec: v.duration || clip.durationSeconds,
          loopsCompleted: loopsRef.current,
          saved,
        });
        // early swipe-away = not for me; watching it round again = really into it
        if (watchSecRef.current < 3 && loopsRef.current === 0) onInterestRef.current('skip');
        else if (loopsRef.current >= 1) onInterestRef.current('rewatch');
        watchSecRef.current = 0;
        loopsRef.current = 0;
      }
      v.pause();
      v.currentTime = 0;
    }
  }, [isActive, isNear, clip.id, clip.topicId, clip.durationSeconds, saved]);

  useEffect(() => {
    mutedRef.current = muted;
    onSoundBlockedRef.current = onSoundBlocked;
    onInterestRef.current = onInterest;
  });

  useEffect(() => {
    // only the active reel ever has sound
    if (videoRef.current) videoRef.current.muted = muted || !isActive;
  }, [muted, isActive]);

  // press and hold = pause (like Instagram); release resumes
  const onPointerDown = () => {
    holdTimer.current = window.setTimeout(() => {
      holding.current = true;
      setHeld(true);
      videoRef.current?.pause();
    }, 260);
  };
  const endHold = () => {
    if (holdTimer.current) window.clearTimeout(holdTimer.current);
    holdTimer.current = null;
    if (holding.current) {
      holding.current = false;
      setHeld(false);
      if (!quizOpen) videoRef.current?.play().catch(() => {});
    }
  };

  // single tap = sound on/off, double tap = like with a heart burst
  const onTap = () => {
    if (held) return;
    const now = Date.now();
    if (now - lastTap.current < 280) {
      if (tapTimer.current) window.clearTimeout(tapTimer.current);
      tapTimer.current = null;
      lastTap.current = 0;
      if (!liked) onLike();
      setBurst((b) => b + 1);
      return;
    }
    lastTap.current = now;
    tapTimer.current = window.setTimeout(() => {
      onToggleMute();
      setSoundFlash((s) => s + 1);
      tapTimer.current = null;
    }, 280);
  };

  const openQuizNow = () => {
    if (!quiz) return;
    quizShownRef.current = true;
    videoRef.current?.pause();
    setPicked((p) => (p === quiz.correctOptionIndex ? p : undefined));
    onOpenQuiz();
  };

  const replayVideo = () => {
    onCloseQuiz();
    quizShownRef.current = picked !== undefined && picked !== null;
    const v = videoRef.current;
    if (v) {
      v.currentTime = 0;
      v.play().catch(() => {});
    }
  };

  const accent = topic?.accentColor ?? '#10b981';

  return (
    <section
      data-reel
      data-index={index}
      data-key={feedKey}
      data-active={isActive}
      className="relative h-full w-full snap-start snap-always flex items-center justify-center bg-ls-bg"
      aria-label={clip.title}
    >
      <div className="relative h-full w-full md:w-auto md:aspect-[9/16] max-w-full bg-black overflow-hidden md:rounded-lg md:my-3 md:h-[calc(100%-24px)]">
        {isNear ? (
          <video
            ref={videoRef}
            src={clip.videoUrl}
            poster={poster}
            className="absolute inset-0 h-full w-full object-cover"
            playsInline
            loop
            muted={muted || !isActive}
            preload={isActive ? 'auto' : 'metadata'}
            onTimeUpdate={(e) => {
              const v = e.currentTarget;
              if (!v.duration) return;
              const cur = v.currentTime;
              const prev = lastTimeRef.current;
              const wrapped = prev > v.duration * 0.7 && cur < v.duration * 0.25;
              // the reel just finished: ask its question (once per view, never after a correct answer)
              if (isActive && quiz && !quizMastered && !quizShownRef.current && (cur >= v.duration - 0.35 || wrapped)) {
                if (wrapped) v.currentTime = Math.max(0, v.duration - 0.05);
                openQuizNow();
              }
              if (wrapped) loopsRef.current += 1;
              else if (cur > prev && cur - prev < 1.5) watchSecRef.current += cur - prev;
              lastTimeRef.current = cur;
              const p = cur / v.duration;
              setProgress(p);
              if (p > 0.8 && !watchedRef.current) {
                watchedRef.current = true;
                onWatched();
              }
            }}
          />
        ) : poster ? (
          // eslint-disable-next-line @next/next/no-img-element
          <img src={poster} alt="" className="absolute inset-0 h-full w-full object-cover" />
        ) : null}

        {/* tap layer */}
        <button
          type="button"
          className="absolute inset-0 z-10 cursor-pointer select-none [-webkit-touch-callout:none]"
          onClick={onTap}
          onPointerDown={onPointerDown}
          onPointerUp={endHold}
          onPointerLeave={endHold}
          onPointerCancel={endHold}
          onContextMenu={(e) => e.preventDefault()}
          aria-label={muted ? 'Turn sound on' : 'Turn sound off'}
        />

        {soundFlash > 0 && isActive && (
          <div key={soundFlash} className="absolute inset-0 z-20 flex items-center justify-center pointer-events-none">
            <div className="rounded-full bg-black/60 p-4 animate-[float-up-fade_0.9s_ease-out_forwards]">
              {muted ? <VolumeX size={28} aria-hidden="true" /> : <Volume2 size={28} aria-hidden="true" />}
            </div>
          </div>
        )}

        {held && (
          <div className="absolute inset-0 z-20 flex items-center justify-center pointer-events-none">
            <Pause size={56} className="fill-white/90 text-white/90 drop-shadow-xl" aria-hidden="true" />
          </div>
        )}

        {burst > 0 && (
          <div key={burst} className="absolute inset-0 z-20 flex items-center justify-center pointer-events-none">
            <span className="rounded-[30%] bg-ls-spark p-6 shadow-2xl animate-[pop-spring_0.9s_ease-out_forwards]">
              <Lightbulb className="h-16 w-16 text-ls-ink" aria-hidden="true" />
            </span>
          </div>
        )}

        {/* caption block */}
        <div
          className={`absolute inset-x-0 bottom-0 z-20 pointer-events-none bg-gradient-to-t from-ls-bg/95 via-ls-bg/40 to-transparent pt-10 pb-3 pl-4 pr-14 transition-opacity ${held ? 'opacity-0' : ''}`}
        >
          <button
            type="button"
            onClick={() => setExpanded((x) => !x)}
            className={`pointer-events-auto block text-left font-display text-[15px] font-bold leading-snug tracking-[-0.01em] cursor-pointer ${expanded ? '' : 'truncate max-w-full'}`}
          >
            {clip.title}
            {expanded && clip.hookText && <span className="block mt-1 font-sans text-sm font-normal text-ls-text/80">{clip.hookText}</span>}
          </button>
          {expanded && (
            <div className="pointer-events-none mt-1 text-xs text-ls-text/75">
              {(clip.coCreators ?? []).length > 0 && (
                <button
                  type="button"
                  onClick={() => openProfile(clip.coCreators![0], { fromClipId: clip.id })}
                  className="pointer-events-auto block max-w-full truncate text-left cursor-pointer"
                >
                  With {clip.coCreators!.length === 1 ? clip.coCreators![0] : `${clip.coCreators![0]} and ${clip.coCreators!.length - 1} more`}
                </button>
              )}
              <div className="flex items-center gap-1 text-ls-text/70">
                <Mic size={11} aria-hidden="true" /> Narrated by {narratorFor(clip.id)}
              </div>
            </div>
          )}
          <div className="mt-1.5 flex flex-nowrap items-center gap-2 pointer-events-none">
            <button
              type="button"
              onClick={onTopic}
              className="pointer-events-auto inline-flex min-w-0 max-w-[45%] items-center gap-1 h-6 px-2 rounded-full text-[11px] font-bold text-ls-ink cursor-pointer"
              style={{ background: accent }}
              aria-label={`Topic: ${topic?.name ?? 'Mixed'}. Choose topics`}
            >
              <TopicIcon name={topic?.icon ?? 'Sparkles'} className="h-3 w-3 shrink-0" />
              <span className="truncate">{topic?.name ?? 'Mixed'}</span>
            </button>
            <button
              type="button"
              onClick={() => openProfile(creatorName, { fromClipId: clip.id })}
              className="pointer-events-auto flex min-w-0 items-center gap-1.5 cursor-pointer text-left"
              aria-label={`Open ${creatorName}'s profile`}
            >
              <Avatar name={creatorName} size={22} />
              <span className="min-w-0 truncate text-xs font-semibold">{creatorName}</span>
            </button>
            {!isOwnPost && (
              <button
                type="button"
                onClick={onToggleFollow}
                className={`pointer-events-auto shrink-0 h-6 px-2.5 rounded-full text-[11px] font-bold cursor-pointer ${
                  isFollowing ? 'bg-white/15 text-ls-text' : 'bg-ls-accent text-ls-ink'
                }`}
              >
                {isFollowing ? 'Following' : 'Follow'}
              </button>
            )}
          </div>
        </div>

        {/* action rail */}
        <div
          className={`absolute right-1.5 bottom-3 z-20 flex flex-col items-center gap-2.5 transition-opacity ${held ? 'opacity-0' : ''}`}
        >
          <RailButton label={liked ? 'Clicked for you' : 'This clicked'} caption={liked ? 'Clicked' : 'Click'} on={liked} tone="spark" onClick={onLike}>
            <Lightbulb size={21} className={liked ? 'animate-[like-pop_0.3s_ease-out]' : ''} />
          </RailButton>
          <RailButton label="Discuss" caption={commentCount > 0 ? String(commentCount) : 'Talk'} onClick={onOpenComments}>
            <MessagesSquare size={20} />
          </RailButton>
          <RailButton label={reshared ? 'Undo boost' : 'Boost to your profile'} caption="Boost" on={reshared} tone="violet" onClick={onReshare}>
            <Rocket size={20} />
          </RailButton>
          <RailButton label="Share" caption="Share" onClick={onShare}>
            <Share size={20} />
          </RailButton>
          {quiz && (
            <RailButton label={quizMastered ? 'Quick check done' : 'Quick check'} caption={quizMastered ? 'Done' : 'Quiz'} on={quizMastered} tone="accent" onClick={openQuizNow}>
              <span className="relative">
                {quizMastered ? <Check size={20} /> : <Target size={20} />}
                {!quizMastered && <span className="absolute -top-1 -right-1.5 h-1.5 w-1.5 rounded-full bg-ls-accent" />}
              </span>
            </RailButton>
          )}
          <RailButton label="More" caption="More" onClick={onMore}>
            <Ellipsis size={20} />
          </RailButton>
        </div>

        {quiz && quizOpen && (
          <ReelQuiz
            quiz={quiz}
            accent={accent}
            picked={picked}
            onPick={(i) => {
              setPicked(i);
              onAnswer(i);
            }}
            onSkip={() => {
              setPicked(null);
              onAnswer(null);
              onCloseQuiz();
              videoRef.current?.play().catch(() => {});
            }}
            onNext={onNext}
            onReplay={replayVideo}
          />
        )}

        {/* progress */}
        <div className="absolute inset-x-0 bottom-0 z-20 h-[2px] bg-white/20">
          <div className="h-full bg-white transition-[width] duration-200 ease-linear" style={{ width: `${progress * 100}%` }} />
        </div>
      </div>
    </section>
  );
}

function RailButton({
  label,
  caption,
  on = false,
  tone = 'accent',
  onClick,
  children,
}: {
  label: string;
  caption: string;
  on?: boolean;
  tone?: 'accent' | 'spark' | 'violet';
  onClick: () => void;
  children: React.ReactNode;
}) {
  const onCls = tone === 'spark' ? 'text-ls-spark' : tone === 'violet' ? 'text-ls-violet' : 'text-ls-accent';
  return (
    <button
      type="button"
      onClick={onClick}
      aria-label={label}
      aria-pressed={on}
      className="flex flex-col items-center gap-0.5 cursor-pointer active:scale-90 hover:scale-110 transition-transform"
    >
      <span
        className={`h-9 w-9 flex items-center justify-center drop-shadow-[0_1px_2px_rgba(0,0,0,0.7)] transition-colors ${
          on ? `${onCls} ${tone === 'spark' ? '[&_svg]:fill-current' : ''}` : 'text-white'
        }`}
      >
        {children}
      </span>
      <span className="-mt-0.5 text-[10px] font-semibold text-white leading-none tabular-nums drop-shadow-[0_1px_2px_rgba(0,0,0,0.7)]">
        {caption}
      </span>
    </button>
  );
}

function TopicSheet({
  topics,
  selected,
  isMixedUp,
  onToggle,
  onClear,
  onClose,
  total,
}: {
  topics: { topic: Topic; count: number }[];
  selected: string[];
  isMixedUp: boolean;
  onToggle: (id: string) => void;
  onClear: () => void;
  onClose: () => void;
  total: number;
}) {
  return (
    <Sheet
      title="Choose reels"
      onClose={onClose}
      footer={
        <div className="p-3 pb-[max(12px,env(safe-area-inset-bottom))] border-t border-white/10">
          <button type="button" onClick={onClose} className="w-full h-11 rounded-lg bg-ls-accent text-ls-ink hover:bg-ls-accent-hover text-sm font-semibold cursor-pointer">
            {isMixedUp ? `Watch everything (${total})` : `Watch ${selected.length} ${selected.length === 1 ? 'topic' : 'topics'}`}
          </button>
        </div>
      }
    >
      <button type="button" onClick={onClear} className="w-full flex items-center gap-3 px-4 py-3 hover:bg-white/5 cursor-pointer text-left">
        <span className="h-11 w-11 rounded-full deck-ring flex items-center justify-center shrink-0">
          <Shuffle size={20} />
        </span>
        <span className="flex-1">
          <span className="block text-sm font-semibold">Everything, mixed</span>
          <span className="block text-sm text-ls-muted">All {total} reels, shuffled</span>
        </span>
        <Radio on={isMixedUp} />
      </button>
      <p className="px-4 pt-3 pb-1 text-sm font-semibold text-ls-muted">Or pick topics</p>
      {topics.map(({ topic, count }) => {
        const on = !isMixedUp && selected.includes(topic.id);
        return (
          <button
            key={topic.id}
            type="button"
            onClick={() => onToggle(topic.id)}
            aria-pressed={on}
            className="w-full flex items-center gap-3 px-4 py-2.5 hover:bg-white/5 cursor-pointer text-left"
          >
            <span className="h-11 w-11 rounded-full flex items-center justify-center shrink-0 border border-white/10" style={{ color: topic.accentColor }}>
              <TopicIcon name={topic.icon} className="h-5 w-5" />
            </span>
            <span className="flex-1 min-w-0">
              <span className="block text-sm font-semibold truncate">{topic.name}</span>
              <span className="block text-sm text-ls-muted tabular-nums">{count} {count === 1 ? 'reel' : 'reels'}</span>
            </span>
            <Radio on={on} square />
          </button>
        );
      })}
    </Sheet>
  );
}

function Radio({ on, square = false }: { on: boolean; square?: boolean }) {
  return (
    <span
      className={`h-6 w-6 shrink-0 flex items-center justify-center border-2 ${square ? 'rounded-md' : 'rounded-full'} ${
        on ? 'bg-ls-accent text-ls-ink border-ls-accent' : 'border-ls-faint'
      }`}
      aria-hidden="true"
    >
      {on && <Check size={14} strokeWidth={3} />}
    </span>
  );
}
