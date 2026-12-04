'use client';

import React, { createContext, useCallback, useContext, useEffect, useMemo, useRef, useState } from 'react';

export interface OpenProfileOptions {
  /** reel the person was opened from; Back returns to it */
  fromClipId?: string;
}

interface ProfileNavValue {
  openProfile: (name: string, opts?: OpenProfileOptions) => void;
}

const NOOP: ProfileNavValue = { openProfile: () => {} };
const ProfileNavContext = createContext<ProfileNavValue>(NOOP);

/** Provided by the app shell. Outside it, `openProfile` does nothing. */
export function ProfileNavProvider({ value, children }: { value: ProfileNavValue; children: React.ReactNode }) {
  return <ProfileNavContext.Provider value={value}>{children}</ProfileNavContext.Provider>;
}

/** `openProfile(name)`: a person's profile page (your own name opens your Me tab). */
export function useOpenProfile(): (name: string, opts?: OpenProfileOptions) => void {
  return useContext(ProfileNavContext).openProfile;
}

/** `?u=<name>` from the address bar, if any. */
export function readProfileParam(): string | null {
  if (typeof window === 'undefined') return null;
  const u = new URLSearchParams(window.location.search).get('u')?.trim();
  return u || null;
}

function setUrlParam(key: string, value: string | null, mode: 'push' | 'replace') {
  const url = new URL(window.location.href);
  if (value) url.searchParams.set(key, value);
  else url.searchParams.delete(key);
  if (mode === 'push') window.history.pushState({ lsProfile: true }, '', url.toString());
  else window.history.replaceState(window.history.state, '', url.toString());
}

interface ControllerArgs {
  ownName: string;
  ownHandle: string;
  /** show the Me tab */
  onOwn: () => void;
}

/** State + history handling for the profile page; the app shell calls this once. */
export function useProfileNavController({ ownName, ownHandle, onOwn }: ControllerArgs) {
  const own = ownName.trim().toLowerCase();
  const handle = ownHandle.trim().toLowerCase();
  const isOwn = useCallback((n: string) => {
    const k = n.trim().toLowerCase();
    return k === own || k === handle;
  }, [own, handle]);

  const [viewing, setViewing] = useState<string | null>(() => {
    const u = readProfileParam();
    return u && !isOwn(u) ? u : null;
  });
  const pushed = useRef(false);

  const clear = useCallback(() => {
    pushed.current = false;
    setViewing(null);
    if (typeof window !== 'undefined' && readProfileParam()) setUrlParam('u', null, 'replace');
  }, []);

  const openProfile = useCallback(
    (name: string, opts?: OpenProfileOptions) => {
      const n = name.trim();
      if (!n) return;
      if (isOwn(n)) {
        clear();
        onOwn();
        return;
      }
      if (typeof window !== 'undefined') {
        // remember the reel so Back lands on it again
        if (opts?.fromClipId) setUrlParam('clip', opts.fromClipId, 'replace');
        setUrlParam('u', n, 'push');
        pushed.current = true;
      }
      setViewing(n);
      if (typeof window !== 'undefined') window.scrollTo({ top: 0 });
    },
    [isOwn, clear, onOwn],
  );

  /** Back arrow: pop our history entry, or just drop `?u=` when we arrived by deep link. */
  const back = useCallback(() => {
    if (pushed.current && typeof window !== 'undefined') {
      window.history.back();
      return;
    }
    clear();
  }, [clear]);

  // phone / browser back and forward
  useEffect(() => {
    const onPop = () => {
      pushed.current = false;
      const u = readProfileParam();
      if (u && !isOwn(u)) {
        setViewing(u);
      } else {
        setViewing(null);
        if (u) onOwn();
      }
    };
    window.addEventListener('popstate', onPop);
    return () => window.removeEventListener('popstate', onPop);
  }, [isOwn, onOwn]);

  const value = useMemo<ProfileNavValue>(() => ({ openProfile }), [openProfile]);
  return { viewing, back, clear, value };
}
