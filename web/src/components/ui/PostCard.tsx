'use client';

import React, { useEffect, useRef, useState } from 'react';
import {
  BookMarked,
  CheckCheck,
  Ellipsis,
  Lightbulb,
  Maximize2,
  MessagesSquare,
  Rocket,
  Share,
  Target,
  Volume2,
  VolumeX,
} from 'lucide-react';
import { Avatar } from '@/components/ui/Avatar';
import { handleFor, timeAgo } from '@/lib/catalog';
import { track } from '@/lib/engagement';
import type { Clip, Topic } from '@/types/learnscroll';

export interface PostCardProps {
  clip: Clip;
  topic?: Topic;
  creatorName: string;
  poster?: string;
  liked: boolean;
  saved: boolean;
  reshared: boolean;
  watched: boolean;
  following: boolean;
  isOwn: boolean;
  commentCount: number;
  hasQuiz: boolean;
  muted: boolean;
  onToggleMute: () => void;
  onLike: () => void;
  onSave: () => void;
  onReshare: () => void;
  onShare: () => void;
  onComments: () => void;
  onFollow: () => void;
  onOpenReel: () => void;
  onMore: () => void;
}

/**
 * Lesson card for the Today feed: plays muted while on screen; tap = sound, double tap = "Clicked" (it made sense).
 */
