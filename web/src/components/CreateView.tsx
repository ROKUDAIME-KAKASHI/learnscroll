'use client';

import React, { useEffect, useMemo, useState } from 'react';
import { Check, ChevronRight, Clapperboard, FileText, Loader2, Sparkles, Users, X } from 'lucide-react';
import { useApp } from '@/lib/store';
import { checkSimpleRequest, TOPIC_THEME, type SimpleRequestDraft } from '@/lib/scriptCheck';
import type { PublicRequest, StudioInfo } from '@/lib/requestTypes';
import { STAGE_STEP, STAGE_STEPS, STATUS_DOT, STATUS_LABEL, approx, statusDetail, useNow, useStudio } from '@/lib/studio';
import { TopicIcon } from '@/lib/topicIcons';
import { Avatar } from '@/components/ui/Avatar';
import { Sheet } from '@/components/ui/Sheet';
import { CollabBoard } from '@/components/CollabBoard';

const DRAFT_KEY = 'learnscroll_simple_request_draft';
export const MINE_KEY = 'learnscroll_my_requests';

/** A request (or collaboration) this browser started, kept locally so its status can be shown. */
export type MyRequest = PublicRequest;

const emptyDraft = (): SimpleRequestDraft => ({ title: '', topicId: '', script: '' });

export function readJson<T>(key: string, fallback: T): T {
  try {
    const raw = window.localStorage.getItem(key);
    return raw ? (JSON.parse(raw) as T) : fallback;
  } catch {
    return fallback;
  }
}

export function writeJson(key: string, value: unknown) {
  try {
    window.localStorage.setItem(key, JSON.stringify(value));
  } catch {
    /* storage blocked: the draft just won't survive a reload */
  }
}

/** Keeps this browser's requests fresh: status, queue position, estimate, timestamps. Polls while any is in progress. */
export function useMyRequests() {
  const [mine, setMine] = useState<MyRequest[]>(() => (typeof window === 'undefined' ? [] : readJson(MINE_KEY, [] as MyRequest[])));
  const active = useMemo(() => mine.some((r) => !['published', 'declined'].includes(r.status)), [mine]);

  useEffect(() => {
    let cancelled = false;
    const refresh = () => {
      const ids = readJson<MyRequest[]>(MINE_KEY, []).map((r) => r.id);
      if (!ids.length) return;
      fetch(`/api/video-requests?ids=${encodeURIComponent(ids.join(','))}`)
        .then((r) => (r.ok ? r.json() : { requests: [] }))
        .then((data: { requests?: MyRequest[] }) => {
          if (cancelled || !data.requests?.length) return;
          setMine((prev) => {
            const byId = new Map(data.requests!.map((r) => [r.id, r]));
            const next = prev.map((r) => ({ ...r, ...(byId.get(r.id) ?? {}) }));
            writeJson(MINE_KEY, next);
            return next;
          });
        })
        .catch(() => {});
    };
    refresh();
    if (!active) {
      return () => {
        cancelled = true;
      };
    }
    const t = window.setInterval(refresh, 8000);
    return () => {
      cancelled = true;
      window.clearInterval(t);
    };
  }, [active]);

  const add = (r: MyRequest) =>
    setMine((prev) => {
      const next = [r, ...prev.filter((x) => x.id !== r.id)];
      writeJson(MINE_KEY, next);
      return next;
    });

  return { mine, add };
}

/** Studio availability strip: online or offline, typical build time, whether requests are reviewed first. */
export function StudioBanner({ studio }: { studio: StudioInfo | null }) {
  if (!studio) return null;
  const minutes = Math.max(1, Math.round(studio.typicalBuildSec / 60));
  return (
    <div className="mx-3 md:mx-0 mb-4 flex items-center gap-3 rounded-2xl border border-ls-line bg-ls-surface px-3.5 py-3">
      <span className={`h-2.5 w-2.5 rounded-full shrink-0 ${studio.online ? 'bg-ls-accent animate-pulse' : 'bg-ls-faint'}`} />
      <p className="text-sm leading-snug">
        <span className="font-semibold">{studio.online ? 'Studio online' : 'Studio offline'}</span>
        <span className="text-ls-muted">
          {studio.online
            ? studio.busyWith
              ? `. Making a lesson now. A lesson takes about ${minutes} min`
              : `. A lesson takes about ${minutes} min${studio.sampleSize ? ` (from the last ${studio.sampleSize})` : ''}`
            : '. Requests wait in line and start automatically when it is back'}
          {studio.queueLength > 0 ? `. ${studio.queueLength} in line` : ''}
          {studio.reviewRequired ? '. The team reviews each request first' : ''}.
        </span>
      </p>
    </div>
  );
}

