'use client';

import type { EngagementType } from '@/lib/requestTypes';

/**
 * Anonymous learner signals for the shared quality score: batched, de-duplicated per page session
 * (a lesson counts one view per visit however often it loops), and sent with keepalive so
 * leaving the page doesn't lose them.
 */
const queue: { clipId: string; type: EngagementType }[] = [];
const sentOnce = new Set<string>();
let timer: number | null = null;
const ONCE: EngagementType[] = ['view', 'complete'];

function flush() {
  timer = null;
  if (!queue.length) return;
  const events = queue.splice(0, queue.length);
  try {
    fetch('/api/engagement', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ events }),
      keepalive: true,
    }).catch(() => {});
  } catch {
    /* offline: these few signals are simply dropped */
  }
}

export function track(clipId: string, type: EngagementType) {
  if (typeof window === 'undefined' || !clipId) return;
  if (ONCE.includes(type)) {
    const k = `${clipId}:${type}`;
    if (sentOnce.has(k)) return;
    sentOnce.add(k);
  }
  queue.push({ clipId, type });
  if (queue.length >= 30) flush();
  else if (timer === null) timer = window.setTimeout(flush, 4000);
}

if (typeof window !== 'undefined') {
  window.addEventListener('pagehide', flush);
}
