'use client';

import { useCallback, useEffect, useRef, useState } from 'react';
import type { PublicRequest, RequestStatus, StudioInfo, TimingStats, TokenStats } from '@/lib/requestTypes';

export const TOKEN_KEY = 'learnscroll_admin_token';

export interface AdminLesson {
  id: string;
  poster: string | null;
  views: number;
  complete: number;
  score: number;
  saves: number;
  boosts: number;
  comments: number;
  quizRight: number;
  quizWrong: number;
  hidden: boolean;
}

export interface AdminPerson {
  key: string;
  name: string;
  requests: number;
  published: number;
  collabsStarted: number;
  collabsJoined: number;
  contributions: number;
  collabVideos: number;
}

export interface AdminReport {
  id: string;
  clipId: string;
  reason: string;
  notes?: string;
  at: string;
  resolvedAt?: string;
  resolution?: 'dismissed' | 'hidden';
}

export interface Overview {
  studio: StudioInfo;
  counts: Record<RequestStatus, number>;
  lessons: AdminLesson[];
  people: AdminPerson[];
  reports: AdminReport[];
  timingStats?: TimingStats;
  tokenStats?: TokenStats;
}

export function readToken(): string {
  try {
    return window.localStorage.getItem(TOKEN_KEY) ?? '';
  } catch {
    return '';
  }
}

export function saveToken(token: string) {
  try {
    if (token) window.localStorage.setItem(TOKEN_KEY, token);
    else window.localStorage.removeItem(TOKEN_KEY);
  } catch {
    /* stays in memory for this visit */
  }
}

export type AdminGate = 'checking' | 'locked' | 'ready';

/** Loads overview + requests for the admin page, refreshes every 15 s, and sends the admin key when there is one. */
export function useAdminData() {
  const [token, setToken] = useState(() => (typeof window === 'undefined' ? '' : readToken()));
  const tokenRef = useRef('');
  const [gate, setGate] = useState<AdminGate>('checking');
  const [overview, setOverview] = useState<Overview | null>(null);
  const [requests, setRequests] = useState<PublicRequest[]>([]);
  const [loading, setLoading] = useState(false);

  const call = useCallback(async (url: string, body?: unknown): Promise<Response> => {
    const t = tokenRef.current;
    return fetch(url, {
      method: body === undefined ? 'GET' : 'POST',
      headers: { 'Content-Type': 'application/json', ...(t ? { Authorization: `Bearer ${t}` } : {}) },
      body: body === undefined ? undefined : JSON.stringify(body),
      cache: 'no-store',
    });
  }, []);

  const reload = useCallback(async () => {
    setLoading(true);
    try {
      const [o, r] = await Promise.all([call('/api/admin/overview'), call('/api/admin/requests')]);
      if (o.status === 401 || r.status === 401) {
        setGate('locked');
        return;
      }
      if (!o.ok || !r.ok) return; // keep the last good data on a hiccup
      setOverview((await o.json()) as Overview);
      setRequests(((await r.json()) as { requests?: PublicRequest[] }).requests ?? []);
      setGate('ready');
    } catch {
      /* offline: try again on the next tick */
    } finally {
      setLoading(false);
    }
  }, [call]);

  useEffect(() => {
    tokenRef.current = readToken();
    const first = window.setTimeout(reload, 0);
    const t = window.setInterval(reload, 15000);
    return () => {
      window.clearTimeout(first);
      window.clearInterval(t);
    };
  }, [reload]);

  const unlock = useCallback(
    (value: string) => {
      tokenRef.current = value;
      setToken(value);
      saveToken(value);
      setGate('checking');
      return reload();
    },
    [reload],
  );

  return { token, gate, overview, requests, loading, call, reload, unlock };
}