/** One request with its live status line (ticks every second while it is being made). */
export function RequestRow({ r, studio }: { r: MyRequest; studio: StudioInfo | null }) {
  const now = useNow(r.status === 'in_production');
  const stage = r.status === 'in_production' ? r.stage : undefined;
  return (
    <li className="flex items-center gap-3 py-2.5">
      <span className="h-11 w-11 rounded-[14px] bg-ls-raised flex items-center justify-center shrink-0">
        {r.kind === 'collab' ? <Users size={19} /> : <Clapperboard size={19} />}
      </span>
      <div className="min-w-0 flex-1 leading-tight">
        <p className="text-sm font-semibold truncate">{r.title}</p>
        <p className="mt-0.5 text-[13px] text-ls-muted flex items-center gap-1.5 min-w-0">
          <span className={`h-2 w-2 rounded-full shrink-0 ${STATUS_DOT[r.status]}`} />
          <span className="font-semibold text-ls-text shrink-0">{STATUS_LABEL[r.status]}</span>
          <span className="truncate tabular-nums">· {statusDetail(r, studio, now)}</span>
        </p>
        {stage && (
          <p className="mt-1 flex items-center gap-1.5 text-[11px] text-ls-faint">
            <span className="flex gap-0.5" aria-hidden>
              {Array.from({ length: STAGE_STEPS }, (_, i) => (
                <span key={i} className={`h-1 w-3.5 rounded-full ${i < STAGE_STEP[stage] ? 'bg-ls-accent' : 'bg-ls-line'}`} />
              ))}
            </span>
            Step {STAGE_STEP[stage]} of {STAGE_STEPS}
          </p>
        )}
      </div>
    </li>
  );
}

/**
 * Create: request a lesson (topic idea or own script), or collaborate on one with others.
 * The studio scripts, animates and voices it, then publishes it under everyone's name.
 */
