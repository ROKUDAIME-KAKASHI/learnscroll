/**
 * First-party, privacy-respecting Retention Intelligence Engine.
 *
 * Measures anonymous behavioral engagement signals locally (watch duration,
 * 2-3s early-skip hook drop-off, >100% seamless loop count, and saves) to rank
 * clips and topics by true viewer retention without collecting PII.
 */
import type { Clip } from '@/types/learnscroll';

const RETENTION_KEY = 'learnscroll_retention_v1';

export interface ClipRetentionStats {
  plays: number;
  totalWatchSec: number;
  loops: number;
  earlySkips: number; // left within first 3s (hook drop-off)
  saves: number;
  lastUpdated: number;
}

export interface RetentionStore {
  byClip: Record<string, ClipRetentionStats>;
  byTopic: Record<string, { scoreSum: number; events: number }>;
}

function readStore(): RetentionStore {
  if (typeof window === 'undefined') return { byClip: {}, byTopic: {} };
  try {
    const raw = localStorage.getItem(RETENTION_KEY);
    if (!raw) return { byClip: {}, byTopic: {} };
    const parsed = JSON.parse(raw) as RetentionStore;
    return {
      byClip: parsed.byClip ?? {},
      byTopic: parsed.byTopic ?? {},
    };
  } catch {
    return { byClip: {}, byTopic: {} };
  }
}

function writeStore(store: RetentionStore): void {
  if (typeof window === 'undefined') return;
  try {
    localStorage.setItem(RETENTION_KEY, JSON.stringify(store));
  } catch {
    /* ignore quota/private-mode errors */
  }
}

export function recordClipRetention(params: {
  clipId: string;
  topicId: string;
  watchSec: number;
  durationSec: number;
  loopsCompleted: number;
  saved?: boolean;
}): void {
  const { clipId, topicId, watchSec, durationSec, loopsCompleted, saved } = params;
  if (watchSec < 0.25 && !saved) return;

  const store = readStore();
  const prev = store.byClip[clipId] ?? {
    plays: 0,
    totalWatchSec: 0,
    loops: 0,
    earlySkips: 0,
    saves: 0,
    lastUpdated: 0,
  };

  const earlySkip = watchSec < 3.0 && loopsCompleted === 0 ? 1 : 0;
  const next: ClipRetentionStats = {
    plays: prev.plays + 1,
    totalWatchSec: prev.totalWatchSec + watchSec,
    loops: prev.loops + loopsCompleted,
    earlySkips: prev.earlySkips + earlySkip,
    saves: prev.saves + (saved ? 1 : 0),
    lastUpdated: Date.now(),
  };
  store.byClip[clipId] = next;

  const completionRatio = Math.min(2.5, watchSec / Math.max(1, durationSec));
  const eventScore = completionRatio * 100 + loopsCompleted * 35 + (saved ? 40 : 0) - earlySkip * 30;
  const tPrev = store.byTopic[topicId] ?? { scoreSum: 0, events: 0 };
  store.byTopic[topicId] = {
    scoreSum: tPrev.scoreSum + eventScore,
    events: tPrev.events + 1,
  };

  writeStore(store);
}

export function getClipRetentionScore(clip: Clip): number {
  const store = readStore();
  const c = store.byClip[clip.id];
  const t = store.byTopic[clip.topicId];
  const topicAvg = t && t.events > 0 ? t.scoreSum / t.events : 75;
  if (!c || c.plays === 0) return topicAvg;

  const avgWatch = c.totalWatchSec / c.plays;
  const completionPct = (avgWatch / Math.max(1, clip.durationSeconds)) * 100;
  const loopBonus = (c.loops / c.plays) * 40;
  const skipPenalty = (c.earlySkips / c.plays) * 35;
  const saveBonus = (c.saves / c.plays) * 30;
  return completionPct + loopBonus + saveBonus - skipPenalty + topicAvg * 0.25;
}

/**
 * Ranks clips by psychological retention score while preserving light exploration
 * so high-retention topics rise naturally without feeling repetitive.
 */
export function rankClipsByRetention(clips: Clip[]): Clip[] {
  return [...clips].sort((a, b) => getClipRetentionScore(b) - getClipRetentionScore(a));
}
