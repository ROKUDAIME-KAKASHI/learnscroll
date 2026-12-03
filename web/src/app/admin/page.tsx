'use client';

import React, { useMemo, useState } from 'react';
import Link from 'next/link';
import { ArrowLeft, Check, Clapperboard, Flag, Trash2, X } from 'lucide-react';
import { useApp } from '@/lib/store';
import { useCatalog } from '@/lib/catalog';
import { useToast } from '@/components/ui/Toast';
import { AdminRequests } from '@/components/AdminRequests';
import { AppMark } from '@/components/ui/Wordmark';
import type { Clip, ClipStatus, TopicLevel } from '@/types/learnscroll';

type AdminTab = 'requests' | 'clips' | 'add-source' | 'add-clip' | 'reports';

const inputCls =
  'w-full h-10 rounded-lg bg-ls-surface border border-ls-line px-3 text-sm text-ls-text placeholder:text-ls-faint outline-none focus:border-ls-faint [color-scheme:dark]';
const areaCls =
  'w-full rounded-lg bg-ls-surface border border-ls-line px-3 py-2.5 text-sm text-ls-text placeholder:text-ls-faint outline-none focus:border-ls-faint resize-none';

const STATUS_DOT: Record<ClipStatus, string> = {
  draft: 'bg-amber-400',
  approved: 'bg-emerald-400',
  rejected: 'bg-ls-danger',
  removed: 'bg-ls-faint',
};

