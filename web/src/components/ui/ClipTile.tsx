import React from 'react';
import { Award, CheckCheck, MessagesSquare, Rocket, Users } from 'lucide-react';
import type { Clip } from '@/types/learnscroll';

interface ClipTileProps {
  clip: Clip;
  poster?: string;
  onOpen: () => void;
  /** grid cell shape */
  shape?: 'portrait' | 'square' | 'tall';
  badge?: 'reel' | 'reshare';
  commentCount?: number;
  watched?: boolean;
  accent?: string;
  /** in the top tier by shared quality score */
  topRated?: boolean;
  className?: string;
}

/** Lesson tile: rounded poster card with its title, topic dot, length and progress badges. */
export function ClipTile({
  clip,
  poster,
  onOpen,
  shape = 'portrait',
  badge = 'reel',
  commentCount = 0,
  watched = false,
  accent,
  topRated = false,
  className = '',
}: ClipTileProps) {
  const aspect = shape === 'square' ? 'aspect-square' : shape === 'tall' ? 'h-full min-h-[240px]' : 'aspect-[3/4]';
  const m = Math.floor(clip.durationSeconds / 60);
  const s = String(clip.durationSeconds % 60).padStart(2, '0');
  return (
    <button
      type="button"
      onClick={onOpen}
      className={`group relative block w-full overflow-hidden rounded-2xl bg-ls-raised cursor-pointer text-left ${aspect} ${className}`}
      aria-label={clip.title}
    >
      {poster ? (
        // eslint-disable-next-line @next/next/no-img-element
        <img
          src={poster}
          alt=""
          loading="lazy"
          decoding="async"
          className="absolute inset-0 h-full w-full object-cover transition-transform duration-500 group-hover:scale-[1.04]"
        />
      ) : (
        <video src={clip.videoUrl} muted playsInline preload="metadata" className="absolute inset-0 h-full w-full object-cover" />
      )}
      <span className="absolute inset-0 bg-gradient-to-t from-ls-bg/95 via-ls-bg/20 to-transparent" />

      <span className="absolute top-2 left-2 right-2 flex items-center justify-between gap-1">
        {watched ? (
          <span className="inline-flex items-center gap-1 h-6 px-2 rounded-full bg-ls-accent text-ls-ink text-[11px] font-bold">
            <CheckCheck size={12} /> Watched
          </span>
        ) : badge === 'reshare' ? (
          <span className="inline-flex items-center gap-1 h-6 px-2 rounded-full bg-ls-violet text-ls-ink text-[11px] font-bold">
            <Rocket size={12} /> Boosted
          </span>
        ) : topRated ? (
          <span className="inline-flex items-center gap-1 h-6 px-2 rounded-full bg-ls-spark text-ls-ink text-[11px] font-bold">
            <Award size={12} /> Top rated
          </span>
        ) : (
          <span />
        )}
        <span className="h-6 px-2 rounded-full bg-black/55 backdrop-blur text-[11px] font-semibold inline-flex items-center tabular-nums">
          {m}:{s}
        </span>
      </span>

      <span className="absolute inset-x-0 bottom-0 p-2.5">
        <span className="flex items-center gap-1.5 text-[11px] text-ls-text/75">
          {accent && <span className="h-1.5 w-1.5 rounded-full" style={{ background: accent }} />}
          {(clip.coCreators ?? []).length > 0 && (
            <span className="inline-flex items-center gap-0.5 text-ls-violet font-semibold">
              <Users size={11} /> {(clip.coCreators ?? []).length + 1}
            </span>
          )}
          {commentCount > 0 && (
            <span className="inline-flex items-center gap-0.5">
              <MessagesSquare size={11} /> {commentCount}
            </span>
          )}
        </span>
        <span className="mt-0.5 block font-display text-[13px] sm:text-sm font-bold leading-tight line-clamp-2">{clip.title}</span>
      </span>
    </button>
  );
}
