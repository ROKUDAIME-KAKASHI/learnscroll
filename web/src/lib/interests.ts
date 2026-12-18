import { tagsFor, TOPIC_TAG } from '@/lib/tags';
import type { Clip } from '@/types/learnscroll';

/**
 * What a learner is into, learned from what they do, as a weight per concept tag (see lib/tags.ts).
 *
 * - Every action on a lesson moves the weights of that lesson's tags: saving or resharing a lot,
 *   finishing or rewatching it a fair bit, skipping it in the first seconds a little the other way,
 *   and "Not interested" strongly the other way.
 * - Weights fade with a two-week half-life, so the feed follows what someone likes now.
 * - A new profile starts from the topics picked during onboarding.
 *
 * The feeds rank with it: 55% how well a lesson's tags match, 30% how good the lesson is (what all
 * learners do with it), 15% how new it is, and about 3 in every 10 slots go to something outside
 * the learner's usual interests, so the feed keeps discovering instead of narrowing.
 */

export type InterestSignal =
  | 'save'
  | 'unsave'
  | 'like'
  | 'unlike'
  | 'reshare'
  | 'unreshare'
  | 'comment'
  | 'complete'
  | 'rewatch'
  | 'quiz_right'
  | 'quiz_wrong'
  | 'skip'
  | 'not_interested';

export const SIGNAL_WEIGHT: Record<InterestSignal, number> = {
  save: 4,
  unsave: -4,
  like: 2,
  unlike: -2,
  reshare: 4,
  unreshare: -4,
  comment: 2,
  complete: 3,
  rewatch: 2,
  quiz_right: 2,
  quiz_wrong: 1, // still engaged with it
  skip: -2,
  not_interested: -8,
};

export interface InterestProfile {
  /** tag -> weight, as of `at` */
  w: Record<string, number>;
  /** when the weights were last updated (ms); older weights fade from here */
  at: number;
  /** lessons marked "Not interested" (never shown again in the feeds) */
  hidden: string[];
  /** bumped on every change so feeds know to re-rank */
  v: number;
}

export const HALF_LIFE_DAYS = 14;
const DAY = 24 * 60 * 60 * 1000;
const CAP = 40;
const MAX_TAGS = 300;
const MAX_HIDDEN = 500;

export function emptyProfile(now = Date.now()): InterestProfile {
  return { w: {}, at: now, hidden: [], v: 0 };
}

/** Start from the onboarding topics, so a new learner's feed isn't random. */
export function seedProfile(topicIds: string[], now = Date.now()): InterestProfile {
  const p = emptyProfile(now);
  for (const id of topicIds) {
    const tag = TOPIC_TAG[id];
    if (tag) p.w[tag] = 3;
  }
  return p;
}

function decayFactor(from: number, to: number): number {
  return Math.pow(0.5, Math.max(0, to - from) / (HALF_LIFE_DAYS * DAY));
}

/** The profile's weights faded to `now`. */
export function currentWeights(p: InterestProfile, now = Date.now()): Record<string, number> {
  const f = decayFactor(p.at, now);
  if (f >= 0.999) return p.w;
  const out: Record<string, number> = {};
  for (const [t, w] of Object.entries(p.w)) out[t] = w * f;
  return out;
}

/** Apply one action on a lesson with these tags. Returns a new profile. */
export function applySignal(p: InterestProfile, tags: string[], signal: InterestSignal, clipId?: string, now = Date.now()): InterestProfile {
  const base = SIGNAL_WEIGHT[signal];
  const w = { ...currentWeights(p, now) };
  if (tags.length && base) {
    // spread over the lesson's tags; the first (broad field) tag moves half as much as the specific ones
    const share = base / Math.sqrt(tags.length);
    tags.forEach((t, i) => {
      const next = (w[t] ?? 0) + share * (i === 0 && tags.length > 2 ? 0.5 : 1);
      w[t] = Math.max(-CAP, Math.min(CAP, next));
    });
  }
  // drop weights that have faded to nothing, and keep the profile small
  let entries = Object.entries(w).filter(([, x]) => Math.abs(x) >= 0.05);
  if (entries.length > MAX_TAGS) entries = entries.sort((a, b) => Math.abs(b[1]) - Math.abs(a[1])).slice(0, MAX_TAGS);
  let hidden = p.hidden;
  if (signal === 'not_interested' && clipId && !hidden.includes(clipId)) hidden = [clipId, ...hidden].slice(0, MAX_HIDDEN);
  return { w: Object.fromEntries(entries.map(([t, x]) => [t, Math.round(x * 1000) / 1000])), at: now, hidden, v: p.v + 1 };
}

/** Undo "Not interested" for a lesson (the tag penalty stays as a fading memory). */
export function unhide(p: InterestProfile, clipId: string): InterestProfile {
  return { ...p, hidden: p.hidden.filter((id) => id !== clipId), v: p.v + 1 };
}

