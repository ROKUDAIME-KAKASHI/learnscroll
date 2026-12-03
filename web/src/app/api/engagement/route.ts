import type { EngagementType } from '@/lib/requestTypes';
import { getStore } from '@/lib/server/store';

const TYPES = new Set<EngagementType>([
  'view', 'complete', 'click', 'unclick', 'save', 'unsave', 'boost', 'unboost', 'comment', 'quiz_right', 'quiz_wrong',
]);
const MAX_EVENTS = 40;

/**
 * POST /api/engagement { events: [{ clipId, type }] }
 * Anonymous, batched learner signals that feed the shared quality score (see qualityFromCounters).
 * Each batch is capped and each clip can move each counter by at most one per batch, so a single
 * client can't inflate a lesson quickly.
 */
export async function POST(request: Request) {
  const raw = await request.text();
  if (raw.length > 8000) return Response.json({ error: 'too large' }, { status: 413 });
  let body: { events?: unknown };
  try {
    body = JSON.parse(raw);
  } catch {
    return Response.json({ error: 'bad json' }, { status: 400 });
  }
  const seen = new Set<string>();
  const events: { clipId: string; type: EngagementType }[] = [];
  for (const e of Array.isArray(body.events) ? body.events.slice(0, MAX_EVENTS) : []) {
    const clipId = typeof e?.clipId === 'string' ? e.clipId.slice(0, 80) : '';
    const type = e?.type as EngagementType;
    if (!/^clip-[a-z0-9-]+$/i.test(clipId) || !TYPES.has(type)) continue;
    const k = `${clipId}:${type}`;
    if (seen.has(k)) continue;
    seen.add(k);
    events.push({ clipId, type });
  }
  if (events.length) await getStore().addCounters(events);
  return Response.json({ ok: true, accepted: events.length });
}
