import { listReports, saveReports, type ServerReport } from '@/lib/server/reports';

const REASONS = [
  'Inaccurate information',
  'Missing or wrong creator credit',
  'Audio / caption issue',
  'Inappropriate content',
];

/** POST { clipId, reason, notes? } -> files a report for the team. Open to everyone; admins read it in /admin. */
export async function POST(request: Request) {
  const b = (await request.json().catch(() => ({}))) as Record<string, unknown>;
  const clipId = typeof b.clipId === 'string' ? b.clipId.trim() : '';
  if (!/^clip-[a-z0-9-]+$/i.test(clipId) || clipId.length > 120) return Response.json({ error: 'bad clip' }, { status: 400 });
  const rawReason = typeof b.reason === 'string' ? b.reason.trim() : '';
  const reason = REASONS.includes(rawReason) ? rawReason : rawReason.slice(0, 40);
  if (!reason) return Response.json({ error: 'reason needed' }, { status: 400 });
  const notes = typeof b.notes === 'string' ? b.notes.trim().slice(0, 300) : '';

  const report: ServerReport = {
    id: `rep-${Date.now().toString(36)}${Math.random().toString(36).slice(2, 6)}`,
    clipId,
    reason,
    ...(notes ? { notes } : {}),
    at: new Date().toISOString(),
  };
  await saveReports([report, ...(await listReports())]);
  return Response.json({ ok: true });
}
