import React from 'react';
import { GalleryVerticalEnd } from 'lucide-react';

/** LearnScroll wordmark: heavy "Learn", lime "Scroll". */
export function Wordmark({ className = '' }: { className?: string }) {
  return (
    <span className={`font-display font-extrabold leading-none tracking-[-0.03em] select-none ${className}`}>
      <span className="text-ls-text">Learn</span>
      <span className="text-ls-accent">Scroll</span>
    </span>
  );
}

/** App mark: a lime tile with a stack of cards (one lesson after another, and the stack ends). */
export function AppMark({ className = '', size = 28 }: { className?: string; size?: number }) {
  return (
    <span
      className={`inline-flex items-center justify-center bg-ls-accent text-ls-ink rounded-[30%] ${className}`}
      style={{ width: size, height: size }}
      aria-hidden="true"
    >
      <GalleryVerticalEnd size={Math.round(size * 0.6)} strokeWidth={2.4} />
    </span>
  );
}
