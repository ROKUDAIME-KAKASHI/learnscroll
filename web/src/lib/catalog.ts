'use client';

import { useEffect, useMemo, useState } from 'react';
import { useApp } from '@/lib/store';
import { mergePlayableClips, type PublishedRequestRecord } from '@/lib/clipDiscovery';
import type { Clip, Topic } from '@/types/learnscroll';

/** What the server knows about rendered videos and published student requests. */
export interface CatalogData {
  urls: Record<string, string>;
  posters: Record<string, string>;
  quality: Record<string, { score: number; views: number }>;
  published: PublishedRequestRecord[];
}

let cache: CatalogData | null = null;
let inflight: Promise<CatalogData> | null = null;

function loadCatalog(): Promise<CatalogData> {
  if (cache) return Promise.resolve(cache);
  if (inflight) return inflight;
  type VideosResponse = {
    urls?: Record<string, string>;
    posters?: Record<string, string>;
    quality?: Record<string, { score: number; views: number }>;
  };
  type RequestsResponse = { requests?: PublishedRequestRecord[] };
  inflight = Promise.all([
    fetch('/api/videos')
      .then((r) => (r.ok ? (r.json() as Promise<VideosResponse>) : {}))
      .catch((): VideosResponse => ({})),
    fetch('/api/video-requests?published=1')
      .then((r) => (r.ok ? (r.json() as Promise<RequestsResponse>) : {}))
      .catch((): RequestsResponse => ({})),
  ]).then(([videos, requests]: [VideosResponse, RequestsResponse]) => {
    cache = {
      urls: videos.urls ?? {},
      posters: videos.posters ?? {},
      quality: videos.quality ?? {},
      published: requests.requests ?? [],
    };
    inflight = null;
    return cache;
  });
  return inflight;
}

export const COMMUNITY_TOPIC: Topic = {
  id: 'custom',
  name: 'Community',
  slug: 'custom',
  icon: 'Sparkles',
  description: 'Videos requested by learners',
  accentColor: '#34d399',
};

/**
 * Shared catalog for every tab: fetched once per page load, then served from memory, so switching
 * tabs is instant. `clips` are the approved clips that have a rendered video, with videoUrl filled in.
 */
export function useCatalog() {
  const { state } = useApp();
  const [data, setData] = useState<CatalogData | null>(cache);

  useEffect(() => {
    if (cache) return;
    let cancelled = false;
    loadCatalog().then((d) => {
      if (!cancelled) setData(d);
    });
    return () => {
      cancelled = true;
    };
  }, []);

  const clips: Clip[] = useMemo(
    () => (data ? mergePlayableClips(state.clips, data.published, data.urls) : []),
    [state.clips, data],
  );

  return {
    ready: data !== null,
    clips,
    posters: data?.posters ?? {},
    quality: data?.quality ?? {},
    published: data?.published ?? [],
  };
}

/** Narrator persona per theme (mirrors the engine's engine/voice/personas.py), shown as the reel's audio line. */
const PERSONA_BY_THEME: Record<string, string> = {
  cars: 'Pit-lane Commentator',
  space: 'Mission Control',
  hist: 'The Storyteller',
  art: 'The Gallery Guide',
  design: 'The Gallery Guide',
  tech: 'The Engineer',
  code: 'The Engineer',
  ai: 'The Engineer',
  math: 'The Puzzle Host',
  biz: 'The Analyst',
  fin: 'The Analyst',
  data: 'The Analyst',
};

export function narratorFor(clipId: string): string {
  const theme = clipId.match(/^clip-([a-z]+)-/)?.[1] ?? '';
  return PERSONA_BY_THEME[theme] ?? 'The Coach';
}

/** "3d", "2w", "Mar 4": Instagram-style compact age. */
export function timeAgo(iso: string): string {
  const t = new Date(iso).getTime();
  if (Number.isNaN(t)) return '';
  const sec = Math.max(0, Math.floor((Date.now() - t) / 1000));
  if (sec < 60) return 'now';
  const min = Math.floor(sec / 60);
  if (min < 60) return `${min}m`;
  const h = Math.floor(min / 60);
  if (h < 24) return `${h}h`;
  const d = Math.floor(h / 24);
  if (d < 7) return `${d}d`;
  if (d < 35) return `${Math.floor(d / 7)}w`;
  return new Date(t).toLocaleDateString(undefined, { month: 'short', day: 'numeric' });
}

/** Stable handle for a creator name: "Open Design & Data Collective" -> "opendesigndatacollective". */
export function handleFor(name: string): string {
  return name.toLowerCase().replace(/[^a-z0-9._]/g, '').slice(0, 24) || 'learnscroll';
}
