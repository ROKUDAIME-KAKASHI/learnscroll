'use client';

import React from 'react';
import { Empty } from './ui';
import type { AdminPerson } from './useAdminData';

const COLS: [string, (p: AdminPerson) => number][] = [
  ['Requests', (p) => p.requests],
  ['Published', (p) => p.published],
  ['Collabs started', (p) => p.collabsStarted],
  ['Collabs joined', (p) => p.collabsJoined],
  ['Contributions', (p) => p.contributions],
];

export function PeopleTab({ people }: { people: AdminPerson[] }) {
  if (people.length === 0) return <Empty text="Nobody has requested a lesson yet." />;
  return (
    <div>
      <div className="hidden sm:flex items-end gap-3 pb-2 text-[11px] text-ls-faint border-b border-ls-line">
        <span className="flex-1">Name</span>
        {COLS.map(([label]) => (
          <span key={label} className="w-[84px] text-center">{label}</span>
        ))}
      </div>
      <ul className="divide-y divide-ls-line">
        {people.map((p) => (
          <li key={p.key} className="py-3 flex flex-col sm:flex-row sm:items-center gap-1.5 sm:gap-3">
            <p className="flex-1 text-sm font-semibold break-words">{p.name || 'Unnamed'}</p>
            <p className="flex flex-wrap gap-x-4 gap-y-0.5 sm:contents text-xs text-ls-muted tabular-nums">
              {COLS.map(([label, get]) => (
                <span key={label} className="sm:w-[84px] sm:text-center">
                  <span className="font-semibold text-ls-text sm:text-sm">{get(p)}</span>
                  <span className="sm:hidden"> {label.toLowerCase()}</span>
                </span>
              ))}
            </p>
          </li>
        ))}
      </ul>
    </div>
  );
}
