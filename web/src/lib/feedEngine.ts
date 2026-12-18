import { affinity, currentWeights, knownTags, seedProfile, type InterestProfile } from '@/lib/interests';
import {
  Clip,
  DailySet,
  DailySetItem,
  FeedMode,
  Quiz,
  QuizAttempt,
  TopicLevel,
  UserTopic,
} from '@/types/learnscroll';

export function getTodayDateString(): string {
  const now = new Date();
  const year = now.getFullYear();
  const month = String(now.getMonth() + 1).padStart(2, '0');
  const day = String(now.getDate()).padStart(2, '0');
  return `${year}-${month}-${day}`;
}

export function getWeekStartString(dateStr: string): string {
  const d = new Date(`${dateStr}T00:00:00`);
  const dayOfWeek = d.getDay(); // 0=Sun
  const diff = d.getDate() - dayOfWeek;
  const start = new Date(d.setDate(diff));
  return start.toISOString().slice(0, 10);
}

export function daysBetween(dateA: string, dateB: string): number {
  const a = new Date(`${dateA}T00:00:00`).getTime();
  const b = new Date(`${dateB}T00:00:00`).getTime();
  return Math.round((b - a) / (1000 * 60 * 60 * 24));
}

function nextHigherLevel(level: TopicLevel): TopicLevel {
  if (level === 'beginner') return 'intermediate';
  return 'advanced';
}

export interface GenerateSetParams {
  date: string;
  goalCount: number;
  userTopics: UserTopic[];
  allClips: Clip[];
  allQuizzes: Quiz[];
  watchedClipIds: string[];
  quizAttempts: QuizAttempt[];
  savedClipIds?: string[];
  feedMode?: FeedMode;
  excludeClipIds?: string[];
  /** the learner's interest profile (lib/interests.ts); seeded from userTopics when missing */
  interests?: InterestProfile;
}

