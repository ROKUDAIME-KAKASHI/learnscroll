'use client';

import React, { useCallback, useEffect, useMemo, useState } from 'react';
import { Check, ChevronRight, Loader2, Plus, Send, Users } from 'lucide-react';
import { useApp } from '@/lib/store';
import { TOPIC_THEME } from '@/lib/scriptCheck';
import { COLLAB_PARTS, creditsFor, type CollabPart, type PublicRequest } from '@/lib/requestTypes';
import { STATUS_DOT, STATUS_LABEL, statusDetail, useNow, useStudio } from '@/lib/studio';
import { timeAgo } from '@/lib/catalog';
import { useOpenProfile } from '@/lib/profileNav';
import { TopicIcon } from '@/lib/topicIcons';
import { Avatar } from '@/components/ui/Avatar';
import { Sheet } from '@/components/ui/Sheet';
import { useToast } from '@/components/ui/Toast';

type Filter = 'open' | 'progress' | 'done';

/** Credits row: overlapping avatars plus "Riya, Dev and 2 others". */
export function CreditStack({ names, size = 24 }: { names: string[]; size?: number }) {
  if (!names.length) return null;
  const shown = names.slice(0, 4);
  const text = names.length <= 2 ? names.join(' and ') : `${names.slice(0, 2).join(', ')} and ${names.length - 2} more`;
  return (
    <span className="inline-flex items-center gap-2 min-w-0">
      <span className="flex -space-x-1.5 shrink-0">
        {shown.map((n) => (
          <span key={n} className="rounded-[36%] ring-2 ring-ls-surface">
            <Avatar name={n} size={size} />
          </span>
        ))}
      </span>
      <span className="text-xs text-ls-muted truncate">{text}</span>
    </span>
  );
}

