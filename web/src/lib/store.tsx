'use client';

import React, { createContext, useContext, useEffect, useRef, useState, useCallback } from 'react';
import { track } from '@/lib/engagement';
import type { EngagementType } from '@/lib/requestTypes';
import { applySignal, knownTags, seedProfile, unhide, type InterestSignal, type InterestProfile } from '@/lib/interests';
import { syncFollow, syncLike } from '@/lib/social';
import {
  AppState,
  Clip,
  ClipStatus,
  DailySet,
  FeedMode,
  Quiz,
  QuizAttempt,
  ReelComment,
  Report,
  Source,
  ThemeMode,
  UserProfile,
  UserTopic,
} from '@/types/learnscroll';
import { placeAnswer } from '@/lib/quizOrder';
import { SEED_CLIPS, SEED_QUIZZES, SEED_SOURCES, SEED_TOPICS } from '@/data/seed';
import {
  daysBetween,
  generateDailySet,
  getTodayDateString,
  getWeekStartString,
} from '@/lib/feedEngine';

const STORAGE_KEY = 'learnscroll_v1_state';

/** Which learner actions also teach the interest profile, and how (see lib/interests.ts). */
const ENGAGEMENT_SIGNAL: Partial<Record<EngagementType, InterestSignal>> = {
  complete: 'complete',
  click: 'like',
  unclick: 'unlike',
  save: 'save',
  unsave: 'unsave',
  boost: 'reshare',
  unboost: 'unreshare',
  comment: 'comment',
  quiz_right: 'quiz_right',
  quiz_wrong: 'quiz_wrong',
};

// set by the provider: updates the interest profile in app state
let learnInterest: ((clipId: string, signal: InterestSignal) => void) | null = null;

/** Send the shared engagement signal and teach this learner's interest profile in one go. */
function trackAndLearn(clipId: string, type: EngagementType) {
  track(clipId, type);
  const signal = ENGAGEMENT_SIGNAL[type];
  if (signal) learnInterest?.(clipId, signal);
}

/** The learner's profile, or a fresh one seeded from their onboarding topics. */
export function profileOf(s: Pick<AppState, 'interests' | 'userTopics'>): InterestProfile {
  return s.interests ?? seedProfile(s.userTopics.map((t) => t.topicId));
}
const SYNC_AT_KEY = 'learnscroll_synced_at';

/** Saves the account's part of the state on the server and remembers when. */
async function pushState(s: AppState): Promise<void> {
  if (!s.user || s.user.guest) return;
  const res = await fetch('/api/account/state', {
    method: 'PUT',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ state: toSynced(s) }),
    keepalive: true,
  });
  if (res.ok) {
    const d = (await res.json()) as { updatedAt?: string };
    try {
      localStorage.setItem(SYNC_AT_KEY, String(d.updatedAt ? new Date(d.updatedAt).getTime() : Date.now()));
    } catch {
      /* storage blocked */
    }
  }
}

/**
 * Count `today` as an active day for the streak (finishing the daily set or answering a quiz).
 * Consecutive days grow the streak; one missed day per week is forgiven (a "freeze"); a longer gap
 * restarts it at 1. Calling it again on the same day changes nothing.
 */
function advanceStreak(streak: AppState['streak'], today: string): AppState['streak'] {
  if (streak.lastCompletedDate === today) return streak;
  const weekStart = getWeekStartString(today);
  let freezesUsed = streak.freezeWeekStart === weekStart ? streak.freezesUsedThisWeek : 0;
  let nextCount = 1;
  if (streak.lastCompletedDate) {
    const gap = daysBetween(streak.lastCompletedDate, today);
    if (gap === 1) {
      nextCount = streak.currentStreak + 1;
    } else if (gap === 2 && freezesUsed < 1) {
      freezesUsed += 1; // 1 free rest day per week
      nextCount = streak.currentStreak + 1;
    }
  }
  return {
    currentStreak: nextCount,
    longestStreak: Math.max(nextCount, streak.longestStreak),
    lastCompletedDate: today,
    freezesUsedThisWeek: freezesUsed,
    freezeWeekStart: weekStart,
  };
}

const DEFAULT_STATE: AppState = {
  user: null,
  userTopics: [],
  sources: SEED_SOURCES,
  clips: SEED_CLIPS,
  quizzes: SEED_QUIZZES,
  dailySets: {},
  watchedClipIds: [],
  quizAttempts: [],
  savedClips: [],
  likedClipIds: [],
  resharedClipIds: [],
  followingCreators: [],
  commentsByClip: {},
  reports: [],
  streak: {
    currentStreak: 0,
    longestStreak: 0,
    lastCompletedDate: null,
    freezesUsedThisWeek: 0,
    freezeWeekStart: null,
  },
  feedMode: 'for_you',
  xp: 0,
};

