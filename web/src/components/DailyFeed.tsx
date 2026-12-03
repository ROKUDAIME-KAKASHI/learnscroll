'use client';

import React, { useEffect, useMemo, useRef, useState } from 'react';
import {
  Bookmark,
  ChevronDown,
  ChevronUp,
  ExternalLink,
  MoreVertical,
  Flame,
  CheckCircle2,
  Sparkles,
  X,
  Info,
  Send,
  Music2,
  BookOpen,
  Check,
} from 'lucide-react';
import { useApp } from '@/lib/store';
import { ClipPlayer } from '@/components/ClipPlayer';
import { Clip, DailySetItem, Quiz } from '@/types/learnscroll';

type FeedSlide =
  | {
      id: string;
      type: 'clip';
      item: DailySetItem;
      clip: Clip;
      clipIndex: number;
    }
  | {
      id: string;
      type: 'quiz';
      item: DailySetItem;
      clip: Clip;
      quiz: Quiz;
    }
  | {
      id: string;
      type: 'completion';
    };

export function DailyFeed() {
  const {
    state,
    topics,
    todaySet,
    setFeedMode,
    markClipWatched,
    extendDailySet,
    submitQuizAttempt,
    toggleSaveClip,
    submitReport,
    updateSettings,
  } = useApp();

  const [activeSlideIndex, setActiveSlideIndex] = useState(0);
  const [quizSelections, setQuizSelections] = useState<Record<string, number | null>>({});
  const [quizSubmittedMap, setQuizSubmittedMap] = useState<Record<string, boolean>>({});

  const [deepDiveClip, setDeepDiveClip] = useState<Clip | null>(null);
  const [reportClip, setReportClip] = useState<Clip | null>(null);
  const [reportReason, setReportReason] = useState('Inaccurate information');
  const [reportNotes, setReportNotes] = useState('');
  const [reportToast, setReportToast] = useState(false);

  const scrollContainerRef = useRef<HTMLDivElement | null>(null);
  const slideRefs = useRef<(HTMLDivElement | null)[]>([]);

  const items = useMemo(() => todaySet?.items ?? [], [todaySet?.items]);
  const totalCount = items.length;
  const completedCount = items.filter((i) => i.completed).length;

  const slides: FeedSlide[] = useMemo(() => {
    const list: FeedSlide[] = [];
    items.forEach((item, idx) => {
      const clip = state.clips.find((c) => c.id === item.clipId);
      if (!clip) return;
      list.push({
        id: `slide-clip-${item.id}`,
        type: 'clip',
        item,
        clip,
        clipIndex: idx,
      });
      if (item.hasQuizSlot) {
        const quiz = state.quizzes.find((q) => q.clipId === clip.id);
        if (quiz) {
          list.push({
            id: `slide-quiz-${item.id}`,
            type: 'quiz',
            item,
            clip,
            quiz,
          });
        }
      }
    });
    if (list.length > 0) {
      list.push({ id: 'slide-completion', type: 'completion' });
    }
    return list;
  }, [items, state.clips, state.quizzes]);

  const scrollToSlide = (index: number) => {
    const clamped = Math.max(0, Math.min(slides.length - 1, index));
    const el = slideRefs.current[clamped];
    if (el) {
      el.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }
  };

  useEffect(() => {
    const container = scrollContainerRef.current;
    if (!container || slides.length === 0) return;

    const observer = new IntersectionObserver(
      (entries) => {
        for (const entry of entries) {
          if (entry.isIntersecting && entry.intersectionRatio >= 0.6) {
            const idxStr = entry.target.getAttribute('data-slide-index');
            if (idxStr !== null) {
              const idx = Number(idxStr);
              setActiveSlideIndex(idx);

              for (let i = 0; i < idx; i++) {
                const prev = slides[i];
                if (prev?.type === 'clip' && !prev.item.completed) {
                  markClipWatched(prev.clip.id);
                }
              }
            }
          }
        }
      },
      {
        root: container,
        threshold: 0.6,
      }
    );

    slideRefs.current.forEach((el) => {
      if (el) observer.observe(el);
    });

    return () => observer.disconnect();
  }, [slides, markClipWatched]);

  useEffect(() => {
    const onKeyDown = (e: KeyboardEvent) => {
      if (deepDiveClip || reportClip) return;
      if (e.key === 'ArrowDown') {
        e.preventDefault();
        scrollToSlide(activeSlideIndex + 1);
      } else if (e.key === 'ArrowUp') {
        e.preventDefault();
        scrollToSlide(activeSlideIndex - 1);
      }
    };
    window.addEventListener('keydown', onKeyDown);
    return () => window.removeEventListener('keydown', onKeyDown);
  });

  const storyTopics = useMemo(() => {
    const topicIdsInSet = new Set<string>();
    items.forEach((item) => {
      const clip = state.clips.find((c) => c.id === item.clipId);
      if (clip) topicIdsInSet.add(clip.topicId);
    });
    const orderedIds = Array.from(
      new Set([
        ...state.userTopics.map((ut) => ut.topicId).filter((id) => topicIdsInSet.has(id)),
        ...Array.from(topicIdsInSet),
      ])
    );
    return orderedIds
      .map((tid) => {
        const topic = topics.find((t) => t.id === tid);
        if (!topic) return null;
        const topicItems = items.filter((item) => {
          const clip = state.clips.find((c) => c.id === item.clipId);
          return clip?.topicId === tid;
        });
        const allCompleted =
          topicItems.length > 0 && topicItems.every((item) => item.completed);
        const firstSlideIndex = slides.findIndex(
          (s) => s.type === 'clip' && s.clip.topicId === tid
        );
        return { topic, allCompleted, firstSlideIndex };
      })
      .filter(
        (entry): entry is NonNullable<typeof entry> =>
          entry !== null && entry.firstSlideIndex >= 0
      );
  }, [items, state.clips, state.userTopics, topics, slides]);

  if (!todaySet) {
    return (
      <div className="flex items-center justify-center py-24 text-sm text-stone-400">
        Preparing today&apos;s set...
      </div>
    );
  }

  if (slides.length === 0) {
    return (
      <div className="text-center py-20 text-sm text-stone-400">
        No approved clips match your topics yet. Check the Admin panel to approve drafts.
      </div>
    );
  }

  const activeSlide = slides[activeSlideIndex];
  const currentClipNumber =
    activeSlide?.type === 'clip'
      ? activeSlide.clipIndex + 1
      : activeSlide?.type === 'quiz'
      ? items.findIndex((i) => i.id === activeSlide.item.id) + 1
      : totalCount;

  const activeFeedMode = state.feedMode ?? 'for_you';
  const dailyPct = totalCount > 0 ? Math.min(100, Math.round((completedCount / totalCount) * 100)) : 0;
  const ringRadius = 10;
  const ringCircumference = 2 * Math.PI * ringRadius;
  const ringDashOffset = ringCircumference * (1 - dailyPct / 100);

  const deepDiveSource = deepDiveClip
    ? state.sources.find((s) => s.id === deepDiveClip.sourceId) ?? null
    : null;

  return (
    <div className="relative flex items-center justify-center sm:py-4 bg-black sm:bg-transparent">
      {/* Full-bleed mobile / 9:16 Instagram Reels Desktop Frame */}
      <div className="relative w-full sm:max-w-[410px] h-[calc(100dvh-3.75rem)] sm:h-[calc(100dvh-5.5rem)] sm:max-h-[760px] sm:rounded-2xl overflow-hidden bg-black sm:shadow-2xl sm:border sm:border-stone-800">
        {/* Instagram Reels Top Overlay + Story Progress */}
        <div className="pointer-events-none absolute top-0 inset-x-0 z-30 px-3 pt-2.5 pb-4 bg-gradient-to-b from-black/80 via-black/40 to-transparent">
          <div className="flex gap-1 mb-2">
            {items.map((item, idx) => (
              <div
                key={item.id}
                className="h-[2.5px] flex-1 rounded-full bg-white/30 overflow-hidden"
              >
                <div
                  className={`h-full transition-all ${
                    item.completed || idx < currentClipNumber - 1
                      ? 'w-full bg-white'
                      : idx === currentClipNumber - 1
                      ? 'w-1/2 bg-white'
                      : 'w-0'
                  }`}
                />
              </div>
            ))}
          </div>

          <div className="flex items-center justify-between gap-2 text-white">
            {/* Left: Live Insight/XP pill */}
            <div className="pointer-events-auto inline-flex items-center gap-1 rounded-full bg-white/15 backdrop-blur-md border border-white/15 px-2.5 py-1 text-[11px] font-semibold font-mono tabular-nums">
              <span>{state.xp ?? 0} XP</span>
            </div>

            {/* Center: Segmented glass pill switcher */}
            <div className="pointer-events-auto inline-flex items-center rounded-full bg-black/45 backdrop-blur-md border border-white/15 p-0.5 text-[11px] font-medium">
              <button
                type="button"
                onClick={() => setFeedMode('for_you')}
                className={`px-2.5 py-0.5 rounded-full transition cursor-pointer ${
                  activeFeedMode === 'for_you'
                    ? 'bg-white text-black font-semibold shadow-sm'
                    : 'text-white/75 hover:text-white'
                }`}
              >
                For You
              </button>
              <button
                type="button"
                onClick={() => setFeedMode('fresh')}
                className={`px-2.5 py-0.5 rounded-full transition cursor-pointer ${
                  activeFeedMode === 'fresh'
                    ? 'bg-white text-black font-semibold shadow-sm'
                    : 'text-white/75 hover:text-white'
                }`}
              >
                Fresh Drops
              </button>
            </div>

            {/* Right: Compact SVG circular daily progress ring + Today X/N */}
            <div className="pointer-events-auto inline-flex items-center gap-1.5 rounded-full bg-white/15 backdrop-blur-md border border-white/15 px-2.5 py-0.5 text-[11px] font-medium font-mono tabular-nums">
              <svg className="h-5 w-5 -rotate-90" viewBox="0 0 24 24">
                <circle
                  cx="12"
                  cy="12"
                  r={ringRadius}
                  fill="none"
                  stroke="rgba(255,255,255,0.22)"
                  strokeWidth="2.5"
                />
                <circle
                  cx="12"
                  cy="12"
                  r={ringRadius}
                  fill="none"
                  stroke="#34d399"
                  strokeWidth="2.5"
                  strokeLinecap="round"
                  strokeDasharray={ringCircumference}
                  strokeDashoffset={ringDashOffset}
                  className="transition-all duration-500"
                />
              </svg>
              <span>
                Today {Math.min(completedCount, totalCount)}/{totalCount}
              </span>
            </div>
          </div>

          {/* Story-Style Topic Rings Strip */}
          {storyTopics.length > 0 && (
            <div className="pointer-events-auto mt-2.5 flex items-center gap-2 overflow-x-auto no-scrollbar pb-0.5">
              {storyTopics.map(({ topic, allCompleted, firstSlideIndex }) => (
                <button
                  key={topic.id}
                  type="button"
                  onClick={() => scrollToSlide(firstSlideIndex)}
                  className="flex items-center gap-1.5 shrink-0 rounded-full pr-2.5 pl-1 py-0.5 bg-black/40 backdrop-blur-md border border-white/10 hover:bg-black/60 transition cursor-pointer active:scale-95"
                >
                  <span
                    className={`h-6 w-6 rounded-full p-[1.5px] flex items-center justify-center ${
                      allCompleted
                        ? 'bg-white/25'
                        : 'bg-gradient-to-tr from-emerald-400 via-teal-400 to-amber-300'
                    }`}
                  >
                    <span className="h-full w-full rounded-full bg-stone-950 flex items-center justify-center text-[10px] font-bold text-white">
                      {allCompleted ? (
                        <Check className="h-3 w-3 text-emerald-400" />
                      ) : (
                        topic.name.charAt(0).toUpperCase()
                      )}
                    </span>
                  </span>
                  <span
                    className={`text-[11px] font-medium whitespace-nowrap ${
                      allCompleted ? 'text-white/55' : 'text-white/90'
                    }`}
                  >
                    {topic.name}
                  </span>
                </button>
              ))}
            </div>
          )}
        </div>

        {/* Scroll-Snap Feed Container */}
        <div
          ref={scrollContainerRef}
          className="h-full w-full overflow-y-auto snap-y snap-mandatory no-scrollbar scroll-smooth"
        >
          {slides.map((slide, idx) => {
            const isActive = idx === activeSlideIndex;

            if (slide.type === 'clip') {
              const { clip } = slide;
              const topic = topics.find((t) => t.id === clip.topicId) ?? null;
              const source = state.sources.find((s) => s.id === clip.sourceId) ?? null;
              const isSaved = state.savedClips.some((s) => s.clipId === clip.id);
              const creatorHandle = source
                ? `@${source.creatorName.toLowerCase().replace(/[^a-z0-9]+/g, '_').replace(/^_|_$/g, '')}`
                : '@learnscroll';
              const avatarLetter = (source?.creatorName ?? 'L').charAt(0).toUpperCase();

              return (
                <div
                  key={slide.id}
                  ref={(el) => {
                    slideRefs.current[idx] = el;
                  }}
                  data-slide-index={idx}
                  className="relative h-full w-full snap-start snap-always shrink-0"
                >
                  <ClipPlayer
                    clip={clip}
                    isActive={isActive}
                    captionsEnabled={state.user?.captionsEnabled ?? true}
                    onToggleCaptions={() =>
                      updateSettings({
                        captionsEnabled: !(state.user?.captionsEnabled ?? true),
                      })
                    }
                    onCompletePlay={() => markClipWatched(clip.id)}
                    onDoubleTapSave={() => {
                      if (!isSaved) toggleSaveClip(clip.id);
                    }}
                  />

                  {/* Instagram Reels Right-Side Action Rail */}
                  <div className="absolute right-3 bottom-20 z-20 flex flex-col items-center gap-3.5">
                    <button
                      type="button"
                      onClick={() => toggleSaveClip(clip.id)}
                      className="flex flex-col items-center gap-1 text-white cursor-pointer active:scale-90 transition-transform"
                    >
                      <span className="h-11 w-11 rounded-full bg-black/35 backdrop-blur-md border border-white/15 flex items-center justify-center shadow-lg">
                        <Bookmark
                          className={`h-5 w-5 ${
                            isSaved ? 'text-emerald-400' : 'text-white'
                          }`}
                          fill={isSaved ? 'currentColor' : 'none'}
                        />
                      </span>
                      <span className="text-[11px] font-medium drop-shadow">
                        {isSaved ? 'Saved' : 'Save'}
                      </span>
                    </button>

                    <button
                      type="button"
                      onClick={() => setDeepDiveClip(clip)}
                      className="flex flex-col items-center gap-1 text-white cursor-pointer active:scale-90 transition-transform"
                    >
                      <span className="h-11 w-11 rounded-full bg-black/35 backdrop-blur-md border border-white/15 flex items-center justify-center shadow-lg">
                        <BookOpen className="h-5 w-5" />
                      </span>
                      <span className="text-[11px] font-medium drop-shadow">Notes</span>
                    </button>

                    <button
                      type="button"
                      onClick={() => setDeepDiveClip(clip)}
                      className="flex flex-col items-center gap-1 text-white cursor-pointer active:scale-90 transition-transform"
                    >
                      <span className="h-11 w-11 rounded-full bg-black/35 backdrop-blur-md border border-white/15 flex items-center justify-center shadow-lg">
                        <Send className="h-5 w-5" />
                      </span>
                      <span className="text-[11px] font-medium drop-shadow">Deeper</span>
                    </button>

                    <button
                      type="button"
                      onClick={() => setReportClip(clip)}
                      aria-label="More options and report"
                      className="flex flex-col items-center gap-1 text-white cursor-pointer active:scale-90 transition-transform"
                    >
                      <span className="h-11 w-11 rounded-full bg-black/35 backdrop-blur-md border border-white/15 flex items-center justify-center shadow-lg">
                        <MoreVertical className="h-5 w-5" />
                      </span>
                    </button>
                  </div>

                  {/* Instagram Reels Bottom-Left Creator & Caption Block */}
                  <div className="absolute inset-x-0 bottom-4 z-20 px-4 pr-16 text-white">
                    {/* Creator Avatar + Handle + Topic */}
                    <div className="flex items-center gap-2.5 mb-2">
                      <div className="h-8 w-8 rounded-full p-[1.5px] bg-gradient-to-tr from-amber-400 via-rose-500 to-emerald-400 shrink-0">
                        <div className="h-full w-full rounded-full bg-stone-900 flex items-center justify-center text-xs font-bold">
                          {avatarLetter}
                        </div>
                      </div>
                      <span className="text-sm font-semibold tracking-tight truncate max-w-[160px]">
                        {creatorHandle}
                      </span>
                      {topic && (
                        <span className="px-2.5 py-0.5 rounded-md border border-white/35 text-[11px] font-medium backdrop-blur-sm">
                          {topic.name}
                        </span>
                      )}
                    </div>

                    {/* Title & Level */}
                    <p className="text-sm font-medium leading-snug line-clamp-2 mb-1.5">
                      {clip.title}
                      <span className="text-white/60 text-xs font-normal ml-2 capitalize">
                        #{clip.level}
                      </span>
                    </p>

                    {topic?.slug === 'personal-finance' && (
                      <div className="inline-block mb-1.5 px-2 py-0.5 rounded text-[10px] bg-amber-500/25 text-amber-200">
                        Educational, not financial advice
                      </div>
                    )}

                    {/* IG-style Audio / Source Credit Pill */}
                    {source && (
                      <button
                        type="button"
                        onClick={() => setDeepDiveClip(clip)}
                        className="mt-0.5 inline-flex items-center gap-1.5 px-2.5 py-1 rounded-full bg-black/45 backdrop-blur-md text-[11px] text-white/90 hover:bg-black/65 cursor-pointer max-w-full"
                      >
                        <Music2 className="h-3 w-3 shrink-0" />
                        <span className="truncate">
                          {source.creatorName} · {source.licenseType}
                        </span>
                      </button>
                    )}
                  </div>
                </div>
              );
            }

            if (slide.type === 'quiz') {
              const { quiz, clip } = slide;
              const selectedOpt = quizSelections[quiz.id] ?? null;
              const isSubmitted = Boolean(quizSubmittedMap[quiz.id]);

              const handleAnswer = (optIdx: number) => {
                if (isSubmitted) return;
                setQuizSelections((prev) => ({ ...prev, [quiz.id]: optIdx }));
                setQuizSubmittedMap((prev) => ({ ...prev, [quiz.id]: true }));
                submitQuizAttempt(quiz, clip.id, clip.topicId, optIdx);
              };

              const handleSkip = () => {
                if (!isSubmitted) {
                  submitQuizAttempt(quiz, clip.id, clip.topicId, null);
                }
                scrollToSlide(idx + 1);
              };

              return (
                <div
                  key={slide.id}
                  ref={(el) => {
                    slideRefs.current[idx] = el;
                  }}
                  data-slide-index={idx}
                  className="relative h-full w-full snap-start snap-always shrink-0 bg-stone-950 text-white px-6 pt-24 pb-8 flex flex-col justify-between overflow-hidden"
                >
                  <div className="pointer-events-none absolute inset-0 bg-[radial-gradient(circle_at_25%_20%,rgba(16,185,129,0.2),transparent_55%),radial-gradient(circle_at_80%_80%,rgba(99,102,241,0.2),transparent_55%)]" />
                  <div className="relative z-10">
                    <div className="flex items-center justify-between mb-3">
                      <div className="text-xs uppercase tracking-wider font-semibold text-emerald-400">
                        Quick Check
                      </div>
                      {isSubmitted && (
                        <div className="inline-flex items-center gap-1 rounded-full border border-emerald-400/40 bg-emerald-500/20 px-2.5 py-0.5 text-[11px] font-semibold font-mono tabular-nums text-emerald-200 animate-[float-up-fade_1.8s_ease-out_forwards]">
                          {selectedOpt === quiz.correctOptionIndex
                            ? '+15 XP'
                            : 'Curiosity +5 XP'}
                        </div>
                      )}
                    </div>

                    <h3 className="text-lg font-semibold leading-snug mb-5">
                      {quiz.question}
                    </h3>

                    <div className="space-y-2.5">
                      {quiz.options.map((opt, optIdx) => {
                        const isSelected = selectedOpt === optIdx;
                        const isCorrect = optIdx === quiz.correctOptionIndex;
                        const keycap = ['A', 'B', 'C', 'D'][optIdx] ?? String(optIdx + 1);
                        let style =
                          'border-white/10 bg-white/[0.05] hover:border-white/25 hover:bg-white/[0.08]';
                        if (isSubmitted) {
                          if (isCorrect) {
                            style =
                              'border-emerald-500 bg-emerald-950/70 text-emerald-100';
                          } else if (isSelected && !isCorrect) {
                            style =
                              'border-rose-500 bg-rose-950/70 text-rose-200';
                          } else {
                            style = 'border-white/10 bg-white/[0.03] opacity-45';
                          }
                        }
                        return (
                          <button
                            key={optIdx}
                            type="button"
                            disabled={isSubmitted}
                            onClick={() => handleAnswer(optIdx)}
                            className={`w-full text-left rounded-xl border p-3.5 text-sm transition cursor-pointer flex items-start gap-3 ${style}`}
                          >
                            <span
                              className={`h-6 w-6 rounded-md font-mono text-xs font-semibold flex items-center justify-center shrink-0 border ${
                                isSubmitted && isCorrect
                                  ? 'bg-emerald-500/25 border-emerald-400/50 text-emerald-200'
                                  : isSubmitted && isSelected && !isCorrect
                                  ? 'bg-rose-500/25 border-rose-400/50 text-rose-200'
                                  : 'bg-white/10 border-white/15 text-white/80'
                              }`}
                            >
                              {keycap}
                            </span>
                            <span className="leading-snug">{opt}</span>
                          </button>
                        );
                      })}
                    </div>

                    {isSubmitted && (
                      <div className="mt-4 rounded-xl bg-white/[0.06] backdrop-blur-md border border-white/10 p-3.5 text-xs text-stone-200 leading-relaxed">
                        <span className="font-semibold text-white">
                          {selectedOpt === quiz.correctOptionIndex
                            ? 'Nice! +15 XP — '
                            : 'Good try · Curiosity +5 XP — '}
                        </span>
                        {quiz.explanation}
                      </div>
                    )}
                  </div>

                  <div className="relative z-10 pt-3">
                    {!isSubmitted ? (
                      <button
                        type="button"
                        onClick={handleSkip}
                        className="w-full rounded-xl border border-white/15 bg-white/[0.04] py-2.5 text-sm text-stone-300 hover:bg-white/[0.08] cursor-pointer transition"
                      >
                        Skip without penalty
                      </button>
                    ) : (
                      <button
                        type="button"
                        onClick={() => scrollToSlide(idx + 1)}
                        className="w-full rounded-xl bg-emerald-500 hover:bg-emerald-400 text-stone-950 py-2.5 text-sm font-semibold shadow-[0_0_24px_rgba(16,185,129,0.45)] cursor-pointer transition"
                      >
                        Scroll to next clip
                      </button>
                    )}
                  </div>
                </div>
              );
            }

            // COMPLETION SLIDE
            const todayAttempted = state.quizAttempts.filter(
              (a) => a.answeredAt.slice(0, 10) === todaySet.date && a.isCorrect !== null
            );
            const todayCorrect = todayAttempted.filter((a) => a.isCorrect).length;
            const accuracy =
              todayAttempted.length > 0
                ? Math.round((todayCorrect / todayAttempted.length) * 100)
                : null;
            const coveredTopicNames = Array.from(
              new Set(
                items
                  .map((i) => state.clips.find((c) => c.id === i.clipId)?.topicId)
                  .map((tid) => topics.find((t) => t.id === tid)?.name)
                  .filter(Boolean)
              )
            );

            return (
              <div
                key={slide.id}
                ref={(el) => {
                  slideRefs.current[idx] = el;
                }}
                data-slide-index={idx}
                className="relative h-full w-full snap-start snap-always shrink-0 bg-stone-950 text-white px-6 pt-24 pb-8 flex flex-col justify-center text-center overflow-hidden"
              >
                <div className="pointer-events-none absolute inset-0 bg-[radial-gradient(circle_at_50%_28%,rgba(16,185,129,0.22),transparent_60%)]" />
                <div className="relative z-10">
                  {/* Animated SVG 100% Daily Ring */}
                  <div className="relative mx-auto mb-4 h-20 w-20 flex items-center justify-center">
                    <svg className="h-20 w-20 -rotate-90" viewBox="0 0 80 80">
                      <circle
                        cx="40"
                        cy="40"
                        r="34"
                        fill="none"
                        stroke="rgba(255,255,255,0.12)"
                        strokeWidth="6"
                      />
                      <circle
                        cx="40"
                        cy="40"
                        r="34"
                        fill="none"
                        stroke="#34d399"
                        strokeWidth="6"
                        strokeLinecap="round"
                        strokeDasharray={2 * Math.PI * 34}
                        strokeDashoffset={0}
                        className="transition-all duration-700"
                      />
                    </svg>
                    <div className="absolute inset-0 flex flex-col items-center justify-center">
                      <CheckCircle2 className="h-6 w-6 text-emerald-400" />
                      <span className="text-[10px] font-mono tabular-nums font-semibold text-emerald-300 mt-0.5">
                        100%
                      </span>
                    </div>
                  </div>

                  <div className="inline-flex items-center gap-1.5 rounded-full border border-emerald-400/30 bg-emerald-500/15 px-3 py-1 text-[11px] font-medium text-emerald-300 mb-3">
                    <span>Done for today — guilt-free</span>
                  </div>

                  <h2 className="text-2xl font-semibold tracking-tight mb-2">
                    You&apos;re done for today
                  </h2>
                  <p className="text-sm text-stone-400 mb-6">
                    You finished your daily set of {totalCount} clips. No endless scroll—see you tomorrow.
                  </p>

                  <div className="grid grid-cols-3 gap-2 mb-5 text-left">
                    <div className="rounded-2xl bg-white/[0.05] border border-white/10 p-3">
                      <div className="text-[11px] text-stone-400">Watched</div>
                      <div className="text-base font-semibold font-mono tabular-nums mt-0.5">
                        {totalCount} clips
                      </div>
                    </div>
                    <div className="rounded-2xl bg-white/[0.05] border border-white/10 p-3">
                      <div className="text-[11px] text-stone-400">Streak</div>
                      <div className="text-base font-semibold font-mono tabular-nums mt-0.5 flex items-center gap-1">
                        <Flame className="h-4 w-4 text-amber-400" />
                        {state.streak.currentStreak}d
                      </div>
                    </div>
                    <div className="rounded-2xl bg-white/[0.05] border border-white/10 p-3">
                      <div className="text-[11px] text-stone-400">Quiz</div>
                      <div className="text-base font-semibold font-mono tabular-nums mt-0.5">
                        {accuracy !== null ? `${accuracy}%` : '—'}
                      </div>
                    </div>
                  </div>

                  {coveredTopicNames.length > 0 && (
                    <div className="mb-6 text-xs text-stone-400">
                      Topics covered:{' '}
                      <span className="font-medium text-stone-200">
                        {coveredTopicNames.join(' · ')}
                      </span>
                    </div>
                  )}

                  <div className="space-y-2.5">
                    <button
                      type="button"
                      onClick={() => {
                        extendDailySet(5);
                        setTimeout(() => scrollToSlide(idx), 80);
                      }}
                      className="w-full rounded-xl border border-emerald-400/30 bg-emerald-500/10 py-2.5 text-sm font-medium text-emerald-200 hover:bg-emerald-500/20 transition cursor-pointer flex items-center justify-center gap-2"
                    >
                      <Sparkles className="h-4 w-4 text-emerald-400" />
                      <span>Watch 5 more (Bonus)</span>
                    </button>
                    <button
                      type="button"
                      onClick={() => scrollToSlide(0)}
                      className="w-full rounded-xl py-2 text-xs text-stone-400 hover:text-white cursor-pointer"
                    >
                      Scroll back to top
                    </button>
                  </div>
                </div>
              </div>
            );
          })}
        </div>
      </div>

      {/* Desktop-only subtle side up/down scroll arrows (like Instagram Web Reels) */}
      <div className="hidden sm:flex flex-col gap-2 ml-4">
        <button
          type="button"
          onClick={() => scrollToSlide(activeSlideIndex - 1)}
          disabled={activeSlideIndex === 0}
          aria-label="Scroll up"
          className="h-10 w-10 rounded-full border border-stone-200 dark:border-stone-800 bg-white dark:bg-stone-900 flex items-center justify-center disabled:opacity-30 hover:bg-stone-100 dark:hover:bg-stone-800 cursor-pointer shadow-sm"
        >
          <ChevronUp className="h-5 w-5" />
        </button>
        <button
          type="button"
          onClick={() => scrollToSlide(activeSlideIndex + 1)}
          disabled={activeSlideIndex >= slides.length - 1}
          aria-label="Scroll down"
          className="h-10 w-10 rounded-full border border-stone-200 dark:border-stone-800 bg-white dark:bg-stone-900 flex items-center justify-center disabled:opacity-30 hover:bg-stone-100 dark:hover:bg-stone-800 cursor-pointer shadow-sm"
        >
          <ChevronDown className="h-5 w-5" />
        </button>
      </div>

      {reportToast && (
        <div className="fixed top-16 left-1/2 -translate-x-1/2 z-50 px-4 py-2 rounded-full bg-stone-900 text-white text-xs font-medium shadow-lg">
          Report submitted to admin queue
        </div>
      )}

      {/* Go Deeper / Notes Sheet */}
      {deepDiveClip && deepDiveSource && (
        <div className="fixed inset-0 z-50 bg-black/70 flex items-end sm:items-center justify-center p-4">
          <div className="w-full max-w-md rounded-3xl bg-white dark:bg-stone-900 border border-stone-200 dark:border-stone-800 p-6 shadow-xl">
            <div className="flex items-start justify-between gap-3 mb-4">
              <div>
                <div className="text-xs font-semibold uppercase tracking-wider text-emerald-600">
                  Go Deeper &amp; Source Credit
                </div>
                <h3 className="text-lg font-semibold mt-0.5">{deepDiveClip.title}</h3>
              </div>
              <button
                type="button"
                onClick={() => setDeepDiveClip(null)}
                className="p-1.5 rounded-full hover:bg-stone-100 dark:hover:bg-stone-800 cursor-pointer"
              >
                <X className="h-4 w-4" />
              </button>
            </div>

            <div className="space-y-3 text-sm">
              <div className="rounded-2xl bg-stone-50 dark:bg-stone-800/70 p-3.5 space-y-1.5">
                <div className="text-xs text-stone-500 dark:text-stone-400">
                  Key takeaways
                </div>
                <ul className="list-disc pl-4 space-y-1 text-xs text-stone-700 dark:text-stone-200">
                  {deepDiveClip.keyTakeaways.map((t, i) => (
                    <li key={i}>{t}</li>
                  ))}
                </ul>
              </div>

              <div className="rounded-2xl border border-stone-200 dark:border-stone-800 p-3.5 text-xs space-y-1">
                <div className="font-medium text-stone-900 dark:text-stone-100">
                  {deepDiveSource.title}
                </div>
                <div className="text-stone-500 dark:text-stone-400">
                  Creator: {deepDiveSource.creatorName}
                </div>
                <div className="text-stone-500 dark:text-stone-400">
                  License: {deepDiveSource.licenseType} · Checked{' '}
                  {deepDiveSource.dateChecked}
                </div>
                <div className="text-stone-500 dark:text-stone-400">
                  {deepDiveSource.creditText}
                </div>
              </div>
            </div>

            <div className="mt-5 flex gap-2.5">
              <a
                href={deepDiveSource.url}
                target="_blank"
                rel="noopener noreferrer"
                className="flex-1 rounded-xl bg-emerald-600 text-white py-2.5 text-sm font-medium flex items-center justify-center gap-1.5 hover:bg-emerald-700 transition"
              >
                <span>Open Full Source</span>
                <ExternalLink className="h-4 w-4" />
              </a>
              <button
                type="button"
                onClick={() => setDeepDiveClip(null)}
                className="px-4 rounded-xl border border-stone-200 dark:border-stone-700 text-sm cursor-pointer"
              >
                Back to feed
              </button>
            </div>
          </div>
        </div>
      )}

      {/* Report Modal */}
      {reportClip && (
        <div className="fixed inset-0 z-50 bg-black/70 flex items-end sm:items-center justify-center p-4">
          <div className="w-full max-w-md rounded-3xl bg-white dark:bg-stone-900 border border-stone-200 dark:border-stone-800 p-6 shadow-xl">
            <div className="flex items-center justify-between mb-4">
              <div className="flex items-center gap-2">
                <Info className="h-4 w-4 text-rose-500" />
                <h3 className="text-base font-semibold">Report clip</h3>
              </div>
              <button
                type="button"
                onClick={() => setReportClip(null)}
                className="p-1.5 rounded-full hover:bg-stone-100 dark:hover:bg-stone-800 cursor-pointer"
              >
                <X className="h-4 w-4" />
              </button>
            </div>

            <div className="space-y-3">
              <div>
                <label className="block text-xs font-medium text-stone-500 mb-1">
                  Reason
                </label>
                <select
                  value={reportReason}
                  onChange={(e) => setReportReason(e.target.value)}
                  className="w-full rounded-xl border border-stone-300 dark:border-stone-700 bg-stone-50 dark:bg-stone-800 px-3 py-2 text-sm"
                >
                  <option>Inaccurate information</option>
                  <option>Missing or wrong creator credit</option>
                  <option>Audio / caption issue</option>
                  <option>Inappropriate content</option>
                </select>
              </div>
              <div>
                <label className="block text-xs font-medium text-stone-500 mb-1">
                  Details (optional)
                </label>
                <textarea
                  rows={3}
                  value={reportNotes}
                  onChange={(e) => setReportNotes(e.target.value)}
                  placeholder="Tell us what needs fixing..."
                  className="w-full rounded-xl border border-stone-300 dark:border-stone-700 bg-stone-50 dark:bg-stone-800 px-3 py-2 text-sm"
                />
              </div>
            </div>

            <div className="mt-5 flex gap-2.5">
              <button
                type="button"
                onClick={() => {
                  submitReport(reportClip.id, reportReason, reportNotes);
                  setReportClip(null);
                  setReportNotes('');
                  setReportToast(true);
                  setTimeout(() => setReportToast(false), 3000);
                }}
                className="flex-1 rounded-xl bg-rose-600 text-white py-2.5 text-sm font-medium hover:bg-rose-700 cursor-pointer"
              >
                Submit Report
              </button>
              <button
                type="button"
                onClick={() => setReportClip(null)}
                className="px-4 rounded-xl border border-stone-200 dark:border-stone-700 text-sm cursor-pointer"
              >
                Cancel
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
