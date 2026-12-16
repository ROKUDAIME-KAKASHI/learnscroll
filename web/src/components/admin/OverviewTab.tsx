'use client';

import React from 'react';
import { AlertTriangle, CheckCircle2, Flag, Hourglass, RotateCcw } from 'lucide-react';
import type { AgentTokens, PublicRequest, RequestStatus, StudioInfo, TimingKey, TimingStats, TokenStats } from '@/lib/requestTypes';
import { STATUS_DOT } from '@/lib/studio';
import { Card } from './ui';
import { RequestRow, type RequestAction } from './RequestsTab';
import { ReportRow } from './ReportsTab';
import type { AdminLesson, AdminReport } from './useAdminData';

export const STUCK_MIN = 45;

/** Requests the studio has been building for too long (it probably crashed or stopped). */
export function stuckRequests(requests: PublicRequest[], now: number): PublicRequest[] {
  return requests.filter((r) => r.status === 'in_production' && r.startedAt && now - new Date(r.startedAt).getTime() > STUCK_MIN * 60000);
}

export function isStudioError(r: PublicRequest): boolean {
  return r.status === 'declined' && /studio error/i.test(r.note ?? '');
}

export function OverviewTab({
  studio,
  counts,
  lessons,
  requests,
  reports,
  timingStats,
  tokenStats,
  now,
  onAct,
  loadBrief,
  titleFor,
  posterFor,
  onResolve,
  goto,
}: {
  studio: StudioInfo;
  counts: Record<RequestStatus, number>;
  lessons: AdminLesson[];
  requests: PublicRequest[];
  reports: AdminReport[];
  timingStats?: TimingStats;
  tokenStats?: TokenStats;
  now: number;
  onAct: (id: string, action: RequestAction, note?: string) => Promise<void>;
  loadBrief: (id: string) => Promise<string>;
  titleFor: (id: string) => string;
  posterFor: (id: string) => string | null;
  onResolve: (id: string, resolution: 'dismissed' | 'hidden') => Promise<void>;
  goto: (tab: 'requests' | 'reports') => void;
}) {
  const review = requests.filter((r) => r.status === 'pending_review');
  const stuck = stuckRequests(requests, now);
  const errors = requests.filter(isStudioError);
  const openReports = reports.filter((r) => !r.resolvedAt);
  const totalViews = lessons.reduce((n, l) => n + l.views, 0);
  const attention = review.length + stuck.length + errors.length + openReports.length;

  const tiles: { label: string; value: number; status?: RequestStatus }[] = [
    { label: 'Waiting for review', value: counts.pending_review, status: 'pending_review' },
    { label: 'In line', value: counts.queued, status: 'queued' },
    { label: 'Being made', value: counts.in_production, status: 'in_production' },
    { label: 'Live', value: counts.published, status: 'published' },
    { label: 'Declined', value: counts.declined, status: 'declined' },
    { label: 'Total lesson views', value: totalViews },
  ];

  return (
    <div className="space-y-5">
      <div className="grid grid-cols-2 sm:grid-cols-3 gap-2.5">
        {tiles.map((t) => (
          <Card key={t.label} className="!p-3.5">
            <p className="font-display text-2xl font-bold tabular-nums">{t.value.toLocaleString()}</p>
            <p className="mt-0.5 text-xs text-ls-muted flex items-center gap-1.5">
              {t.status && <span className={`h-2 w-2 rounded-full ${STATUS_DOT[t.status]}`} />}
              {t.label}
            </p>
          </Card>
        ))}
      </div>

      <Card>
        <p className="text-sm font-bold flex items-center gap-2">
          <span className={`h-2.5 w-2.5 rounded-full ${studio.online ? 'bg-ls-accent' : 'bg-ls-faint'}`} />
          Studio {studio.online ? 'online' : 'offline'}
          {studio.busyWith && <span className="font-normal text-ls-muted">· making &ldquo;{studio.busyWith}&rdquo;</span>}
        </p>
        <ul className="mt-2 space-y-1 text-sm text-ls-muted">
          <li>{studio.queueLength} in line</li>
          <li>
            Typical build time: about {Math.max(1, Math.round(studio.typicalBuildSec / 60))} min
            {studio.sampleSize > 0 ? ` (from the last ${studio.sampleSize})` : ' (default, no finished lessons yet)'}
          </li>
          <li>
            Review is <span className="font-semibold text-ls-text">{studio.reviewRequired ? 'on' : 'off'}</span>.{' '}
            {studio.reviewRequired ? 'New requests wait for you to approve them.' : 'Requests go straight to the studio.'} This is controlled by the
            LS_REVIEW_REQUESTS setting on Vercel (1 = on, 0 = off).
          </li>
        </ul>
      </Card>

      <TimingCard stats={timingStats} />
      <TokenCard stats={tokenStats} />

      <section>
        <h2 className="text-sm font-bold flex items-center gap-2 mb-1">
          <AlertTriangle size={16} className="text-ls-spark" /> Needs attention
          {attention > 0 && <span className="text-ls-muted font-normal">({attention})</span>}
        </h2>
        {attention === 0 ? (
          <p className="py-8 text-center text-sm text-ls-muted flex flex-col items-center gap-2">
            <CheckCircle2 size={22} className="text-ls-accent" /> All clear. Nothing needs you right now.
          </p>
        ) : (
          <div className="divide-y divide-ls-line">
            {review.length > 0 && (
              <Group title={`Waiting for review (${review.length})`} icon={<Hourglass size={13} />}>
                {review.map((r) => <RequestRow key={r.id} r={r} studio={studio} now={now} onAct={onAct} loadBrief={loadBrief} />)}
              </Group>
            )}
            {stuck.length > 0 && (
              <Group title={`Stuck in production for over ${STUCK_MIN} min (${stuck.length})`} icon={<AlertTriangle size={13} />}>
                {stuck.map((r) => <RequestRow key={r.id} r={r} studio={studio} now={now} onAct={onAct} loadBrief={loadBrief} />)}
              </Group>
            )}
            {errors.length > 0 && (
              <Group title={`Studio errors (${errors.length})`} icon={<RotateCcw size={13} />}>
                {errors.map((r) => <RequestRow key={r.id} r={r} studio={studio} now={now} onAct={onAct} loadBrief={loadBrief} />)}
              </Group>
            )}
            {openReports.length > 0 && (
              <Group title={`Open reports (${openReports.length})`} icon={<Flag size={13} />}>
                {openReports.slice(0, 5).map((rep) => (
                  <ReportRow key={rep.id} rep={rep} titleFor={titleFor} posterFor={posterFor} onResolve={onResolve} />
                ))}
                {openReports.length > 5 && (
                  <li className="py-2 list-none">
                    <button type="button" onClick={() => goto('reports')} className="text-xs text-ls-accent hover:underline cursor-pointer">
                      See all {openReports.length} reports
                    </button>
                  </li>
                )}
              </Group>
            )}
          </div>
        )}
      </section>
    </div>
  );
}