export function PostCard(p: PostCardProps) {
  const { clip, topic, creatorName } = p;
  const boxRef = useRef<HTMLDivElement | null>(null);
  const videoRef = useRef<HTMLVideoElement | null>(null);
  const [inView, setInView] = useState(false);
  const [burst, setBurst] = useState(0);
  const [expanded, setExpanded] = useState(false);
  const [progress, setProgress] = useState(0);
  const lastTap = useRef(0);
  const tapTimer = useRef<number | null>(null);

  useEffect(() => {
    const el = boxRef.current;
    if (!el) return;
    const io = new IntersectionObserver(([e]) => setInView(e.isIntersecting && e.intersectionRatio >= 0.6), {
      threshold: [0, 0.6, 1],
    });
    io.observe(el);
    return () => io.disconnect();
  }, []);

  useEffect(() => {
    const v = videoRef.current;
    if (!v) return;
    if (inView) {
      v.play().catch(() => {});
      track(clip.id, 'view');
    }
    else v.pause();
  }, [inView, clip.id]);

  useEffect(() => {
    if (videoRef.current) videoRef.current.muted = p.muted;
  }, [p.muted]);

  const onTap = () => {
    const now = Date.now();
    if (now - lastTap.current < 280) {
      if (tapTimer.current) window.clearTimeout(tapTimer.current);
      tapTimer.current = null;
      lastTap.current = 0;
      if (!p.liked) p.onLike();
      setBurst((b) => b + 1);
      return;
    }
    lastTap.current = now;
    tapTimer.current = window.setTimeout(() => {
      p.onToggleMute();
      tapTimer.current = null;
    }, 280);
  };

  const handle = handleFor(creatorName);
  const co = clip.coCreators ?? [];
  const extra = clip.sourceId === 'student-request' ? '' : clip.hookText;
  const accent = topic?.accentColor ?? '#c6f45e';
  const mins = Math.floor(clip.durationSeconds / 60);
  const secs = String(clip.durationSeconds % 60).padStart(2, '0');

  return (
    <article className="mx-3 md:mx-0 mb-4 rounded-[22px] bg-ls-surface border border-ls-line overflow-hidden">
      {/* header */}
      <header className="flex items-center gap-3 px-3.5 pt-3.5 pb-3">
        {co.length > 0 ? (
          <span className="relative h-[38px] w-[46px] shrink-0">
            <span className="absolute left-0 top-0"><Avatar name={creatorName} size={30} /></span>
            <span className="absolute right-0 bottom-0 rounded-[36%] ring-2 ring-ls-surface"><Avatar name={co[0]} size={26} /></span>
          </span>
        ) : (
          <Avatar name={creatorName} size={38} />
        )}
        <div className="min-w-0 flex-1 leading-tight">
          <p className="text-[15px] font-semibold truncate">
            {creatorName}
            {co.length > 0 && <span className="font-normal text-ls-muted"> with {co.length === 1 ? co[0] : `${co[0]} and ${co.length - 1} more`}</span>}
          </p>
          <p className="text-[13px] text-ls-muted truncate">
            {co.length > 0 ? <span className="text-ls-violet font-semibold">Collaboration · </span> : `@${handle} · `}
            {timeAgo(clip.createdAt)}
          </p>
        </div>
        {!p.isOwn && (
          <button
            type="button"
            onClick={p.onFollow}
            className={`h-8 px-3.5 rounded-full text-[13px] font-semibold cursor-pointer transition-colors ${
              p.following ? 'text-ls-muted bg-ls-raised' : 'text-ls-accent border border-ls-accent/60 hover:bg-ls-accent/10'
            }`}
          >
            {p.following ? 'Following' : 'Follow'}
          </button>
        )}
        <button type="button" onClick={p.onMore} className="h-8 w-8 -mr-1 rounded-full flex items-center justify-center text-ls-muted hover:bg-ls-raised cursor-pointer" aria-label="More options">
          <Ellipsis size={20} />
        </button>
      </header>

      {/* media */}
      <div ref={boxRef} className="relative mx-2 aspect-[4/5] bg-black rounded-2xl overflow-hidden">
        <video
          ref={videoRef}
          src={clip.videoUrl}
          poster={p.poster}
          muted={p.muted}
          loop
          playsInline
          preload={inView ? 'auto' : 'none'}
          className="absolute inset-0 h-full w-full object-cover"
          onTimeUpdate={(e) => {
            const v = e.currentTarget;
            if (v.duration) setProgress(v.currentTime / v.duration);
          }}
        />
        <button type="button" onClick={onTap} className="absolute inset-0 z-10 cursor-pointer" aria-label={p.muted ? 'Turn sound on' : 'Turn sound off'} />
        {burst > 0 && (
          <div key={burst} className="absolute inset-0 z-20 flex items-center justify-center pointer-events-none">
            <span className="rounded-[30%] bg-ls-spark/95 p-5 shadow-2xl animate-[pop-spring_0.9s_ease-out_forwards]">
              <Lightbulb className="h-14 w-14 text-ls-ink fill-ls-ink/10" aria-hidden="true" />
            </span>
          </div>
        )}
        {/* top chips */}
        <div className="absolute top-2.5 inset-x-2.5 z-20 flex items-center justify-between pointer-events-none">
          <span className="inline-flex items-center gap-1.5 rounded-full bg-black/60 backdrop-blur px-2.5 h-7 text-xs font-semibold">
            <span className="h-2 w-2 rounded-full" style={{ background: accent }} />
            {topic?.name ?? clip.subtopic}
          </span>
          <span className="flex items-center gap-1.5">
            {p.watched && (
              <span className="inline-flex items-center gap-1 rounded-full bg-ls-accent text-ls-ink px-2 h-7 text-xs font-bold">
                <CheckCheck size={14} /> Watched
              </span>
            )}
            <span className="rounded-full bg-black/60 backdrop-blur px-2.5 h-7 inline-flex items-center text-xs font-semibold tabular-nums">
              {mins}:{secs}
            </span>
          </span>
        </div>
        {/* bottom controls */}
        <div className="absolute bottom-3 inset-x-2.5 z-20 flex items-center justify-between">
          <button
            type="button"
            onClick={p.onToggleMute}
            className="h-8 px-3 rounded-full bg-black/60 backdrop-blur inline-flex items-center gap-1.5 text-xs font-semibold cursor-pointer"
            aria-label={p.muted ? 'Turn sound on' : 'Turn sound off'}
          >
            {p.muted ? <VolumeX size={14} /> : <Volume2 size={14} />}
            {p.muted ? 'Sound off' : 'Sound on'}
          </button>
          <button
            type="button"
            onClick={p.onOpenReel}
            className="h-8 w-8 rounded-full bg-black/60 backdrop-blur inline-flex items-center justify-center cursor-pointer"
            aria-label="Watch full screen"
          >
            <Maximize2 size={15} />
          </button>
        </div>
        <div className="absolute inset-x-0 bottom-0 z-20 h-[3px] bg-white/10">
          <div className="h-full bg-ls-accent" style={{ width: `${progress * 100}%` }} />
        </div>
      </div>

      {/* lesson text */}
      <div className="px-3.5 pt-3">
        <h3 className="font-display text-[18px] font-bold leading-snug tracking-[-0.01em]">{clip.title}</h3>
        {extra && (
          <p className={`mt-1 text-sm text-ls-muted leading-snug ${expanded ? '' : 'line-clamp-1'}`}>
            {extra}
          </p>
        )}
        {expanded && clip.keyTakeaways.length > 0 && (
          <ul className="mt-2 space-y-1">
            {clip.keyTakeaways.map((t) => (
              <li key={t} className="flex gap-2 text-sm">
                <span className="mt-[7px] h-1.5 w-1.5 rounded-full bg-ls-accent shrink-0" />
                {t}
              </li>
            ))}
          </ul>
        )}
        {(extra || clip.keyTakeaways.length > 0) && (
          <button type="button" onClick={() => setExpanded((x) => !x)} className="mt-1 text-[13px] font-semibold text-ls-muted hover:text-ls-text cursor-pointer">
            {expanded ? 'Show less' : 'Key takeaways'}
          </button>
        )}
      </div>

      {p.hasQuiz && (
        <button
          type="button"
          onClick={p.onOpenReel}
          className="mx-3.5 mt-3 w-[calc(100%-28px)] flex items-center gap-2.5 rounded-xl border border-dashed border-ls-accent/50 px-3 py-2.5 text-left hover:bg-ls-accent/5 cursor-pointer"
        >
          <Target size={18} className="text-ls-accent shrink-0" />
          <span className="flex-1 text-[13px]">
            <span className="font-semibold">Quick check after this lesson</span>
            <span className="text-ls-muted"> · one question</span>
          </span>
          <span className="text-xs font-bold text-ls-accent">+15 XP</span>
        </button>
      )}

      {/* reactions */}
      <div className="flex items-center gap-1.5 px-2.5 py-3">
        <Pill on={p.liked} tone="spark" onClick={p.onLike} label={p.liked ? 'Clicked for you' : 'This clicked'}>
          <Lightbulb size={17} className={p.liked ? 'fill-ls-spark/30' : ''} />
          <span>Clicked</span>
        </Pill>
        <Pill onClick={p.onComments} label="Discuss">
          <MessagesSquare size={17} />
          <span className="tabular-nums">{p.commentCount > 0 ? p.commentCount : 'Discuss'}</span>
        </Pill>
        <Pill on={p.reshared} tone="violet" onClick={p.onReshare} label={p.reshared ? 'Undo boost' : 'Boost to your profile'}>
          <Rocket size={17} />
        </Pill>
        <Pill onClick={p.onShare} label="Share">
          <Share size={17} />
        </Pill>
        <span className="flex-1" />
        <Pill on={p.saved} tone="accent" onClick={p.onSave} label={p.saved ? 'Remove from notebook' : 'Save to notebook'}>
          <BookMarked size={17} />
        </Pill>
      </div>
    </article>
  );
}

function Pill({
  on = false,
  tone = 'accent',
  onClick,
  label,
  children,
}: {
  on?: boolean;
  tone?: 'accent' | 'spark' | 'violet';
  onClick: () => void;
  label: string;
  children: React.ReactNode;
}) {
  const onCls =
    tone === 'spark'
      ? 'bg-ls-spark/15 text-ls-spark'
      : tone === 'violet'
        ? 'bg-ls-violet/20 text-ls-violet'
        : 'bg-ls-accent/15 text-ls-accent';
  return (
    <button
      type="button"
      onClick={onClick}
      aria-label={label}
      aria-pressed={on}
      title={label}
      className={`h-9 px-3 rounded-full inline-flex items-center gap-1.5 text-[13px] font-semibold transition-colors cursor-pointer active:scale-95 ${
        on ? onCls : 'bg-ls-raised text-ls-text hover:bg-[#262a35]'
      }`}
    >
      {children}
    </button>
  );
}
