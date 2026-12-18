'use client';

import { currentWeights } from '@/lib/interests';
import { tagLabel } from '@/lib/tags';

import { useShowAdminLink } from '@/lib/useAdminLink';
import React, { useEffect, useMemo, useState } from 'react';
import Link from 'next/link';
import {
  Activity,
  BookMarked,
  CheckCheck,
  ChevronRight,
  Clapperboard,
  Download,
  KeyRound,
  Lightbulb,
  LogOut,
  Plus,
  Rocket,
  Settings2,
  Share,
  Shield,
  Shuffle,
  Trash2,
} from 'lucide-react';
import { useApp } from '@/lib/store';
import { api } from '@/lib/social';
import { getCreatorName, sortNewestFirst } from '@/lib/clipDiscovery';
import { handleFor, useCatalog } from '@/lib/catalog';
import { usePersonStats } from '@/lib/people';
import { useOpenProfile } from '@/lib/profileNav';
import type { TabKey } from '@/lib/nav';
import { TopicIcon } from '@/lib/topicIcons';
import { Avatar } from '@/components/ui/Avatar';
import { ClipTile } from '@/components/ui/ClipTile';
import { ProfileButton, Stat } from '@/components/ui/ProfileBits';
import { Sheet } from '@/components/ui/Sheet';
import { useToast } from '@/components/ui/Toast';
import type { Clip, TopicLevel, UserTopic } from '@/types/learnscroll';

type ProfileTab = 'posts' | 'reshares' | 'saved' | 'liked';

interface SettingsViewProps {
  onOpenReels?: (clipId?: string) => void;
  onNavigate?: (tab: TabKey) => void;
  onNeedAccount?: () => void;
}

