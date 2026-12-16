/** Shared (client + server) shapes for video requests, collaborations, quality stats and the studio. */

export type RequestStatus =
  | 'open' // collaboration collecting parts from people
  | 'pending_review' // waiting for the team to approve it
  | 'queued' // approved, waiting for the studio
  | 'in_production' // the studio is making it now
  | 'published'
  | 'declined';

/** What the studio is doing right now for a request that is being made, in order. */
export const STUDIO_STAGES = ['script', 'animating', 'waiting_render', 'voice', 'captions', 'rendering', 'publishing'] as const;
export type StudioStage = (typeof STUDIO_STAGES)[number];

export function isStudioStage(v: unknown): v is StudioStage {
  return typeof v === 'string' && (STUDIO_STAGES as readonly string[]).includes(v);
}

export type RequestKind = 'solo' | 'collab';

export const COLLAB_PARTS = [
  { key: 'hook', label: 'Hook', hint: 'The opening line that makes people stay.' },
  { key: 'explain', label: 'Explanation', hint: 'The core idea in plain words.' },
  { key: 'example', label: 'Real example', hint: 'Where people see this in real life.' },
  { key: 'facts', label: 'Facts and sources', hint: 'Numbers, dates, or where it comes from.' },
  { key: 'visual', label: 'Visual idea', hint: 'What the animation could show.' },
] as const;

export type CollabPart = (typeof COLLAB_PARTS)[number]['key'];

export interface Contribution {
  name: string;
  /** account id (older parts from before accounts only have a name) */
  userId?: string;
  part: CollabPart;
  text: string;
  at: string;
}

export interface VideoRequestRecord {
  id: string;
  title: string;
  topicId: string;
  author: string;
  /** account id of the person who requested or started it */
  authorId?: string;
  submittedAt: string;
  status: RequestStatus;
  kind?: RequestKind;
  note?: string;
  /** collaboration only: what the starter asked for and who added what */
  brief?: string;
  contributions?: Contribution[];
  /** timing, filled in by the studio */
  startedAt?: string;
  finishedAt?: string;
  /** current studio step while status is in_production */
  stage?: StudioStage;
  /** seconds spent in each production stage, reported by the studio worker */
  timings?: Record<string, number>;
  /** set when the video lives outside public/videos (hosted mode: blob storage) */
  videoUrl?: string;
  posterUrl?: string;
  /** concept tags the studio wrote for the finished video */
  tags?: string[];
  /** what the studio's agent used to make it (agy only) */
  tokens?: AgentTokens;
}

/** Everyone credited on a request: starter first, then contributors in order of their first part. */
export function creditsFor(r: Pick<VideoRequestRecord, 'author' | 'contributions'>): string[] {
  const names = [r.author, ...(r.contributions ?? []).map((c) => c.name)];
  const seen = new Set<string>();
  return names.filter((n) => {
    const k = n.trim().toLowerCase();
    if (!k || seen.has(k)) return false;
    seen.add(k);
    return true;
  });
}

/** Stable identity per credited person: the account id, or "name:<lowercase name>" for records from before accounts. */
export function creditKeysFor(r: Pick<VideoRequestRecord, 'author' | 'authorId' | 'contributions'>): string[] {
  const keys = [
    r.authorId ?? `name:${r.author.trim().toLowerCase()}`,
    ...(r.contributions ?? []).map((c) => c.userId ?? `name:${c.name.trim().toLowerCase()}`),
  ];
  return [...new Set(keys)];
}

/** Public view of a request (never the private brief file). */
export type PublicRequest = Omit<VideoRequestRecord, never> & { position?: number; etaSec?: number };

export interface StudioInfo {
  /** true when the studio can take work right now */
  online: boolean;
  /** 'local' = the app runs on the studio machine itself, 'remote' = hosted app + studio heartbeat */
  mode: 'local' | 'remote';
  lastSeen?: string;
  /** first busy id (older workers report only this) */
  busyWith?: string;
  /** every request the studio is making right now */
  busy?: string[];
  queueLength: number;
  /** typical seconds from "studio starts" to "published", from recent videos */
  typicalBuildSec: number;
  /** how many finished videos that estimate is based on */
  sampleSize: number;
  reviewRequired: boolean;
}

