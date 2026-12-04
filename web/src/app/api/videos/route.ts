import { qualityFromCounters } from '@/lib/requestTypes';
import { getStore } from '@/lib/server/store';
import { collectVideos, hiddenClips } from '@/lib/server/videos';

/**
 * GET /api/videos -> { ids, urls, posters, quality }
 * Where the videos come from is described in lib/server/videos.ts. Lessons an admin hid are left out.
 * quality = shared 0-100 score per lesson from what learners actually do (see qualityFromCounters).
 */
export async function GET() {
  const store = getStore();
  const [requests, counters, hidden] = await Promise.all([
    store.listRequests().catch(() => []),
    store.getCounters().catch(() => ({})),
    hiddenClips(),
  ]);
  const { urls, posters } = await collectVideos(requests);
  for (const id of hidden) {
    delete urls[id];
    delete posters[id];
  }

  const quality: Record<string, { score: number; views: number }> = {};
  for (const id of Object.keys(urls)) quality[id] = qualityFromCounters((counters as Record<string, object>)[id]);

  return Response.json({ ids: Object.keys(urls).sort(), urls, posters, quality });
}