/** Profile: header, stats, highlights, and a grid of your posts / reshares / saved / liked reels. */
export function SettingsView({ onOpenReels, onNavigate, onNeedAccount }: SettingsViewProps) {
  const { state, topics, updateSettings, toggleFollowCreator, exportUserData, signOut, deleteAccount, isGuest } = useApp();
  // top interests the feed has learned (onboarding topics, then what this person saves, finishes and rewatches)
  const learned = useMemo(() => {
    if (!state.interests) return [];
    return Object.entries(currentWeights(state.interests))
      .filter(([, w]) => w >= 1.5)
      .sort((a, b) => b[1] - a[1])
      .slice(0, 8)
      .map(([t]) => t);
  }, [state.interests]);
  const showAdmin = useShowAdminLink();
  const { clips, posters, published } = useCatalog();
  const { toast, show } = useToast();
  const openProfile = useOpenProfile();

  const [activeTab, setActiveTab] = useState<ProfileTab>('posts');
  const [editOpen, setEditOpen] = useState(false);
  const [followingOpen, setFollowingOpen] = useState(false);
  const [menuOpen, setMenuOpen] = useState(false);
  const [topicsOpen, setTopicsOpen] = useState(false);
  const [confirmDelete, setConfirmDelete] = useState(false);

  const user = state.user!;
  const collab = usePersonStats(isGuest ? undefined : user.id, user.displayName);
  const [pwOpen, setPwOpen] = useState(false);
  const [followers, setFollowers] = useState<number | null>(null);
  useEffect(() => {
    if (isGuest) return;
    let live = true;
    api<{ count: number }>(`/api/follows?name=${encodeURIComponent(user.displayName)}`).then((d) => live && d && setFollowers(d.count));
    return () => {
      live = false;
    };
  }, [isGuest, user.displayName]);
  const [pwCurrent, setPwCurrent] = useState('');
  const [pwNext, setPwNext] = useState('');
  const [delPassword, setDelPassword] = useState('');
  const [accountError, setAccountError] = useState('');
  const [draftName, setDraftName] = useState(user.displayName);
  const [draftUsername, setDraftUsername] = useState('');
  const [draftBio, setDraftBio] = useState('');

  const handle = (user.username?.trim() || handleFor(user.displayName)).replace(/^@+/, '');
  const myName = user.displayName.trim().toLowerCase();
  const clipMap = useMemo(() => new Map(clips.map((c) => [c.id, c])), [clips]);
  const watchedSet = useMemo(() => new Set(state.watchedClipIds), [state.watchedClipIds]);
  const commentsByClip = state.commentsByClip ?? {};

  const posts = useMemo(() => {
    // made = every published lesson that credits you, solo or as a collaborator
    const mine = new Set(
      published
        .filter((r) =>
          r.creditIds?.length
            ? r.creditIds.includes(user.id) || r.creditIds.includes(`name:${myName}`)
            : (r.credits ?? [r.author]).some((n) => n.trim().toLowerCase() === myName),
        )
        .map((r) => r.id),
    );
    return sortNewestFirst(
      clips.filter((c) => c.sourceId === 'student-request' && (mine.has(c.id) || getCreatorName(c).toLowerCase() === myName)),
      published,
    );
  }, [clips, published, myName, user.id]);
  const pick = (ids: string[]) => ids.map((id) => clipMap.get(id)).filter((c): c is Clip => Boolean(c));
  const reshares = pick(state.resharedClipIds ?? []);
  const saved = pick(state.savedClips.map((s) => s.clipId));
  const liked = pick(state.likedClipIds ?? []);
  const grid = activeTab === 'posts' ? posts : activeTab === 'reshares' ? reshares : activeTab === 'saved' ? saved : liked;
  const followingList = state.followingCreators ?? [];

  const selectedMap = new Map(state.userTopics.map((ut) => [ut.topicId, ut.level]));
  const isMixedUp = state.userTopics.length >= topics.length;
  const topicById = new Map(topics.map((t) => [t.id, t]));

  const openEdit = () => {
    setDraftName(user.displayName);
    setDraftUsername(handle);
    setDraftBio(user.bio ?? '');
    setEditOpen(true);
  };

  const saveEdits = (e: React.FormEvent) => {
    e.preventDefault();
    updateSettings({
      displayName: draftName.trim() || user.displayName,
      username: draftUsername.trim().replace(/^@+/, '').replace(/[^a-zA-Z0-9._]/g, '') || handle,
      bio: draftBio.trim(),
    });
    setEditOpen(false);
    show('Profile saved');
  };

  const shareProfile = async () => {
    const url = `${window.location.origin}/?u=${handle}`;
    try {
      if (navigator.share) {
        await navigator.share({ title: `${user.displayName} (@${handle})`, url });
        return;
      }
      await navigator.clipboard.writeText(url);
      show('Profile link copied');
    } catch {
      /* cancelled */
    }
  };

  const toggleTopic = (topicId: string) => {
    const next = new Map(selectedMap);
    if (next.has(topicId)) {
      if (next.size <= 1) return;
      next.delete(topicId);
    } else next.set(topicId, 'beginner');
    updateSettings({}, Array.from(next.entries()).map(([id, level]): UserTopic => ({ topicId: id, level })));
  };
  const selectAllTopics = () =>
    updateSettings({}, topics.map((t): UserTopic => ({ topicId: t.id, level: selectedMap.get(t.id) ?? 'beginner' })));
  const changeLevel = (topicId: string, level: TopicLevel) =>
    updateSettings({}, state.userTopics.map((ut) => (ut.topicId === topicId ? { ...ut, level } : ut)));

  const handleExport = () => {
    const blob = new Blob([exportUserData()], { type: 'application/json' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `learnscroll-export-${new Date().toISOString().slice(0, 10)}.json`;
    a.click();
    URL.revokeObjectURL(url);
  };

  const changePassword = async (e: React.FormEvent) => {
    e.preventDefault();
    setAccountError('');
    const res = await fetch('/api/account', {
      method: 'PATCH',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ currentPassword: pwCurrent, newPassword: pwNext }),
    });
    const d = await res.json().catch(() => ({}));
    if (!res.ok) {
      setAccountError(d.error ?? 'Could not change the password.');
      return;
    }
    setPwOpen(false);
    setPwCurrent('');
    setPwNext('');
    show('Password changed');
  };

  const removeAccount = async () => {
    setAccountError('');
    if (isGuest) {
      deleteAccount();
      return;
    }
    const res = await fetch('/api/account', {
      method: 'DELETE',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ password: delPassword }),
    });
    const d = await res.json().catch(() => ({}));
    if (!res.ok) {
      setAccountError(d.error ?? 'Could not delete the account.');
      return;
    }
    deleteAccount();
  };

  const tabs: { key: ProfileTab; label: string; icon: React.ReactNode }[] = [
    { key: 'posts', label: 'Made', icon: <Clapperboard size={16} /> },
    { key: 'reshares', label: 'Boosts', icon: <Rocket size={16} /> },
    { key: 'saved', label: 'Notebook', icon: <BookMarked size={16} /> },
    { key: 'liked', label: 'Clicked', icon: <Lightbulb size={16} /> },
  ];

  const empty: Record<ProfileTab, { title: string; body: string; cta?: { label: string; go: () => void } }> = {
    posts: { title: 'Make your first lesson', body: 'Request a lesson. It shows up here, credited to you, when it goes live.', cta: { label: 'Request a lesson', go: () => onNavigate?.('create') } },
    reshares: { title: 'Nothing boosted yet', body: 'Boost a lesson to feature it on your profile.' },
    saved: { title: 'Your notebook is empty', body: 'Save lessons to come back to them. Only you can see your notebook.' },
    liked: { title: 'Nothing clicked yet', body: 'Tap Clicked when a lesson makes something click. They collect here.' },
  };

  const chosenTopics = isMixedUp ? [] : state.userTopics.map((ut) => topicById.get(ut.topicId)).filter((t): t is NonNullable<typeof t> => Boolean(t));

  return (
    <div className="mx-auto w-full max-w-[880px] md:px-6 md:pt-8">
      {/* phone top bar */}
      <header className="md:hidden sticky top-0 z-30 bg-ls-bg/90 backdrop-blur h-14 px-4 flex items-center justify-between">
        <span className="text-sm font-semibold text-ls-muted truncate">@{handle}</span>
        <div className="flex items-center gap-2">
          <button type="button" onClick={shareProfile} className="h-9 w-9 rounded-full bg-ls-raised flex items-center justify-center cursor-pointer" aria-label="Share profile">
            <Share size={17} />
          </button>
          <button type="button" onClick={() => setMenuOpen(true)} className="h-9 w-9 rounded-full bg-ls-raised flex items-center justify-center cursor-pointer" aria-label="Settings and activity">
            <Settings2 size={18} />
          </button>
        </div>
      </header>

      {/* learner card */}
      <section className="mx-3 md:mx-0 rounded-[26px] bg-ls-surface border border-ls-line p-5 md:p-7">
        <div className="flex items-start gap-4 md:gap-6">
          <Avatar name={user.displayName} size={76} ring={posts.length > 0 ? 'story' : 'none'} />
          <div className="min-w-0 flex-1">
            <h1 className="font-display text-[26px] md:text-[32px] font-extrabold leading-tight tracking-[-0.02em] truncate">{user.displayName}</h1>
            <p className="text-sm text-ls-muted">
              @{handle} · <span className="text-ls-accent font-semibold">{state.xp ?? 0} XP</span>
            </p>
            <p className="mt-2 text-sm leading-snug whitespace-pre-line">{user.bio?.trim() || 'Learning something new every day, one lesson at a time.'}</p>
          </div>
          <div className="hidden md:flex gap-2">
            <ProfileButton onClick={openEdit}>Edit profile</ProfileButton>
            <ProfileButton onClick={shareProfile}>Share</ProfileButton>
            <button type="button" onClick={() => setMenuOpen(true)} className="h-9 w-9 rounded-full bg-ls-raised flex items-center justify-center cursor-pointer" aria-label="Settings">
              <Settings2 size={18} />
            </button>
          </div>
        </div>

        <div className={`mt-5 grid gap-2 ${followers === null ? 'grid-cols-3' : 'grid-cols-4'}`}>
          <Stat n={posts.length} label="made" />
          <Stat n={state.streak.currentStreak} label="day streak" onClick={() => onNavigate?.('activity')} />
          {followers !== null && <Stat n={followers} label="followers" />}
          <Stat n={followingList.length} label="following" onClick={() => setFollowingOpen(true)} />
        </div>
        <div className="mt-2 grid grid-cols-3 gap-2">
          <Stat n={collab.collabsStarted} label="collabs started" onClick={() => onNavigate?.('create')} />
          <Stat n={collab.collabsJoined} label="collabs joined" onClick={() => onNavigate?.('create')} />
          <Stat n={collab.collabVideos} label="made together" />
        </div>

        <div className="mt-4 md:hidden">
          <ProfileButton onClick={openEdit} wide>Edit profile</ProfileButton>
        </div>

        {/* topics */}
        <div className="mt-5 flex flex-wrap gap-1.5">
          {isMixedUp ? (
            <span className="h-8 px-3 rounded-full deck-ring text-ls-ink text-xs font-bold inline-flex items-center gap-1.5">
              <Shuffle size={14} /> All topics
            </span>
          ) : (
            chosenTopics.map((t) => (
              <span key={t.id} className="h-8 px-3 rounded-full text-xs font-semibold inline-flex items-center gap-1.5" style={{ background: `${t.accentColor}22`, color: t.accentColor }}>
                <TopicIcon name={t.icon} className="h-3.5 w-3.5" />
                {t.name}
              </span>
            ))
          )}
          <button type="button" onClick={() => setTopicsOpen(true)} className="h-8 px-3 rounded-full border border-dashed border-ls-faint text-xs font-semibold text-ls-muted hover:text-ls-text inline-flex items-center gap-1 cursor-pointer">
            <Plus size={14} /> Edit topics
          </button>
        </div>

        {/* what the feed has learned (lib/interests.ts): the strongest tags, from saves, finishes, rewatches */}
        {learned.length > 0 && (
          <div className="mt-4">
            <p className="text-[11px] font-bold uppercase tracking-[0.08em] text-ls-muted">Your feed has learned you like</p>
            <div className="mt-2 flex flex-wrap gap-1.5">
              {learned.map((t) => (
                <span key={t} className="h-7 px-2.5 rounded-full bg-ls-raised text-xs font-semibold inline-flex items-center">
                  {tagLabel(t)}
                </span>
              ))}
            </div>
          </div>
        )}
      </section>

      {/* collection switch */}
      <div className="mx-3 md:mx-0 mt-5 mb-3 grid grid-cols-4 rounded-full bg-ls-surface border border-ls-line p-1">
        {tabs.map((t) => (
          <button
            key={t.key}
            type="button"
            onClick={() => setActiveTab(t.key)}
            aria-pressed={activeTab === t.key}
            className={`h-9 rounded-full inline-flex items-center justify-center gap-1.5 text-[12px] sm:text-[13px] font-semibold cursor-pointer transition-colors ${
              activeTab === t.key ? 'bg-ls-text text-ls-ink' : 'text-ls-muted hover:text-ls-text'
            }`}
          >
            <span className="hidden sm:inline">{t.icon}</span>
            {t.label}
          </button>
        ))}
      </div>

      {grid.length === 0 ? (
        <div className="mx-3 md:mx-0 rounded-[22px] border border-ls-line ls-dots py-14 px-8 text-center">
          <div className="mx-auto h-14 w-14 rounded-[30%] bg-ls-raised text-ls-accent flex items-center justify-center">
            {tabs.find((t) => t.key === activeTab)?.icon}
          </div>
          <p className="mt-4 font-display text-2xl font-extrabold">{empty[activeTab].title}</p>
          <p className="mt-2 text-sm text-ls-muted max-w-xs mx-auto">{empty[activeTab].body}</p>
          {empty[activeTab].cta && (
            <button type="button" onClick={empty[activeTab].cta!.go} className="mt-5 h-10 px-5 rounded-full bg-ls-accent text-ls-ink text-sm font-bold cursor-pointer">
              {empty[activeTab].cta!.label}
            </button>
          )}
        </div>
      ) : (
        <div className="grid grid-cols-2 sm:grid-cols-3 gap-2.5 px-3 md:px-0">
          {grid.map((clip) => (
            <ClipTile
              key={`${activeTab}-${clip.id}`}
              clip={clip}
              poster={posters[clip.id]}
              accent={topicById.get(clip.topicId)?.accentColor}
              badge={activeTab === 'reshares' ? 'reshare' : 'reel'}
              commentCount={(commentsByClip[clip.id] ?? []).length}
              watched={activeTab !== 'posts' && activeTab !== 'reshares' && watchedSet.has(clip.id)}
              onOpen={() => onOpenReels?.(clip.id)}
            />
          ))}
        </div>
      )}

      {toast}

      {followingOpen && (
        <Sheet title="Following" onClose={() => setFollowingOpen(false)} height="min(60dvh, 520px)">
          {followingList.length === 0 ? (
            <p className="px-6 py-12 text-center text-sm text-ls-muted">You&apos;re not following anyone yet. Tap Follow on any reel.</p>
          ) : (
            <ul className="py-2">
              {followingList.map((name) => (
                <li key={name} className="flex items-center gap-3 px-4 py-2">
                  <button
                    type="button"
                    onClick={() => {
                      setFollowingOpen(false);
                      openProfile(name);
                    }}
                    className="flex min-w-0 flex-1 items-center gap-3 text-left cursor-pointer"
                    aria-label={`Open ${name}'s profile`}
                  >
                    <Avatar name={name} size={44} />
                    <div className="min-w-0 flex-1 leading-tight">
                      <p className="text-sm font-semibold truncate">{handleFor(name)}</p>
                      <p className="text-sm text-ls-muted truncate">{name}</p>
                    </div>
                  </button>
                  <ProfileButton onClick={() => toggleFollowCreator(name)}>Following</ProfileButton>
                </li>
              ))}
            </ul>
          )}
        </Sheet>
      )}

      {editOpen && (
        <Sheet title="Edit profile" onClose={() => setEditOpen(false)}>
          <form onSubmit={saveEdits} className="px-4 py-4 space-y-4 pb-[max(16px,env(safe-area-inset-bottom))]">
            <div className="flex flex-col items-center gap-2">
              <Avatar name={draftName || user.displayName} size={72} />
            </div>
            <Field label="Name">
              <input value={draftName} onChange={(e) => setDraftName(e.target.value)} maxLength={40} className={inputCls} />
            </Field>
            <Field label="Username">
              <input value={draftUsername} onChange={(e) => setDraftUsername(e.target.value)} maxLength={30} className={inputCls} />
            </Field>
            <Field label="Bio">
              <textarea value={draftBio} onChange={(e) => setDraftBio(e.target.value)} maxLength={140} rows={3} placeholder="What are you learning?" className={`${inputCls} resize-none`} />
            </Field>
            <button type="submit" className="w-full h-11 rounded-lg bg-ls-accent text-ls-ink hover:bg-ls-accent-hover text-sm font-semibold cursor-pointer">
              Save
            </button>
          </form>
        </Sheet>
      )}

      {topicsOpen && (
        <Sheet title="Your topics" onClose={() => setTopicsOpen(false)} height="min(78dvh, 640px)">
          <button type="button" onClick={selectAllTopics} className="w-full flex items-center gap-3 px-4 py-3 hover:bg-white/5 cursor-pointer text-left">
            <span className="h-10 w-10 rounded-[12px] deck-ring text-ls-ink flex items-center justify-center"><Shuffle size={18} /></span>
            <span className="flex-1 text-[15px] font-semibold">Everything</span>
            {isMixedUp && <CheckCheck size={20} className="text-ls-accent" />}
          </button>
          {topics.map((topic) => {
            const on = selectedMap.has(topic.id);
            const level = selectedMap.get(topic.id) ?? 'beginner';
            return (
              <div key={topic.id} className="flex items-center gap-3 px-4 py-2.5 border-t border-white/5">
                <button type="button" onClick={() => toggleTopic(topic.id)} className="flex items-center gap-3 flex-1 min-w-0 text-left cursor-pointer" aria-pressed={on}>
                  <span className="h-10 w-10 rounded-[12px] flex items-center justify-center shrink-0" style={{ color: topic.accentColor, background: `${topic.accentColor}22` }}>
                    <TopicIcon name={topic.icon} className="h-5 w-5" />
                  </span>
                  <span className="text-[15px] truncate">{topic.name}</span>
                </button>
                {on && !isMixedUp && (
                  <div className="flex gap-1">
                    {(['beginner', 'intermediate'] as TopicLevel[]).map((lvl) => (
                      <button
                        key={lvl}
                        type="button"
                        onClick={() => changeLevel(topic.id, lvl)}
                        className={`h-7 px-2.5 rounded-md text-xs font-semibold capitalize cursor-pointer ${level === lvl ? 'bg-ls-text text-ls-bg' : 'bg-white/10'}`}
                      >
                        {lvl === 'beginner' ? 'Basics' : 'Deeper'}
                      </button>
                    ))}
                  </div>
                )}
                <span className={`h-6 w-6 rounded-full border-2 shrink-0 ${on ? 'bg-ls-accent text-ls-ink border-ls-accent' : 'border-ls-faint'}`} aria-hidden="true" />
              </div>
            );
          })}
        </Sheet>
      )}

      {menuOpen && (
        <Sheet title="Settings and activity" onClose={() => setMenuOpen(false)} height="min(85dvh, 720px)">
          <Group title="Your activity">
            <Row icon={<Activity size={22} />} label="Streak, XP and progress" onClick={() => { setMenuOpen(false); onNavigate?.('activity'); }} />
            <Row icon={<BookMarked size={22} />} label="Notebook" detail={String(saved.length)} onClick={() => { setMenuOpen(false); setActiveTab('saved'); }} />
            <Row icon={<Lightbulb size={22} />} label="Clicked" detail={String(liked.length)} onClick={() => { setMenuOpen(false); setActiveTab('liked'); }} />
          </Group>
          <Group title="How you learn">
            <Row icon={<Shuffle size={22} />} label="Topics and levels" detail={isMixedUp ? 'Everything' : String(state.userTopics.length)} onClick={() => { setMenuOpen(false); setTopicsOpen(true); }} />
            <div className="px-4 py-3">
              <p className="text-[15px] mb-2">Daily goal</p>
              <div className="grid grid-cols-3 gap-1.5">
                {([5, 10, 15] as const).map((g) => (
                  <button
                    key={g}
                    type="button"
                    onClick={() => updateSettings({ dailyGoal: g })}
                    className={`h-9 rounded-lg text-sm font-semibold cursor-pointer ${user.dailyGoal === g ? 'bg-ls-text text-ls-bg' : 'bg-white/10 hover:bg-white/15'}`}
                  >
                    {g} reels
                  </button>
                ))}
              </div>
            </div>
            <Toggle label="Daily reminder" sub={user.reminderTime} on={user.remindersEnabled} onChange={() => updateSettings({ remindersEnabled: !user.remindersEnabled })} />
            {user.remindersEnabled && (
              <div className="px-4 pb-3">
                <input
                  type="time"
                  value={user.reminderTime}
                  onChange={(e) => updateSettings({ reminderTime: e.target.value })}
                  className="h-9 rounded-lg bg-white/10 px-3 text-sm [color-scheme:dark]"
                  aria-label="Reminder time"
                />
              </div>
            )}
            <Toggle label="Captions" on={user.captionsEnabled} onChange={() => updateSettings({ captionsEnabled: !user.captionsEnabled })} />
          </Group>
          <Group title="Data and account">
            <Row icon={<Download size={22} />} label="Download your data" onClick={handleExport} />
            {showAdmin && (
              <Link href="/admin" className="flex items-center gap-4 px-4 py-3.5 hover:bg-white/5">
                <Shield size={22} /> <span className="flex-1 text-[15px]">Admin</span> <ChevronRight size={18} className="text-ls-muted" />
              </Link>
            )}
          </Group>
          <Group title="Account">
            {isGuest ? (
              <div className="px-4 py-3">
                <p className="text-sm text-ls-muted">You are a guest. Progress stays on this device only, and making lessons needs an account.</p>
                <button
                  type="button"
                  onClick={() => {
                    setMenuOpen(false);
                    onNeedAccount?.();
                  }}
                  className="mt-3 h-10 px-5 rounded-full bg-ls-accent text-ls-ink text-sm font-bold cursor-pointer"
                >
                  Create an account
                </button>
              </div>
            ) : (
              <>
                <div className="px-4 py-3 text-sm">
                  <p className="text-ls-muted">Signed in as</p>
                  <p className="font-semibold">{user.email}</p>
                  <p className="mt-1 text-xs text-ls-faint">Your progress is saved to this account and follows you to any device.</p>
                </div>
                {!pwOpen ? (
                  <Row icon={<KeyRound size={22} />} label="Change password" onClick={() => setPwOpen(true)} />
                ) : (
                  <form onSubmit={changePassword} className="px-4 py-3 space-y-2">
                    <input type="password" value={pwCurrent} onChange={(e) => setPwCurrent(e.target.value)} placeholder="Current password" autoComplete="current-password" className={inputCls} />
                    <input type="password" value={pwNext} onChange={(e) => setPwNext(e.target.value)} placeholder="New password (8+ characters)" autoComplete="new-password" className={inputCls} />
                    <div className="flex gap-2">
                      <button type="submit" disabled={!pwCurrent || pwNext.length < 8} className="flex-1 h-9 rounded-full bg-ls-accent text-ls-ink text-sm font-bold disabled:opacity-40 cursor-pointer">Save</button>
                      <button type="button" onClick={() => setPwOpen(false)} className="flex-1 h-9 rounded-full bg-white/10 text-sm font-semibold cursor-pointer">Cancel</button>
                    </div>
                  </form>
                )}
              </>
            )}
          </Group>
          {accountError && <p className="px-4 pb-2 text-sm text-ls-danger" role="alert">{accountError}</p>}
          <div className="border-t border-white/10 py-1 pb-[max(8px,env(safe-area-inset-bottom))]">
            <button type="button" onClick={() => signOut()} className="w-full flex items-center gap-4 px-4 py-3.5 text-[15px] text-ls-accent hover:bg-white/5 cursor-pointer">
              <LogOut size={22} /> {isGuest ? 'Leave guest mode' : 'Log out'}
            </button>
            {!confirmDelete ? (
              <button type="button" onClick={() => setConfirmDelete(true)} className="w-full flex items-center gap-4 px-4 py-3.5 text-[15px] text-ls-danger hover:bg-white/5 cursor-pointer">
                <Trash2 size={22} /> {isGuest ? 'Clear guest data' : 'Delete account'}
              </button>
            ) : (
              <div className="px-4 py-3 space-y-2">
                <p className="text-sm text-ls-muted">
                  {isGuest
                    ? 'This clears your streak, saves and progress on this device.'
                    : 'This deletes your account and its saved progress everywhere. Lessons you helped make stay published with your name. It cannot be undone.'}
                </p>
                {!isGuest && (
                  <input type="password" value={delPassword} onChange={(e) => setDelPassword(e.target.value)} placeholder="Your password" autoComplete="current-password" className={inputCls} />
                )}
                <div className="flex gap-2">
                  <button type="button" onClick={removeAccount} disabled={!isGuest && !delPassword} className="flex-1 h-9 rounded-full bg-ls-danger text-ls-ink text-sm font-bold disabled:opacity-40 cursor-pointer">
                    {isGuest ? 'Clear everything' : 'Delete my account'}
                  </button>
                  <button type="button" onClick={() => setConfirmDelete(false)} className="flex-1 h-9 rounded-full bg-white/10 text-sm font-semibold cursor-pointer">Cancel</button>
                </div>
              </div>
            )}
          </div>
        </Sheet>
      )}
    </div>
  );
}

