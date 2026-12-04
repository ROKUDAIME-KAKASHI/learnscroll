'use client';

import React from 'react';
import { ArrowLeft, Flame, MessageCircle, Shield, Target, Users, Zap } from 'lucide-react';
import { useApp } from '@/lib/store';
import { useNeedAccount, useSocial } from '@/lib/social';
import { NotificationsList } from '@/components/NotificationsList';
import { usePersonStats } from '@/lib/people';
import { useStudio } from '@/lib/studio';
import { RequestRow, StudioBanner, useMyRequests } from '@/components/CreateView';

/** Updates: your requests and collaborations with live timers, then streak, week, quizzes, topics. */
export function ProgressView({ onBack, onOpenReels }: { onBack?: () => void; onOpenReels?: (clipId?: string) => void }) {
  const { state, topics, todaySet, isGuest } = useApp();
  const { unreadMessages, openInbox } = useSocial();
  const needAccount = useNeedAccount();
  const studio = useStudio();
  const { mine } = useMyRequests();
  const me = usePersonStats(state.user?.guest ? undefined : state.user?.id, state.user?.displayName);

  const todayItems = todaySet?.items ?? [];
  const todayDone = todayItems.filter((i) => i.completed).length;
  const goal = state.user?.dailyGoal ?? todayItems.length;
  const pct = goal > 0 ? Math.min(100, Math.round((todayDone / goal) * 100)) : 0;

  const weekDays = ['M', 'T', 'W', 'T', 'F', 'S', 'S'];
  const now = new Date();
  const dow = (now.getDay() + 6) % 7;
  const monday = new Date(now);
  monday.setDate(now.getDate() - dow);
  const week = weekDays.map((label, idx) => {
    const d = new Date(monday);
    d.setDate(monday.getDate() + idx);
    const key = `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`;
    const ds = state.dailySets[key];
    return { label, key, done: Boolean(ds?.completedAt || ds?.items.some((i) => i.completed)), today: idx === dow };
  });

  const answered = state.quizAttempts.filter((a) => a.isCorrect !== null);
  const correct = answered.filter((a) => a.isCorrect).length;
  const accuracy = answered.length ? Math.round((correct / answered.length) * 100) : null;
  const freezes = Math.max(0, 1 - state.streak.freezesUsedThisWeek);
  const watched = new Set(state.watchedClipIds);

  const r = 30;
  const circ = 2 * Math.PI * r;

  return (
    <div className="mx-auto w-full max-w-[600px] md:pt-6 pb-10">
      <header className="sticky top-0 z-30 bg-ls-bg h-[52px] px-4 flex items-center gap-4 md:static">
        <button type="button" onClick={onBack} className="md:hidden cursor-pointer" aria-label="Back">
          <ArrowLeft size={26} />
        </button>
        <h1 className="font-display text-[26px] md:text-[30px] font-extrabold tracking-[-0.02em] flex-1">Updates</h1>
        <button
          type="button"
          onClick={() => (isGuest ? needAccount() : openInbox())}
          className="relative h-9 w-9 rounded-full bg-ls-raised flex items-center justify-center cursor-pointer"
          aria-label="Messages"
        >
          <MessageCircle size={18} />
          {unreadMessages > 0 && <span className="absolute top-0 right-0 h-2.5 w-2.5 rounded-full bg-ls-accent ring-2 ring-ls-bg" aria-label="New messages" />}
        </button>
      </header>

      <NotificationsList onOpenReels={onOpenReels} />

      {/* requests and collaborations */}
      <section className="pt-2">
        <StudioBanner studio={studio} />
        <h2 className="px-4 pb-1 font-display text-lg font-bold">Your requests</h2>
        {mine.length === 0 ? (
          <p className="px-4 pb-4 text-sm text-ls-muted">When you request a lesson or start a collaboration, its progress shows up here.</p>
        ) : (
          <ul className="px-4">
            {mine.map((r) => (
              <RequestRow key={r.id} r={r} studio={studio} />
            ))}
          </ul>
        )}
      </section>

      <section className="px-4 pt-4">
        <h2 className="font-display text-lg font-bold mb-2 flex items-center gap-2">
          <Users size={18} className="text-ls-violet" /> Collaboration
        </h2>
        <div className="grid grid-cols-3 gap-2">
          <Tile icon={null} label="Started" value={String(me.collabsStarted)} sub="collaborations" />
          <Tile icon={null} label="Joined" value={String(me.collabsJoined)} sub={`${me.contributions} parts added`} />
          <Tile icon={null} label="Made together" value={String(me.collabVideos)} sub="published" />
        </div>
      </section>

      <div className="h-px bg-ls-line my-3" />

      {/* today */}
      <section className="px-4 py-2 flex items-center gap-4">
        <div className="relative h-[72px] w-[72px] shrink-0">
          <svg className="h-full w-full -rotate-90" viewBox="0 0 72 72" aria-hidden="true">
            <circle cx="36" cy="36" r={r} fill="none" stroke="#1d2029" strokeWidth="6" />
            <circle cx="36" cy="36" r={r} fill="none" stroke="url(#ring)" strokeWidth="6" strokeLinecap="round" strokeDasharray={circ} strokeDashoffset={circ * (1 - pct / 100)} className="transition-all duration-700" />
            <defs>
              <linearGradient id="ring" x1="0" y1="0" x2="1" y2="1">
                <stop offset="0%" stopColor="#c6f45e" />
                <stop offset="50%" stopColor="#5ee6d0" />
                <stop offset="100%" stopColor="#8f7dff" />
              </linearGradient>
            </defs>
          </svg>
          <span className="absolute inset-0 flex items-center justify-center text-sm font-bold tabular-nums">{pct}%</span>
        </div>
        <div className="flex-1 min-w-0">
          <p className="font-display text-lg font-bold">Today</p>
          <p className="text-sm text-ls-muted tabular-nums">{todayDone} of {goal} lessons · {state.xp ?? 0} XP total</p>
          <div className="mt-2 flex gap-1.5">
            {week.map((d) => (
              <span
                key={d.key}
                className={`h-7 w-7 rounded-[10px] flex items-center justify-center text-[11px] font-bold ${
                  d.done ? 'bg-ls-accent text-ls-ink' : d.today ? 'border-2 border-ls-text' : 'bg-ls-raised text-ls-muted'
                }`}
                aria-label={`${d.label}${d.done ? ' done' : ''}${d.today ? ' (today)' : ''}`}
              >
                {d.label}
              </span>
            ))}
          </div>
        </div>
      </section>

      <section className="grid grid-cols-2 gap-2 px-4 pt-4">
        <Tile icon={<Flame size={18} className="text-orange-400" />} label="Streak" value={`${state.streak.currentStreak}d`} sub={`Best ${state.streak.longestStreak}d`} />
        <Tile icon={<Shield size={18} className="text-emerald-400" />} label="Rest day" value={`${freezes}/1`} sub="Free this week" />
        <Tile icon={<Zap size={18} className="text-amber-300" />} label="Reels watched" value={String(state.watchedClipIds.length)} sub="All time" />
        <Tile icon={<Target size={18} className="text-sky-400" />} label="Quiz accuracy" value={accuracy === null ? '—' : `${accuracy}%`} sub={`${answered.length} answered`} />
      </section>

      <section className="px-4 pt-6">
        <h2 className="font-display text-lg font-bold mb-3">Topics</h2>
        <ul className="space-y-3.5">
          {topics
            .map((t) => {
              const inTopic = state.clips.filter((c) => c.topicId === t.id && c.status === 'approved');
              const seen = inTopic.filter((c) => watched.has(c.id)).length;
              return { t, total: inTopic.length, seen };
            })
            .filter((x) => x.total > 0)
            .sort((a, b) => b.seen / b.total - a.seen / a.total)
            .map(({ t, total, seen }) => (
              <li key={t.id}>
                <div className="flex items-center justify-between text-sm mb-1.5">
                  <span className="font-semibold">{t.name}</span>
                  <span className="text-ls-muted tabular-nums">{seen}/{total}</span>
                </div>
                <div className="h-1.5 rounded-full bg-ls-raised overflow-hidden">
                  <div className="h-full rounded-full" style={{ width: `${Math.round((seen / total) * 100)}%`, background: t.accentColor }} />
                </div>
              </li>
            ))}
        </ul>
      </section>
    </div>
  );
}

function Tile({ icon, label, value, sub }: { icon: React.ReactNode; label: string; value: string; sub: string }) {
  return (
    <div className="rounded-2xl bg-ls-surface border border-ls-line p-3.5">
      <div className="flex items-center gap-1.5 text-xs text-ls-muted">
        {icon}
        {label}
      </div>
      <p className="mt-1 font-display text-2xl font-extrabold tabular-nums">{value}</p>
      <p className="text-xs text-ls-faint">{sub}</p>
    </div>
  );
}