export type EngagementType =
  | 'view'
  | 'complete'
  | 'click'
  | 'unclick'
  | 'save'
  | 'unsave'
  | 'boost'
  | 'unboost'
  | 'comment'
  | 'quiz_right'
  | 'quiz_wrong';

export interface ClipCounters {
  view?: number;
  complete?: number;
  click?: number;
  save?: number;
  boost?: number;
  comment?: number;
  quiz_right?: number;
  quiz_wrong?: number;
}

/**
 * Quality score 0-100 from what learners actually do, smoothed so a lesson with three views
 * can't outrank one with three hundred. A lesson nobody has watched yet scores about 50.
 */
export function qualityFromCounters(c: ClipCounters | undefined): { score: number; views: number } {
  const views = Math.max(0, c?.view ?? 0);
  const k = 8; // pseudo-views of prior
  const rate = (n: number | undefined, prior: number) => ((n ?? 0) + prior * k) / (views + k);
  const completion = Math.min(1, rate(c?.complete, 0.55));
  const clicked = Math.min(1, rate(c?.click, 0.12));
  const kept = Math.min(1, rate((c?.save ?? 0) + (c?.boost ?? 0), 0.06));
  const talk = Math.min(1, rate(c?.comment, 0.03));
  const answered = (c?.quiz_right ?? 0) + (c?.quiz_wrong ?? 0);
  const quiz = ((c?.quiz_right ?? 0) + 0.65 * 6) / (answered + 6);
  const score =
    100 *
    (0.4 * completion +
      0.25 * Math.min(1, clicked / 0.3) +
      0.15 * quiz +
      0.12 * Math.min(1, kept / 0.15) +
      0.08 * Math.min(1, talk / 0.08));
  return { score: Math.round(Math.max(0, Math.min(100, score))), views };
}

/** Production stages the studio reports timings for (pipeline order, then extras). */
export const TIMING_KEYS = ['script', 'animating', 'waiting_render', 'voice', 'captions', 'rendering', 'publishing', 'voice_early', 'total'] as const;
export type TimingKey = (typeof TIMING_KEYS)[number];

/** Average seconds per stage over recent timed, published lessons. */
/** Agent token use for one video: fresh input, re-read (cached) input, output, and model calls. */
export interface AgentTokens {
  fresh: number;
  cached: number;
  output: number;
  calls: number;
}

export const TOKEN_KEYS = ['fresh', 'cached', 'output', 'calls'] as const;

export function sanitizeTokens(input: unknown): AgentTokens | undefined {
  if (!input || typeof input !== 'object' || Array.isArray(input)) return undefined;
  const o = input as Record<string, unknown>;
  const out = {} as AgentTokens;
  for (const k of TOKEN_KEYS) {
    const v = o[k];
    if (typeof v !== 'number' || !Number.isFinite(v) || v < 0 || v > 1e9) return undefined;
    out[k] = Math.round(v);
  }
  return out.calls > 0 ? out : undefined;
}

/** Average agent token use per video over the most recent videos that reported it. */
export interface TokenStats {
  count: number;
  avg: AgentTokens;
  /** the most recent video's use, to compare against the average */
  last?: { id: string; tokens: AgentTokens };
}

export interface TimingStats {
  /** how many lessons the averages come from */
  count: number;
  /** stage key -> average seconds (only keys that were reported) */
  avg: Partial<Record<TimingKey, number>>;
}

/** Keep only known stage keys with finite 0..7200 second values (input is untrusted). */
/** Concept tags from the studio: lowercase kebab-case words, at most 10. */
export function sanitizeTags(input: unknown): string[] | undefined {
  if (!Array.isArray(input)) return undefined;
  const out = [...new Set(input.filter((t): t is string => typeof t === 'string')
    .map((t) => t.trim().toLowerCase())
    .filter((t) => /^[a-z0-9]+(-[a-z0-9]+)*$/.test(t) && t.length <= 40))].slice(0, 10);
  return out.length ? out : undefined;
}

export function sanitizeTimings(input: unknown): Record<string, number> | undefined {
  if (!input || typeof input !== 'object' || Array.isArray(input)) return undefined;
  const out: Record<string, number> = {};
  for (const k of TIMING_KEYS) {
    const v = (input as Record<string, unknown>)[k];
    if (typeof v === 'number' && Number.isFinite(v) && v >= 0 && v <= 7200) out[k] = Math.round(v * 10) / 10;
  }
  return Object.keys(out).length ? out : undefined;
}
