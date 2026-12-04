'use client';

import React, { useMemo, useState } from 'react';
import { Eye, EyeOff } from 'lucide-react';
import { btnGhost, btnDanger, Chip, Empty, SearchBox, Thumb } from './ui';
import type { AdminLesson } from './useAdminData';

type Sort = 'views' | 'quality' | 'lowest';

export function LessonsTab({
  lessons,
  titleFor,
  onHide,
}: {
  lessons: AdminLesson[];
  titleFor: (id: string) => string;
  onHide: (id: string, hide: boolean) => Promise<void>;
}) {
  const [sort, setSort] = useState<Sort>('views');
  const [q, setQ] = useState('');
  const [busyId, setBusyId] = useState<string | null>(null);

  const list = useMemo(() => {
    const needle = q.trim().toLowerCase();
    const rows = lessons.filter((l) => !needle || `${titleFor(l.id)} ${l.id}`.toLowerCase().includes(needle));
    return rows.sort((a, b) => (sort === 'views' ? b.views - a.views : sort === 'quality' ? b.score - a.score : a.score - b.score) || a.id.localeCompare(b.id));
  }, [lessons, q, sort, titleFor]);

  const toggle = async (l: AdminLesson) => {
    setBusyId(l.id);
    try {
      await onHide(l.id, !l.hidden);
    } finally {
      setBusyId(null);
    }
  };

  return (
    <div>
      <SearchBox value={q} onChange={setQ} placeholder="Search lessons" />
      <div className="flex gap-2 overflow-x-auto no-scrollbar py-3">
        <Chip active={sort === 'views'} onClick={() => setSort('views')}>Most views</Chip>
        <Chip active={sort === 'quality'} onClick={() => setSort('quality')}>Best quality</Chip>
        <Chip active={sort === 'lowest'} onClick={() => setSort('lowest')}>Lowest quality</Chip>
        <span className="shrink-0 self-center pl-1 text-xs text-ls-faint">{list.length} lessons</span>
      </div>
      {list.length === 0 ? (
        <Empty text="No lessons match." />
      ) : (
        <ul className="divide-y divide-ls-line">
          {list.map((l) => {
            const completion = l.views ? Math.min(100, Math.round((l.complete / l.views) * 100)) : null;
            const quiz = l.quizRight + l.quizWrong;
            return (
              <li key={l.id} className={`flex items-center gap-3 py-3 ${l.hidden ? 'opacity-70' : ''}`}>
                <Thumb src={l.poster} />
                <div className="min-w-0 flex-1">
                  <p className="text-sm font-semibold break-words flex flex-wrap items-center gap-1.5">
                    {titleFor(l.id)}
                    {l.hidden && <span className="rounded-full bg-ls-danger/20 text-ls-danger text-[10px] font-bold px-2 py-0.5">HIDDEN</span>}
                  </p>
                  <p className="text-[11px] text-ls-faint break-all">{l.id}</p>
                  <p className="mt-1 text-xs text-ls-muted flex flex-wrap gap-x-3 gap-y-0.5 tabular-nums">
                    <span>{l.views} views</span>
                    <span>{completion === null ? 'no completion yet' : `${completion}% finished`}</span>
                    <span className="font-semibold text-ls-text">Quality {l.score}</span>
                    <span>{l.saves} saves · {l.boosts} boosts · {l.comments} comments</span>
                    {quiz > 0 && <span>Quiz {l.quizRight}/{quiz} right</span>}
                  </p>
                </div>
                <button type="button" disabled={busyId === l.id} onClick={() => toggle(l)} className={`${l.hidden ? btnGhost : btnDanger} shrink-0`}>
                  {l.hidden ? <Eye size={14} /> : <EyeOff size={14} />}
                  <span className="hidden sm:inline">{l.hidden ? 'Show again' : 'Hide from feed'}</span>
                  <span className="sm:hidden">{l.hidden ? 'Show' : 'Hide'}</span>
                </button>
              </li>
            );
          })}
        </ul>
      )}
    </div>
  );
}
