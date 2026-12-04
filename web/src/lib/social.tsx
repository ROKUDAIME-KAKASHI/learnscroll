'use client';

import { createContext, useCallback, useContext } from 'react';

/** Client-side plumbing for comments, notifications and messages (provided by SocialProvider in the app shell). */

export interface SocialValue {
  /** unread notifications */
  unread: number;
  /** unread direct messages */
  unreadMessages: number;
  /** re-fetch the unread counts now */
  refresh: () => void;
  /** open the inbox, or straight into a conversation */
  openInbox: (withId?: string, withName?: string) => void;
  /** public comment counts per lesson */
  commentCounts: Record<string, number>;
  bumpComments: (clipId: string, delta: number) => void;
}

const NOOP: SocialValue = {
  unread: 0,
  unreadMessages: 0,
  refresh: () => {},
  openInbox: () => {},
  commentCounts: {},
  bumpComments: () => {},
};

export const SocialContext = createContext<SocialValue>(NOOP);

export const useSocial = () => useContext(SocialContext);

/** Asks the app shell to show the sign-up screen (guests can read but not write). */
export const NEED_ACCOUNT_EVENT = 'ls-need-account';
export function useNeedAccount(): () => void {
  return useCallback(() => {
    if (typeof window !== 'undefined') window.dispatchEvent(new Event(NEED_ACCOUNT_EVENT));
  }, []);
}

/** JSON request helper that never throws: returns null on any failure. */
export async function api<T>(url: string, init?: { method?: string; body?: unknown }): Promise<T | null> {
  try {
    const res = await fetch(url, {
      method: init?.method ?? (init?.body ? 'POST' : 'GET'),
      headers: init?.body ? { 'Content-Type': 'application/json' } : undefined,
      body: init?.body ? JSON.stringify(init.body) : undefined,
      cache: 'no-store',
    });
    if (!res.ok) return null;
    return (await res.json()) as T;
  } catch {
    return null;
  }
}

/** Fire-and-forget: tell the server about a like or follow so the right people get notified. */
export function syncLike(clipId: string, on: boolean) {
  void api('/api/likes', { body: { clipId, on } });
}
export function syncFollow(name: string, on: boolean) {
  void api('/api/follows', { body: { name, on } });
}
