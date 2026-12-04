import 'server-only';
import { readdir } from 'fs/promises';
import path from 'path';
import manifest from '@/data/video-manifest.json';
import videoIndex from '@/data/video-index.json';
import type { VideoRequestRecord } from '@/lib/requestTypes';
import { getStore } from '@/lib/server/store';

type Manifest = Record<string, { video: string; poster?: string }>;

export const HIDDEN_KEY = 'hidden_clips';

export async function hiddenClips(): Promise<string[]> {
  const v = await getStore().getKv<string[]>(HIDDEN_KEY).catch(() => null);
  return Array.isArray(v) ? v.filter((x) => typeof x === 'string') : [];
}

/**
 * Every lesson video the server knows about, merged in this order (later wins):
 *  1. public/videos/** and public/posters/*.jpg on this machine (local studio setup)
 *  2. src/data/video-index.json, the same list captured at build time (Vercel functions cannot read public/)
 *  3. src/data/video-manifest.json (videos uploaded to blob storage)
 *  4. published requests that carry their own videoUrl (made by the studio while the app is hosted)
 * Hidden lessons are NOT removed here; callers decide.
 */
export async function collectVideos(requests: VideoRequestRecord[]): Promise<{ urls: Record<string, string>; posters: Record<string, string> }> {
  const urls: Record<string, string> = {};
  const posters: Record<string, string> = {};

  try {
    const root = path.join(process.cwd(), 'public', 'videos');
    for (const entry of await readdir(root, { withFileTypes: true })) {
      if (entry.isFile() && entry.name.toLowerCase().endsWith('.mp4')) {
        urls[entry.name.slice(0, -4)] = `/videos/${entry.name}`;
      } else if (entry.isDirectory()) {
        for (const f of await readdir(path.join(root, entry.name), { withFileTypes: true })) {
          if (f.isFile() && f.name.toLowerCase().endsWith('.mp4')) urls[f.name.slice(0, -4)] = `/videos/${entry.name}/${f.name}`;
        }
      }
    }
    for (const f of await readdir(path.join(process.cwd(), 'public', 'posters'))) {
      if (f.toLowerCase().endsWith('.jpg')) posters[f.slice(0, -4)] = `/posters/${f}`;
    }
  } catch {
    /* hosted: public/ isn't on the function's disk; the manifest and the database cover it */
  }

  for (const [id, m] of Object.entries(videoIndex as Manifest)) {
    if (!urls[id]) urls[id] = m.video;
    if (m.poster && !posters[id]) posters[id] = m.poster;
  }
  for (const [id, m] of Object.entries(manifest as Manifest)) {
    urls[id] = m.video;
    if (m.poster) posters[id] = m.poster;
  }
  for (const r of requests) {
    if (r.status === 'published' && r.videoUrl) {
      urls[r.id] = r.videoUrl;
      if (r.posterUrl) posters[r.id] = r.posterUrl;
    }
  }
  for (const id of Object.keys(posters)) if (!urls[id]) delete posters[id];
  return { urls, posters };
}
