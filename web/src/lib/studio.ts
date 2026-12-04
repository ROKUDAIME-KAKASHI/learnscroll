'use client';

import { useEffect, useState } from 'react';
import type { PublicRequest, RequestStatus, StudioInfo, StudioStage } from '@/lib/requestTypes';

/** Polls the studio status (online/offline, queue, typical build time) while mounted. */
export function useStudio(intervalMs = 20000): StudioInfo | null {
  const [info, setInfo] = useState<StudioInfo | null>(null);
  useEffect(() => {
    let cancelled = false;
    const load = () =>
      fetch('/api/studio')
        .then((r) => (r.ok ? r.json() : null))
        .then((d: { studio?: StudioInfo } | null) => {
          if (!cancelled && d?.studio) setInfo(d.studio);
        })
        .catch(() => {});
    load();
    const t = window.setInterval(load, intervalMs);
    return () => {
      cancelled = true;
      window.clearInterval(t);
    };
  }, [intervalMs]);
  return info;
}

/** Ticks every second while `active`, so elapsed timers stay live. */
export function useNow(active: boolean): number {
  const [now, setNow] = useState(() => Date.now());
  useEffect(() => {
    if (!active) return;
    const t = window.setInterval(() => setNow(Date.now()), 1000);
    return () => window.clearInterval(t);
  }, [active]);
  return now;
}

/** "about 5 min", "about 1 h 10 min" */
export function approx(sec: number): string {
  const m = Math.max(1, Math.round(sec / 60));
  if (m < 60) return `about ${m} min`;
  return `about ${Math.floor(m / 60)} h${m % 60 ? ` ${m % 60} min` : ''}`;
}

/** "3:07" or "1:02:45" */
export function clock(sec: number): string {
  const s = Math.max(0, Math.floor(sec));
  const h = Math.floor(s / 3600);
  const m = Math.floor((s % 3600) / 60);
  const r = String(s % 60).padStart(2, '0');
  return h ? `${h}:${String(m).padStart(2, '0')}:${r}` : `${m}:${r}`;
}

export const STATUS_LABEL: Record<RequestStatus, string> = {
  open: 'Collecting parts',
  pending_review: 'Waiting for review',
  queued: 'In line',
  in_production: 'Being made',
  published: 'Live',
  declined: 'Not accepted',
};

export const STATUS_DOT: Record<RequestStatus, string> = {
  open: 'bg-ls-violet',
  pending_review: 'bg-ls-spark',
  queued: 'bg-sky-400',
  in_production: 'bg-ls-accent animate-pulse',
  published: 'bg-ls-accent',
  declined: 'bg-ls-danger',
};

export const STAGE_LABEL: Record<StudioStage, string> = {
  script: 'Writing the script',
  animating: 'Building animations',
  waiting_render: 'Waiting for the render slot',
  voice: 'Recording the voice',
  captions: 'Timing captions',
  rendering: 'Rendering the video',
  publishing: 'Publishing',
};

/** 1-based step shown as "Step n of 6" (waiting for the render slot counts as part of the animation step). */
export const STAGE_STEP: Record<StudioStage, number> = {
  script: 1,
  animating: 2,
  waiting_render: 2,
  voice: 3,
  captions: 4,
  rendering: 5,
  publishing: 6,
};
export const STAGE_STEPS = 6;

/** One-line progress text for a request, including the live "being made" timer. */
export function statusDetail(r: PublicRequest, studio: StudioInfo | null, now: number): string {
  switch (r.status) {
    case 'open':
      return `${(r.contributions ?? []).length} part${(r.contributions ?? []).length === 1 ? '' : 's'} added so far`;
    case 'pending_review':
      return 'The team will look at it soon';
    case 'queued':
      if (studio && !studio.online) return 'Studio offline. It starts automatically when the studio is back';
      return `${r.position ? `Number ${r.position} in line. ` : ''}Ready in ${approx(r.etaSec ?? studio?.typicalBuildSec ?? 900)}`;
    case 'in_production': {
      const elapsed = r.startedAt ? (now - new Date(r.startedAt).getTime()) / 1000 : 0;
      const typical = studio?.typicalBuildSec ?? 900;
      const left = typical - elapsed;
      const timing = `${clock(elapsed)} so far. ${left > 45 ? `${approx(left)} left` : 'Almost done'}`;
      return r.stage ? `${STAGE_LABEL[r.stage]} · ${clock(elapsed)}. ${left > 45 ? `${approx(left)} left` : 'Almost done'}` : timing;
    }
    case 'published': {
      const took = r.startedAt && r.finishedAt ? (new Date(r.finishedAt).getTime() - new Date(r.startedAt).getTime()) / 1000 : 0;
      return took > 30 ? `Made in ${approx(took).replace('about ', '')}` : 'Live in Watch';
    }
    case 'declined':
      return r.note || 'Not accepted';
  }
}