export function generateDailySet(params: GenerateSetParams): DailySet {
  const {
    date,
    goalCount,
    userTopics,
    allClips,
    allQuizzes,
    watchedClipIds,
    quizAttempts,
    savedClipIds = [],
    feedMode = 'for_you',
    excludeClipIds = [],
    interests,
  } = params;

  const profile = interests ?? seedProfile(userTopics.map((t) => t.topicId));
  const hiddenSet = new Set(profile.hidden);
  // "Not interested" lessons never come back
  const approvedClips = allClips.filter((c) => c.status === 'approved' && !hiddenSet.has(c.id));
  const tagWeights = currentWeights(profile);
  const watchedSet = new Set([...watchedClipIds, ...excludeClipIds]);
  const excludeSet = new Set(excludeClipIds);
  const savedSet = new Set(savedClipIds);
  const quizByClipId = new Map(allQuizzes.map((q) => [q.clipId, q]));
  const clipById = new Map(approvedClips.map((c) => [c.id, c]));

  const selectedTopicIds = new Set(userTopics.map((ut) => ut.topicId));
  const levelByTopic = new Map(userTopics.map((ut) => [ut.topicId, ut.level]));

  // 1. Engagement affinity & quiz accuracy per topic
  const nowMs = Date.now();
  const sevenDaysAgo = nowMs - 7 * 24 * 60 * 60 * 1000;
  const seventyTwoHoursMs = 72 * 60 * 60 * 1000;

  const topicEngagement = new Map<string, number>();
  const topicAccuracy = new Map<string, { correct: number; total: number }>();

  for (const ut of userTopics) {
    topicEngagement.set(ut.topicId, 1); // base weight
    topicAccuracy.set(ut.topicId, { correct: 0, total: 0 });
  }

  for (const attempt of quizAttempts) {
    if (new Date(attempt.answeredAt).getTime() >= sevenDaysAgo) {
      topicEngagement.set(
        attempt.topicId,
        (topicEngagement.get(attempt.topicId) ?? 0) + 2
      );
    }
    if (attempt.isCorrect !== null) {
      const prev = topicAccuracy.get(attempt.topicId) ?? { correct: 0, total: 0 };
      prev.total += 1;
      if (attempt.isCorrect) prev.correct += 1;
      topicAccuracy.set(attempt.topicId, prev);
    }
  }

  // Boost topics with saved clips
  for (const clipId of savedSet) {
    const clip = clipById.get(clipId);
    if (clip) {
      topicEngagement.set(
        clip.topicId,
        (topicEngagement.get(clip.topicId) ?? 0) + 3
      );
    }
  }

  // Boost topics with recently watched clips (capped per topic to prevent runaway)
  const watchedTopicCounts = new Map<string, number>();
  for (const clipId of watchedClipIds.slice(-30)) {
    const clip = clipById.get(clipId);
    if (clip) {
      const count = watchedTopicCounts.get(clip.topicId) ?? 0;
      if (count < 5) {
        watchedTopicCounts.set(clip.topicId, count + 1);
        topicEngagement.set(
          clip.topicId,
          (topicEngagement.get(clip.topicId) ?? 0) + 1
        );
      }
    }
  }

  // 2. Multi-signal scorer
  const freshnessBoost = (clip: Clip, mode: FeedMode): number => {
    const createdMs = new Date(clip.createdAt).getTime();
    const ageMs = Math.max(0, nowMs - createdMs);
    if (ageMs <= seventyTwoHoursMs) {
      const recencyRatio = 1 - ageMs / seventyTwoHoursMs; // 1.0 (brand new) -> 0.0 (72h old)
      return mode === 'fresh' ? 60 + recencyRatio * 40 : 12 + recencyRatio * 18;
    }
    // Gentle recency tie-breaker for older clips (newer still edges out older)
    const daysOld = ageMs / (24 * 60 * 60 * 1000);
    const decay = Math.max(0, 10 - daysOld * 0.5);
    return mode === 'fresh' ? decay * 2 : decay * 0.5;
  };

  const scoreClip = (clip: Clip, mode: FeedMode): number => {
    const engagement = topicEngagement.get(clip.topicId) ?? 1;
    const engagementScore = mode === 'fresh' ? engagement * 3 : engagement * 10;
    const freshScore = freshnessBoost(clip, mode);
    const deterministicJitter = (clip.id.charCodeAt(clip.id.length - 1) % 5) * 0.25;
    // how well the lesson's concept tags match what this learner saves, finishes and rewatches (-1..1)
    const interest = affinity(tagWeights, knownTags(clip.id, clip)) * (mode === 'fresh' ? 20 : 30);
    return engagementScore + freshScore + interest + deterministicJitter;
  };

  const picked: Clip[] = [];
  const pickedIds = new Set<string>();

  if (feedMode === 'fresh') {
    // FRESH MODE: Prioritizes newest unseen clips across user's topics (any level)
    // + ~30% discovery from trending/newest clips in non-selected topics
    const discoveryQuota = Math.max(1, Math.round(goalCount * 0.3));
    const userTopicQuota = goalCount - discoveryQuota;

    const freshUserPool = approvedClips
      .filter((c) => !watchedSet.has(c.id) && selectedTopicIds.has(c.topicId))
      .sort((a, b) => scoreClip(b, 'fresh') - scoreClip(a, 'fresh'));

    const freshDiscoveryPool = approvedClips
      .filter((c) => !watchedSet.has(c.id) && !selectedTopicIds.has(c.topicId))
      .sort((a, b) => scoreClip(b, 'fresh') - scoreClip(a, 'fresh'));

    for (const clip of freshUserPool) {
      if (picked.length >= userTopicQuota) break;
      if (!pickedIds.has(clip.id)) {
        picked.push(clip);
        pickedIds.add(clip.id);
      }
    }

    for (const clip of freshDiscoveryPool) {
      if (picked.length >= goalCount) break;
      if (!pickedIds.has(clip.id)) {
        picked.push(clip);
        pickedIds.add(clip.id);
      }
    }
  } else {
    // FOR YOU MODE: Balances topic/level match, engagement affinity, freshness, and ~20% adaptive challenge
    const primaryPool = approvedClips
      .filter((clip) => {
        if (watchedSet.has(clip.id)) return false;
        const userLevel = levelByTopic.get(clip.topicId);
        if (!userLevel) return false;
        return clip.level === userLevel;
      })
      .sort((a, b) => scoreClip(b, 'for_you') - scoreClip(a, 'for_you'));

    // Stretch / Adaptive challenge pool (~20%):
    // 1) Next higher level (intermediate/advanced) for topics where accuracy > 80%
    // 2) Adjacent discovery topics scored by freshness & engagement
    const stretchPool = approvedClips
      .filter((clip) => {
        if (watchedSet.has(clip.id)) return false;
        const userLevel = levelByTopic.get(clip.topicId);
        if (!userLevel) {
          return true; // adjacent discovery topic
        }
        const acc = topicAccuracy.get(clip.topicId);
        const accuracyRate = acc && acc.total >= 2 ? acc.correct / acc.total : 0;
        return accuracyRate > 0.8 && clip.level === nextHigherLevel(userLevel);
      })
      .sort((a, b) => {
        // Prioritize higher-level challenge in user's strong topics first, then newest discovery
        const aIsUserTopic = selectedTopicIds.has(a.topicId) ? 15 : 0;
        const bIsUserTopic = selectedTopicIds.has(b.topicId) ? 15 : 0;
        return (
          scoreClip(b, 'for_you') +
          bIsUserTopic -
          (scoreClip(a, 'for_you') + aIsUserTopic)
        );
      });

    const stretchTarget = Math.max(1, Math.floor(goalCount * 0.2));
    const primaryQuota = goalCount - stretchTarget;

    for (const clip of primaryPool) {
      if (picked.length >= primaryQuota) break;
      if (!pickedIds.has(clip.id)) {
        picked.push(clip);
        pickedIds.add(clip.id);
      }
    }

    for (const clip of stretchPool) {
      if (picked.length >= goalCount) break;
      if (!pickedIds.has(clip.id)) {
        picked.push(clip);
        pickedIds.add(clip.id);
      }
    }
  }

  // Fill remaining slots from any unwatched approved clips in chosen topics (any level)
  if (picked.length < goalCount) {
    const remainingUserTopic = approvedClips
      .filter(
        (c) =>
          !watchedSet.has(c.id) &&
          !pickedIds.has(c.id) &&
          selectedTopicIds.has(c.topicId)
      )
      .sort((a, b) => scoreClip(b, feedMode) - scoreClip(a, feedMode));

    for (const clip of remainingUserTopic) {
      if (picked.length >= goalCount) break;
      picked.push(clip);
      pickedIds.add(clip.id);
    }
  }

  // Fill from any other unwatched approved clips if pool still short
  if (picked.length < goalCount) {
    const remainingAny = approvedClips
      .filter((c) => !watchedSet.has(c.id) && !pickedIds.has(c.id))
      .sort((a, b) => scoreClip(b, feedMode) - scoreClip(a, feedMode));

    for (const clip of remainingAny) {
      if (picked.length >= goalCount) break;
      picked.push(clip);
      pickedIds.add(clip.id);
    }
  }

  // Final fallback: if user has watched all clips, allow replay of approved clips in chosen topics
  if (picked.length < goalCount) {
    for (const clip of approvedClips) {
      if (picked.length >= goalCount) break;
      if (
        !excludeSet.has(clip.id) &&
        !pickedIds.has(clip.id) &&
        selectedTopicIds.has(clip.topicId)
      ) {
        picked.push(clip);
        pickedIds.add(clip.id);
      }
    }
  }

  // Reorder so no two consecutive clips share the same sourceId
  // and no topic repeats 3 times in a row when multiple topics are present
  const ordered = diversifySequence(picked);

  // Build DailySetItems and place quiz slots roughly after every 3rd clip
  const items: DailySetItem[] = ordered.map((clip, idx) => {
    const isEveryThird = (idx + 1) % 3 === 0;
    const hasQuiz = quizByClipId.has(clip.id);
    return {
      id: `item-${date}-${clip.id}-${idx}`,
      clipId: clip.id,
      position: idx,
      completed: false,
      hasQuizSlot: isEveryThird && hasQuiz,
    };
  });

  // Ensure at least 1 quiz slot in small sets (e.g. goal 5) if any clip has a quiz
  if (items.length >= 2 && !items.some((i) => i.hasQuizSlot)) {
    const candidate = items.find((i, idx) => idx >= 1 && quizByClipId.has(i.clipId));
    if (candidate) candidate.hasQuizSlot = true;
  }

  return {
    id: `set-${date}`,
    date,
    goalCount: items.length,
    items,
  };
}