export default function AdminPage() {
  const { state, topics, hydrated, addSource, addClipWithOptionalQuiz, updateClipStatus, resolveReport } = useApp();
  const { posters } = useCatalog();
  const { toast, show } = useToast();

  const [tab, setTab] = useState<AdminTab>('requests');
  const [filter, setFilter] = useState<ClipStatus | 'all'>('all');

  // Add Source form state
  const [srcTitle, setSrcTitle] = useState('');
  const [srcUrl, setSrcUrl] = useState('');
  const [srcCreator, setSrcCreator] = useState('');
  const [srcLicense, setSrcLicense] = useState('CC BY 4.0');
  const [srcEdits, setSrcEdits] = useState(true);
  const [srcCommercial, setSrcCommercial] = useState(true);
  const [srcCredit, setSrcCredit] = useState('');
  // empty = today (filled in on save; reading the clock during render breaks prerendering)
  const [srcDateChecked, setSrcDateChecked] = useState('');
  const [srcNotes, setSrcNotes] = useState('');

  // Add Clip + Quiz form state
  const [clipSourceId, setClipSourceId] = useState(state.sources[0]?.id ?? '');
  const [clipTopicId, setClipTopicId] = useState(topics[0]?.id ?? '');
  const [clipSubtopic, setClipSubtopic] = useState('');
  const [clipTitle, setClipTitle] = useState('');
  const [clipHook, setClipHook] = useState('');
  const [clipLevel, setClipLevel] = useState<TopicLevel>('beginner');
  const [clipDuration, setClipDuration] = useState(35);
  const [clipVideoUrl, setClipVideoUrl] = useState('');
  const [clipTakeaways, setClipTakeaways] = useState('');

  const [includeQuiz, setIncludeQuiz] = useState(true);
  const [quizQuestion, setQuizQuestion] = useState('');
  const [quizOptA, setQuizOptA] = useState('');
  const [quizOptB, setQuizOptB] = useState('');
  const [quizOptC, setQuizOptC] = useState('');
  const [quizCorrect, setQuizCorrect] = useState(0);
  const [quizExplanation, setQuizExplanation] = useState('');

  const sortedClips = useMemo(() => {
    const order: Record<ClipStatus, number> = { draft: 0, approved: 1, rejected: 2, removed: 3 };
    return [...state.clips]
      .filter((c) => filter === 'all' || c.status === filter)
      .sort((a, b) => order[a.status] - order[b.status]);
  }, [state.clips, filter]);

  if (!hydrated) {
    return (
      <div className="min-h-dvh flex items-center justify-center bg-ls-bg">
        <AppMark className="scale-150" />
      </div>
    );
  }

  const drafts = state.clips.filter((c) => c.status === 'draft').length;
  const openReports = state.reports.filter((r) => !r.resolvedAt);

  const handleCreateSource = (e: React.FormEvent) => {
    e.preventDefault();
    if (!srcTitle.trim() || !srcUrl.trim() || !srcCreator.trim()) return;
    const created = addSource({
      title: srcTitle.trim(),
      url: srcUrl.trim(),
      creatorName: srcCreator.trim(),
      licenseType: srcLicense.trim(),
      allowsEdits: srcEdits,
      allowsCommercial: srcCommercial,
      creditText: srcCredit.trim() || `Credit: ${srcCreator.trim()} (${srcLicense})`,
      dateChecked: srcDateChecked || new Date().toISOString().slice(0, 10),
      permissionNotes: srcNotes.trim() || undefined,
    });
    setClipSourceId(created.id);
    setSrcTitle('');
    setSrcUrl('');
    setSrcCreator('');
    setSrcCredit('');
    setSrcNotes('');
    show('Source saved with its license record');
  };

  const handleCreateClip = (e: React.FormEvent) => {
    e.preventDefault();
    if (!clipTitle.trim() || !clipHook.trim() || !clipSourceId) return;

    const takeaways = clipTakeaways.split('\n').map((s) => s.trim()).filter(Boolean);
    const themeByTopic: Record<string, Clip['visualTheme']> = {
      'topic-coding': 'code',
      'topic-finance': 'finance',
      'topic-comms': 'comms',
      'topic-ai': 'ai',
      'topic-psych': 'psych',
      'topic-career': 'career',
      'topic-productivity': 'productivity',
      'topic-design': 'design',
      'topic-business': 'business',
      'topic-health': 'health',
      'topic-data': 'data',
      'topic-writing': 'writing',
    };
    const captions = [
      { startSec: 0, endSec: Math.floor(clipDuration / 2), text: clipHook.trim() },
      { startSec: Math.floor(clipDuration / 2), endSec: clipDuration, text: takeaways[0] ?? clipTitle.trim() },
    ];
    const quizPayload =
      includeQuiz && quizQuestion.trim() && quizOptA.trim() && quizOptB.trim() && quizOptC.trim()
        ? {
            question: quizQuestion.trim(),
            options: [quizOptA.trim(), quizOptB.trim(), quizOptC.trim()] as [string, string, string],
            correctOptionIndex: quizCorrect,
            explanation: quizExplanation.trim() || 'Reviewed and verified.',
          }
        : null;

    addClipWithOptionalQuiz(
      {
        sourceId: clipSourceId,
        topicId: clipTopicId,
        subtopic: clipSubtopic.trim() || 'General',
        title: clipTitle.trim(),
        hookText: clipHook.trim(),
        level: clipLevel,
        durationSeconds: Number(clipDuration) || 35,
        videoUrl: clipVideoUrl.trim() || undefined,
        language: 'English',
        keyTakeaways: takeaways.length > 0 ? takeaways : [clipHook.trim()],
        captions,
        visualTheme: themeByTopic[clipTopicId] ?? 'code',
      },
      quizPayload,
    );

    setClipTitle('');
    setClipHook('');
    setClipSubtopic('');
    setClipVideoUrl('');
    setClipTakeaways('');
    setQuizQuestion('');
    setQuizOptA('');
    setQuizOptB('');
    setQuizOptC('');
    setQuizExplanation('');
    setTab('clips');
    setFilter('draft');
    show('Clip saved as a draft. Approve it to publish.');
  };

  const tabs: { key: AdminTab; label: string; count?: number }[] = [
    { key: 'requests', label: 'Requests' },
    { key: 'clips', label: 'Clips', count: drafts },
    { key: 'reports', label: 'Reports', count: openReports.length },
    { key: 'add-clip', label: 'New clip' },
    { key: 'add-source', label: 'New source' },
  ];

  return (
    <div className="min-h-dvh bg-ls-bg text-ls-text pb-16">
      <header className="sticky top-0 z-30 bg-ls-bg/95 backdrop-blur border-b border-ls-line">
        <div className="max-w-[935px] mx-auto px-4 h-[52px] flex items-center gap-4">
          <Link href="/" className="hover:opacity-70" aria-label="Back to the app">
            <ArrowLeft size={24} />
          </Link>
          <h1 className="text-base font-bold flex-1">Admin</h1>
          <span className="text-sm text-ls-muted tabular-nums">
            {state.clips.length} clips · {state.sources.length} sources
          </span>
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
              {t.count ? (
                <span className="min-w-5 h-5 px-1.5 rounded-full bg-ls-danger text-white text-[11px] font-bold inline-flex items-center justify-center tabular-nums">
                  {t.count}
                </span>
              ) : null}
            </button>
          ))}
        </nav>
      </header>

      <main className="max-w-[935px] mx-auto px-4 pt-4">
        {tab === 'requests' && <AdminRequests onToast={show} />}

        {/* REVIEW QUEUE */}
        {tab === 'clips' && (
          <>
            <div className="flex gap-2 overflow-x-auto no-scrollbar pb-3">
              {(['all', 'draft', 'approved', 'rejected', 'removed'] as const).map((f) => (
                <button
                  key={f}
                  type="button"
                  onClick={() => setFilter(f)}
                  aria-pressed={filter === f}
                  className={`shrink-0 h-8 px-3.5 rounded-lg text-sm font-semibold capitalize cursor-pointer ${
                    filter === f ? 'bg-ls-text text-ls-bg' : 'bg-ls-raised hover:bg-[#363636]'
                  }`}
                >
                  {f === 'all' ? `All (${state.clips.length})` : `${f} (${state.clips.filter((c) => c.status === f).length})`}
                </button>
              ))}
            </div>
            {sortedClips.length === 0 ? (
              <Empty text="Nothing here." />
            ) : (
              <ul className="divide-y divide-ls-line">
                {sortedClips.map((clip) => {
                  const source = state.sources.find((s) => s.id === clip.sourceId);
                  const topic = topics.find((t) => t.id === clip.topicId);
                  return (
                    <li key={clip.id} className="flex items-center gap-3 py-3">
                      <span className="relative h-16 w-12 rounded-md overflow-hidden bg-ls-raised shrink-0 flex items-center justify-center">
                        {posters[clip.id] ? (
                          // eslint-disable-next-line @next/next/no-img-element
                          <img src={posters[clip.id]} alt="" className="h-full w-full object-cover" />
                        ) : (
                          <Clapperboard size={18} className="text-ls-faint" />
                        )}
                      </span>
                      <div className="min-w-0 flex-1">
                        <p className="text-sm font-semibold truncate">{clip.title}</p>
                        <p className="text-xs text-ls-muted truncate">
                          {topic?.name ?? clip.topicId} · {clip.level} · {clip.durationSeconds}s
                        </p>
                        <p className="text-xs text-ls-muted truncate flex items-center gap-1.5">
                          <span className={`h-2 w-2 rounded-full ${STATUS_DOT[clip.status]}`} />
                          <span className="capitalize">{clip.status}</span>
                          <span>· {source?.creatorName ?? 'Unknown source'} ({source?.licenseType ?? 'no license'})</span>
                        </p>
                      </div>
                      <div className="flex items-center gap-1.5 shrink-0">
                        {clip.status !== 'approved' && (
                          <IconBtn tone="blue" label="Approve" onClick={() => { updateClipStatus(clip.id, 'approved'); show('Approved'); }}>
                            <Check size={16} strokeWidth={2.5} />
                          </IconBtn>
                        )}
                        {clip.status !== 'rejected' && (
                          <IconBtn label="Reject" onClick={() => { updateClipStatus(clip.id, 'rejected'); show('Rejected'); }}>
                            <X size={16} />
                          </IconBtn>
                        )}
                        {clip.status !== 'removed' && (
                          <IconBtn tone="danger" label="Remove" onClick={() => { updateClipStatus(clip.id, 'removed'); show('Removed from the feed'); }}>
                            <Trash2 size={16} />
                          </IconBtn>
                        )}
                      </div>
                    </li>
                  );
                })}
              </ul>
            )}
          </>
        )}

        {/* REPORTS */}
        {tab === 'reports' &&
          (state.reports.length === 0 ? (
            <Empty icon={<Flag size={28} />} text="No reports yet." />
          ) : (
            <ul className="divide-y divide-ls-line">
              {state.reports.map((rep) => {
                const clip = state.clips.find((c) => c.id === rep.clipId);
                return (
                  <li key={rep.id} className="flex items-center gap-3 py-3">
                    <span className="h-11 w-11 rounded-full bg-ls-raised flex items-center justify-center shrink-0">
                      <Flag size={18} className={rep.resolvedAt ? 'text-ls-faint' : 'text-ls-danger'} />
                    </span>
                    <div className="min-w-0 flex-1 text-sm">
                      <p className="truncate">
                        <span className="font-semibold">{rep.reason}</span> · {clip?.title ?? rep.clipId}
                      </p>
                      {rep.notes && <p className="text-xs text-ls-muted truncate">&ldquo;{rep.notes}&rdquo;</p>}
                      {rep.resolvedAt && <p className="text-xs text-emerald-400">Resolved ({rep.resolution})</p>}
                    </div>
                    {!rep.resolvedAt && (
                      <div className="flex gap-1.5 shrink-0">
                        <PillBtn onClick={() => { resolveReport(rep.id, 'dismissed'); show('Report dismissed'); }}>Dismiss</PillBtn>
                        <PillBtn tone="danger" onClick={() => { resolveReport(rep.id, 'removed'); show('Clip removed'); }}>Remove clip</PillBtn>
                      </div>
                    )}
                  </li>
                );
              })}
            </ul>
          ))}

        {/* NEW SOURCE */}
        {tab === 'add-source' && (
          <form onSubmit={handleCreateSource} className="max-w-[600px] space-y-4">
            <p className="text-sm text-ls-muted">Every clip credits a licensed source. Record the license before adding clips from it.</p>
            <div className="grid sm:grid-cols-2 gap-3">
              <Field label="Source title"><input required value={srcTitle} onChange={(e) => setSrcTitle(e.target.value)} className={inputCls} /></Field>
              <Field label="Creator"><input required value={srcCreator} onChange={(e) => setSrcCreator(e.target.value)} className={inputCls} /></Field>
              <Field label="URL"><input required type="url" placeholder="https://" value={srcUrl} onChange={(e) => setSrcUrl(e.target.value)} className={inputCls} /></Field>
              <Field label="License"><input required value={srcLicense} onChange={(e) => setSrcLicense(e.target.value)} className={inputCls} /></Field>
              <Field label="Credit text (optional)"><input value={srcCredit} onChange={(e) => setSrcCredit(e.target.value)} className={inputCls} /></Field>
              <Field label="License checked on (blank = today)"><input type="date" value={srcDateChecked} onChange={(e) => setSrcDateChecked(e.target.value)} className={inputCls} /></Field>
            </div>
            <div className="rounded-lg border border-ls-line divide-y divide-ls-line">
              <Switch label="Allows edits" on={srcEdits} onChange={() => setSrcEdits((v) => !v)} />
              <Switch label="Allows commercial use" on={srcCommercial} onChange={() => setSrcCommercial((v) => !v)} />
            </div>
            <Field label="Permission notes (optional)">
              <textarea rows={2} value={srcNotes} onChange={(e) => setSrcNotes(e.target.value)} className={areaCls} />
            </Field>
            <SubmitBtn>Save source</SubmitBtn>
          </form>
        )}

        {/* NEW CLIP */}
        {tab === 'add-clip' && (
          <form onSubmit={handleCreateClip} className="max-w-[600px] space-y-4">
            <p className="text-sm text-ls-muted">New clips start as drafts and only reach the feed once approved.</p>
            <div className="grid sm:grid-cols-2 gap-3">
              <Field label="Source">
                <select value={clipSourceId} onChange={(e) => setClipSourceId(e.target.value)} className={inputCls}>
                  {state.sources.map((s) => (
                    <option key={s.id} value={s.id}>{s.creatorName} — {s.title}</option>
                  ))}
                </select>
              </Field>
              <Field label="Topic">
                <select value={clipTopicId} onChange={(e) => setClipTopicId(e.target.value)} className={inputCls}>
                  {topics.map((t) => (
                    <option key={t.id} value={t.id}>{t.name}</option>
                  ))}
                </select>
              </Field>
              <Field label="Title"><input required value={clipTitle} onChange={(e) => setClipTitle(e.target.value)} className={inputCls} /></Field>
              <Field label="Subtopic"><input placeholder="e.g. HTTP, SIPs" value={clipSubtopic} onChange={(e) => setClipSubtopic(e.target.value)} className={inputCls} /></Field>
              <Field label="Level">
                <select value={clipLevel} onChange={(e) => setClipLevel(e.target.value as TopicLevel)} className={inputCls}>
                  <option value="beginner">Beginner</option>
                  <option value="intermediate">Intermediate</option>
                  <option value="advanced">Advanced</option>
                </select>
              </Field>
              <Field label="Length (seconds)">
                <input type="number" min={15} max={90} value={clipDuration} onChange={(e) => setClipDuration(Number(e.target.value))} className={inputCls} />
              </Field>
            </div>
            <Field label="Hook (the one-line idea)"><input required value={clipHook} onChange={(e) => setClipHook(e.target.value)} className={inputCls} /></Field>
            <Field label="Video URL (optional)"><input placeholder="/videos/clip-….mp4" value={clipVideoUrl} onChange={(e) => setClipVideoUrl(e.target.value)} className={inputCls} /></Field>
            <Field label="Key takeaways (one per line)">
              <textarea rows={3} value={clipTakeaways} onChange={(e) => setClipTakeaways(e.target.value)} className={areaCls} />
            </Field>

            <div className="rounded-lg border border-ls-line">
              <Switch label="Add a quick-check question" on={includeQuiz} onChange={() => setIncludeQuiz((v) => !v)} />
              {includeQuiz && (
                <div className="border-t border-ls-line p-3 space-y-3">
                  <input placeholder="Question" value={quizQuestion} onChange={(e) => setQuizQuestion(e.target.value)} className={inputCls} />
                  {([
                    [quizOptA, setQuizOptA],
                    [quizOptB, setQuizOptB],
                    [quizOptC, setQuizOptC],
                  ] as const).map(([val, set], i) => (
                    <label key={i} className="flex items-center gap-2.5">
                      <button
                        type="button"
                        onClick={() => setQuizCorrect(i)}
                        aria-pressed={quizCorrect === i}
                        aria-label={`Mark option ${'ABC'[i]} correct`}
                        className={`h-6 w-6 shrink-0 rounded-full border-2 flex items-center justify-center cursor-pointer ${quizCorrect === i ? 'bg-ls-accent text-ls-ink border-ls-accent' : 'border-ls-faint'}`}
                      >
                        {quizCorrect === i && <Check size={13} strokeWidth={3} />}
                      </button>
                      <input placeholder={`Option ${'ABC'[i]}`} value={val} onChange={(e) => set(e.target.value)} className={inputCls} />
                    </label>
                  ))}
                  <p className="text-xs text-ls-muted">Tap the circle next to the right answer.</p>
                  <input placeholder="One-line explanation" value={quizExplanation} onChange={(e) => setQuizExplanation(e.target.value)} className={inputCls} />
                </div>
              )}
            </div>
            <SubmitBtn>Save as draft</SubmitBtn>
          </form>
        )}
      </main>
      {toast}
    </div>
  );
}

