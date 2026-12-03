'use client';

import React, { useEffect, useMemo, useRef, useState } from 'react';
import {
  Play,
  Pause,
  Volume2,
  VolumeX,
  Captions,
  RotateCcw,
  Bookmark,
  Check,
} from 'lucide-react';
import { Clip } from '@/types/learnscroll';

interface ClipPlayerProps {
  clip: Clip;
  isActive?: boolean;
  captionsEnabled: boolean;
  onToggleCaptions: () => void;
  onCompletePlay?: () => void;
  onDoubleTapSave?: () => void;
}

const THEME_GRADIENTS: Record<Clip['visualTheme'], string> = {
  code: 'from-slate-900 via-slate-900 to-blue-950',
  finance: 'from-stone-900 via-emerald-950 to-stone-900',
  comms: 'from-stone-900 via-amber-950/90 to-stone-900',
  ai: 'from-slate-950 via-violet-950 to-indigo-950',
  psych: 'from-zinc-950 via-pink-950/90 to-slate-900',
  career: 'from-slate-950 via-sky-950 to-slate-900',
  productivity: 'from-stone-950 via-orange-950/90 to-stone-900',
  design: 'from-slate-950 via-teal-950 to-emerald-950',
  business: 'from-slate-950 via-indigo-950 to-slate-900',
  health: 'from-stone-950 via-green-950 to-emerald-950',
  data: 'from-slate-950 via-cyan-950 to-slate-900',
  writing: 'from-stone-950 via-yellow-950/80 to-stone-900',
};

const THEME_RADIAL_GLOW: Record<Clip['visualTheme'], string> = {
  code: 'bg-[radial-gradient(circle_at_30%_25%,rgba(59,130,246,0.28),transparent_55%),radial-gradient(circle_at_75%_75%,rgba(16,185,129,0.2),transparent_55%)]',
  finance: 'bg-[radial-gradient(circle_at_30%_25%,rgba(16,185,129,0.3),transparent_55%),radial-gradient(circle_at_75%_75%,rgba(245,158,11,0.16),transparent_55%)]',
  comms: 'bg-[radial-gradient(circle_at_30%_25%,rgba(245,158,11,0.28),transparent_55%),radial-gradient(circle_at_75%_75%,rgba(244,63,94,0.18),transparent_55%)]',
  ai: 'bg-[radial-gradient(circle_at_30%_25%,rgba(139,92,246,0.32),transparent_55%),radial-gradient(circle_at_75%_75%,rgba(99,102,241,0.22),transparent_55%)]',
  psych: 'bg-[radial-gradient(circle_at_30%_25%,rgba(236,72,153,0.28),transparent_55%),radial-gradient(circle_at_75%_75%,rgba(168,85,247,0.2),transparent_55%)]',
  career: 'bg-[radial-gradient(circle_at_30%_25%,rgba(14,165,233,0.28),transparent_55%),radial-gradient(circle_at_75%_75%,rgba(16,185,129,0.18),transparent_55%)]',
  productivity: 'bg-[radial-gradient(circle_at_30%_25%,rgba(249,115,22,0.28),transparent_55%),radial-gradient(circle_at_75%_75%,rgba(234,179,8,0.18),transparent_55%)]',
  design: 'bg-[radial-gradient(circle_at_30%_25%,rgba(20,184,166,0.3),transparent_55%),radial-gradient(circle_at_75%_75%,rgba(16,185,129,0.22),transparent_55%)]',
  business: 'bg-[radial-gradient(circle_at_30%_25%,rgba(99,102,241,0.3),transparent_55%),radial-gradient(circle_at_75%_75%,rgba(59,130,246,0.18),transparent_55%)]',
  health: 'bg-[radial-gradient(circle_at_30%_25%,rgba(34,197,94,0.3),transparent_55%),radial-gradient(circle_at_75%_75%,rgba(16,185,129,0.22),transparent_55%)]',
  data: 'bg-[radial-gradient(circle_at_30%_25%,rgba(6,182,212,0.3),transparent_55%),radial-gradient(circle_at_75%_75%,rgba(59,130,246,0.2),transparent_55%)]',
  writing: 'bg-[radial-gradient(circle_at_30%_25%,rgba(234,179,8,0.26),transparent_55%),radial-gradient(circle_at_75%_75%,rgba(249,115,22,0.18),transparent_55%)]',
};