export function CreateView({ onNeedAccount }: { onNeedAccount?: () => void }) {
  const { state, topics, isGuest } = useApp();
  const studio = useStudio();
  const { mine, add } = useMyRequests();
  const [tab, setTab] = useState<'request' | 'collab'>('request');
  const [draft, setDraft] = useState<SimpleRequestDraft>(() => readJson(DRAFT_KEY, emptyDraft()));
  const [submitting, setSubmitting] = useState(false);
  const [serverErrors, setServerErrors] = useState<string[]>([]);
  const [done, setDone] = useState<MyRequest | null>(null);
  const [topicPicker, setTopicPicker] = useState(false);
  const [mode, setMode] = useState<'idea' | 'script'>(() => (readJson(DRAFT_KEY, emptyDraft()).script ? 'script' : 'idea'));

  const check = useMemo(() => checkSimpleRequest(draft), [draft]);
  const topicChoices = useMemo(() => topics.filter((t) => TOPIC_THEME[t.id]), [topics]);
  const pickedTopic = topics.find((t) => t.id === draft.topicId);
  const name = state.user?.displayName ?? 'Learner';

  const update = (next: SimpleRequestDraft) => {
    setDraft(next);
    setServerErrors([]);
    writeJson(DRAFT_KEY, next);
  };

  const discard = () => {
    update(emptyDraft());
    setMode('idea');
  };

  const submit = async () => {
    if (!check.ok || submitting) return;
    setSubmitting(true);
    setServerErrors([]);
    try {
      const res = await fetch('/api/video-requests', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(draft),
      });
      const data = await res.json();
      if (!res.ok) {
        setServerErrors(data.errors ?? ['Something went wrong. Try again.']);
        return;
      }
      add(data.request);
      setDone(data.request);
      update(emptyDraft());
      setMode('idea');
      window.scrollTo({ top: 0, behavior: 'smooth' });
    } catch {
      setServerErrors(['Could not reach the server. Check your connection and try again.']);
    } finally {
      setSubmitting(false);
    }
  };

  const dirty = Boolean(draft.title || draft.script || draft.topicId);

  return (
    <div className="mx-auto w-full max-w-[640px] md:pt-6 pb-10">
      <header className="px-4 md:px-0 pt-4 md:pt-0 pb-3 flex items-center justify-between">
        <h1 className="font-display text-[28px] font-extrabold tracking-[-0.02em]">Create</h1>
        {tab === 'request' && dirty && (
          <button type="button" onClick={discard} className="h-9 px-3 rounded-full bg-ls-raised text-sm font-semibold inline-flex items-center gap-1 cursor-pointer">
            <X size={15} /> Clear
          </button>
        )}
      </header>

      <div className="mx-3 md:mx-0 mb-4 grid grid-cols-2 rounded-full bg-ls-surface border border-ls-line p-1 text-sm font-semibold">
        {(
          [
            ['request', 'Request a lesson', <Clapperboard key="r" size={16} />],
            ['collab', 'Collaborate', <Users key="c" size={16} />],
          ] as const
        ).map(([k, label, icon]) => (
          <button
            key={k}
            type="button"
            onClick={() => setTab(k)}
            aria-pressed={tab === k}
            className={`h-10 rounded-full inline-flex items-center justify-center gap-2 cursor-pointer transition-colors ${
              tab === k ? 'bg-ls-text text-ls-ink' : 'text-ls-muted hover:text-ls-text'
            }`}
          >
            {icon}
            {label}
          </button>
        ))}
      </div>

      <StudioBanner studio={studio} />

      {isGuest ? (
        <div className="mx-3 md:mx-0 rounded-[22px] bg-ls-surface border border-ls-line p-6 text-center">
          <p className="font-display text-xl font-extrabold">Make lessons with an account</p>
          <p className="mt-1.5 text-sm text-ls-muted max-w-sm mx-auto">
            Requests and collaborations are credited to you, so they need an account. Your progress as a guest comes with you.
          </p>
          <button
            type="button"
            onClick={onNeedAccount}
            className="mt-5 h-11 px-6 rounded-full bg-ls-accent text-ls-ink text-[15px] font-bold cursor-pointer"
          >
            Create an account
          </button>
        </div>
      ) : tab === 'collab' ? (
        <CollabBoard onStarted={add} />
      ) : (
        <>
          {done && (
            <div className="mx-3 md:mx-0 mb-4 flex items-center gap-3 rounded-2xl bg-ls-accent/10 border border-ls-accent/30 px-4 py-3" role="status">
              <span className="h-8 w-8 rounded-[30%] bg-ls-accent text-ls-ink flex items-center justify-center shrink-0">
                <Check size={18} strokeWidth={3} />
              </span>
              <div className="text-sm min-w-0">
                <p className="font-semibold truncate">&ldquo;{done.title}&rdquo; is in</p>
                <p className="text-ls-muted">
                  {done.status === 'pending_review'
                    ? 'The team will look at it, then the studio makes it. Follow it below.'
                    : studio && !studio.online
                      ? 'The studio is offline right now. It starts automatically when the studio is back.'
                      : `Usually ready in ${approx(studio?.typicalBuildSec ?? 900)}. Follow it below.`}
                </p>
              </div>
            </div>
          )}

          <div className="mx-3 md:mx-0 rounded-[22px] bg-ls-surface border border-ls-line overflow-hidden">
            {/* idea / script switch */}
            <div className="grid grid-cols-2 border-b border-ls-line text-sm font-semibold">
              {(
                [
                  ['idea', 'Topic idea', <Sparkles key="i" size={16} />],
                  ['script', 'My own script', <FileText key="s" size={16} />],
                ] as const
              ).map(([key, label, icon]) => (
                <button
                  key={key}
                  type="button"
                  onClick={() => setMode(key)}
                  className={`py-3 inline-flex items-center justify-center gap-2 border-b-2 cursor-pointer ${
                    mode === key ? 'border-ls-accent text-ls-text' : 'border-transparent text-ls-faint'
                  }`}
                >
                  {icon}
                  {label}
                </button>
              ))}
            </div>

            <div className="flex gap-3 px-4 py-4">
              <Avatar name={name} size={36} />
              <div className="flex-1 min-w-0 space-y-3">
                <input
                  value={draft.title}
                  onChange={(e) => update({ ...draft, title: e.target.value })}
                  maxLength={120}
                  placeholder={mode === 'idea' ? 'What should we explain? e.g. Why astronauts float' : 'Title for your lesson'}
                  aria-label="Topic or title"
                  className="w-full bg-transparent text-[17px] font-semibold placeholder:text-ls-faint placeholder:font-normal outline-none"
                />
                {mode === 'script' ? (
                  <textarea
                    value={draft.script}
                    onChange={(e) => update({ ...draft, script: e.target.value })}
                    rows={9}
                    maxLength={8000}
                    placeholder="Paste your script. Seven short beats work best: hook, why it matters, the question, the explanation, the twist, a real example, the takeaway."
                    aria-label="Your script"
                    className="w-full resize-none bg-transparent text-[15px] leading-relaxed placeholder:text-ls-faint outline-none"
                  />
                ) : (
                  <p className="text-sm text-ls-muted leading-relaxed">
                    Just the idea is enough. The studio researches it, writes a 38-second script, animates every scene and voices it.
                  </p>
                )}
              </div>
            </div>
            {mode === 'script' && (
              <p className="px-4 pb-3 text-right text-xs text-ls-faint tabular-nums">{draft.script.length.toLocaleString()} / 8,000</p>
            )}

            <div className="border-t border-ls-line">
              <button type="button" onClick={() => setTopicPicker(true)} className="w-full flex items-center gap-3 px-4 py-3.5 hover:bg-white/5 cursor-pointer text-left">
                <span className="text-[15px] flex-1">Topic</span>
                <span className="text-sm text-ls-muted truncate max-w-[55%]">{pickedTopic?.name ?? 'Let the studio decide'}</span>
                <ChevronRight size={18} className="text-ls-muted" />
              </button>
              <div className="flex items-center gap-3 px-4 py-3.5 border-t border-ls-line">
                <span className="text-[15px] flex-1">Credited to</span>
                <span className="text-sm text-ls-muted">{name}</span>
              </div>
            </div>

            {(serverErrors.length > 0 || (dirty && !check.ok)) && (
              <ul className="px-4 py-3 space-y-1 text-sm text-ls-danger border-t border-ls-line">
                {(serverErrors.length ? serverErrors : check.errors).map((e) => (
                  <li key={e}>{e}</li>
                ))}
              </ul>
            )}

            <div className="px-4 pt-1 pb-4">
              <button
                type="button"
                onClick={submit}
                disabled={!check.ok || submitting}
                className="w-full h-12 rounded-full bg-ls-accent text-ls-ink hover:bg-ls-accent-hover text-[15px] font-bold disabled:opacity-35 cursor-pointer disabled:cursor-default inline-flex items-center justify-center gap-2"
              >
                {submitting && <Loader2 size={16} className="animate-spin" />}
                {submitting ? 'Sending' : 'Send request'}
              </button>
            </div>
          </div>
        </>
      )}

      {mine.length > 0 && (
        <section className="mt-6 px-4 md:px-0">
          <h2 className="font-display text-lg font-bold mb-1">Your requests and collaborations</h2>
          <ul>
            {mine.map((r) => (
              <RequestRow key={r.id} r={r} studio={studio} />
            ))}
          </ul>
        </section>
      )}

      {topicPicker && (
        <Sheet title="Topic" onClose={() => setTopicPicker(false)}>
          <div className="pb-[max(8px,env(safe-area-inset-bottom))]">
            {[{ id: '', name: 'Let the studio decide', icon: 'Sparkles', accentColor: '#9aa0ae' }, ...topicChoices].map((t) => (
              <button
                key={t.id || 'none'}
                type="button"
                onClick={() => {
                  update({ ...draft, topicId: t.id });
                  setTopicPicker(false);
                }}
                className="w-full flex items-center gap-3 px-4 py-2.5 hover:bg-white/5 cursor-pointer text-left"
              >
                <span className="h-10 w-10 rounded-[12px] flex items-center justify-center" style={{ color: t.accentColor, background: `${t.accentColor}22` }}>
                  <TopicIcon name={t.icon} className="h-5 w-5" />
                </span>
                <span className="flex-1 text-[15px]">{t.name}</span>
                {draft.topicId === t.id && <Check size={20} />}
              </button>
            ))}
          </div>
        </Sheet>
      )}
    </div>
  );
}
