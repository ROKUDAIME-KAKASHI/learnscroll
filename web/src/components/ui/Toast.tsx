'use client';

import React, { useCallback, useRef, useState } from 'react';

/** Small bottom toast: `const { toast, show } = useToast();` then render `{toast}`. */
export function useToast() {
  const [msg, setMsg] = useState<string | null>(null);
  const timer = useRef<number | null>(null);
  const show = useCallback((text: string) => {
    if (timer.current) window.clearTimeout(timer.current);
    setMsg(text);
    timer.current = window.setTimeout(() => setMsg(null), 1800);
  }, []);
  const toast = msg ? (
    <div
      role="status"
      className="fixed left-1/2 -translate-x-1/2 bottom-[76px] md:bottom-8 z-[70] rounded-lg bg-ls-raised text-ls-text text-sm font-medium px-4 py-2.5 shadow-xl animate-[fade-in_0.15s_ease-out]"
    >
      {msg}
    </div>
  ) : null;
  return { toast, show };
}
