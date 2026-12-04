'use client';

import React, { useMemo, useState } from 'react';
import { Check, ChevronDown, Clapperboard, ExternalLink, RotateCcw, Trash2, Users, X } from 'lucide-react';
import { COLLAB_PARTS, creditsFor, type PublicRequest, type StudioInfo } from '@/lib/requestTypes';
import { STATUS_DOT, STATUS_LABEL, statusDetail } from '@/lib/studio';
import { timeAgo, useCatalog } from '@/lib/catalog';
import { btnDanger, btnGhost, btnPrimary, Chip, Empty, SearchBox, Thumb, duration, when } from './ui';

export type RequestAction = 'approve' | 'decline' | 'requeue' | 'delete';
type Filter = 'review' | 'progress' | 'live' | 'declined' | 'all';

const FILTERS: Record<Filter, (r: PublicRequest) => boolean> = {
  review: (r) => r.status === 'pending_review',
  progress: (r) => ['open', 'queued', 'in_production'].includes(r.status),
  live: (r) => r.status === 'published',
  declined: (r) => r.status === 'declined',
  all: () => true,
};
const FILTER_LABEL: Record<Filter, string> = { review: 'To review', progress: 'In progress', live: 'Live', declined: 'Declined', all: 'All' };

export function RequestsTab({
  requests,
  studio,
  now,
  onAct,
  loadBrief,
  initialFilter = 'review',
}: {
  requests: PublicRequest[];
  studio: StudioInfo | null;
  now: number;
  onAct: (id: string, action: RequestAction, note?: string) => Promise<void>;
  loadBrief: (id: string) => Promise<string>;
  initialFilter?: Filter;
}) {
  const [filter, setFilter] = useState<Filter>(initialFilter);
  const [q, setQ] = useState('');

  const list = useMemo(() => {
    const needle = q.trim().toLowerCase();
    return requests.filter(FILTERS[filter]).filter((r) => !needle || `${r.title} ${r.author} ${r.id}`.toLowerCase().includes(needle));
  }, [requests, filter, q]);

  return (
    <div>
      <SearchBox value={q} onChange={setQ} placeholder="Search by title, author or id" />
      <div className="flex gap-2 overflow-x-auto no-scrollbar py-3">
        {(Object.keys(FILTERS) as Filter[]).map((k) => (
          <Chip key={k} active={filter === k} onClick={() => setFilter(k)}>
            {FILTER_LABEL[k]} ({requests.filter(FILTERS[k]).length})
          </Chip>
        ))}
      </div>
      {list.length === 0 ? (
        <Empty text={filter === 'review' && !q ? 'Nothing waiting for review.' : 'Nothing here.'} />
      ) : (
        <ul className="divide-y divide-ls-line">
          {list.map((r) => (
            <RequestRow key={r.id} r={r} studio={studio} now={now} onAct={onAct} loadBrief={loadBrief} />
          ))}
        </ul>
      )}
    </div>
  );
}