const inputCls = 'w-full rounded-lg bg-ls-bg border border-white/15 px-3 py-2.5 text-sm outline-none focus:border-white/40';

function Field({ label, children }: { label: string; children: React.ReactNode }) {
  return (
    <label className="block">
      <span className="block text-xs text-ls-muted mb-1">{label}</span>
      {children}
    </label>
  );
}

function Group({ title, children }: { title: string; children: React.ReactNode }) {
  return (
    <div className="border-t border-white/10 first:border-t-0 py-1">
      <p className="px-4 pt-3 pb-1 text-sm font-semibold text-ls-muted">{title}</p>
      {children}
    </div>
  );
}

function Row({ icon, label, detail, onClick }: { icon: React.ReactNode; label: string; detail?: string; onClick: () => void }) {
  return (
    <button type="button" onClick={onClick} className="w-full flex items-center gap-4 px-4 py-3.5 hover:bg-white/5 cursor-pointer text-left">
      {icon}
      <span className="flex-1 text-[15px]">{label}</span>
      {detail && <span className="text-sm text-ls-muted">{detail}</span>}
      <ChevronRight size={18} className="text-ls-muted" />
    </button>
  );
}

function Toggle({ label, sub, on, onChange }: { label: string; sub?: string; on: boolean; onChange: () => void }) {
  return (
    <button type="button" onClick={onChange} role="switch" aria-checked={on} className="w-full flex items-center gap-4 px-4 py-3 hover:bg-white/5 cursor-pointer text-left">
      <span className="flex-1">
        <span className="block text-[15px]">{label}</span>
        {sub && on && <span className="block text-xs text-ls-muted">{sub}</span>}
      </span>
      <span className={`relative h-[26px] w-[44px] rounded-full transition-colors ${on ? 'bg-ls-accent text-ls-ink' : 'bg-ls-faint/60'}`}>
        <span className={`absolute top-[3px] h-5 w-5 rounded-full bg-white transition-all ${on ? 'left-[21px]' : 'left-[3px]'}`} />
      </span>
    </button>
  );
}
