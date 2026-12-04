'use client';

import React, { useCallback, useEffect, useState } from 'react';
import Link from 'next/link';
import { Bell, CirclePlay, Compass, Ellipsis, MessageCircle, Plus, Shield, Sun } from 'lucide-react';
import { useApp } from '@/lib/store';
import { NEED_ACCOUNT_EVENT, useSocial } from '@/lib/social';
import { SocialProvider } from '@/components/SocialProvider';
import { useShowAdminLink } from '@/lib/useAdminLink';
import { AuthScreen } from '@/components/AuthScreen';
import { OnboardingFlow } from '@/components/OnboardingFlow';
import { ForYouView } from '@/components/ForYouView';
import { SearchView } from '@/components/SearchView';
import { ReelsFeed } from '@/components/ReelsFeed';
import { ProgressView } from '@/components/ProgressView';
import { SettingsView } from '@/components/SettingsView';
import { PersonProfileView } from '@/components/PersonProfileView';
import { CreateView } from '@/components/CreateView';
import { Avatar } from '@/components/ui/Avatar';
import { AppMark, Wordmark } from '@/components/ui/Wordmark';
import type { TabKey } from '@/lib/nav';
import { ProfileNavProvider, readProfileParam, useProfileNavController } from '@/lib/profileNav';
import { handleFor } from '@/lib/catalog';

export default function HomePage() {
  const { state, hydrated } = useApp();

  if (!hydrated) {
    return (
      <div className="min-h-dvh flex items-center justify-center bg-ls-bg">
        <AppMark className="scale-150" />
      </div>
    );
  }

  if (!state.user) return <AuthScreen />;
  if (!state.user.onboarded) return <OnboardingFlow />;

  // keyed by account, so every sign-in starts fresh on Home
  return (
    <SocialProvider key={state.user.email}>
      <AppShell />
    </SocialProvider>
  );
}

