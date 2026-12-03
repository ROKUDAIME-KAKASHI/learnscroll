'use client';

import React, { useEffect } from 'react';

interface SheetProps {
  title?: string;
  onClose: () => void;
  children: React.ReactNode;
  /** fixed height for list sheets like comments; content-sized when omitted */
  height?: string;
  footer?: React.ReactNode;
  label?: string;
}

/**
 * Bottom sheet on phones (drag handle, rounded top), centered dialog on desktop.
 * Esc and a tap on the dimmed backdrop close it.
 */
export function Sheet({ title, onClose, children, height, footer, label }: SheetProps) {
  useEffect(() => {
    const onKey = (e: KeyboardEvent) => e.key === 'Escape' && onClose();
    window.addEventListener('keydown', onKey);
    const prev = document.body.style.overflow;
    document.body.style.overflow = 'hidden';
    return () => {
      window.removeEventListener('keydown', onKey);
      document.body.style.overflow = prev;
    };
  }, [onClose]);

  return (
    <div className="fixed inset-0 z-[60] flex items-end sm:items-center justify-center" role="dialog" aria-modal="true" aria-label={label ?? title}>
      <button
        type="button"
        className="absolute inset-0 bg-black/65 animate-[fade-in_0.15s_ease-out] cursor-default"
        onClick={onClose}
        aria-label="Close"
      />
      <div
        className="relative w-full sm:max-w-[400px] max-h-[88dvh] flex flex-col rounded-t-[28px] sm:rounded-[24px] bg-ls-surface border border-ls-line text-ls-text shadow-2xl animate-[sheet-up_0.22s_cubic-bezier(0.2,0.8,0.2,1)] sm:animate-[fade-in_0.15s_ease-out] overflow-hidden"
        style={height ? { height } : undefined}
      >
        <div className="shrink-0 pt-2.5 pb-2">
          <div className="mx-auto h-1.5 w-12 rounded-full bg-ls-raised sm:hidden" />
          {title && <h2 className="mt-2.5 px-5 font-display text-lg font-bold">{title}</h2>}
        </div>
        {title && <div className="h-px bg-white/10 shrink-0" />}
        <div className="flex-1 overflow-y-auto overscroll-contain">{children}</div>
        {footer}
      </div>
    </div>
  );
}

interface MenuItem {
  label: string;
  onClick: () => void;
  tone?: 'danger' | 'default';
  icon?: React.ReactNode;
}

/** Action list sheet ("..." menus). */
export function ActionSheet({ items, onClose, title }: { items: MenuItem[]; onClose: () => void; title?: string }) {
  return (
    <Sheet onClose={onClose} title={title} label={title ?? 'Options'}>
      <div className="pb-[max(8px,env(safe-area-inset-bottom))]">
        {items.map((it, i) => (
          <button
            key={it.label}
            type="button"
            onClick={() => {
              onClose();
              it.onClick();
            }}
            className={`w-full flex items-center gap-3 px-5 py-3.5 text-left text-[15px] hover:bg-white/5 cursor-pointer ${
              i > 0 ? 'border-t border-white/10' : ''
            } ${it.tone === 'danger' ? 'text-ls-danger font-semibold' : ''}`}
          >
            {it.icon}
            {it.label}
          </button>
        ))}
      </div>
    </Sheet>
  );
}
