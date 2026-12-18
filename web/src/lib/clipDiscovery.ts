import { getClipRetentionScore } from '@/lib/retentionEngine';
import { noteClipTags } from '@/lib/interests';
import { tagsFor } from '@/lib/tags';
import type { Clip, Quiz, ReelComment, Source, Topic } from '@/types/learnscroll';

export interface PublishedRequestRecord {
  id: string;
  title: string;
  topicId: string;
  author: string;
  submittedAt: string;
  finishedAt?: string;
  kind?: 'solo' | 'collab';
  credits?: string[];
  /** account ids (or "name:<name>" for older records) of everyone credited */
  creditIds?: string[];
  /** concept tags the studio wrote for the video */
  tags?: string[];
}

export interface RankedClipResult {
  clip: Clip;
  topic?: Topic;
  source?: Source;
  creatorName: string;
  qualityScore: number; // 0-100
  engagementScore: number; // unbounded positive score
  combinedScore: number;
  likesCount: number;
  commentsCount: number;
  resharesCount: number;
  savedCount: number;
  matchReason?: string;
}

export function mergePlayableClips(
  stateClips: Clip[],
  publishedRequests: PublishedRequestRecord[],
  videoUrls: Record<string, string>,
): Clip[] {
  const known = new Set(stateClips.map((c) => c.id));
  const studentClips: Clip[] = publishedRequests
    .filter((r) => !known.has(r.id))
    .map((r) => ({
      id: r.id,
      sourceId: 'student-request',
      topicId: r.topicId,
      subtopic: r.kind === 'collab' ? 'Collaboration' : 'Community',
      coCreators: (r.credits ?? []).slice(1),
      tags: r.tags,
      title: r.title,
      hookText: `Created by ${r.author}`,
      level: 'beginner',
      durationSeconds: 38,
      videoUrl: videoUrls[r.id] ?? `/videos/${r.id}.mp4`,
      language: 'en',
      status: 'approved',
      createdAt: r.submittedAt,
      keyTakeaways: [],
      captions: [],
      visualTheme: 'code',
    }));

  const merged = [...studentClips, ...stateClips]
    .filter((c) => c.status === 'approved' && Boolean(videoUrls[c.id] || c.videoUrl))
    .map((c): Clip => ({
      ...c,
      videoUrl: videoUrls[c.id] ?? c.videoUrl ?? `/videos/${c.id}.mp4`,
      tags: tagsFor(c),
    }));
  noteClipTags(merged); // so the interest profile can learn from an action knowing only the lesson id
  return merged;
}

/**
 * Newest first. Published requests are dated by finishedAt (fallback submittedAt); clips with no
 * date (seed lessons) go after the dated ones, keeping their existing order.
 */
export function sortNewestFirst(clips: Clip[], published: PublishedRequestRecord[]): Clip[] {
  const when = new Map<string, number>();
  for (const r of published) {
    const t = Date.parse(r.finishedAt ?? '') || Date.parse(r.submittedAt);
    if (!Number.isNaN(t)) when.set(r.id, t);
  }
  return clips
    .map((c, i) => ({ c, i, t: when.get(c.id) }))
    .sort((a, b) => {
      if (a.t !== undefined && b.t !== undefined) return b.t - a.t || a.i - b.i;
      if (a.t !== undefined) return -1;
      if (b.t !== undefined) return 1;
      return a.i - b.i;
    })
    .map((x) => x.c);
}

export function getCreatorName(clip: Clip, source?: Source): string {
  if (clip.sourceId === 'student-request') {
    const match = clip.hookText.match(/(?:Created|Written) by\s+(.+)/i);
    if (match?.[1]) return match[1].trim();
    return 'Community Creator';
  }
  return source?.creatorName ?? 'LearnScroll Studio';
}

export function scoreClipQualityAndEngagement(params: {
  clip: Clip;
  source?: Source;
  hasQuiz: boolean;
  likedSet: Set<string>;
  resharedSet: Set<string>;
  savedSet: Set<string>;
  comments: ReelComment[];
  watchedSet: Set<string>;
}): {
  qualityScore: number;
  engagementScore: number;
  combinedScore: number;
  likesCount: number;
  commentsCount: number;
  resharesCount: number;
  savedCount: number;
} {
  const { clip, source, hasQuiz, likedSet, resharedSet, savedSet, comments, watchedSet } = params;

  // Quality (0-100): rendered video + verified source + quiz + takeaways + captions + ideal length
  let quality = 20;
  if (clip.videoUrl) quality += 25;
  if (source || clip.sourceId === 'student-request') quality += 15;
  if (hasQuiz) quality += 15;
  if (clip.keyTakeaways.length > 0) quality += 10;
  if (clip.captions.length > 0) quality += 5;
  if (clip.durationSeconds >= 20 && clip.durationSeconds <= 65) quality += 10;
  const qualityScore = Math.min(100, quality);

  // Engagement: retention intelligence + social interactions
  const retention = getClipRetentionScore(clip);
  const likesCount = likedSet.has(clip.id) ? 1 : 0;
  const commentsCount = comments.length;
  const resharesCount = resharedSet.has(clip.id) ? 1 : 0;
  const savedCount = savedSet.has(clip.id) ? 1 : 0;
  const watchedBonus = watchedSet.has(clip.id) ? 12 : 0;

  const engagementScore = Math.round(
    retention +
      likesCount * 22 +
      commentsCount * 18 +
      resharesCount * 28 +
      savedCount * 20 +
      watchedBonus,
  );

  const combinedScore = Math.round(qualityScore * 1.4 + engagementScore);

  return {
    qualityScore,
    engagementScore,
    combinedScore,
    likesCount,
    commentsCount,
    resharesCount,
    savedCount,
  };
}

