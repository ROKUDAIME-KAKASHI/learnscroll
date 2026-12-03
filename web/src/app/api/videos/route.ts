import { readdir } from 'fs/promises';
import path from 'path';
import manifest from '@/data/video-manifest.json';
import videoIndex from '@/data/video-index.json';
import { qualityFromCounters } from '@/lib/requestTypes';
import { getStore } from '@/lib/server/store';

type Manifest = Record<string, { video: string; poster?: string }>;

/**
 * GET /api/videos -> { ids, urls, posters, quality }
 *
 * Where videos come from, merged in this order (later wins):
 *  1. public/videos/** and public/posters/*.jpg on this machine (local studio setup)
 *  2. src/data/video-index.json, the same list captured at build time (Vercel functions cannot read public/)
 *  3. src/data/video-manifest.json (videos uploaded to blob storage with `npm run upload-videos`, for hosting)
 *  4. published requests that carry their own videoUrl (made by the studio while the app is hosted)
 * quality = shared 0-100 score per lesson from what learners actually do (see qualityFromCounters).
 */
export async function GET() {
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

  // build-time list of public/videos (written by scripts/build-video-index.mjs before next build)
  for (const [id, m] of Object.entries(videoIndex as Manifest)) {
    if (!urls[id]) urls[id] = m.video;
    if (m.poster && !posters[id]) posters[id] = m.poster;
  }

  for (const [id, m] of Object.entries(manifest as Manifest)) {
    urls[id] = m.video;
    if (m.poster) posters[id] = m.poster;
  }

  const store = getStore();
  const [requests, counters] = await Promise.all([
    store.listRequests().catch(() => []),
    store.getCounters().catch(() => ({})),
  ]);
  for (const r of requests) {
    if (r.status === 'published' && r.videoUrl) {
      urls[r.id] = r.videoUrl;
      if (r.posterUrl) posters[r.id] = r.posterUrl;
    }
  }
  for (const id of Object.keys(posters)) if (!urls[id]) delete posters[id];

  const quality: Record<string, { score: number; views: number }> = {};
  for (const id of Object.keys(urls)) quality[id] = qualityFromCounters((counters as Record<string, object>)[id]);

  return Response.json({ ids: Object.keys(urls).sort(), urls, posters, quality });
}
