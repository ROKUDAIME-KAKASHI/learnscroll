'use client';

import React, { useState } from 'react';
import { Flag } from 'lucide-react';
import { btnDanger, btnGhost, Empty, Thumb, when } from './ui';
import type { AdminReport } from './useAdminData';

export function ReportRow({
  rep,
  titleFor,
  posterFor,
  onResolve,
}: {
  rep: AdminReport;
  titleFor: (id: string) => string;
  posterFor: (id: string) => string | null;
  onResolve: (id: string, resolution: 'dismissed' | 'hidden') => Promise<void>;
}) {
  const [busy, setBusy] = useState(false);
  const run = async (res: 'dismissed' | 'hidden') => {
    setBusy(true);
    try {
      await onResolve(rep.id, res);
    } finally {
      setBusy(false);
    }
  };
  return (
    <li className="flex items-start gap-3 py-3">
      <Thumb src={posterFor(rep.clipId)} size="sm" />
      <div className="min-w-0 flex-1 text-sm">
        <p className="font-semibold break-words">{titleFor(rep.clipId)}</p>
        <p className="text-xs text-ls-muted">
          <Flag size={11} className={`inline -mt-0.5 mr-1 ${rep.resolvedAt ? 'text-ls-faint' : 'text-ls-danger'}`} />
          {rep.reason} · {when(rep.at)}
        </p>
        {rep.notes && <p className="mt-0.5 text-xs text-ls-muted break-words">&ldquo;{rep.notes}&rdquo;</p>}
        {rep.resolvedAt && <p className="mt-0.5 text-xs text-ls-accent">{rep.resolution === 'hidden' ? 'Lesson hidden' : 'Dismissed'} · {when(rep.resolvedAt)}</p>}
        {!rep.resolvedAt && (
          <div className="mt-2 flex gap-1.5">
            <button type="button" disabled={busy} onClick={() => run('dismissed')} className={btnGhost}>Dismiss</button>
            <button type="button" disabled={busy} onClick={() => run('hidden')} className={btnDanger}>Hide lesson</button>
          </div>
        )}
      </div>
    </li>
  );
}

export function ReportsTab(props: {
  reports: AdminReport[];
  titleFor: (id: string) => string;
  posterFor: (id: string) => string | null;
  onResolve: (id: string, resolution: 'dismissed' | 'hidden') => Promise<void>;
}) {
  if (props.reports.length === 0) return <Empty text="No reports yet." />;
  return (
    <ul className="divide-y divide-ls-line">
      {props.reports.map((rep) => (
        <ReportRow key={rep.id} rep={rep} {...props} />
      ))}
    </ul>
  );
}
