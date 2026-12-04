'use client';

import React, { useState } from 'react';
import Link from 'next/link';
import { KeyRound } from 'lucide-react';

export function UnlockCard({ onUnlock, hadToken }: { onUnlock: (token: string) => Promise<void>; hadToken: boolean }) {
  const [value, setValue] = useState('');
  const [busy, setBusy] = useState(false);
  return (
    <div className="min-h-dvh bg-ls-bg text-ls-text flex items-center justify-center px-4">
      <form
        onSubmit={async (e) => {
          e.preventDefault();
          setBusy(true);
          try {
            await onUnlock(value.trim());
          } finally {
            setBusy(false);
          }
        }}
        className="w-full max-w-[420px] rounded-[22px] border border-ls-line bg-ls-surface p-5 space-y-3"
      >
        <p className="font-display text-lg font-bold flex items-center gap-2">
          <KeyRound size={18} className="text-ls-accent" /> Admin access
        </p>
        <p className="text-sm text-ls-muted">Sign in with an account listed in ADMIN_EMAILS, or enter the admin key (ADMIN_TOKEN).</p>
        <input
          type="password"
          value={value}
          onChange={(e) => setValue(e.target.value)}
          autoComplete="off"
          placeholder="Admin key"
          aria-label="Admin key"
          className="w-full h-11 rounded-xl bg-ls-bg border border-ls-line px-3 text-sm outline-none focus:border-ls-accent/70"
        />
        {hadToken && <p className="text-xs text-ls-danger">That key was not accepted.</p>}
        <div className="flex items-center gap-3">
          <button type="submit" disabled={busy || !value.trim()} className="h-10 px-5 rounded-full bg-ls-accent text-ls-ink text-sm font-bold cursor-pointer disabled:opacity-40">
            Unlock
          </button>
          <Link href="/" className="text-sm text-ls-muted hover:text-ls-text">
            Back to the app
          </Link>
        </div>
      </form>
    </div>
  );
}