export function ClipPlayer({
  clip,
  isActive = true,
  captionsEnabled,
  onToggleCaptions,
  onCompletePlay,
  onDoubleTapSave,
}: ClipPlayerProps) {
  const [isPlaying, setIsPlaying] = useState(true);
  const [isMuted, setIsMuted] = useState(true);
  const [elapsedSec, setElapsedSec] = useState(0);
  const [showSaveBurst, setShowSaveBurst] = useState(false);
  const videoRef = useRef<HTMLVideoElement | null>(null);
  const completedFiredRef = useRef(false);
  const lastTapRef = useRef<number>(0);
  const singleTapTimerRef = useRef<ReturnType<typeof setTimeout> | null>(null);

  // Built-in timed lesson playback when no external videoUrl is attached
  useEffect(() => {
    if (clip.videoUrl) return;
    if (!isPlaying || !isActive) return;

    const interval = setInterval(() => {
      setElapsedSec((prev) => {
        const next = prev + 0.25;
        if (next >= clip.durationSeconds) {
          if (!completedFiredRef.current) {
            completedFiredRef.current = true;
            onCompletePlay?.();
          }
          return clip.durationSeconds;
        }
        return next;
      });
    }, 250);

    return () => clearInterval(interval);
  }, [clip.id, clip.videoUrl, clip.durationSeconds, isPlaying, isActive, onCompletePlay]);

  // Sync HTML5 video play/pause & mute
  useEffect(() => {
    const vid = videoRef.current;
    if (!vid) return;
    vid.muted = isMuted;
    if (isPlaying && isActive) {
      vid.play().catch(() => {});
    } else {
      vid.pause();
    }
  }, [isPlaying, isActive, isMuted, clip.id]);

  const activeCaption = useMemo(() => {
    return (
      clip.captions.find(
        (c) => elapsedSec >= c.startSec && elapsedSec <= c.endSec
      )?.text ?? clip.captions[clip.captions.length - 1]?.text ?? ''
    );
  }, [clip.captions, elapsedSec]);

  const activeTakeawayIdx = useMemo(() => {
    if (clip.keyTakeaways.length === 0) return 0;
    const progress = elapsedSec / Math.max(1, clip.durationSeconds);
    return Math.min(
      clip.keyTakeaways.length - 1,
      Math.floor(progress * clip.keyTakeaways.length)
    );
  }, [clip.keyTakeaways.length, clip.durationSeconds, elapsedSec]);

  const progressPct = Math.min(
    100,
    (elapsedSec / Math.max(1, clip.durationSeconds)) * 100
  );

  const handleReplay = (e: React.MouseEvent) => {
    e.stopPropagation();
    setElapsedSec(0);
    setIsPlaying(true);
    completedFiredRef.current = false;
    if (videoRef.current) {
      videoRef.current.currentTime = 0;
      videoRef.current.play().catch(() => {});
    }
  };

  const handleSurfaceClick = () => {
    const now = Date.now();
    if (now - lastTapRef.current < 280) {
      if (singleTapTimerRef.current) {
        clearTimeout(singleTapTimerRef.current);
        singleTapTimerRef.current = null;
      }
      onDoubleTapSave?.();
      setShowSaveBurst(true);
      setTimeout(() => setShowSaveBurst(false), 650);
      lastTapRef.current = 0;
    } else {
      lastTapRef.current = now;
      singleTapTimerRef.current = setTimeout(() => {
        setIsPlaying((p) => !p);
      }, 240);
    }
  };

  return (
    <div
      onClick={handleSurfaceClick}
      className={`relative w-full h-full select-none overflow-hidden bg-gradient-to-br ${
        THEME_GRADIENTS[clip.visualTheme]
      } text-white cursor-pointer`}
    >
      {clip.videoUrl ? (
        <video
          ref={videoRef}
          src={clip.videoUrl}
          className="absolute inset-0 w-full h-full object-cover"
          playsInline
          autoPlay
          loop
          muted={isMuted}
          onTimeUpdate={(e) => {
            const v = e.currentTarget;
            const t = v.currentTime;
            setElapsedSec(t);
            if (v.duration && t >= v.duration - 0.35 && !completedFiredRef.current) {
              completedFiredRef.current = true;
              onCompletePlay?.();
            }
          }}
        />
      ) : (
        /* Calm, structured visual lesson stage for built-in clips */
        <div className="absolute inset-0 flex flex-col justify-center px-5 pb-32 pt-16">
          <div
            className={`pointer-events-none absolute inset-0 ${
              THEME_RADIAL_GLOW[clip.visualTheme]
            }`}
          />
          <div className="relative rounded-3xl border border-white/15 bg-white/[0.07] backdrop-blur-xl p-6 shadow-2xl">
            <div className="flex items-center justify-between gap-2 mb-3">
              <span className="inline-flex items-center gap-1.5 rounded-full border border-white/15 bg-white/10 px-2.5 py-0.5 text-[11px] font-medium uppercase tracking-wider text-white/85">
                {clip.subtopic}
              </span>
              <span className="rounded-full bg-black/30 border border-white/10 px-2 py-0.5 text-[11px] font-mono tabular-nums text-white/75">
                {clip.durationSeconds}s
              </span>
            </div>
            <p className="text-lg sm:text-xl font-bold tracking-[-0.02em] leading-snug text-white mb-4">
              {clip.hookText}
            </p>
            <div className="space-y-2">
              {clip.keyTakeaways.map((point, idx) => {
                const isActivePoint = idx === activeTakeawayIdx;
                const isCompletedPoint =
                  progressPct >= 100 || idx < activeTakeawayIdx;
                return (
                  <div
                    key={idx}
                    className={`rounded-xl px-3.5 py-2.5 text-xs sm:text-sm transition-all duration-300 flex items-start gap-2.5 ${
                      isActivePoint
                        ? 'border-l-2 border-emerald-400 bg-emerald-500/15 text-white font-medium shadow-sm'
                        : isCompletedPoint
                        ? 'bg-white/[0.06] border-l-2 border-emerald-400/40 text-white/80'
                        : 'bg-white/[0.04] border-l-2 border-transparent text-white/60'
                    }`}
                  >
                    <span
                      className={`mt-0.5 h-4 w-4 rounded-full flex items-center justify-center shrink-0 ${
                        isCompletedPoint && !isActivePoint
                          ? 'bg-emerald-500/25 text-emerald-300'
                          : isActivePoint
                          ? 'bg-emerald-400/25 text-emerald-300'
                          : 'bg-white/10 text-white/40'
                      }`}
                    >
                      {isCompletedPoint && !isActivePoint ? (
                        <Check className="h-2.5 w-2.5" />
                      ) : (
                        <span className="text-[10px] font-mono tabular-nums">
                          {idx + 1}
                        </span>
                      )}
                    </span>
                    <span className="leading-snug">{point}</span>
                  </div>
                );
              })}
            </div>
          </div>
        </div>
      )}

      {/* Subtle dark gradient at bottom for readability */}
      <div className="pointer-events-none absolute inset-x-0 bottom-0 h-56 bg-gradient-to-t from-black/85 via-black/45 to-transparent" />

      {/* Top-right player controls */}
      <div
        className="absolute top-12 right-3 z-20 flex items-center gap-2"
        onClick={(e) => e.stopPropagation()}
      >
        <button
          type="button"
          onClick={onToggleCaptions}
          title={captionsEnabled ? 'Hide captions' : 'Show captions'}
          className={`h-8 px-2.5 rounded-full text-xs font-medium flex items-center gap-1 backdrop-blur-md transition cursor-pointer ${
            captionsEnabled
              ? 'bg-white/25 text-white'
              : 'bg-black/40 text-white/60'
          }`}
        >
          <Captions className="h-3.5 w-3.5" />
          <span>CC</span>
        </button>

        <button
          type="button"
          onClick={() => setIsMuted((m) => !m)}
          title={isMuted ? 'Unmute' : 'Mute'}
          className="h-8 w-8 rounded-full bg-black/40 backdrop-blur-md flex items-center justify-center text-white/90 hover:bg-black/60 cursor-pointer"
        >
          {isMuted ? (
            <VolumeX className="h-4 w-4" />
          ) : (
            <Volume2 className="h-4 w-4" />
          )}
        </button>

        {elapsedSec >= clip.durationSeconds && (
          <button
            type="button"
            onClick={handleReplay}
            title="Replay clip"
            className="h-8 w-8 rounded-full bg-black/40 backdrop-blur-md flex items-center justify-center text-white/90 hover:bg-black/60 cursor-pointer"
          >
            <RotateCcw className="h-4 w-4" />
          </button>
        )}
      </div>

      {/* Double-tap Save Burst (Instagram-style) */}
      {showSaveBurst && (
        <div className="pointer-events-none absolute inset-0 flex items-center justify-center z-30">
          <div className="h-20 w-20 rounded-full bg-black/55 backdrop-blur-md border border-emerald-400/60 ring-4 ring-emerald-400/25 shadow-[0_0_32px_rgba(52,211,153,0.45)] flex items-center justify-center animate-[pop-spring_0.45s_ease-out]">
            <Bookmark className="h-10 w-10 text-emerald-300" fill="currentColor" />
          </div>
        </div>
      )}

      {/* Center Play/Pause indicator when paused */}
      {!isPlaying && (
        <div className="pointer-events-none absolute inset-0 flex items-center justify-center z-10">
          <div className="h-14 w-14 rounded-full bg-black/55 backdrop-blur-md flex items-center justify-center">
            <Play className="h-6 w-6 text-white ml-0.5" />
          </div>
        </div>
      )}

      {/* Large Readable Captions (on by default) */}
      {captionsEnabled && activeCaption && (
        <div className="pointer-events-none absolute inset-x-4 bottom-36 z-10 flex justify-center">
          <div className="max-w-[92%] rounded-xl bg-black/75 px-3.5 py-2 text-center text-sm sm:text-base font-medium leading-snug text-white shadow">
            {activeCaption}
          </div>
        </div>
      )}

      {/* Swipe up hint when clip completes */}
      {progressPct >= 100 && (
        <div className="pointer-events-none absolute inset-x-0 bottom-28 z-20 flex justify-center">
          <div className="rounded-full border border-white/20 bg-black/55 backdrop-blur-md px-3.5 py-1.5 text-xs font-medium text-white shadow-lg animate-[swipe-hint-bounce_1.4s_ease-in-out_infinite]">
            Swipe up for next ↑
          </div>
        </div>
      )}

      {/* Clip timeline bar at very bottom */}
      <div className="absolute inset-x-0 bottom-0 h-1 bg-white/20 z-20">
        <div
          className="h-full bg-emerald-400 transition-all duration-200"
          style={{ width: `${progressPct}%` }}
        />
      </div>

      {/* Tiny pause state icon */}
      <div className="pointer-events-none absolute top-12 left-3 z-20 text-[11px] text-white/75 bg-black/35 px-2.5 py-0.5 rounded-full backdrop-blur-sm flex items-center gap-1.5 border border-white/10">
        {isPlaying ? <Pause className="h-3 w-3" /> : <Play className="h-3 w-3" />}
        <span className="font-mono tabular-nums">
          {Math.floor(elapsedSec)}s / {clip.durationSeconds}s
        </span>
      </div>
    </div>
  );
}
