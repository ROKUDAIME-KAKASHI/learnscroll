export type TopicLevel = 'beginner' | 'intermediate' | 'advanced';

export type ClipStatus = 'draft' | 'approved' | 'rejected' | 'removed';

export type ThemeMode = 'light' | 'dark';

export type FeedMode = 'for_you' | 'fresh';

export type VisualTheme =
  | 'code'
  | 'finance'
  | 'comms'
  | 'ai'
  | 'psych'
  | 'career'
  | 'productivity'
  | 'design'
  | 'business'
  | 'health'
  | 'data'
  | 'writing';

export interface Topic {
  id: string;
  name: string;
  slug: string;
  icon: string;
  description: string;
  accentColor: string;
}

export interface UserTopic {
  topicId: string;
  level: TopicLevel;
}

export interface Source {
  id: string;
  title: string;
  url: string;
  creatorName: string;
  licenseType: string;
  allowsEdits: boolean;
  allowsCommercial: boolean;
  creditText: string;
  proofUrl?: string;
  dateChecked: string;
  permissionNotes?: string;
}

export interface CaptionCue {
  startSec: number;
  endSec: number;
  text: string;
}

export interface Clip {
  id: string;
  sourceId: string;
  topicId: string;
  subtopic: string;
  title: string;
  hookText: string;
  level: TopicLevel;
  durationSeconds: number;
  videoUrl?: string;
  language: string;
  status: ClipStatus;
  createdAt: string;
  keyTakeaways: string[];
  captions: CaptionCue[];
  visualTheme: VisualTheme;
  /** collaboration: everyone credited after the starter */
  coCreators?: string[];
  /** concept tags (src/data/clip-tags.json, or sent by the studio for new videos) */
  tags?: string[];
}

export interface Quiz {
  id: string;
  clipId: string;
  question: string;
  options: [string, string, string] | [string, string, string, string];
  correctOptionIndex: number;
  explanation: string;
}

export interface DailySetItem {
  id: string;
  clipId: string;
  position: number;
  watchedAt?: string;
  completed: boolean;
  hasQuizSlot: boolean;
}

export interface DailySet {
  id: string;
  date: string; // YYYY-MM-DD
  goalCount: number;
  items: DailySetItem[];
  completedAt?: string;
}

export interface QuizAttempt {
  id: string;
  quizId: string;
  clipId: string;
  topicId: string;
  selectedOptionIndex: number | null; // null if skipped
  isCorrect: boolean | null;
  answeredAt: string;
}

export interface SavedClip {
  clipId: string;
  savedAt: string;
}

export interface ReelComment {
  id: string;
  clipId: string;
  authorName: string;
  authorHandle: string;
  text: string;
  createdAt: string;
  likes: number;
  likedByMe?: boolean;
}

export interface Report {
  id: string;
  clipId: string;
  reason: string;
  notes: string;
  createdAt: string;
  resolvedAt?: string;
  resolution?: 'dismissed' | 'removed';
}

export interface StreakState {
  currentStreak: number;
  longestStreak: number;
  lastCompletedDate: string | null;
  freezesUsedThisWeek: number;
  freezeWeekStart: string | null;
}

export interface UserProfile {
  id: string;
  email: string;
  displayName: string;
  username?: string;
  bio?: string;
  createdAt: string;
  dailyGoal: 5 | 10 | 15;
  reminderTime: string;
  remindersEnabled: boolean;
  captionsEnabled: boolean;
  theme: ThemeMode;
  onboarded: boolean;
  /** local-only guest (no server account) */
  guest?: boolean;
  /** account is on the ADMIN_EMAILS list */
  isAdmin?: boolean;
}

export interface AppState {
  /** what this learner is into, per concept tag (lib/interests.ts); synced with the account */
  interests?: import('@/lib/interests').InterestProfile;
  /** distinct lessons finished today (any screen), for the home page's daily goal */
  finishedToday?: { date: string; ids: string[] };
  user: UserProfile | null;
  userTopics: UserTopic[];
  sources: Source[];
  clips: Clip[];
  quizzes: Quiz[];
  dailySets: Record<string, DailySet>; // keyed by YYYY-MM-DD
  watchedClipIds: string[];
  quizAttempts: QuizAttempt[];
  savedClips: SavedClip[];
  likedClipIds?: string[];
  resharedClipIds?: string[];
  followingCreators?: string[];
  commentsByClip?: Record<string, ReelComment[]>;
  reports: Report[];
  streak: StreakState;
  feedMode?: FeedMode;
  xp?: number;
}