/** -1 (avoid) .. 0 (unknown) .. 1 (loves it): how well a lesson's tags match the profile. */
export function affinity(weights: Record<string, number>, tags: string[]): number {
  if (!tags.length) return 0;
  let sum = 0;
  tags.forEach((t, i) => {
    sum += (weights[t] ?? 0) * (i === 0 && tags.length > 2 ? 0.5 : 1);
  });
  return Math.tanh(sum / Math.sqrt(tags.length) / 6);
}

// ------------------------------------------------------------------ tags of every lesson in the app
// The catalog registers the tags of every playable lesson (including student videos, whose tags come
// from the studio), so the store can learn from an action knowing only the lesson's id.
const TAGS_BY_CLIP = new Map<string, string[]>();

export function noteClipTags(clips: Pick<Clip, 'id' | 'topicId' | 'subtopic' | 'tags'>[]): void {
  for (const c of clips) TAGS_BY_CLIP.set(c.id, tagsFor(c));
}

export function knownTags(clipId: string, fallback?: Pick<Clip, 'id' | 'topicId' | 'subtopic' | 'tags'>): string[] {
  return TAGS_BY_CLIP.get(clipId) ?? (fallback ? tagsFor(fallback) : []);
}

// ------------------------------------------------------------------ ranking

export interface RankOptions {
  /** 0-100 quality per lesson (shared score from all learners and/or this device's retention) */
  quality?: (clip: Clip) => number;
  now?: number;
  /** share of slots for discovery outside the learner's interests (default 0.3) */
  explore?: number;
  /** randomness so consecutive cycles differ (0 = deterministic) */
  jitter?: number;
  random?: () => number;
}

export interface Scored {
  clip: Clip;
  aff: number;
  score: number;
}

function freshness(clip: Clip, now: number): number {
  const age = Math.max(0, now - new Date(clip.createdAt).getTime()) / DAY;
  return Number.isFinite(age) ? Math.exp(-age / 21) : 0; // 1 when brand new, ~0.24 after a month
}

/** Score lessons: 55% interest match, 30% quality, 15% freshness. */
export function scoreClips(clips: Clip[], profile: InterestProfile | undefined, opts: RankOptions = {}): Scored[] {
  const now = opts.now ?? Date.now();
  const weights = profile ? currentWeights(profile, now) : {};
  const rnd = opts.random ?? Math.random;
  const jitter = opts.jitter ?? 0;
  return clips.map((clip) => {
    const aff = affinity(weights, knownTags(clip.id, clip));
    const q = Math.max(0, Math.min(100, opts.quality?.(clip) ?? 50)) / 100;
    const score = 0.55 * ((aff + 1) / 2) + 0.3 * q + 0.15 * freshness(clip, now) + jitter * (rnd() - 0.5);
    return { clip, aff, score };
  });
}

/**
 * Order lessons for an Instagram-style feed: mostly what matches the learner, with about 3 in 10 slots
 * for discovery (well-rated lessons outside their interests), never the same topic three times in a
 * row, and never two lessons in a row that share their main concept. "Not interested" lessons are left out.
 */
export function mixFeed(clips: Clip[], profile: InterestProfile | undefined, opts: RankOptions = {}): Clip[] {
  const hidden = new Set(profile?.hidden ?? []);
  const scored = scoreClips(
    clips.filter((c) => !hidden.has(c.id)),
    profile,
    { jitter: 0.08, ...opts },
  );
  const learned = profile && Object.keys(profile.w).length > 0;
  // related = clearly matches; discovery = everything else, best-rated first
  const related = scored.filter((s) => learned && s.aff > 0.15).sort((a, b) => b.score - a.score);
  const discovery = scored
    .filter((s) => !(learned && s.aff > 0.15))
    .sort((a, b) => b.score - b.aff * 0.2 - (a.score - a.aff * 0.2));
  const explore = opts.explore ?? 0.3;
  const out: Scored[] = [];
  let r = 0;
  let d = 0;
  while (r < related.length || d < discovery.length) {
    // discovery slot whenever discovery is behind its share (or related ran out)
    const wantDiscovery = r >= related.length || (d < discovery.length && d < Math.round((out.length + 1) * explore));
    if (wantDiscovery && d < discovery.length) out.push(discovery[d++]);
    else out.push(related[r++]);
  }
  return spreadOut(out).map((s) => s.clip);
}

/** Reorder lightly so no topic appears 3 times running and no main tag twice running. */
function spreadOut(list: Scored[]): Scored[] {
  const out: Scored[] = [];
  const rest = [...list];
  const mainTag = (s: Scored) => knownTags(s.clip.id, s.clip)[1] ?? knownTags(s.clip.id, s.clip)[0] ?? '';
  while (rest.length) {
    const prev = out[out.length - 1];
    const prev2 = out[out.length - 2];
    const ok = (s: Scored) =>
      !(prev && prev2 && prev.clip.topicId === s.clip.topicId && prev2.clip.topicId === s.clip.topicId) &&
      !(prev && mainTag(prev) && mainTag(prev) === mainTag(s));
    const i = rest.findIndex(ok);
    out.push(rest.splice(i >= 0 && i < 6 ? i : 0, 1)[0]);
  }
  return out;
}
