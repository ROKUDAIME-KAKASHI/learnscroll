'use client';

import React, { useCallback, useEffect, useState } from 'react';
import { Check, Clapperboard, KeyRound, RotateCcw, Users, X } from 'lucide-react';
import type { PublicRequest, StudioInfo } from '@/lib/requestTypes';
import { COLLAB_PARTS, creditsFor } from '@/lib/requestTypes';
import { STATUS_DOT, STATUS_LABEL, statusDetail, useNow } from '@/lib/studio';
import { timeAgo } from '@/lib/catalog';

const TOKEN_KEY = 'learnscroll_admin_token';

function readToken(): string {
  try {
    return window.localStorage.getItem(TOKEN_KEY) ?? '';
  } catch {
    return '';
  }
}

/**
 * Team review: approve requests and collaborations before the studio makes them, decline with a reason,
 * or send a failed one back to the queue. When the app is hosted this needs the ADMIN_TOKEN.
 */
export function AdminRequests({ onToast }: { onToast: (msg: string) => void }) {
  const [token, setToken] = useState(() => (typeof window === 'undefined' ? '' : readToken()));
  const [needsToken, setNeedsToken] = useState(false);
  const [requests, setRequests] = useState<PublicRequest[] | null>(null);
  const [studio, setStudio] = useState<StudioInfo | null>(null);
  const [filter, setFilter] = useState<'review' | 'active' | 'all'>('review');
  const [declining, setDeclining] = useState<string | null>(null);
  const [note, setNote] = useState('');
  const now = useNow(Boolean(requests?.some((r) => r.status === 'in_production')));

  const headers = useCallback(
    (): Record<string, string> => ({ 'Content-Type': 'application/json', ...(token ? { Authorization: `Bearer ${token}` } : {}) }),
    [token],
  );

  const load = useCallback(() => {
    fetch('/api/admin/requests', { headers: headers() })
      .then(async (r) => {
        if (r.status === 401) {
          setNeedsToken(true);
          setRequests([]);
          return;
        }
        const d = await r.json();
        setNeedsToken(false);
        setRequests(d.requests ?? []);
        setStudio(d.studio ?? null);
      })
      .catch(() => setRequests([]));
  }, [headers]);

  useEffect(() => {
    load();
    const t = window.setInterval(load, 15000);
    return () => window.clearInterval(t);
  }, [load]);

  const act = async (id: string, action: 'approve' | 'decline' | 'requeue', reason?: string) => {
    const res = await fetch('/api/admin/requests', { method: 'POST', headers: headers(), body: JSON.stringify({ id, action, note: reason }) });
    if (!res.ok) {
      onToast(res.status === 401 ? 'Admin key needed' : 'Could not update');
      return;
    }
    onToast(action === 'approve' ? 'Approved. The studio picks it up next.' : action === 'requeue' ? 'Back in the queue' : 'Declined');
    setDeclining(null);
    setNote('');
    load();
  };

  if (needsToken) {
    return (
      <form
        onSubmit={(e) => {
          e.preventDefault();
          try {
            window.localStorage.setItem(TOKEN_KEY, token);
          } catch {
            /* stays in memory for this visit */
          }
          load();
        }}
        className="max-w-[420px] rounded-[22px] border border-ls-line bg-ls-surface p-5 space-y-3"
      >
        <p className="font-display text-lg font-bold flex items-center gap-2">
          <KeyRound size={18} className="text-ls-accent" /> Admin key
        </p>
        <p className="text-sm text-ls-muted">This app is public, so reviewing requests needs the ADMIN_TOKEN set on the server.</p>
        <input
          type="password"
          value={token}
          onChange={(e) => setToken(e.target.value)}
          autoComplete="off"
          className="w-full h-11 rounded-xl bg-ls-bg border border-ls-line px-3 text-sm outline-none focus:border-ls-accent/70"
          aria-label="Admin key"
        />
        <button type="submit" className="h-10 px-5 rounded-full bg-ls-accent text-ls-ink text-sm font-bold cursor-pointer">
          Unlock
        </button>
      </form>
    );
  }

  const list = (requests ?? []).filter((r) =>
    filter === 'review' ? r.status === 'pending_review' : filter === 'active' ? ['open', 'queued', 'in_production'].includes(r.status) : true,
  );

  return (
    <div>
      {studio && (
        <p className="mb-3 text-sm text-ls-muted">
          <span className={`inline-block h-2 w-2 rounded-full mr-1.5 ${studio.online ? 'bg-ls-accent' : 'bg-ls-faint'}`} />
          Studio {studio.online ? 'online' : 'offline'} · {studio.queueLength} in line · about {Math.round(studio.typicalBuildSec / 60)} min per lesson
          {studio.reviewRequired ? ' · review is on' : ' · review is off (requests go straight to the studio)'}
        </p>
      )}
      <div className="flex gap-2 pb-3">
        {(
          [
            ['review', `To review (${(requests ?? []).filter((r) => r.status === 'pending_review').length})`],
            ['active', 'In progress'],
            ['all', `All (${(requests ?? []).length})`],
          ] as const
        ).map(([k, label]) => (
          <button
            key={k}
            type="button"
            onClick={() => setFilter(k)}
            aria-pressed={filter === k}
            className={`h-8 px-3.5 rounded-full text-sm font-semibold cursor-pointer ${filter === k ? 'bg-ls-text text-ls-ink' : 'bg-ls-raised hover:bg-[#262a35]'}`}
          >
            {label}
          </button>
        ))}
      </div>

      {list.length === 0 ? (
        <p className="py-14 text-center text-sm text-ls-muted">{filter === 'review' ? 'Nothing waiting for review.' : 'Nothing here.'}</p>
      ) : (
        <ul className="divide-y divide-ls-line">
          {list.map((r) => (
            <li key={r.id} className="py-3.5">
              <div className="flex items-start gap-3">
                <span className="h-10 w-10 rounded-[12px] bg-ls-raised flex items-center justify-center shrink-0">
                  {r.kind === 'collab' ? <Users size={18} className="text-ls-violet" /> : <Clapperboard size={18} />}
                </span>
                <div className="min-w-0 flex-1">
                  <p className="text-sm font-semibold">{r.title}</p>
                  <p className="text-xs text-ls-muted">
                    {r.kind === 'collab' ? `Collaboration by ${creditsFor(r).join(', ')}` : `By ${r.author}`} · {timeAgo(r.submittedAt)} ago · {r.id}
                  </p>
                  <p className="mt-1 text-xs flex items-center gap-1.5">
                    <span className={`h-2 w-2 rounded-full ${STATUS_DOT[r.status]}`} />
                    <span className="font-semibold">{STATUS_LABEL[r.status]}</span>
                    <span className="text-ls-muted">· {statusDetail(r, studio, now)}</span>
                  </p>
                  {r.kind === 'collab' && (r.contributions ?? []).length > 0 && (
                    <details className="mt-2 text-xs">
                      <summary className="cursor-pointer text-ls-muted">{(r.contributions ?? []).length} parts</summary>
                      <ul className="mt-1.5 space-y-1">
                        {(r.contributions ?? []).map((c) => (
                          <li key={`${c.name}-${c.at}`}>
                            <span className="font-semibold">{COLLAB_PARTS.find((p) => p.key === c.part)?.label}</span> by {c.name}: {c.text}
                          </li>
                        ))}
                      </ul>
                    </details>
                  )}
                </div>
                <div className="flex gap-1.5 shrink-0">
                  {r.status === 'pending_review' && (
                    <button type="button" onClick={() => act(r.id, 'approve')} title="Approve" aria-label="Approve" className="h-8 w-8 rounded-lg bg-ls-accent text-ls-ink flex items-center justify-center cursor-pointer">
                      <Check size={16} strokeWidth={2.6} />
                    </button>
                  )}
                  {['declined', 'in_production'].includes(r.status) && (
                    <button type="button" onClick={() => act(r.id, 'requeue')} title="Back to the queue" aria-label="Back to the queue" className="h-8 w-8 rounded-lg bg-ls-raised hover:bg-[#262a35] flex items-center justify-center cursor-pointer">
                      <RotateCcw size={15} />
                    </button>
                  )}
                  {!['declined', 'published'].includes(r.status) && (
                    <button type="button" onClick={() => setDeclining(declining === r.id ? null : r.id)} title="Decline" aria-label="Decline" className="h-8 w-8 rounded-lg bg-ls-raised text-ls-danger hover:bg-[#262a35] flex items-center justify-center cursor-pointer">
                      <X size={16} />
                    </button>
                  )}
                </div>
              </div>
              {declining === r.id && (
                <form
                  onSubmit={(e) => {
                    e.preventDefault();
                    act(r.id, 'decline', note);
                  }}
                  className="mt-2.5 ml-[52px] flex gap-2"
                >
                  <input
                    value={note}
                    onChange={(e) => setNote(e.target.value)}
                    maxLength={120}
                    placeholder="Short reason the student will see"
                    className="flex-1 h-9 rounded-lg bg-ls-surface border border-ls-line px-3 text-sm outline-none focus:border-ls-faint"
                  />
                  <button type="submit" className="h-9 px-3 rounded-lg bg-ls-danger text-ls-ink text-sm font-semibold cursor-pointer">
                    Decline
                  </button>
                </form>
              )}
            </li>
          ))}
        </ul>
      )}
    </div>
  );
}