function Group({ title, icon, children }: { title: string; icon: React.ReactNode; children: React.ReactNode }) {
  return (
    <div className="py-3">
      <p className="text-xs font-semibold text-ls-muted flex items-center gap-1.5 mb-1">
        {icon} {title}
      </p>
      <ul className="divide-y divide-ls-line">{children}</ul>
    </div>
  );
}

const TIMING_ROWS: { key: TimingKey; label: string }[] = [
  { key: 'script', label: 'Script' },
  { key: 'animating', label: 'Animating' },
  { key: 'waiting_render', label: 'Waiting for render' },
  { key: 'voice', label: 'Voice' },
  { key: 'captions', label: 'Captions' },
  { key: 'rendering', label: 'Rendering' },
  { key: 'publishing', label: 'Publishing' },
];

function fmtSec(s: number): string {
  const n = Math.round(s);
  if (n < 60) return `${n}s`;
  const m = Math.floor(n / 60);
  return `${m}m ${String(n % 60).padStart(2, '0')}s`;
}

function TimingCard({ stats }: { stats?: TimingStats }) {
  const avg = stats?.avg ?? {};
  const rows = TIMING_ROWS.filter((r) => typeof avg[r.key] === 'number');
  const max = Math.max(1, ...rows.map((r) => avg[r.key] ?? 0));
  return (
    <Card>
      <p className="text-sm font-bold">Where the time goes</p>
      {!stats || stats.count === 0 || rows.length === 0 ? (
        <p className="mt-2 text-sm text-ls-muted">No timed lessons yet. Timings appear after the next lesson is made.</p>
      ) : (
        <>
          <p className="mt-0.5 text-xs text-ls-muted">{stats.count === 1 ? 'From the last timed lesson' : `Average over the last ${stats.count} timed lessons`}</p>
          <ul className="mt-3 space-y-2">
            {rows.map((r) => {
              const v = avg[r.key] ?? 0;
              return (
                <li key={r.key} className="text-sm">
                  <div className="flex justify-between gap-3">
                    <span className="text-ls-muted">{r.label}</span>
                    <span className="tabular-nums font-semibold">{fmtSec(v)}</span>
                  </div>
                  <div className="mt-1 h-2 rounded-full bg-ls-raised overflow-hidden">
                    <div className="h-full rounded-full bg-ls-accent" style={{ width: `${Math.max(2, (v / max) * 100)}%` }} />
                  </div>
                </li>
              );
            })}
          </ul>
          <div className="mt-3 pt-3 border-t border-ls-line space-y-1 text-sm">
            {typeof avg.total === 'number' && (
              <p className="flex justify-between gap-3">
                <span className="text-ls-muted">Total per lesson</span>
                <span className="tabular-nums font-bold">{fmtSec(avg.total)}</span>
              </p>
            )}
            {typeof avg.voice_early === 'number' && (
              <p className="flex justify-between gap-3">
                <span className="text-ls-muted">voice (recorded during animation)</span>
                <span className="tabular-nums font-semibold">{fmtSec(avg.voice_early)}</span>
              </p>
            )}
          </div>
        </>
      )}
    </Card>
  );
}