export function rankAndSearchClips(params: {
  clips: Clip[];
  topics: Topic[];
  sources: Source[];
  quizzes: Quiz[];
  likedIds: string[];
  resharedIds: string[];
  savedIds: string[];
  watchedIds: string[];
  commentsByClip: Record<string, ReelComment[]>;
  query?: string;
  filterMode?: 'all' | 'people' | 'genre';
  /** shared 0-100 score from what all learners do (from /api/videos); blended into qualityScore */
  sharedQuality?: Record<string, { score: number; views: number }>;
}): RankedClipResult[] {
  const {
    clips,
    topics,
    sources,
    quizzes,
    likedIds,
    resharedIds,
    savedIds,
    watchedIds,
    commentsByClip,
    query = '',
    filterMode = 'all',
    sharedQuality = {},
  } = params;

  const topicMap = new Map(topics.map((t) => [t.id, t]));
  topicMap.set('custom', {
    id: 'custom',
    name: 'Community Requests',
    slug: 'custom',
    icon: 'Sparkles',
    description: 'Videos requested by learners',
    accentColor: '#34d399',
  });
  const sourceMap = new Map(sources.map((s) => [s.id, s]));
  const quizClipIds = new Set(quizzes.map((q) => q.clipId));
  const likedSet = new Set(likedIds);
  const resharedSet = new Set(resharedIds);
  const savedSet = new Set(savedIds);
  const watchedSet = new Set(watchedIds);

  const q = query.trim().toLowerCase();

  const results: RankedClipResult[] = [];

  for (const clip of clips) {
    const topic = topicMap.get(clip.topicId);
    const source = sourceMap.get(clip.sourceId);
    const creatorName = getCreatorName(clip, source);
    const comments = commentsByClip[clip.id] ?? [];

    let matchReason: string | undefined;
    let relevanceBoost = 0;

    if (q) {
      const personFields = [creatorName, ...(clip.coCreators ?? []), source?.title ?? '', clip.hookText].join(' ').toLowerCase();
      const genreFields = [
        topic?.name ?? '',
        topic?.slug ?? '',
        topic?.description ?? '',
        clip.subtopic,
        clip.visualTheme,
        // concept tags, as words ("plate-tectonics" matches "plate tectonics")
        ...tagsFor(clip).map((t) => t.replace(/-/g, ' ')),
      ]
        .join(' ')
        .toLowerCase();
      const contentFields = [clip.title, ...clip.keyTakeaways].join(' ').toLowerCase();

      const matchesPerson = personFields.includes(q);
      const matchesGenre = genreFields.includes(q);
      const matchesContent = contentFields.includes(q);

      if (filterMode === 'people' && !matchesPerson) continue;
      if (filterMode === 'genre' && !matchesGenre) continue;
      if (filterMode === 'all' && !matchesPerson && !matchesGenre && !matchesContent) continue;

      if (matchesPerson) {
        matchReason = `Creator · ${creatorName}`;
        relevanceBoost += 40;
      } else if (matchesGenre) {
        matchReason = `Genre · ${topic?.name ?? clip.subtopic}`;
        relevanceBoost += 35;
      } else {
        matchReason = 'Topic match';
        relevanceBoost += 20;
      }
    }

    const scores = scoreClipQualityAndEngagement({
      clip,
      source,
      hasQuiz: quizClipIds.has(clip.id),
      likedSet,
      resharedSet,
      savedSet,
      comments,
      watchedSet,
    });

    // the more people have watched it, the more the shared score counts (up to 80% after ~40 views)
    const shared = sharedQuality[clip.id];
    const weight = shared ? Math.min(0.8, 0.3 + shared.views / 80) : 0;
    const qualityScore = shared ? Math.round(scores.qualityScore * (1 - weight) + shared.score * weight) : scores.qualityScore;

    results.push({
      clip,
      topic,
      source,
      creatorName,
      ...scores,
      qualityScore,
      combinedScore: scores.combinedScore + Math.round((qualityScore - scores.qualityScore) * 1.4) + relevanceBoost,
      matchReason,
    });
  }

  return results.sort((a, b) => b.combinedScore - a.combinedScore);
}
