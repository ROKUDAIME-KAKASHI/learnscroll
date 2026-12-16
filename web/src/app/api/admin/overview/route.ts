import { qualityFromCounters, sanitizeTimings, sanitizeTokens, TIMING_KEYS, TOKEN_KEYS, type AgentTokens, type ClipCounters, type RequestStatus, type TimingKey, type TimingStats, type TokenStats } from '@/lib/requestTypes';
import { getStore } from '@/lib/server/store';
import { isAdmin, peopleStats, studioInfo } from '@/lib/server/requests';
import { collectVideos, hiddenClips, HIDDEN_KEY } from '@/lib/server/videos';
import { listReports, saveReports } from '@/lib/server/reports';

/**
 * Everything the admin dashboard needs in one call. Needs an admin (see isAdmin).
 *
 * GET  -> { studio, counts, lessons, people, reports, timingStats, tokenStats }
 * POST { action: "hide" | "unhide", clipId }
 * POST { action: "resolve_report", id, resolution: "dismissed" | "hidden" }  ("hidden" also hides the lesson)
 */
export async function GET(request: Request) {
  if (!(await isAdmin(request))) return Response.json({ error: 'unauthorized' }, { status: 401 });
  const store = getStore();
  const [requests, counters, hidden, reports] = await Promise.all([
    store.listRequests(),
    store.getCounters().catch(() => ({})),
    hiddenClips(),
    listReports(),
  ]);
  const { urls, posters } = await collectVideos(requests);
  const hiddenSet = new Set(hidden);

  const counts: Record<RequestStatus, number> = { open: 0, pending_review: 0, queued: 0, in_production: 0, published: 0, declined: 0 };
  for (const r of requests) counts[r.status] += 1;

  const ids = new Set([...Object.keys(urls), ...hidden]);
  const lessons = [...ids].sort().map((id) => {
    const c = (counters as Record<string, ClipCounters>)[id];
    return {
      id,
      poster: posters[id] ?? null,
      views: c?.view ?? 0,
      complete: c?.complete ?? 0,
      score: qualityFromCounters(c).score,
      saves: c?.save ?? 0,
      boosts: c?.boost ?? 0,
      comments: c?.comment ?? 0,
      quizRight: c?.quiz_right ?? 0,
      quizWrong: c?.quiz_wrong ?? 0,
      hidden: hiddenSet.has(id),
    };
  });

  const sortedReports = [...reports].sort((a, b) => Number(Boolean(a.resolvedAt)) - Number(Boolean(b.resolvedAt)) || b.at.localeCompare(a.at));

  // average seconds per stage over the 30 most recent published lessons that have timings
  const timed = requests
    .filter((r) => r.status === 'published' && r.timings)
    .sort((a, b) => (b.finishedAt ?? b.submittedAt).localeCompare(a.finishedAt ?? a.submittedAt))
    .slice(0, 30);
  const sums: Partial<Record<TimingKey, { sum: number; n: number }>> = {};
  for (const r of timed) {
    const t = sanitizeTimings(r.timings) ?? {};
    for (const k of TIMING_KEYS) {
      if (typeof t[k] !== 'number') continue;
      const s = (sums[k] ??= { sum: 0, n: 0 });
      s.sum += t[k];
      s.n += 1;
    }
  }
  const avg: TimingStats['avg'] = {};
  for (const k of TIMING_KEYS) {
    const s = sums[k];
    if (s) avg[k] = Math.round((s.sum / s.n) * 10) / 10;
  }
  const timingStats: TimingStats = { count: timed.length, avg };

  // average agent tokens per video over the 30 most recent finished videos that reported them
  const counted = requests
    .map((r) => ({ r, t: sanitizeTokens(r.tokens) }))
    .filter((x): x is { r: typeof x.r; t: AgentTokens } => Boolean(x.t) && (x.r.status === 'published' || x.r.status === 'declined'))
    .sort((a, b) => (b.r.finishedAt ?? b.r.submittedAt).localeCompare(a.r.finishedAt ?? a.r.submittedAt))
    .slice(0, 30);
  const tokenAvg = { fresh: 0, cached: 0, output: 0, calls: 0 } as AgentTokens;
  for (const { t } of counted) for (const k of TOKEN_KEYS) tokenAvg[k] += t[k] / counted.length;
  for (const k of TOKEN_KEYS) tokenAvg[k] = Math.round(tokenAvg[k]);
  const tokenStats: TokenStats = {
    count: counted.length,
    avg: tokenAvg,
    last: counted[0] ? { id: counted[0].r.id, tokens: counted[0].t } : undefined,
  };

  return Response.json({
    timingStats,
    tokenStats,
    studio: await studioInfo(requests),
    counts,
    lessons,
    people: peopleStats(requests),
    reports: sortedReports,
  });
}

export async function POST(request: Request) {
  if (!(await isAdmin(request))) return Response.json({ error: 'unauthorized' }, { status: 401 });
  const b = (await request.json().catch(() => ({}))) as Record<string, unknown>;
  const store = getStore();

  const setHidden = async (clipId: string, hide: boolean) => {
    const cur = await hiddenClips();
    const next = hide ? [...new Set([...cur, clipId])] : cur.filter((x) => x !== clipId);
    await store.setKv(HIDDEN_KEY, next);
  };

  if (b.action === 'hide' || b.action === 'unhide') {
    const clipId = typeof b.clipId === 'string' ? b.clipId : '';
    if (!/^clip-[a-z0-9-]+$/i.test(clipId)) return Response.json({ error: 'bad clip' }, { status: 400 });
    await setHidden(clipId, b.action === 'hide');
    return Response.json({ ok: true });
  }

  if (b.action === 'resolve_report') {
    const id = typeof b.id === 'string' ? b.id : '';
    const resolution = b.resolution === 'hidden' ? 'hidden' : b.resolution === 'dismissed' ? 'dismissed' : null;
    if (!resolution) return Response.json({ error: 'bad resolution' }, { status: 400 });
    const list = await listReports();
    const rep = list.find((r) => r.id === id);
    if (!rep) return Response.json({ error: 'not found' }, { status: 404 });
    if (resolution === 'hidden') await setHidden(rep.clipId, true);
    await saveReports(list.map((r) => (r.id === id ? { ...r, resolvedAt: new Date().toISOString(), resolution } : r)));
    return Response.json({ ok: true });
  }

  return Response.json({ error: 'unknown action' }, { status: 400 });
}
