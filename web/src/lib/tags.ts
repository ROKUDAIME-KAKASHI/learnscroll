import CLIP_TAGS from '@/data/clip-tags.json';
import type { Clip } from '@/types/learnscroll';

/**
 * Concept tags for every lesson. They decide what counts as "related" when the feed learns
 * what someone likes.
 *
 * Where they come from, in order:
 *  1. src/data/clip-tags.json: written from each video's script (edit it freely; lowercase kebab-case)
 *  2. tags the studio sent with a newly published video (Clip.tags)
 *  3. a fallback from the lesson's topic and subtopic, so nothing is ever untagged
 */
const FILE_TAGS: Record<string, string[]> = CLIP_TAGS;

/** Broad field tag for each topic, matching the words used in clip-tags.json. */
export const TOPIC_TAG: Record<string, string> = {
  'topic-ai': 'artificial-intelligence',
  'topic-art': 'art-history',
  'topic-business': 'business',
  'topic-career': 'career',
  'topic-cars': 'cars',
  'topic-coding': 'programming',
  'topic-comms': 'communication',
  'topic-data': 'data',
  'topic-design': 'design',
  'topic-finance': 'personal-finance',
  'topic-health': 'health',
  'topic-history': 'history',
  'topic-math': 'math',
  'topic-productivity': 'productivity',
  'topic-psych': 'psychology',
  'topic-space': 'space',
  'topic-tech': 'technology',
  'topic-writing': 'writing',
};

export function slugTag(text: string): string {
  return text
    .toLowerCase()
    .replace(/&/g, ' and ')
    .replace(/[^a-z0-9]+/g, '-')
    .replace(/^-+|-+$/g, '');
}

/** The lesson's concept tags (never empty for a lesson with a topic). */
export function tagsFor(clip: Pick<Clip, 'id' | 'topicId' | 'subtopic' | 'tags'>): string[] {
  const fromFile = FILE_TAGS[clip.id];
  if (fromFile?.length) return fromFile;
  if (clip.tags?.length) return clip.tags;
  const out: string[] = [];
  const broad = TOPIC_TAG[clip.topicId];
  if (broad) out.push(broad);
  const sub = slugTag(clip.subtopic ?? '');
  // "Community" / "Collaboration" are placeholders for student videos, not concepts
  if (sub && sub !== 'community' && sub !== 'collaboration' && !out.includes(sub)) out.push(sub);
  return out;
}

/** "plate-tectonics" -> "Plate tectonics" */
export function tagLabel(tag: string): string {
  const words = tag.split('-').join(' ');
  return words.charAt(0).toUpperCase() + words.slice(1);
}

/** How many tags two lessons share (0 when unrelated). */
export function sharedTagCount(a: string[], b: string[]): number {
  const set = new Set(a);
  return b.reduce((n, t) => n + (set.has(t) ? 1 : 0), 0);
}