/** The collaboration board: start one, browse open ones, add your part, send to the studio. */
export function CollabBoard({ onStarted }: { onStarted?: (c: PublicRequest) => void }) {
  const { state, topics } = useApp();
  const me = state.user?.displayName?.trim() || '';
  const meId = state.user?.id ?? '';
  const studio = useStudio();
  const { toast, show } = useToast();
  const [collabs, setCollabs] = useState<PublicRequest[] | null>(null);
  const [filter, setFilter] = useState<Filter>('open');
  const [openId, setOpenId] = useState<string | null>(null);
  const [starting, setStarting] = useState(false);

  const load = useCallback(() => {
    fetch('/api/collabs')
      .then((r) => (r.ok ? r.json() : { collabs: [] }))
      .then((d: { collabs?: PublicRequest[] }) => setCollabs(d.collabs ?? []))
      .catch(() => setCollabs([]));
  }, []);

  useEffect(() => {
    load();
    const t = window.setInterval(load, 20000);
    return () => window.clearInterval(t);
  }, [load]);

  const lists = useMemo(() => {
    const all = collabs ?? [];
    return {
      open: all.filter((c) => c.status === 'open'),
      progress: all.filter((c) => ['pending_review', 'queued', 'in_production'].includes(c.status)),
      done: all.filter((c) => c.status === 'published'),
    };
  }, [collabs]);

  const topicById = useMemo(() => new Map(topics.map((t) => [t.id, t])), [topics]);
  const active = collabs?.find((c) => c.id === openId) ?? null;

  const replace = (c: PublicRequest) => setCollabs((prev) => (prev ?? []).map((x) => (x.id === c.id ? c : x)));

  return (
    <div>
      {/* intro + start */}
      <div className="mx-3 md:mx-0 rounded-[22px] bg-ls-surface border border-ls-line p-4 flex items-center gap-4">
        <span className="h-12 w-12 rounded-[30%] bg-ls-violet text-ls-ink flex items-center justify-center shrink-0">
          <Users size={24} />
        </span>
        <div className="flex-1 min-w-0">
          <p className="font-display text-lg font-bold leading-tight">Make a lesson together</p>
          <p className="text-sm text-ls-muted">Start a topic, others add the hook, facts and examples. Everyone gets credit.</p>
        </div>
        <button
          type="button"
          onClick={() => setStarting(true)}
          className="h-10 px-4 rounded-full bg-ls-accent text-ls-ink text-sm font-bold inline-flex items-center gap-1.5 shrink-0 cursor-pointer"
        >
          <Plus size={16} strokeWidth={2.6} /> Start
        </button>
      </div>

      {/* filter */}
      <div className="mx-3 md:mx-0 mt-4 mb-3 grid grid-cols-3 rounded-full bg-ls-surface border border-ls-line p-1 text-[13px] font-semibold">
        {(
          [
            ['open', `Open (${lists.open.length})`],
            ['progress', `In the studio (${lists.progress.length})`],
            ['done', `Done (${lists.done.length})`],
          ] as const
        ).map(([k, label]) => (
          <button
            key={k}
            type="button"
            onClick={() => setFilter(k)}
            aria-pressed={filter === k}
            className={`h-8 rounded-full cursor-pointer transition-colors ${filter === k ? 'bg-ls-text text-ls-ink' : 'text-ls-muted hover:text-ls-text'}`}
          >
            {label}
          </button>
        ))}
      </div>

      {collabs === null ? (
        <div className="mx-3 md:mx-0 h-28 rounded-[22px] bg-ls-surface animate-pulse" />
      ) : lists[filter].length === 0 ? (
        <div className="mx-3 md:mx-0 rounded-[22px] border border-ls-line ls-dots py-12 px-6 text-center">
          <p className="font-display text-lg font-bold">
            {filter === 'open' ? 'No open collaborations' : filter === 'progress' ? 'Nothing in the studio' : 'No finished collaborations yet'}
          </p>
          <p className="mt-1 text-sm text-ls-muted">{filter === 'open' ? 'Start one and invite others to add their part.' : 'Check back soon.'}</p>
        </div>
      ) : (
        <ul className="mx-3 md:mx-0 space-y-2.5">
          {lists[filter].map((c) => {
            const topic = topicById.get(c.topicId);
            const filled = new Set((c.contributions ?? []).map((x) => x.part));
            const credits = creditsFor(c);
            return (
              <li key={c.id}>
                <button
                  type="button"
                  onClick={() => setOpenId(c.id)}
                  className="w-full text-left rounded-[22px] bg-ls-surface border border-ls-line hover:border-ls-faint p-4 cursor-pointer transition-colors"
                >
                  <div className="flex items-start gap-3">
                    <div className="min-w-0 flex-1">
                      <div className="flex items-center gap-2 text-xs text-ls-muted">
                        {topic && (
                          <span className="inline-flex items-center gap-1 font-semibold" style={{ color: topic.accentColor }}>
                            <TopicIcon name={topic.icon} className="h-3.5 w-3.5" /> {topic.name}
                          </span>
                        )}
                        <span>{timeAgo(c.submittedAt)} ago</span>
                      </div>
                      <p className="mt-1 font-display text-[17px] font-bold leading-snug">{c.title}</p>
                    </div>
                    <ChevronRight size={18} className="text-ls-faint mt-1 shrink-0" />
                  </div>
                  {/* parts progress */}
                  <div className="mt-3 flex flex-wrap gap-1.5">
                    {COLLAB_PARTS.map((p) => (
                      <span
                        key={p.key}
                        className={`h-6 px-2 rounded-full text-[11px] font-semibold inline-flex items-center gap-1 ${
                          filled.has(p.key) ? 'bg-ls-accent/15 text-ls-accent' : 'bg-ls-raised text-ls-faint'
                        }`}
                      >
                        {filled.has(p.key) && <Check size={11} strokeWidth={3} />}
                        {p.label}
                      </span>
                    ))}
                  </div>
                  <div className="mt-3 flex items-center justify-between gap-3">
                    <CreditStack names={credits} />
                    <span className="inline-flex items-center gap-1.5 text-xs font-semibold shrink-0">
                      <span className={`h-2 w-2 rounded-full ${STATUS_DOT[c.status]}`} />
                      {STATUS_LABEL[c.status]}
                    </span>
                  </div>
                </button>
              </li>
            );
          })}
        </ul>
      )}

      {starting && (
        <StartSheet
          topics={topics.filter((t) => TOPIC_THEME[t.id])}
          onClose={() => setStarting(false)}
          onCreated={(c) => {
            setStarting(false);
            setCollabs((prev) => [c, ...(prev ?? [])]);
            setFilter('open');
            setOpenId(c.id);
            onStarted?.(c);
            show('Collaboration started. Add the first part or wait for others.');
          }}
        />
      )}

      {active && (
        <CollabSheet
          collab={active}
          me={me}
          meId={meId}
          studio={studio}
          topicName={topicById.get(active.topicId)?.name}
          onClose={() => setOpenId(null)}
          onChange={(c, msg) => {
            replace(c);
            if (msg) show(msg);
          }}
        />
      )}
      {toast}
    </div>
  );
}

