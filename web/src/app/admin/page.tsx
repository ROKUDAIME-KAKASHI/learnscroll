'use client';

import React, { useCallback, useMemo, useState } from 'react';
import Link from 'next/link';
import { ArrowLeft, RefreshCw } from 'lucide-react';
import type { PublicRequest } from '@/lib/requestTypes';
import { useApp } from '@/lib/store';
import { useCatalog, timeAgo } from '@/lib/catalog';
import { useNow } from '@/lib/studio';
import { useToast } from '@/components/ui/Toast';
import { AppMark } from '@/components/ui/Wordmark';
import { useAdminData, type Overview } from '@/components/admin/useAdminData';
import { UnlockCard } from '@/components/admin/UnlockCard';
import { OverviewTab, stuckRequests, isStudioError } from '@/components/admin/OverviewTab';
import { RequestsTab, type RequestAction } from '@/components/admin/RequestsTab';
import { LessonsTab } from '@/components/admin/LessonsTab';
import { ReportsTab } from '@/components/admin/ReportsTab';
import { PeopleTab } from '@/components/admin/PeopleTab';
import { Badge } from '@/components/admin/ui';

type Tab = 'overview' | 'requests' | 'lessons' | 'reports' | 'people';

export default function AdminPage() {
  const { state, hydrated } = useApp();
  const { posters } = useCatalog();
  const { toast, show } = useToast();
  const { token, gate, overview, requests, loading, call, reload, unlock } = useAdminData();

  const titles = useMemo(() => {
    const m = new Map<string, string>();
    for (const c of state.clips) m.set(c.id, c.title);
    for (const r of requests) m.set(r.id, r.title);
    return m;
  }, [state.clips, requests]);
  const titleFor = useCallback((id: string) => titles.get(id) ?? id, [titles]);

  const posterFor = useCallback(
    (id: string): string | null =>
      overview?.lessons.find((l) => l.id === id)?.poster ?? requests.find((r) => r.id === id)?.posterUrl ?? posters[id] ?? null,
    [overview, requests, posters],
  );

  // POST helper: toast on failure, reload on success
  const post = useCallback(
    async (url: string, body: unknown, ok: string): Promise<boolean> => {
      try {
        const res = await call(url, body);
        if (!res.ok) {
          show(res.status === 401 ? 'Admin access needed' : 'Could not save that change');
          return false;
        }
        show(ok);
        await reload();
        return true;
      } catch {
        show('Network problem. Try again.');
        return false;
      }
    },
    [call, reload, show],
  );

  const onAct = useCallback(
    async (id: string, action: RequestAction, note?: string) => {
      const msg: Record<RequestAction, string> = {
        approve: 'Approved. The studio picks it up next.',
        decline: 'Declined',
        requeue: 'Back in the queue',
        delete: 'Deleted',
      };
      await post('/api/admin/requests', { id, action, note }, msg[action]);
    },
    [post],
  );

  const loadBrief = useCallback(
    async (id: string) => {
      const res = await call(`/api/admin/requests?brief=${encodeURIComponent(id)}`);
      return res.ok ? (((await res.json()) as { brief?: string }).brief ?? '') : '';
    },
    [call],
  );

  const onHide = useCallback(
    async (clipId: string, hide: boolean) => {
      await post('/api/admin/overview', { action: hide ? 'hide' : 'unhide', clipId }, hide ? 'Hidden from the feed' : 'Back in the feed');
    },
    [post],
  );

  const onResolve = useCallback(
    async (id: string, resolution: 'dismissed' | 'hidden') => {
      await post('/api/admin/overview', { action: 'resolve_report', id, resolution }, resolution === 'hidden' ? 'Lesson hidden' : 'Report dismissed');
    },
    [post],
  );

  if (!hydrated || gate === 'checking') {
    return (
      <div className="min-h-dvh flex items-center justify-center bg-ls-bg">
        <AppMark className="scale-150" />
      </div>
    );
  }

  if (gate === 'locked' || !overview) {
    return <UnlockCard hadToken={Boolean(token)} onUnlock={unlock} />;
  }

  return (
    <Dashboard
      overview={overview}
      requests={requests}
      loading={loading}
      reload={reload}
      toast={toast}
      titleFor={titleFor}
      posterFor={posterFor}
      onAct={onAct}
      loadBrief={loadBrief}
      onHide={onHide}
      onResolve={onResolve}
    />
  );
}