export function RequestRow({
  r,
  studio,
  now,
  onAct,
  loadBrief,
}: {
  r: PublicRequest;
  studio: StudioInfo | null;
  now: number;
  onAct: (id: string, action: RequestAction, note?: string) => Promise<void>;
  loadBrief: (id: string) => Promise<string>;
}) {
  // lessons made on this PC live in public/videos, so fall back to the catalog when the request has no blob URLs
  const catalog = useCatalog();
  const posterUrl = r.posterUrl ?? catalog.posters[r.id];
  const videoUrl = r.videoUrl ?? catalog.clips.find((c) => c.id === r.id)?.videoUrl;
  const [open, setOpen] = useState(false);
  const [brief, setBrief] = useState<string | null>(null);
  const [declining, setDeclining] = useState(false);
  const [note, setNote] = useState('');
  const [busy, setBusy] = useState(false);

  const run = async (action: RequestAction, reason?: string) => {
    setBusy(true);
    try {
      await onAct(r.id, action, reason);
      setDeclining(false);
      setNote('');
    } finally {
      setBusy(false);
    }
  };

  const toggle = () => {
    const next = !open;
    setOpen(next);
    if (next && brief === null) loadBrief(r.id).then(setBrief).catch(() => setBrief(''));
  };

  const remove = () => {
    if (window.confirm(`Delete "${r.title}" permanently?\n\nThis removes the request and its brief. It cannot be undone.`)) run('delete');
  };

  const took = duration(r.startedAt, r.finishedAt);
  const canDecline = !['declined', 'published'].includes(r.status);

  return (
    <li className="py-3.5">
      <div className="flex items-start gap-3">
        <button type="button" onClick={toggle} aria-expanded={open} aria-label={open ? 'Hide details' : 'Show details'} className="flex items-start gap-3 min-w-0 flex-1 text-left cursor-pointer">
          {r.status === 'published' && posterUrl ? (
            <Thumb src={posterUrl} size="sm" />
          ) : (
            <span className="h-12 w-9 rounded-md bg-ls-raised flex items-center justify-center shrink-0">
              {r.kind === 'collab' ? <Users size={16} className="text-ls-violet" /> : <Clapperboard size={16} className="text-ls-faint" />}
            </span>
          )}
          <span className="min-w-0 flex-1">
            <span className="block text-sm font-semibold break-words">{r.title}</span>
            <span className="block text-xs text-ls-muted break-words">
              {r.kind === 'collab' ? `Collaboration by ${creditsFor(r).join(', ')}` : `By ${r.author}`} · {timeAgo(r.submittedAt)} ago
            </span>
            <span className="mt-1 text-xs flex items-start gap-1.5">
              <span className={`mt-1 h-2 w-2 shrink-0 rounded-full ${STATUS_DOT[r.status]}`} />
              <span>
                <span className="font-semibold">{STATUS_LABEL[r.status]}</span>
                <span className="text-ls-muted"> · {statusDetail(r, studio, now)}</span>
              </span>
            </span>
          </span>
          <ChevronDown size={16} className={`mt-1 shrink-0 text-ls-faint transition-transform ${open ? 'rotate-180' : ''}`} />
        </button>
        <div className="flex gap-1.5 shrink-0">
          {r.status === 'pending_review' && (
            <button type="button" disabled={busy} onClick={() => run('approve')} title="Approve" aria-label="Approve" className={`${btnPrimary} !w-8 !px-0`}>
              <Check size={16} strokeWidth={2.6} />
            </button>
          )}
          {['declined', 'in_production'].includes(r.status) && (
            <button type="button" disabled={busy} onClick={() => run('requeue')} title="Back to the queue" aria-label="Back to the queue" className={btnGhost}>
              <RotateCcw size={14} /> Retry
            </button>
          )}
          {canDecline && (
            <button type="button" disabled={busy} onClick={() => setDeclining((d) => !d)} title="Decline" aria-label="Decline" className={`${btnDanger} !w-8 !px-0`}>
              <X size={16} />
            </button>
          )}
        </div>
      </div>

      {declining && (
        <form
          onSubmit={(e) => {
            e.preventDefault();
            run('decline', note);
          }}
          className="mt-2.5 flex gap-2"
        >
          <input
            value={note}
            onChange={(e) => setNote(e.target.value)}
            maxLength={120}
            placeholder="Short reason the student will see"
            className="min-w-0 flex-1 h-9 rounded-lg bg-ls-surface border border-ls-line px-3 text-sm outline-none focus:border-ls-faint"
          />
          <button type="submit" disabled={busy} className="h-9 px-3 rounded-lg bg-ls-danger text-ls-ink text-sm font-semibold cursor-pointer disabled:opacity-40">
            Decline
          </button>
        </form>
      )}

      {open && (
        <div className="mt-3 rounded-2xl bg-ls-surface border border-ls-line p-3.5 space-y-3 text-sm">
          <dl className="grid grid-cols-2 gap-x-4 gap-y-1.5 text-xs">
            <Fact label="Id" value={r.id} />
            <Fact label="Topic" value={r.topicId || 'custom'} />
            <Fact label="Submitted" value={when(r.submittedAt)} />
            <Fact label="Started" value={when(r.startedAt) || 'not yet'} />
            <Fact label="Finished" value={when(r.finishedAt) || 'not yet'} />
            <Fact label="Build time" value={took || 'n/a'} />
          </dl>
          {r.note && (
            <p className="text-xs">
              <span className="font-semibold">Note: </span>
              <span className="text-ls-muted">{r.note}</span>
            </p>
          )}
          {r.kind === 'collab' && (
            <div className="text-xs space-y-1.5">
              {r.brief && (
                <p>
                  <span className="font-semibold">Starter asked: </span>
                  <span className="text-ls-muted">{r.brief}</span>
                </p>
              )}
              {(r.contributions ?? []).length === 0 ? (
                <p className="text-ls-muted">No parts added yet.</p>
              ) : (
                <ul className="space-y-1">
                  {(r.contributions ?? []).map((c) => (
                    <li key={`${c.name}-${c.at}-${c.part}`}>
                      <span className="font-semibold">{COLLAB_PARTS.find((p) => p.key === c.part)?.label}</span> by {c.name}: <span className="text-ls-muted">{c.text}</span>
                    </li>
                  ))}
                </ul>
              )}
            </div>
          )}
          <div>
            <p className="text-xs font-semibold mb-1">Brief the studio works from</p>
            <pre className="max-h-64 overflow-auto whitespace-pre-wrap break-words rounded-xl bg-ls-bg border border-ls-line p-3 text-xs text-ls-muted">
              {brief === null ? 'Loading...' : brief.trim() || 'No brief saved.'}
            </pre>
          </div>
          {r.status === 'published' && videoUrl && (
            <div className="space-y-1.5">
              <video src={videoUrl} poster={posterUrl} controls preload="none" playsInline className="w-[180px] max-w-full rounded-xl bg-black aspect-[9/16]" />
              <a href={videoUrl} target="_blank" rel="noreferrer" className="inline-flex items-center gap-1 text-xs text-ls-accent hover:underline">
                Open video <ExternalLink size={12} />
              </a>
            </div>
          )}
          <div className="flex justify-end pt-1">
            <button type="button" disabled={busy} onClick={remove} className={btnDanger}>
              <Trash2 size={14} /> Delete permanently
            </button>
          </div>
        </div>
      )}
    </li>
  );
}

function Fact({ label, value }: { label: string; value: string }) {
  return (
    <div className="min-w-0">
      <dt className="text-ls-faint">{label}</dt>
      <dd className="break-words">{value}</dd>
    </div>
  );
}
