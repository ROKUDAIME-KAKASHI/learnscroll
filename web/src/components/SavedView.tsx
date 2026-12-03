'use client';

import React, { useState } from 'react';
import { Bookmark, ExternalLink, Trash2 } from 'lucide-react';
import { useApp } from '@/lib/store';

export function SavedView() {
  const { state, topics, toggleSaveClip } = useApp();
  const [filterTopicId, setFilterTopicId] = useState<string>('all');

  const savedItems = state.savedClips
    .map((saved) => {
      const clip = state.clips.find((c) => c.id === saved.clipId);
      if (!clip || clip.status !== 'approved') return null;
      const topic = topics.find((t) => t.id === clip.topicId);
      const source = state.sources.find((s) => s.id === clip.sourceId);
      return { saved, clip, topic, source };
    })
    .filter((x): x is NonNullable<typeof x> => x !== null)
    .filter((x) => filterTopicId === 'all' || x.clip.topicId === filterTopicId);

  return (
    <div className="max-w-2xl mx-auto px-4 py-6">
      <div className="flex items-center justify-between gap-3 mb-5">
        <div>
          <h1 className="text-xl font-semibold tracking-tight">Saved Clips</h1>
          <p className="text-xs text-slate-400">
            Revisit key takeaways and source links anytime.
          </p>
        </div>

        <select
          value={filterTopicId}
          onChange={(e) => setFilterTopicId(e.target.value)}
          className="rounded-xl border border-white/10 bg-[#0E131D] px-3 py-1.5 text-xs"
        >
          <option value="all">All topics</option>
          {topics.map((t) => (
            <option key={t.id} value={t.id}>
              {t.name}
            </option>
          ))}
        </select>
      </div>

      {savedItems.length === 0 ? (
        <div className="rounded-3xl border border-dashed border-white/15 dark:border-stone-800 p-10 text-center">
          <Bookmark className="h-8 w-8 mx-auto text-stone-400 mb-3" />
          <p className="text-sm font-medium mb-1">No saved clips yet</p>
          <p className="text-xs text-slate-400">
            Tap Save on any clip in Today&apos;s Set to keep it here for review.
          </p>
        </div>
      ) : (
        <div className="space-y-3">
          {savedItems.map(({ clip, topic, source }) => (
            <div
              key={clip.id}
              className="rounded-2xl border border-white/10 bg-[#0E131D] p-4 shadow-xs"
            >
              <div className="flex items-start justify-between gap-3">
                <div>
                  <div className="flex items-center gap-2 mb-1">
                    {topic && (
                      <span className="px-2 py-0.5 rounded-full text-[11px] font-medium bg-white/[0.07] text-stone-700 dark:text-stone-300">
                        {topic.name}
                      </span>
                    )}
                    <span className="text-[11px] capitalize text-stone-400">
                      {clip.level} · {clip.subtopic}
                    </span>
                  </div>
                  <h2 className="font-semibold text-sm sm:text-base">{clip.title}</h2>
                </div>
                <button
                  type="button"
                  onClick={() => toggleSaveClip(clip.id)}
                  title="Remove bookmark"
                  className="p-2 rounded-xl text-stone-400 hover:text-rose-600 hover:bg-white/[0.08] cursor-pointer"
                >
                  <Trash2 className="h-4 w-4" />
                </button>
              </div>

              <ul className="mt-3 space-y-1 text-xs text-stone-600 dark:text-stone-300 list-disc pl-4">
                {clip.keyTakeaways.map((t, i) => (
                  <li key={i}>{t}</li>
                ))}
              </ul>

              {source && (
                <div className="mt-3 pt-3 border-t border-stone-100 dark:border-stone-800 flex items-center justify-between text-xs">
                  <span className="text-slate-400">
                    {source.creatorName} ({source.licenseType})
                  </span>
                  <a
                    href={source.url}
                    target="_blank"
                    rel="noopener noreferrer"
                    className="text-emerald-600 font-medium inline-flex items-center gap-1 hover:underline"
                  >
                    <span>Go deeper</span>
                    <ExternalLink className="h-3.5 w-3.5" />
                  </a>
                </div>
              )}
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
