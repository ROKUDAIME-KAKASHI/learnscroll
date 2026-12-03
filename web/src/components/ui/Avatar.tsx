import React from 'react';

// flat two-tone fills (no glossy gradients): background tint + readable letter color
const SWATCHES: [string, string][] = [
  ['#c6f45e', '#1b2a00'],
  ['#8f7dff', '#140c3d'],
  ['#5ee6d0', '#06312a'],
  ['#ffc23d', '#3a2600'],
  ['#ff8fa3', '#3d0712'],
  ['#7cc4ff', '#032641'],
  ['#f6a5ff', '#36093d'],
  ['#ffb48a', '#3d1703'],
];

function hash(s: string): number {
  let h = 0;
  for (let i = 0; i < s.length; i++) h = (h * 31 + s.charCodeAt(i)) | 0;
  return Math.abs(h);
}

function initials(name: string): string {
  const words = name.trim().split(/\s+/).filter((w) => /[a-z0-9]/i.test(w));
  if (words.length === 0) return 'L';
  if (words.length === 1) return words[0][0].toUpperCase();
  return (words[0][0] + words[1][0]).toUpperCase();
}

interface AvatarProps {
  name: string;
  size?: number;
  /** 'story' = gradient outline (new lessons), 'seen' = quiet outline, 'none' = bare */
  ring?: 'story' | 'seen' | 'none';
  className?: string;
}

/** Rounded-square initials avatar with a stable per-name color, optionally outlined. */
export function Avatar({ name, size = 32, ring = 'none', className = '' }: AvatarProps) {
  const [bg, fg] = SWATCHES[hash(name) % SWATCHES.length];
  const fontSize = Math.max(9, Math.round(size * 0.38));
  const face = (
    <span
      className="font-display font-bold flex items-center justify-center select-none shrink-0 rounded-[32%]"
      style={{ width: size, height: size, fontSize, background: bg, color: fg }}
      aria-hidden="true"
    >
      {initials(name)}
    </span>
  );
  if (ring === 'none') return <span className={`inline-flex shrink-0 ${className}`}>{face}</span>;
  const pad = size >= 56 ? 3 : 2;
  return (
    <span
      className={`inline-flex shrink-0 rounded-[36%] ${ring === 'story' ? 'deck-ring' : 'bg-ls-raised'} ${className}`}
      style={{ padding: pad }}
    >
      <span className="rounded-[34%] bg-ls-bg inline-flex" style={{ padding: pad }}>
        {face}
      </span>
    </span>
  );
}
