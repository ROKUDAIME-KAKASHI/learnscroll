import React from 'react';

/** Number tile used on profile cards. */
export function Stat({ n, label, onClick }: { n: number | string; label: string; onClick?: () => void }) {
  return (
    <button
      type="button"
      onClick={onClick}
      disabled={!onClick}
      className="rounded-2xl bg-ls-raised px-3 py-3 text-left cursor-pointer disabled:cursor-default enabled:hover:bg-[#262a35]"
    >
      <span className="block font-display text-2xl font-extrabold tabular-nums leading-none">{n}</span>
      <span className="mt-1 block text-xs text-ls-muted">{label}</span>
    </button>
  );
}

/** Pill button used on profile cards. */
export function ProfileButton({
  onClick,
  children,
  wide = false,
  primary = false,
}: {
  onClick: () => void;
  children: React.ReactNode;
  wide?: boolean;
  primary?: boolean;
}) {
  return (
    <button
      type="button"
      onClick={onClick}
      className={`h-9 px-4 rounded-full text-sm font-semibold cursor-pointer ${
        primary ? 'bg-ls-accent text-ls-ink hover:bg-ls-accent-hover' : 'bg-ls-raised hover:bg-[#262a35]'
      } ${wide ? 'w-full' : ''}`}
    >
      {children}
    </button>
  );
}
