'use client';

import React from 'react';
import { Clapperboard } from 'lucide-react';

export const btnBase = 'h-8 px-3 rounded-lg text-[13px] font-semibold cursor-pointer inline-flex items-center justify-center gap-1.5 disabled:opacity-40';
export const btnGhost = `${btnBase} bg-ls-raised hover:bg-[#262a35]`;
export const btnPrimary = `${btnBase} bg-ls-accent text-ls-ink hover:bg-ls-accent-hover`;
export const btnDanger = `${btnBase} bg-ls-raised text-ls-danger hover:bg-[#262a35]`;

export function Card({ className = '', children }: { className?: string; children: React.ReactNode }) {
  return <div className={`rounded-[18px] border border-ls-line bg-ls-surface p-4 ${className}`}>{children}</div>;
}

export function Empty({ text }: { text: string }) {
  return <p className="py-14 text-center text-sm text-ls-muted">{text}</p>;
}

export function Thumb({ src, size = 'md' }: { src?: string | null; size?: 'sm' | 'md' }) {
  const cls = size === 'sm' ? 'h-12 w-9' : 'h-16 w-12';
  return (
    <span className={`${cls} rounded-md overflow-hidden bg-ls-raised shrink-0 flex items-center justify-center`}>
      {src ? (
        // eslint-disable-next-line @next/next/no-img-element
        <img src={src} alt="" loading="lazy" className="h-full w-full object-cover" />
      ) : (
        <Clapperboard size={16} className="text-ls-faint" />
      )}
    </span>
  );
}

export function Chip({ active, onClick, children }: { active: boolean; onClick: () => void; children: React.ReactNode }) {
  return (
    <button
      type="button"
      onClick={onClick}
      aria-pressed={active}
      className={`shrink-0 h-8 px-3.5 rounded-full text-sm font-semibold cursor-pointer ${active ? 'bg-ls-text text-ls-ink' : 'bg-ls-raised hover:bg-[#262a35]'}`}
    >
      {children}
    </button>
  );
}

export function SearchBox({ value, onChange, placeholder }: { value: string; onChange: (v: string) => void; placeholder: string }) {
  return (
    <input
      type="search"
      value={value}
      onChange={(e) => onChange(e.target.value)}
      placeholder={placeholder}
      aria-label={placeholder}
      className="w-full h-10 rounded-xl bg-ls-surface border border-ls-line px-3 text-sm text-ls-text placeholder:text-ls-faint outline-none focus:border-ls-faint"
    />
  );
}

export function Badge({ n, tone = 'danger' }: { n: number; tone?: 'danger' | 'spark' }) {
  if (!n) return null;
  return (
    <span
      className={`min-w-5 h-5 px-1.5 rounded-full text-[11px] font-bold inline-flex items-center justify-center tabular-nums ${
        tone === 'spark' ? 'bg-ls-spark text-ls-ink' : 'bg-ls-danger text-white'
      }`}
    >
      {n}
    </span>
  );
}

export function when(iso?: string): string {
  if (!iso) return '';
  const d = new Date(iso);
  return Number.isNaN(d.getTime()) ? '' : d.toLocaleString(undefined, { month: 'short', day: 'numeric', hour: 'numeric', minute: '2-digit' });
}

export function duration(a?: string, b?: string): string {
  if (!a || !b) return '';
  const s = (new Date(b).getTime() - new Date(a).getTime()) / 1000;
  if (!Number.isFinite(s) || s < 1) return '';
  const m = Math.round(s / 60);
  return m < 1 ? `${Math.round(s)}s` : m < 60 ? `${m} min` : `${Math.floor(m / 60)} h ${m % 60} min`;
}