function StartSheet({
  topics,
  onClose,
  onCreated,
}: {
  topics: { id: string; name: string }[];
  onClose: () => void;
  onCreated: (c: PublicRequest) => void;
}) {
  const [title, setTitle] = useState('');
  const [notes, setNotes] = useState('');
  const [topicId, setTopicId] = useState('');
  const [busy, setBusy] = useState(false);
  const [errors, setErrors] = useState<string[]>([]);

  const submit = async (e: React.FormEvent) => {
    e.preventDefault();
    setBusy(true);
    setErrors([]);
    try {
      const res = await fetch('/api/collabs', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ title, notes, topicId }),
      });
      const d = await res.json();
      if (!res.ok) setErrors(d.errors ?? ['Something went wrong.']);
      else onCreated(d.collab);
    } catch {
      setErrors(['Could not reach the server.']);
    } finally {
      setBusy(false);
    }
  };

  return (
    <Sheet title="Start a collaboration" onClose={onClose}>
      <form onSubmit={submit} className="px-5 py-4 space-y-4 pb-[max(16px,env(safe-area-inset-bottom))]">
        <label className="block">
          <span className="block text-xs font-semibold text-ls-muted mb-1.5">Topic</span>
          <input
            value={title}
            onChange={(e) => setTitle(e.target.value)}
            maxLength={120}
            placeholder="How do vaccines train your immune system?"
            className="w-full h-12 rounded-2xl border border-ls-line bg-ls-bg px-4 text-[15px] outline-none focus:border-ls-accent/70"
          />
        </label>
        <label className="block">
          <span className="block text-xs font-semibold text-ls-muted mb-1.5">What should it cover? (optional)</span>
          <textarea
            value={notes}
            onChange={(e) => setNotes(e.target.value)}
            maxLength={1200}
            rows={3}
            placeholder="The angle you want, who it is for, anything to avoid."
            className="w-full rounded-2xl border border-ls-line bg-ls-bg px-4 py-3 text-[15px] outline-none focus:border-ls-accent/70 resize-none"
          />
        </label>
        <div>
          <span className="block text-xs font-semibold text-ls-muted mb-1.5">Area</span>
          <div className="flex flex-wrap gap-1.5">
            {[{ id: '', name: 'Any' }, ...topics].map((t) => (
              <button
                key={t.id || 'any'}
                type="button"
                onClick={() => setTopicId(t.id)}
                aria-pressed={topicId === t.id}
                className={`h-8 px-3 rounded-full text-xs font-semibold cursor-pointer ${
                  topicId === t.id ? 'bg-ls-accent text-ls-ink' : 'bg-ls-raised text-ls-text hover:bg-[#262a35]'
                }`}
              >
                {t.name}
              </button>
            ))}
          </div>
        </div>
        {errors.length > 0 && (
          <ul className="text-sm text-ls-danger space-y-1">
            {errors.map((e) => (
              <li key={e}>{e}</li>
            ))}
          </ul>
        )}
        <button
          type="submit"
          disabled={busy || title.trim().length < 5}
          className="w-full h-12 rounded-full bg-ls-accent text-ls-ink text-[15px] font-bold disabled:opacity-40 cursor-pointer disabled:cursor-default inline-flex items-center justify-center gap-2"
        >
          {busy && <Loader2 size={16} className="animate-spin" />} Start collaboration
        </button>
      </form>
    </Sheet>
  );
}