interface AppContextValue {
  state: AppState;
  hydrated: boolean;
  topics: typeof SEED_TOPICS;
  todaySet: DailySet | null;
  feedMode: FeedMode;
  xp: number;
  setFeedMode: (mode: FeedMode) => void;
  /** apply a real account (after sign up / sign in) and its saved progress from the server */
  signInWithAccount: (account: AccountInfo, saved: SyncedState | null) => void;
  /** local-only guest: can watch and learn, can't request or collaborate */
  signInDemo: () => void;
  signOut: () => Promise<void>;
  /** clears everything on this device (after the server account is deleted, or for a guest) */
  deleteAccount: () => void;
  /** true while signed in as a guest (no server account) */
  isGuest: boolean;
  completeOnboarding: (userTopics: UserTopic[], dailyGoal: 5 | 10 | 15) => void;
  updateSettings: (
    updates: Partial<
      Pick<
        UserProfile,
        'dailyGoal' | 'reminderTime' | 'remindersEnabled' | 'captionsEnabled' | 'theme' | 'displayName' | 'username' | 'bio'
      >
    >,
    newUserTopics?: UserTopic[]
  ) => void;
  markClipWatched: (clipId: string) => void;
  extendDailySet: (count?: number) => void;
  submitQuizAttempt: (quiz: Quiz, clipId: string, topicId: string, selectedOptionIndex: number | null) => void;
  toggleSaveClip: (clipId: string) => void;
  toggleLikeClip: (clipId: string) => void;
  toggleReshareClip: (clipId: string) => void;
  /** teach the interest profile something the feed noticed (an early skip, a rewatch) */
  recordInterest: (clipId: string, signal: InterestSignal) => void;
  /** "Not interested": hide the lesson and show less like it */
  markNotInterested: (clipId: string) => void;
  undoNotInterested: (clipId: string) => void;
  toggleFollowCreator: (creatorName: string) => void;
  addComment: (clipId: string, text: string) => void;
  toggleCommentLike: (clipId: string, commentId: string) => void;
  submitReport: (clipId: string, reason: string, notes: string) => void;
  // Admin actions
  addSource: (source: Omit<Source, 'id'>) => Source;
  addClipWithOptionalQuiz: (
    clip: Omit<Clip, 'id' | 'createdAt' | 'status'>,
    quiz?: Omit<Quiz, 'id' | 'clipId'> | null
  ) => void;
  updateClipStatus: (clipId: string, status: ClipStatus) => void;
  resolveReport: (reportId: string, resolution: 'dismissed' | 'removed') => void;
  exportUserData: () => string;
}

export interface AccountInfo {
  id: string;
  email: string;
  name: string;
  isAdmin?: boolean;
}

/** The part of the app state that belongs to an account and is saved on the server. */
export interface SyncedState {
  profile?: Partial<Pick<UserProfile, 'dailyGoal' | 'reminderTime' | 'remindersEnabled' | 'captionsEnabled' | 'theme' | 'onboarded' | 'username' | 'bio'>>;
  userTopics?: UserTopic[];
  dailySets?: AppState['dailySets'];
  watchedClipIds?: string[];
  quizAttempts?: AppState['quizAttempts'];
  savedClips?: AppState['savedClips'];
  likedClipIds?: string[];
  resharedClipIds?: string[];
  followingCreators?: string[];
  commentsByClip?: AppState['commentsByClip'];
  streak?: AppState['streak'];
  feedMode?: FeedMode;
  xp?: number;
  interests?: InterestProfile;
  finishedToday?: AppState['finishedToday'];
}

function toSynced(s: AppState): SyncedState {
  const u = s.user;
  return {
    profile: u
      ? {
          dailyGoal: u.dailyGoal,
          reminderTime: u.reminderTime,
          remindersEnabled: u.remindersEnabled,
          captionsEnabled: u.captionsEnabled,
          theme: u.theme,
          onboarded: u.onboarded,
          username: u.username,
          bio: u.bio,
        }
      : undefined,
    userTopics: s.userTopics,
    dailySets: s.dailySets,
    watchedClipIds: s.watchedClipIds,
    quizAttempts: s.quizAttempts,
    savedClips: s.savedClips,
    likedClipIds: s.likedClipIds,
    resharedClipIds: s.resharedClipIds,
    followingCreators: s.followingCreators,
    commentsByClip: s.commentsByClip,
    streak: s.streak,
    feedMode: s.feedMode,
    xp: s.xp,
    interests: s.interests,
    finishedToday: s.finishedToday,
  };
}

function accountUser(a: AccountInfo, profile?: SyncedState['profile']): UserProfile {
  return {
    id: a.id,
    email: a.email,
    displayName: a.name,
    createdAt: new Date().toISOString(),
    dailyGoal: 10,
    reminderTime: '20:30',
    remindersEnabled: false,
    captionsEnabled: true,
    theme: 'dark',
    onboarded: false,
    ...profile,
    isAdmin: Boolean(a.isAdmin),
  };
}