function Dashboard({
  overview,
  requests,
  loading,
  reload,
  toast,
  titleFor,
  posterFor,
  onAct,
  loadBrief,
  onHide,
  onResolve,
}: {
  overview: Overview;
  requests: PublicRequest[];
  loading: boolean;
  reload: () => Promise<void>;
  toast: React.ReactNode;
  titleFor: (id: string) => string;
  posterFor: (id: string) => string | null;
  onAct: (id: string, action: RequestAction, note?: string) => Promise<void>;
  loadBrief: (id: string) => Promise<string>;
  onHide: (clipId: string, hide: boolean) => Promise<void>;
  onResolve: (id: string, resolution: 'dismissed' | 'hidden') => Promise<void>;
}) {
  const [tab, setTab] = useState<Tab>('overview');
  const now = useNow(requests.some((r) => r.status === 'in_production'));
  const { studio } = overview;
  const waiting = overview.counts.pending_review;
  const openReports = overview.reports.filter((r) => !r.resolvedAt).length;
  const attention = stuckRequests(requests, now).length + requests.filter(isStudioError).length;

  const tabs: { key: Tab; label: string; count?: number; tone?: 'danger' | 'spark' }[] = [
    { key: 'overview', label: 'Overview', count: attention, tone: 'spark' },
    { key: 'requests', label: 'Requests', count: waiting },
    { key: 'lessons', label: 'Lessons' },
    { key: 'reports', label: 'Reports', count: openReports },
    { key: 'people', label: 'People' },
  ];

  return (
    <div className="min-h-dvh bg-ls-bg text-ls-text pb-16">
      <header className="sticky top-0 z-30 bg-ls-bg/95 backdrop-blur border-b border-ls-line">
        <div className="max-w-[935px] mx-auto px-4 h-[52px] flex items-center gap-3">
          <Link href="/" className="hover:opacity-70" aria-label="Back to the app">
            <ArrowLeft size={24} />
          </Link>
          <h1 className="text-base font-bold">Admin</h1>
          <span
            className="ml-1 min-w-0 flex-1 inline-flex items-center gap-1.5 text-xs text-ls-muted truncate"
            title={studio.busyWith ? `Making ${studio.busyWith}` : undefined}
          >
            <span className={`h-2 w-2 shrink-0 rounded-full ${studio.online ? 'bg-ls-accent' : 'bg-ls-faint'}`} />
            <span className="truncate">
              Studio {studio.online ? 'online' : 'offline'}
              {studio.mode === 'remote' && studio.lastSeen ? ` · last seen ${timeAgo(studio.lastSeen)} ago` : ''}
              {studio.busyWith ? ` · busy with ${studio.busyWith}` : ''}
            </span>
          </span>
          <button
            type="button"
            onClick={() => reload()}
            aria-label="Refresh"
            title="Refresh"
            className="h-9 w-9 rounded-full hover:bg-ls-raised flex items-center justify-center cursor-pointer"
          >
            <RefreshCw size={17} className={loading ? 'animate-spin' : ''} />
          </button>
        </div>
        <nav className="max-w-[935px] mx-auto px-4 flex gap-6 overflow-x-auto no-scrollbar" aria-label="Admin sections">
          {tabs.map((t) => (
            <button
              key={t.key}
              type="button"
              onClick={() => setTab(t.key)}
              aria-current={tab === t.key ? 'page' : undefined}
              className={`h-11 shrink-0 inline-flex items-center gap-1.5 text-sm font-semibold border-b-2 cursor-pointer ${
                tab === t.key ? 'border-ls-text text-ls-text' : 'border-transparent text-ls-faint hover:text-ls-muted'
              }`}
            >
              {t.label}
              <Badge n={t.count ?? 0} tone={t.tone} />
            </button>
          ))}
        </nav>
      </header>

      <main className="max-w-[935px] mx-auto px-4 pt-4">
        {tab === 'overview' && (
          <OverviewTab
            studio={studio}
            counts={overview.counts}
            lessons={overview.lessons}
            requests={requests}
            reports={overview.reports}
            timingStats={overview.timingStats}
            tokenStats={overview.tokenStats}
            now={now}
            onAct={onAct}
            loadBrief={loadBrief}
            titleFor={titleFor}
            posterFor={posterFor}
            onResolve={onResolve}
            goto={setTab}
          />
        )}
        {tab === 'requests' && (
          <RequestsTab
            requests={requests}
            studio={studio}
            now={now}
            onAct={onAct}
            loadBrief={loadBrief}
            initialFilter={waiting > 0 ? 'review' : 'all'}
          />
        )}
        {tab === 'lessons' && <LessonsTab lessons={overview.lessons} titleFor={titleFor} onHide={onHide} />}
        {tab === 'reports' && <ReportsTab reports={overview.reports} titleFor={titleFor} posterFor={posterFor} onResolve={onResolve} />}
        {tab === 'people' && <PeopleTab people={overview.people} />}
      </main>
      {toast}
    </div>
  );
}