function Field({ label, children }: { label: string; children: React.ReactNode }) {
  return (
    <label className="block">
      <span className="block text-xs font-semibold text-ls-muted mb-1">{label}</span>
      {children}
    </label>
  );
}

function Switch({ label, on, onChange }: { label: string; on: boolean; onChange: () => void }) {
  return (
    <button type="button" role="switch" aria-checked={on} onClick={onChange} className="w-full flex items-center justify-between px-3 py-3 text-sm cursor-pointer">
      {label}
      <span className={`relative h-[26px] w-[44px] rounded-full transition-colors ${on ? 'bg-ls-accent text-ls-ink' : 'bg-ls-faint/60'}`}>
        <span className={`absolute top-[3px] h-5 w-5 rounded-full bg-white transition-all ${on ? 'left-[21px]' : 'left-[3px]'}`} />
      </span>
    </button>
  );
}

function SubmitBtn({ children }: { children: React.ReactNode }) {
  return (
    <button type="submit" className="h-10 px-6 rounded-lg bg-ls-accent text-ls-ink hover:bg-ls-accent-hover text-sm font-semibold cursor-pointer">
      {children}
    </button>
  );
}

function IconBtn({ label, onClick, tone, children }: { label: string; onClick: () => void; tone?: 'blue' | 'danger'; children: React.ReactNode }) {
  const cls = tone === 'blue' ? 'bg-ls-accent text-ls-ink hover:bg-ls-accent-hover' : tone === 'danger' ? 'bg-ls-raised text-ls-danger hover:bg-[#363636]' : 'bg-ls-raised hover:bg-[#363636]';
  return (
    <button type="button" onClick={onClick} title={label} aria-label={label} className={`h-8 w-8 rounded-lg flex items-center justify-center cursor-pointer ${cls}`}>
      {children}
    </button>
  );
}

function PillBtn({ onClick, tone, children }: { onClick: () => void; tone?: 'danger'; children: React.ReactNode }) {
  return (
    <button
      type="button"
      onClick={onClick}
      className={`h-8 px-3 rounded-lg text-sm font-semibold cursor-pointer ${tone === 'danger' ? 'bg-ls-danger hover:opacity-90' : 'bg-ls-raised hover:bg-[#363636]'}`}
    >
      {children}
    </button>
  );
}

function Empty({ text, icon }: { text: string; icon?: React.ReactNode }) {
  return (
    <div className="py-16 text-center text-ls-muted">
      {icon && <div className="mx-auto mb-3 h-14 w-14 rounded-full border-2 border-ls-text text-ls-text flex items-center justify-center">{icon}</div>}
      <p className="text-sm">{text}</p>
    </div>
  );
}