function CollabSheet({
  collab,
  me,
  meId,
  studio,
  topicName,
  onClose,
  onChange,
}: {
  collab: PublicRequest;
  me: string;
  meId: string;
  studio: ReturnType<typeof useStudio>;
  topicName?: string;
  onClose: () => void;
  onChange: (c: PublicRequest, msg?: string) => void;
}) {
  const openProfile = useOpenProfile();
  const [part, setPart] = useState<CollabPart>('hook');
  const [text, setText] = useState('');
  const [busy, setBusy] = useState(false);
  const [errors, setErrors] = useState<string[]>([]);
  const now = useNow(collab.status === 'in_production');
  const isStarter = collab.authorId ? collab.authorId === meId : collab.author.trim().toLowerCase() === me.toLowerCase();
  const others = (collab.contributions ?? []).filter((c) =>
    c.userId && collab.authorId ? c.userId !== collab.authorId : c.name.toLowerCase() !== collab.author.toLowerCase(),
  ).length;

  const act = async (payload: Record<string, unknown>, msg: string) => {
    setBusy(true);
    setErrors([]);
    try {
      const res = await fetch(`/api/collabs/${collab.id}`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload),
      });
      const d = await res.json();
      if (!res.ok) setErrors(d.errors ?? ['Something went wrong.']);
      else {
        onChange(d.collab, msg);
        setText('');
      }
    } catch {
      setErrors(['Could not reach the server.']);
    } finally {
      setBusy(false);
    }
  };

  const hint = COLLAB_PARTS.find((p) => p.key === part)?.hint;

  return (
    <Sheet title={collab.title} onClose={onClose} height="min(88dvh, 760px)">
      <div className="px-5 py-4 space-y-5">
        <div className="space-y-2">
          <p className="text-xs text-ls-muted">
            {topicName ? `${topicName} · ` : ''}started by <span className="font-semibold text-ls-text">{collab.author}</span> {timeAgo(collab.submittedAt)} ago
          </p>
          {collab.brief && <p className="text-sm leading-relaxed">{collab.brief}</p>}
          <div className="flex items-center justify-between gap-3 rounded-2xl bg-ls-raised px-3 py-2.5">
            <span className="inline-flex items-center gap-2 text-sm font-semibold">
              <span className={`h-2 w-2 rounded-full ${STATUS_DOT[collab.status]}`} />
              {STATUS_LABEL[collab.status]}
            </span>
            <span className="text-xs text-ls-muted text-right">{statusDetail(collab, studio, now)}</span>
          </div>
        </div>

        {/* parts */}
        <div className="space-y-3">
          {COLLAB_PARTS.map((p) => {
            const items = (collab.contributions ?? []).filter((c) => c.part === p.key);
            return (
              <section key={p.key}>
                <p className="text-xs font-bold uppercase tracking-wider text-ls-faint">{p.label}</p>
                {items.length === 0 ? (
                  <p className="mt-1 text-sm text-ls-faint">Nobody yet.</p>
                ) : (
                  <ul className="mt-1.5 space-y-2">
                    {items.map((c) => (
                      <li key={`${c.name}-${c.at}`} className="flex gap-2.5">
                        <button type="button" onClick={() => { onClose(); openProfile(c.name); }} className="shrink-0 self-start cursor-pointer" aria-label={`Open ${c.name}'s profile`}>
                          <Avatar name={c.name} size={26} />
                        </button>
                        <div className="min-w-0 text-sm">
                          <button type="button" onClick={() => { onClose(); openProfile(c.name); }} className="font-semibold cursor-pointer">{c.name}</button>
                          <span className="text-ls-faint"> · {timeAgo(c.at)}</span>
                          <p className="leading-snug text-ls-text/90 break-words">{c.text}</p>
                        </div>
                      </li>
                    ))}
                  </ul>
                )}
              </section>
            );
          })}
        </div>

        {/* add a part */}
        {collab.status === 'open' && (
          <div className="rounded-[22px] border border-ls-line bg-ls-bg p-3.5 space-y-3">
            <p className="font-display font-bold">Add your part</p>
            <div className="flex flex-wrap gap-1.5">
              {COLLAB_PARTS.map((p) => (
                <button
                  key={p.key}
                  type="button"
                  onClick={() => setPart(p.key)}
                  aria-pressed={part === p.key}
                  className={`h-8 px-3 rounded-full text-xs font-semibold cursor-pointer ${
                    part === p.key ? 'bg-ls-accent text-ls-ink' : 'bg-ls-raised hover:bg-[#262a35]'
                  }`}
                >
                  {p.label}
                </button>
              ))}
            </div>
            <textarea
              value={text}
              onChange={(e) => setText(e.target.value)}
              rows={3}
              maxLength={600}
              placeholder={hint}
              className="w-full rounded-2xl border border-ls-line bg-ls-surface px-3.5 py-3 text-sm outline-none focus:border-ls-accent/70 resize-none"
            />
            <div className="flex items-center justify-between">
              <span className="text-xs text-ls-faint tabular-nums">{text.length} / 600</span>
              <button
                type="button"
                disabled={busy || text.trim().length < 15}
                onClick={() => act({ action: 'contribute', part, text }, 'Part added. You are credited on this lesson.')}
                className="h-9 px-4 rounded-full bg-ls-accent text-ls-ink text-sm font-bold disabled:opacity-40 cursor-pointer disabled:cursor-default"
              >
                Add part
              </button>
            </div>
          </div>
        )}

        {errors.length > 0 && (
          <ul className="text-sm text-ls-danger space-y-1">
            {errors.map((e) => (
              <li key={e}>{e}</li>
            ))}
          </ul>
        )}

        {isStarter && collab.status === 'open' && (
          <div className="space-y-2 pb-[max(8px,env(safe-area-inset-bottom))]">
            <button
              type="button"
              disabled={busy || others === 0}
              onClick={() =>
                act(
                  { action: 'send' },
                  studio?.reviewRequired ? 'Sent. The team will review it, then the studio makes it.' : 'Sent to the studio.',
                )
              }
              className="w-full h-12 rounded-full bg-ls-violet text-ls-ink text-[15px] font-bold disabled:opacity-40 cursor-pointer disabled:cursor-default inline-flex items-center justify-center gap-2"
            >
              <Send size={17} /> Send to the studio
            </button>
            <p className="text-xs text-ls-muted text-center">
              {others === 0
                ? 'Waiting for at least one other person to add a part.'
                : `${creditsFor(collab).length} people will be credited. ${studio ? `Usually ready in ${Math.max(1, Math.round(studio.typicalBuildSec / 60))} min once the studio starts.` : ''}`}
            </p>
          </div>
        )}
      </div>
    </Sheet>
  );
}