/** Merge saved progress into state (server copy wins for everything it has). */
function applySynced(prev: AppState, a: AccountInfo, saved: SyncedState | null): AppState {
  if (!saved) {
    // brand-new account: keep anything learned on this device so far, under the new account
    return { ...prev, user: { ...accountUser(a), ...(prev.user && !prev.user.guest ? {} : pickProfile(prev.user)), id: a.id, email: a.email, displayName: a.name, guest: false, isAdmin: Boolean(a.isAdmin) } };
  }
  const { profile, ...rest } = saved;
  const clean = Object.fromEntries(Object.entries(rest).filter(([, v]) => v !== undefined)) as Partial<AppState>;
  return { ...prev, ...clean, user: accountUser(a, profile) };
}

function pickProfile(u: UserProfile | null): Partial<UserProfile> {
  if (!u) return {};
  const { dailyGoal, reminderTime, remindersEnabled, captionsEnabled, theme, onboarded, username, bio } = u;
  return { dailyGoal, reminderTime, remindersEnabled, captionsEnabled, theme, onboarded, username, bio };
}

const AppContext = createContext<AppContextValue | null>(null);

export function AppProvider({ children }: { children: React.ReactNode }) {
  const [state, setState] = useState<AppState>(DEFAULT_STATE);
  // latest state for actions that need to know what changed (for learner signals) outside setState updaters
  const stateRef = useRef<AppState>(DEFAULT_STATE);
  // set when state was just loaded from the server, so the sync effect doesn't echo it straight back
  const skipNextSync = useRef(false);
  useEffect(() => {
    stateRef.current = state;
  }, [state]);
  const [hydrated, setHydrated] = useState(false);
  const [todayStr] = useState<string>(() =>
    typeof window === 'undefined' ? '' : getTodayDateString(),
  );

  useEffect(() => {
    try {
      const raw = localStorage.getItem(STORAGE_KEY);
      if (raw) {
        const parsed = JSON.parse(raw) as Partial<AppState>;
        const mergeById = <T extends { id: string }>(stored: T[] | undefined, seed: T[]): T[] => {
          if (!stored || stored.length === 0) return seed;
          const map = new Map(stored.map((item) => [item.id, item]));
          for (const s of seed) {
            if (!map.has(s.id)) map.set(s.id, s);
          }
          return Array.from(map.values());
        };
        const mergeClips = (stored: Clip[] | undefined, seed: Clip[]): Clip[] => {
          if (!stored || stored.length === 0) return seed;
          const seedMap = new Map(seed.map((c) => [c.id, c]));
          const map = new Map(
            stored.map((item) => {
              const fromSeed = seedMap.get(item.id);
              return [
                item.id,
                fromSeed ? { ...item, videoUrl: fromSeed.videoUrl } : item,
              ];
            })
          );
          for (const s of seed) {
            if (!map.has(s.id)) map.set(s.id, s);
          }
          return Array.from(map.values());
        };
        // users from before real accounts (local-only ids) carry on as guests, keeping their progress
        const user =
          parsed.user && !parsed.user.guest && !parsed.user.id.startsWith('u_') ? { ...parsed.user, guest: true } : parsed.user ?? null;
        setState({
          ...DEFAULT_STATE,
          ...parsed,
          user,
          feedMode: parsed.feedMode ?? 'for_you',
          xp: parsed.xp ?? 0,
          likedClipIds: parsed.likedClipIds ?? [],
          resharedClipIds: parsed.resharedClipIds ?? [],
          followingCreators: parsed.followingCreators ?? [],
          commentsByClip: parsed.commentsByClip ?? {},
          sources: mergeById(parsed.sources, SEED_SOURCES),
          clips: mergeClips(parsed.clips, SEED_CLIPS),
          // built-in quizzes always come from the code (fixes reach everyone); admin-added ones are kept
          quizzes: [...SEED_QUIZZES, ...(parsed.quizzes ?? []).filter((q) => !SEED_QUIZZES.some((s) => s.id === q.id))],
        });
      }
    } catch {
      // ignore corrupted storage and fall back to defaults
    } finally {
      setHydrated(true);
    }
  }, []);

  // Attach rendered video URLs (including per-theme subfolders) from /api/videos
  useEffect(() => {
    if (!hydrated) return;
    let cancelled = false;
    fetch('/api/videos')
      .then((r) => (r.ok ? r.json() : { urls: {} }))
      .then((data: { urls?: Record<string, string> }) => {
        const urls = data.urls ?? {};
        if (cancelled || Object.keys(urls).length === 0) return;
        setState((prev) => ({
          ...prev,
          clips: prev.clips.map((c) => (urls[c.id] ? { ...c, videoUrl: urls[c.id] } : c)),
        }));
      })
      .catch(() => {});
    return () => {
      cancelled = true;
    };
  }, [hydrated]);

  useEffect(() => {
    if (!hydrated) return;
    try {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(state));
    } catch {
      // ignore storage quota errors
    }
  }, [state, hydrated]);

  // Signed in with a real account: confirm the session on this device and pull newer progress from the server.
  useEffect(() => {
    if (!hydrated) return;
    const u = stateRef.current.user;
    if (!u || u.guest) return;
    let cancelled = false;
    fetch('/api/account')
      .then(async (r) => {
        if (cancelled) return;
        if (r.status === 401) {
          // session ended (signed out elsewhere, expired, or account deleted): back to the sign-in screen
          setState(DEFAULT_STATE);
          return;
        }
        if (!r.ok) return;
        const d = (await r.json()) as { user: AccountInfo; state: SyncedState | null; stateUpdatedAt: string | null };
        const localAt = Number(localStorage.getItem(SYNC_AT_KEY) ?? 0);
        const serverAt = d.stateUpdatedAt ? new Date(d.stateUpdatedAt).getTime() : 0;
        if (d.state && serverAt > localAt) {
          skipNextSync.current = true;
          setState((prev) => applySynced(prev, d.user, d.state));
        } else {
          setState((prev) => (prev.user ? { ...prev, user: { ...prev.user, displayName: d.user.name, isAdmin: Boolean(d.user.isAdmin) } } : prev));
        }
      })
      .catch(() => {
        /* offline: keep using this device's copy; it syncs on the next change */
      });
    return () => {
      cancelled = true;
    };
  }, [hydrated]);

  // Save progress to the account a moment after it changes.
  useEffect(() => {
    if (!hydrated || !state.user || state.user.guest) return;
    if (skipNextSync.current) {
      skipNextSync.current = false;
      return;
    }
    const t = window.setTimeout(() => {
      pushState(state).catch(() => {});
    }, 2500);
    return () => window.clearTimeout(t);
  }, [state, hydrated]);

  // Apply theme class to document root (obsidian dark by default)
  useEffect(() => {
    const theme: ThemeMode = state.user?.theme ?? 'dark';
    const root = document.documentElement;
    if (theme === 'dark') {
      root.classList.add('dark');
    } else {
      root.classList.remove('dark');
    }
  }, [state.user?.theme]);

  // Ensure today's daily set exists once user is onboarded
  useEffect(() => {
    if (!hydrated || !todayStr || !state.user?.onboarded || state.userTopics.length === 0) return;
    if (!state.dailySets[todayStr]) {
      const generated = generateDailySet({
        date: todayStr,
        goalCount: state.user.dailyGoal,
        userTopics: state.userTopics,
        interests: state.interests,
        allClips: state.clips,
        allQuizzes: state.quizzes,
        watchedClipIds: state.watchedClipIds,
        quizAttempts: state.quizAttempts,
        savedClipIds: state.savedClips.map((s) => s.clipId),
        feedMode: state.feedMode ?? 'for_you',
      });
      setState((prev) => ({
        ...prev,
        dailySets: {
          ...prev.dailySets,
          [todayStr]: generated,
        },
      }));
    }
  }, [
    hydrated,
    state.user?.onboarded,
    state.user?.dailyGoal,
    state.userTopics,
    state.dailySets,
    state.clips,
    state.quizzes,
    state.watchedClipIds,
    state.quizAttempts,
    state.savedClips,
    state.feedMode,
    state.interests,
    todayStr,
  ]);

  const signInWithAccount = useCallback((account: AccountInfo, saved: SyncedState | null) => {
    skipNextSync.current = Boolean(saved); // what we just loaded is already on the server
    setState((prev) => applySynced(prev, account, saved));
  }, []);

  const signInDemo = useCallback(() => {
    setState((prev) => ({
      ...prev,
      user: {
        id: 'user-guest',
        email: '',
        displayName: 'Guest',
        createdAt: new Date().toISOString(),
        dailyGoal: 5,
        reminderTime: '20:30',
        remindersEnabled: false,
        captionsEnabled: true,
        theme: 'dark',
        onboarded: false,
        guest: true,
      },
    }));
  }, []);

  const signOut = useCallback(async () => {
    const wasAccount = Boolean(stateRef.current.user && !stateRef.current.user.guest);
    if (wasAccount) {
      // save the latest progress first, then end the session
      await pushState(stateRef.current).catch(() => {});
      await fetch('/api/auth/logout', { method: 'POST' }).catch(() => {});
    }
    try {
      localStorage.removeItem(STORAGE_KEY);
    } catch {
      /* storage blocked */
    }
    setState(DEFAULT_STATE);
  }, []);

  const deleteAccount = useCallback(() => {
    try {
      localStorage.removeItem(STORAGE_KEY);
    } catch {
      /* storage blocked */
    }
    setState(DEFAULT_STATE);
  }, []);

  const completeOnboarding = useCallback((userTopics: UserTopic[], dailyGoal: 5 | 10 | 15) => {
    const today = getTodayDateString();
    setState((prev) => {
      if (!prev.user) return prev;
      const updatedUser: UserProfile = {
        ...prev.user,
        dailyGoal,
        onboarded: true,
      };
      const newSet = generateDailySet({
        date: today,
        goalCount: dailyGoal,
        userTopics,
        interests: prev.interests,
        allClips: prev.clips,
        allQuizzes: prev.quizzes,
        watchedClipIds: prev.watchedClipIds,
        quizAttempts: prev.quizAttempts,
        savedClipIds: prev.savedClips.map((s) => s.clipId),
        feedMode: prev.feedMode ?? 'for_you',
      });
      return {
        ...prev,
        user: updatedUser,
        userTopics,
        dailySets: {
          ...prev.dailySets,
          [today]: newSet,
        },
      };
    });
  }, []);

  const updateSettings = useCallback(
    (
      updates: Partial<
        Pick<
          UserProfile,
          'dailyGoal' | 'reminderTime' | 'remindersEnabled' | 'captionsEnabled' | 'theme' | 'displayName'
        >
      >,
      newUserTopics?: UserTopic[]
    ) => {
      const today = getTodayDateString();
      const u = stateRef.current.user;
      if (updates.displayName && u && !u.guest && updates.displayName !== u.displayName) {
        fetch('/api/account', {
          method: 'PATCH',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ name: updates.displayName }),
        }).catch(() => {});
      }
      setState((prev) => {
        if (!prev.user) return prev;
        const nextUser = { ...prev.user, ...updates };
        const nextTopics = newUserTopics ?? prev.userTopics;
        const currentSet = prev.dailySets[today];
        let nextDailySets = prev.dailySets;

        // If goal or topics changed and today's set isn't completed yet, regenerate remaining/set
        if ((updates.dailyGoal || newUserTopics) && currentSet && !currentSet.completedAt) {
          const freshSet = generateDailySet({
            date: today,
            goalCount: nextUser.dailyGoal,
            userTopics: nextTopics,
            interests: prev.interests,
            allClips: prev.clips,
            allQuizzes: prev.quizzes,
            watchedClipIds: prev.watchedClipIds,
            quizAttempts: prev.quizAttempts,
            savedClipIds: prev.savedClips.map((s) => s.clipId),
            feedMode: prev.feedMode ?? 'for_you',
          });
          nextDailySets = { ...prev.dailySets, [today]: freshSet };
        }

        return {
          ...prev,
          user: nextUser,
          userTopics: nextTopics,
          dailySets: nextDailySets,
        };
      });
    },
    []
  );

  const recordInterest = useCallback((clipId: string, signal: InterestSignal) => {
    setState((prev) => ({
      ...prev,
      interests: applySignal(profileOf(prev), knownTags(clipId, prev.clips.find((c) => c.id === clipId)), signal, clipId),
    }));
  }, []);
  useEffect(() => {
    learnInterest = recordInterest;
    return () => {
      learnInterest = null;
    };
  }, [recordInterest]);
  const markNotInterested = useCallback((clipId: string) => recordInterest(clipId, 'not_interested'), [recordInterest]);
  const undoNotInterested = useCallback((clipId: string) => {
    setState((prev) => ({ ...prev, interests: unhide(profileOf(prev), clipId) }));
  }, []);

  const markClipWatched = useCallback((clipId: string) => {
    const today = getTodayDateString();
    if (!stateRef.current.watchedClipIds.includes(clipId)) trackAndLearn(clipId, 'complete');
    // the home page's daily goal: distinct lessons finished today, on any screen; reaching it keeps the streak
    setState((prev) => {
      const done = prev.finishedToday?.date === today ? prev.finishedToday.ids : [];
      if (done.includes(clipId)) return prev;
      const ids = [...done, clipId];
      const reached = ids.length >= (prev.user?.dailyGoal ?? 10);
      return { ...prev, finishedToday: { date: today, ids }, streak: reached ? advanceStreak(prev.streak, today) : prev.streak };
    });
    setState((prev) => {
      const currentSet = prev.dailySets[today];
      // Reels can play clips outside today's daily set: they still count as watched and earn XP once.
      if (!currentSet || !currentSet.items.some((item) => item.clipId === clipId)) {
        if (prev.watchedClipIds.includes(clipId)) return prev;
        return { ...prev, watchedClipIds: [...prev.watchedClipIds, clipId], xp: (prev.xp ?? 0) + 10 };
      }

      const updatedItems = currentSet.items.map((item) =>
        item.clipId === clipId && !item.completed
          ? { ...item, completed: true, watchedAt: new Date().toISOString() }
          : item
      );

      const allCompleted = updatedItems.length > 0 && updatedItems.every((i) => i.completed);
      const justCompleted = allCompleted && !currentSet.completedAt;

      const updatedSet: DailySet = {
        ...currentSet,
        items: updatedItems,
        completedAt: justCompleted ? new Date().toISOString() : currentSet.completedAt,
      };

      // Update streak if the daily goal was just finished
      const nextStreak = justCompleted ? advanceStreak(prev.streak, today) : prev.streak;

      const nextWatched = prev.watchedClipIds.includes(clipId)
        ? prev.watchedClipIds
        : [...prev.watchedClipIds, clipId];

      const wasAlreadyCompleted = currentSet.items.some(
        (item) => item.clipId === clipId && item.completed
      );
      const earnedXp = (wasAlreadyCompleted ? 0 : 10) + (justCompleted ? 25 : 0);

      return {
        ...prev,
        watchedClipIds: nextWatched,
        dailySets: {
          ...prev.dailySets,
          [today]: updatedSet,
        },
        streak: nextStreak,
        xp: (prev.xp ?? 0) + earnedXp,
      };
    });
  }, []);

  const extendDailySet = useCallback((count = 5) => {
    const today = getTodayDateString();
    setState((prev) => {
      const currentSet = prev.dailySets[today];
      if (!currentSet) return prev;

      const existingIds = currentSet.items.map((i) => i.clipId);
      const extraSet = generateDailySet({
        date: today,
        goalCount: count,
        userTopics: prev.userTopics,
        interests: prev.interests,
        allClips: prev.clips,
        allQuizzes: prev.quizzes,
        watchedClipIds: prev.watchedClipIds,
        quizAttempts: prev.quizAttempts,
        savedClipIds: prev.savedClips.map((s) => s.clipId),
        feedMode: prev.feedMode ?? 'for_you',
        excludeClipIds: existingIds,
      });

      if (extraSet.items.length === 0) return prev;

      const offset = currentSet.items.length;
      const appendedItems = extraSet.items.map((item, idx) => ({
        ...item,
        id: `item-${today}-ext-${offset + idx}-${item.clipId}`,
        position: offset + idx,
      }));

      return {
        ...prev,
        dailySets: {
          ...prev.dailySets,
          [today]: {
            ...currentSet,
            goalCount: currentSet.items.length + appendedItems.length,
            completedAt: undefined,
            items: [...currentSet.items, ...appendedItems],
          },
        },
      };
    });
  }, []);

  const submitQuizAttempt = useCallback(
    (quiz: Quiz, clipId: string, topicId: string, selectedOptionIndex: number | null) => {
      const attempt: QuizAttempt = {
        id: `qa-${Date.now()}-${Math.random().toString(36).slice(2, 6)}`,
        quizId: quiz.id,
        clipId,
        topicId,
        selectedOptionIndex,
        isCorrect: selectedOptionIndex === null ? null : selectedOptionIndex === quiz.correctOptionIndex,
        answeredAt: new Date().toISOString(),
      };
      if (attempt.isCorrect !== null) trackAndLearn(clipId, attempt.isCorrect ? 'quiz_right' : 'quiz_wrong');
      const quizXp =
        attempt.isCorrect === true ? 15 : attempt.isCorrect === false ? 5 : 0;
      setState((prev) => ({
        ...prev,
        quizAttempts: [...prev.quizAttempts, attempt],
        xp: (prev.xp ?? 0) + quizXp,
        // answering a quiz (right or wrong, not skipping) keeps the daily streak alive
        streak: attempt.isCorrect === null ? prev.streak : advanceStreak(prev.streak, getTodayDateString()),
      }));
    },
    []
  );

  const setFeedMode = useCallback((mode: FeedMode) => {
    const today = getTodayDateString();
    setState((prev) => {
      const currentSet = prev.dailySets[today];
      let nextDailySets = prev.dailySets;

      if (currentSet && !currentSet.completedAt && prev.userTopics.length > 0) {
        const completedItems = currentSet.items.filter((i) => i.completed);
        const remainingCount = Math.max(
          0,
          currentSet.items.length - completedItems.length
        );

        if (remainingCount > 0) {
          const completedClipIds = completedItems.map((i) => i.clipId);
          const regenerated = generateDailySet({
            date: today,
            goalCount: remainingCount,
            userTopics: prev.userTopics,
            interests: prev.interests,
            allClips: prev.clips,
            allQuizzes: prev.quizzes,
            watchedClipIds: prev.watchedClipIds,
            quizAttempts: prev.quizAttempts,
            savedClipIds: prev.savedClips.map((s) => s.clipId),
            feedMode: mode,
            excludeClipIds: completedClipIds,
          });

          const offset = completedItems.length;
          const reindexedNew = regenerated.items.map((item, idx) => ({
            ...item,
            id: `item-${today}-${mode}-${offset + idx}-${item.clipId}`,
            position: offset + idx,
          }));

          nextDailySets = {
            ...prev.dailySets,
            [today]: {
              ...currentSet,
              items: [...completedItems, ...reindexedNew],
            },
          };
        }
      }

      return {
        ...prev,
        feedMode: mode,
        dailySets: nextDailySets,
      };
    });
  }, []);

  const toggleSaveClip = useCallback((clipId: string) => {
    trackAndLearn(clipId, stateRef.current.savedClips.some((s) => s.clipId === clipId) ? 'unsave' : 'save');
    setState((prev) => {
      const exists = prev.savedClips.some((s) => s.clipId === clipId);
      const savedClips = exists
        ? prev.savedClips.filter((s) => s.clipId !== clipId)
        : [{ clipId, savedAt: new Date().toISOString() }, ...prev.savedClips];
      return { ...prev, savedClips };
    });
  }, []);

  const toggleLikeClip = useCallback((clipId: string) => {
    const wasLiked = (stateRef.current.likedClipIds ?? []).includes(clipId);
    trackAndLearn(clipId, wasLiked ? 'unclick' : 'click');
    // tell the server (signed-in accounts only) so the lesson's creators get a notification
    if (stateRef.current.user && !stateRef.current.user.guest) syncLike(clipId, !wasLiked);
    setState((prev) => {
      const current = prev.likedClipIds ?? [];
      const exists = current.includes(clipId);
      const likedClipIds = exists
        ? current.filter((id) => id !== clipId)
        : [clipId, ...current];
      return { ...prev, likedClipIds };
    });
  }, []);

  const toggleReshareClip = useCallback((clipId: string) => {
    trackAndLearn(clipId, (stateRef.current.resharedClipIds ?? []).includes(clipId) ? 'unboost' : 'boost');
    setState((prev) => {
      const current = prev.resharedClipIds ?? [];
      const exists = current.includes(clipId);
      const resharedClipIds = exists
        ? current.filter((id) => id !== clipId)
        : [clipId, ...current];
      return { ...prev, resharedClipIds };
    });
  }, []);

  const toggleFollowCreator = useCallback((creatorName: string) => {
    const clean = creatorName.trim();
    if (!clean) return;
    if (stateRef.current.user && !stateRef.current.user.guest) {
      const was = (stateRef.current.followingCreators ?? []).some((c) => c.toLowerCase() === clean.toLowerCase());
      syncFollow(clean, !was);
    }
    setState((prev) => {
      const current = prev.followingCreators ?? [];
      const exists = current.some((c) => c.toLowerCase() === clean.toLowerCase());
      const followingCreators = exists
        ? current.filter((c) => c.toLowerCase() !== clean.toLowerCase())
        : [clean, ...current];
      return { ...prev, followingCreators };
    });
  }, []);

  const addComment = useCallback((clipId: string, text: string) => {
    const trimmed = text.trim();
    if (!trimmed) return;
    trackAndLearn(clipId, 'comment');
    setState((prev) => {
      const name = prev.user?.displayName?.trim() || 'Learner';
      const rawHandle = prev.user?.username?.trim() || name.toLowerCase().replace(/[^a-z0-9._]/g, '');
      const authorHandle = rawHandle.replace(/^@+/, '') || 'learner';
      const comment: ReelComment = {
        id: `cmt-${Date.now()}-${Math.random().toString(36).slice(2, 6)}`,
        clipId,
        authorName: name,
        authorHandle,
        text: trimmed,
        createdAt: new Date().toISOString(),
        likes: 0,
        likedByMe: false,
      };
      const existing = prev.commentsByClip?.[clipId] ?? [];
      return {
        ...prev,
        commentsByClip: {
          ...(prev.commentsByClip ?? {}),
          [clipId]: [comment, ...existing],
        },
      };
    });
  }, []);

  const toggleCommentLike = useCallback((clipId: string, commentId: string) => {
    setState((prev) => {
      const existing = prev.commentsByClip?.[clipId] ?? [];
      const updated = existing.map((c) => {
        if (c.id !== commentId) return c;
        const nextLiked = !c.likedByMe;
        return {
          ...c,
          likedByMe: nextLiked,
          likes: Math.max(0, c.likes + (nextLiked ? 1 : -1)),
        };
      });
      return {
        ...prev,
        commentsByClip: {
          ...(prev.commentsByClip ?? {}),
          [clipId]: updated,
        },
      };
    });
  }, []);

  const submitReport = useCallback((clipId: string, reason: string, notes: string) => {
    const report: Report = {
      id: `rep-${Date.now()}`,
      clipId,
      reason,
      notes,
      createdAt: new Date().toISOString(),
    };
    // also tell the team's server-side queue (the local copy below keeps working offline)
    fetch('/api/reports', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ clipId, reason, notes }),
    }).catch(() => {});
    setState((prev) => ({
      ...prev,
      reports: [report, ...prev.reports],
    }));
  }, []);

  const addSource = useCallback((sourceData: Omit<Source, 'id'>): Source => {
    const newSource: Source = {
      ...sourceData,
      id: `src-${Date.now()}`,
    };
    setState((prev) => ({
      ...prev,
      sources: [newSource, ...prev.sources],
    }));
    return newSource;
  }, []);

  const addClipWithOptionalQuiz = useCallback(
    (
      clipData: Omit<Clip, 'id' | 'createdAt' | 'status'>,
      quizData?: Omit<Quiz, 'id' | 'clipId'> | null
    ) => {
      const clipId = `clip-${Date.now()}`;
      const newClip: Clip = {
        ...clipData,
        id: clipId,
        status: 'draft',
        createdAt: new Date().toISOString(),
      };
      setState((prev) => {
        const nextQuizzes = quizData
          ? [
              ...prev.quizzes,
              placeAnswer({
                ...quizData,
                id: `quiz-${Date.now()}`,
                clipId,
              }),
            ]
          : prev.quizzes;
        return {
          ...prev,
          clips: [newClip, ...prev.clips],
          quizzes: nextQuizzes,
        };
      });
    },
    []
  );

  const updateClipStatus = useCallback((clipId: string, status: ClipStatus) => {
    setState((prev) => {
      const nextClips = prev.clips.map((c) => (c.id === clipId ? { ...c, status } : c));
      // If removed or rejected, strip immediately from today's uncompleted items
      const today = getTodayDateString();
      const todayDailySet = prev.dailySets[today];
      let nextDailySets = prev.dailySets;
      if ((status === 'removed' || status === 'rejected') && todayDailySet) {
        nextDailySets = {
          ...prev.dailySets,
          [today]: {
            ...todayDailySet,
            items: todayDailySet.items.filter((i) => i.clipId !== clipId),
          },
        };
      }
      return { ...prev, clips: nextClips, dailySets: nextDailySets };
    });
  }, []);

  const resolveReport = useCallback((reportId: string, resolution: 'dismissed' | 'removed') => {
    setState((prev) => {
      const target = prev.reports.find((r) => r.id === reportId);
      const nextReports = prev.reports.map((r) =>
        r.id === reportId
          ? { ...r, resolvedAt: new Date().toISOString(), resolution }
          : r
      );

      let nextClips = prev.clips;
      let nextDailySets = prev.dailySets;
      if (resolution === 'removed' && target) {
        nextClips = prev.clips.map((c) =>
          c.id === target.clipId ? { ...c, status: 'removed' as ClipStatus } : c
        );
        const today = getTodayDateString();
        const todayDailySet = prev.dailySets[today];
        if (todayDailySet) {
          nextDailySets = {
            ...prev.dailySets,
            [today]: {
              ...todayDailySet,
              items: todayDailySet.items.filter((i) => i.clipId !== target.clipId),
            },
          };
        }
      }

      return {
        ...prev,
        reports: nextReports,
        clips: nextClips,
        dailySets: nextDailySets,
      };
    });
  }, []);

  const exportUserData = useCallback(() => {
    return JSON.stringify(
      {
        exportedAt: new Date().toISOString(),
        user: state.user,
        userTopics: state.userTopics,
        watchedClipIds: state.watchedClipIds,
        quizAttempts: state.quizAttempts,
        savedClips: state.savedClips,
        streak: state.streak,
      },
      null,
      2
    );
  }, [state]);

  const todaySet = todayStr ? state.dailySets[todayStr] ?? null : null;
  const feedMode: FeedMode = state.feedMode ?? 'for_you';
  const xp: number = state.xp ?? 0;

  return (
    <AppContext.Provider
      value={{
        state,
        hydrated,
        topics: SEED_TOPICS,
        todaySet,
        feedMode,
        xp,
        setFeedMode,
        signInWithAccount,
        signInDemo,
        signOut,
        deleteAccount,
        isGuest: Boolean(state.user?.guest),
        completeOnboarding,
        updateSettings,
        markClipWatched,
        extendDailySet,
        submitQuizAttempt,
        toggleSaveClip,
        recordInterest,
        markNotInterested,
        undoNotInterested,
        toggleLikeClip,
        toggleReshareClip,
        toggleFollowCreator,
        addComment,
        toggleCommentLike,
        submitReport,
        addSource,
        addClipWithOptionalQuiz,
        updateClipStatus,
        resolveReport,
        exportUserData,
      }}
    >
      {children}
    </AppContext.Provider>
  );
}

export function useApp() {
  const ctx = useContext(AppContext);
  if (!ctx) throw new Error('useApp must be used inside AppProvider');
  return ctx;
}