function fmtTokens(n: number): string {
  if (n >= 1_000_000) return `${(n / 1_000_000).toFixed(1)}M`;
  if (n >= 1000) return `${Math.round(n / 1000)}k`;
  return String(n);
}

const TOKEN_ROWS: { key: keyof AgentTokens; label: string; hint: string }[] = [
  { key: 'fresh', label: 'Fresh input', hint: 'new text the agent read' },
  { key: 'cached', label: 'Re-read input', hint: 'the conversation re-sent on every call' },
  { key: 'output', label: 'Output', hint: 'what the agent wrote, incl. thinking' },
];

/** Agent token use per video (agy only), from the studio worker's report. */
function TokenCard({ stats }: { stats?: TokenStats }) {
  const total = (t: AgentTokens) => t.fresh + t.cached + t.output;
  return (
    <Card>
      <p className="text-sm font-bold">Tokens per video</p>
      {!stats || stats.count === 0 ? (
        <p className="mt-2 text-sm text-ls-muted">No token reports yet. They appear after the studio makes its next lesson.</p>
      ) : (
        <>
          <p className="mt-0.5 text-xs text-ls-muted">
            {stats.count === 1 ? 'From the last lesson' : `Average over the last ${stats.count} lessons`} · {stats.avg.calls} model calls
          </p>
          <ul className="mt-3 space-y-1.5 text-sm">
            {TOKEN_ROWS.map((r) => (
              <li key={r.key} className="flex justify-between gap-3">
                <span className="text-ls-muted">
                  {r.label} <span className="text-ls-faint text-xs">· {r.hint}</span>
                </span>
                <span className="tabular-nums font-semibold">{fmtTokens(stats.avg[r.key])}</span>
              </li>
            ))}
          </ul>
          <div className="mt-3 pt-3 border-t border-ls-line space-y-1 text-sm">
            <p className="flex justify-between gap-3">
              <span className="text-ls-muted">Total per lesson</span>
              <span className="tabular-nums font-bold">{fmtTokens(total(stats.avg))}</span>
            </p>
            {stats.last && stats.count > 1 && (
              <p className="flex justify-between gap-3">
                <span className="text-ls-muted">Last lesson</span>
                <span className="tabular-nums font-semibold">{fmtTokens(total(stats.last.tokens))}</span>
              </p>
            )}
          </div>
        </>
      )}
    </Card>
  );
}