function diversifySequence(clips: Clip[]): Clip[] {
  if (clips.length <= 2) return clips;
  const remaining = [...clips];
  const result: Clip[] = [];

  while (remaining.length > 0) {
    const len = result.length;
    const prevSourceId = len > 0 ? result[len - 1].sourceId : null;
    const prevTopic1 = len > 0 ? result[len - 1].topicId : null;
    const prevTopic2 = len > 1 ? result[len - 2].topicId : null;
    const avoidTopicId = prevTopic1 && prevTopic1 === prevTopic2 ? prevTopic1 : null;

    // 1. Best candidate: different sourceId AND does not create 3-in-a-row same topic
    let nextIdx = remaining.findIndex(
      (c) => c.sourceId !== prevSourceId && c.topicId !== avoidTopicId
    );

    // 2. Fallback: at least different sourceId
    if (nextIdx < 0) {
      nextIdx = remaining.findIndex((c) => c.sourceId !== prevSourceId);
    }

    // 3. Fallback: at least avoid 3-in-a-row topic
    if (nextIdx < 0 && avoidTopicId) {
      nextIdx = remaining.findIndex((c) => c.topicId !== avoidTopicId);
    }

    if (nextIdx >= 0) {
      result.push(remaining.splice(nextIdx, 1)[0]);
    } else {
      result.push(remaining.shift()!);
    }
  }

  return result;
}