function AppShell() {
  const { state, isGuest } = useApp();
  const showAdmin = useShowAdminLink();
  const [wantsAccount, setWantsAccount] = useState(false);
  const ownName = state.user?.displayName || 'Learner';
  const ownHandle = (state.user?.username?.trim() || handleFor(ownName)).replace(/^@+/, '');
  const [activeTab, setActiveTab] = useState<TabKey>(() => {
    // a ?u=<own name or handle> deep link lands on your own profile tab
    const u = readProfileParam()?.toLowerCase();
    return u && (u === ownName.trim().toLowerCase() || u === ownHandle.toLowerCase()) ? 'profile' : 'home';
  });
  const [moreOpen, setMoreOpen] = useState(false);
  const { unread, unreadMessages, openInbox } = useSocial();
  const anyUnread = unread + unreadMessages > 0;

  // guests who try to write (comment, message) get sent to the sign-up screen
  useEffect(() => {
    const ask = () => setWantsAccount(true);
    window.addEventListener(NEED_ACCOUNT_EVENT, ask);
    return () => window.removeEventListener(NEED_ACCOUNT_EVENT, ask);
  }, []);

  const showOwnProfile = useCallback(() => {
    setActiveTab('profile');
    setMoreOpen(false);
    if (typeof window !== 'undefined') window.scrollTo({ top: 0 });
  }, []);
  const profileNav = useProfileNavController({ ownName, ownHandle, onOwn: showOwnProfile });
  const { viewing: viewingPerson, back: closeProfile, clear: clearProfile } = profileNav;

  const go = useCallback((tab: TabKey) => {
    clearProfile();
    setActiveTab(tab);
    setMoreOpen(false);
    if (typeof window !== 'undefined') {
      window.scrollTo({ top: 0 });
      // tapping the Watch tab itself starts a fresh feed, not the last deep-linked reel
      if (tab === 'reels' && window.location.search.includes('clip=')) {
        const url = new URL(window.location.href);
        url.searchParams.delete('clip');
        window.history.replaceState({}, '', url.toString());
      }
    }
  }, [clearProfile]);

  const openReels = useCallback((clipId?: string) => {
    clearProfile();
    if (typeof window !== 'undefined') {
      const url = new URL(window.location.href);
      if (clipId) url.searchParams.set('clip', clipId);
      else url.searchParams.delete('clip');
      window.history.replaceState({}, '', url.toString());
    }
    setActiveTab('reels');
  }, [clearProfile]);

  const name = ownName;
  const isReels = activeTab === 'reels' && !viewingPerson;

  if (wantsAccount && isGuest) {
    return (
      <div className="relative">
        <button
          type="button"
          onClick={() => setWantsAccount(false)}
          className="fixed top-4 right-4 z-50 h-10 px-4 rounded-full bg-ls-raised text-sm font-semibold cursor-pointer"
        >
          Back to the app
        </button>
        <AuthScreen initialMode="signup" />
      </div>
    );
  }

  const icon = (tab: TabKey, size = 22) => {
    const on = activeTab === tab;
    const sw = on ? 2.4 : 1.8;
    switch (tab) {
      case 'home':
        return <Sun size={size} strokeWidth={sw} />;
      case 'search':
        return <Compass size={size} strokeWidth={sw} />;
      case 'create':
        return <Plus size={size} strokeWidth={2.6} />;
      case 'reels':
        return <CirclePlay size={size} strokeWidth={sw} />;
      case 'activity':
        return <Bell size={size} strokeWidth={sw} />;
      case 'profile':
        return (
          <span className={`inline-flex rounded-[36%] p-[2px] ${on ? 'bg-ls-accent' : ''}`}>
            <Avatar name={name} size={size - (on ? 4 : 0)} />
          </span>
        );
    }
  };

  const labels: Record<TabKey, string> = {
    home: 'Today',
    search: 'Explore',
    create: 'Create',
    reels: 'Watch',
    activity: 'Updates',
    profile: 'Me',
  };
  const sideItems: TabKey[] = ['home', 'search', 'reels', 'activity', 'create', 'profile'];
  const dockItems: TabKey[] = ['home', 'search', 'create', 'reels', 'profile'];

  return (
    <div className="min-h-dvh bg-ls-bg text-ls-text">
      {/* Desktop / tablet: slim rail (icons on md, icons + labels on xl) */}
      <nav
        className="hidden md:flex fixed inset-y-0 left-0 z-40 w-[76px] xl:w-[232px] flex-col bg-ls-surface border-r border-ls-line px-3 pt-5 pb-4"
        aria-label="Main"
      >
        <button type="button" onClick={() => go('home')} className="h-14 px-2.5 mb-4 flex items-center gap-2.5 cursor-pointer" aria-label="LearnScroll home">
          <AppMark size={30} />
          <Wordmark className="hidden xl:inline text-[22px]" />
        </button>
        <div className="flex flex-col gap-1">
          {sideItems.map((key) => {
            const on = activeTab === key;
            return (
              <button
                key={key}
                type="button"
                onClick={() => go(key)}
                className={`relative flex items-center gap-3.5 rounded-xl px-3 h-12 transition cursor-pointer ${
                  on ? 'bg-ls-raised text-ls-text font-semibold' : 'text-ls-muted hover:bg-ls-hover hover:text-ls-text'
                }`}
                aria-current={on ? 'page' : undefined}
                title={labels[key]}
              >
                {on && <span className="absolute left-0 top-3 bottom-3 w-[3px] rounded-full bg-ls-accent" aria-hidden="true" />}
                <span className={`relative ${on && key !== 'profile' ? 'text-ls-accent' : ''}`}>
                  {icon(key)}
                  {key === 'activity' && unread > 0 && <UnreadDot />}
                </span>
                <span className="hidden xl:inline text-[15px]">{labels[key]}</span>
              </button>
            );
          })}
          <button
            type="button"
            onClick={() => (isGuest ? setWantsAccount(true) : openInbox())}
            className="relative flex items-center gap-3.5 rounded-xl px-3 h-12 transition cursor-pointer text-ls-muted hover:bg-ls-hover hover:text-ls-text"
            title="Messages"
          >
            <span className="relative">
              <MessageCircle size={22} strokeWidth={1.8} />
              {unreadMessages > 0 && <UnreadDot />}
            </span>
            <span className="hidden xl:inline text-[15px]">Messages</span>
          </button>
        </div>
        <div className="mt-auto relative">
          <button
            type="button"
            onClick={() => go('activity')}
            className="hidden xl:block w-full mb-2 rounded-xl border border-ls-line p-3 text-left hover:bg-ls-hover cursor-pointer"
          >
            <p className="font-display text-2xl font-bold leading-none">
              {state.streak.currentStreak}
              <span className="text-sm font-semibold text-ls-muted"> day streak</span>
            </p>
            <p className="mt-1 text-xs text-ls-muted">{state.xp ?? 0} XP earned</p>
          </button>
          {showAdmin && moreOpen && (
            <div className="absolute bottom-14 left-0 w-[240px] rounded-2xl bg-ls-raised border border-ls-line shadow-2xl p-1.5 animate-[fade-in_0.12s_ease-out]">
              <Link href="/admin" className="flex items-center gap-3 rounded-xl px-3 py-3 text-sm hover:bg-white/5">
                <Shield size={18} /> Admin
              </Link>
            </div>
          )}
          {showAdmin && (
            <button
              type="button"
              onClick={() => setMoreOpen((o) => !o)}
              className="w-full flex items-center gap-3.5 rounded-xl px-3 h-12 text-ls-muted hover:bg-ls-hover hover:text-ls-text transition cursor-pointer"
              aria-expanded={moreOpen}
            >
              <Ellipsis size={22} />
              <span className="hidden xl:inline text-[15px]">More</span>
            </button>
          )}
        </div>
      </nav>

      <ProfileNavProvider value={profileNav.value}>
      <main className={`md:ml-[76px] xl:ml-[232px] ${isReels ? 'h-[calc(100dvh-84px)] md:h-dvh overflow-hidden' : 'pb-[100px] md:pb-0'}`}>
        {viewingPerson && <PersonProfileView key={viewingPerson.toLowerCase()} name={viewingPerson} onBack={closeProfile} onOpenReels={openReels} />}
        {activeTab === 'home' && <div hidden={Boolean(viewingPerson)}><ForYouView onOpenReels={openReels} onNavigate={go} /></div>}
        {activeTab === 'search' && <div hidden={Boolean(viewingPerson)}><SearchView onOpenReels={openReels} /></div>}
        {activeTab === 'create' && <div hidden={Boolean(viewingPerson)}><CreateView onNeedAccount={() => setWantsAccount(true)} /></div>}
        {!viewingPerson && activeTab === 'reels' && <ReelsFeed onCreate={() => go('create')} />}
        {activeTab === 'activity' && <div hidden={Boolean(viewingPerson)}><ProgressView onBack={() => go('home')} onOpenReels={openReels} /></div>}
        {activeTab === 'profile' && <div hidden={Boolean(viewingPerson)}><SettingsView onOpenReels={openReels} onNavigate={go} onNeedAccount={() => setWantsAccount(true)} /></div>}
      </main>
      </ProfileNavProvider>

      {/* Phone: floating dock with labels and a raised Create button */}
      <nav
        className="md:hidden fixed bottom-0 inset-x-0 z-40 px-3 pb-[max(10px,env(safe-area-inset-bottom))] pt-2 bg-gradient-to-t from-ls-bg via-ls-bg/90 to-transparent"
        aria-label="Main"
      >
        <div className="max-w-md mx-auto h-[64px] rounded-[22px] bg-ls-surface/95 backdrop-blur border border-ls-line grid grid-cols-5 items-center px-1 shadow-[0_8px_30px_rgba(0,0,0,0.45)]">
          {dockItems.map((key) => {
            const on = activeTab === key;
            if (key === 'create') {
              return (
                <button
                  key={key}
                  type="button"
                  onClick={() => go(key)}
                  className="mx-auto h-12 w-12 rounded-[16px] bg-ls-accent text-ls-ink flex items-center justify-center shadow-[0_6px_18px_rgba(198,244,94,0.35)] active:scale-90 transition-transform cursor-pointer"
                  aria-label="Create"
                  aria-current={on ? 'page' : undefined}
                >
                  {icon(key, 24)}
                </button>
              );
            }
            return (
              <button
                key={key}
                type="button"
                onClick={() => go(key)}
                className={`flex flex-col items-center justify-center gap-1 h-full cursor-pointer active:scale-90 transition-transform ${on ? 'text-ls-accent' : 'text-ls-muted'}`}
                aria-label={labels[key]}
                aria-current={on ? 'page' : undefined}
              >
                <span className="relative">
                  {icon(key)}
                  {key === 'profile' && anyUnread && <UnreadDot />}
                </span>
                <span className={`text-[10px] leading-none ${on ? 'font-bold' : 'font-medium'}`}>{labels[key]}</span>
              </button>
            );
          })}
        </div>
      </nav>
    </div>
  );
}

/** Small "something new" dot on top of a nav icon. */
function UnreadDot() {
  return <span className="absolute -top-0.5 -right-1 h-2.5 w-2.5 rounded-full bg-ls-accent ring-2 ring-ls-surface" aria-label="New" />;
}
