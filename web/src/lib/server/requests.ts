import 'server-only';
import { COLLAB_PARTS, creditsFor, type PublicRequest, type StudioInfo, type VideoRequestRecord } from '@/lib/requestTypes';
import { authorized, getStore, isRemoteStudio, reviewRequired } from '@/lib/server/store';
import { adminEmails, currentAccount } from '@/lib/server/accounts';

const DEFAULT_BUILD_SEC = 15 * 60;
const HEARTBEAT_FRESH_MS = 2 * 60 * 1000;

function secondsBetween(a?: string, b?: string): number | null {
  if (!a || !b) return null;
  const d = (new Date(b).getTime() - new Date(a).getTime()) / 1000;
  return Number.isFinite(d) && d > 30 && d < 6 * 3600 ? d : null;
}

function median(xs: number[]): number {
  const s = [...xs].sort((a, b) => a - b);
  const m = Math.floor(s.length / 2);
  return s.length % 2 ? s[m] : (s[m - 1] + s[m]) / 2;
}

export async function studioInfo(list?: VideoRequestRecord[]): Promise<StudioInfo> {
  const store = getStore();
  const all = list ?? (await store.listRequests());
  const durations = all
    .filter((r) => r.status === 'published')
    .map((r) => secondsBetween(r.startedAt, r.finishedAt))
    .filter((d): d is number => d !== null)
    .slice(-12);
  const remote = isRemoteStudio();
  const beat = await store.lastBeat();
  const fresh = beat ? Date.now() - new Date(beat.lastSeen).getTime() < HEARTBEAT_FRESH_MS : false;
  return {
    online: remote ? fresh : true, // locally, the app itself starts the studio worker
    mode: remote ? 'remote' : 'local',
    lastSeen: beat?.lastSeen,
    busyWith: fresh ? beat?.busyWith : undefined,
    busy: fresh ? (beat?.busy ?? (beat?.busyWith ? beat.busyWith.split(',').filter(Boolean) : [])) : [],
    queueLength: all.filter((r) => r.status === 'queued').length,
    typicalBuildSec: durations.length ? Math.round(median(durations)) : DEFAULT_BUILD_SEC,
    sampleSize: durations.length,
    reviewRequired: reviewRequired(),
  };
}

/** Adds queue position and an estimated "ready in" time to each request. */
export function withEta(list: VideoRequestRecord[], all: VideoRequestRecord[], info: StudioInfo): PublicRequest[] {
  const queued = all.filter((r) => r.status === 'queued').sort((a, b) => a.submittedAt.localeCompare(b.submittedAt));
  const building = all.find((r) => r.status === 'in_production');
  const buildLeft = building?.startedAt
    ? Math.max(60, info.typicalBuildSec - (Date.now() - new Date(building.startedAt).getTime()) / 1000)
    : 0;
  return list.map((r) => {
    const out: PublicRequest = { ...r };
    if (r.status === 'queued') {
      const pos = queued.findIndex((q) => q.id === r.id) + 1;
      out.position = pos;
      out.etaSec = Math.round(buildLeft + pos * info.typicalBuildSec);
    } else if (r.status === 'in_production') {
      out.etaSec = r.startedAt
        ? Math.round(Math.max(60, info.typicalBuildSec - (Date.now() - new Date(r.startedAt).getTime()) / 1000))
        : info.typicalBuildSec;
    }
    return out;
  });
}

/** Markdown brief for a collaboration: the starter's idea plus every part people added, with credits. */
export function collabBriefMd(r: VideoRequestRecord): string {
  const lines = [
    `# Student video request: ${r.id}`,
    '',
    `> Collaboration started ${r.submittedAt} by ${r.author}. Credits: ${creditsFor(r).join(', ')}.`,
    '> Process locally with the `new-explainer-video` skill: use the parts below as raw material, fact-check them,',
    '> structure a 7-scene script, build bespoke animations, and render.',
    '',
    `- **Title / Topic**: ${r.title}`,
    `- **Category**: ${r.topicId || 'custom'}`,
    '',
    '## What the starter asked for',
    '',
    r.brief?.trim() || '_No extra notes._',
    '',
    '## Parts from collaborators',
    '',
  ];
  for (const part of COLLAB_PARTS) {
    const items = (r.contributions ?? []).filter((c) => c.part === part.key);
    if (!items.length) continue;
    lines.push(`### ${part.label}`, '');
    for (const c of items) lines.push(`- ${c.name}: ${c.text.replace(/\s+/g, ' ').trim()}`);
    lines.push('');
  }
  if (!(r.contributions ?? []).length) lines.push('_Nobody added parts; write it from the title and notes._', '');
  return lines.join('\n');
}

/** Admin = signed in with an email listed in ADMIN_EMAILS, or the ADMIN_TOKEN (and open in plain local mode). */
export async function isAdmin(request: Request): Promise<boolean> {
  if (authorized(request, 'ADMIN_TOKEN')) return true;
  const me = await currentAccount(request);
  return Boolean(me && adminEmails().includes(me.email));
}

export interface PersonStats {
  /** account id, or "name:<name>" for people from before accounts */
  key: string;
  name: string;
  requests: number;
  published: number;
  collabsStarted: number;
  collabsJoined: number;
  contributions: number;
  /** published collaborations this person started or added to */
  collabVideos: number;
}

export function peopleStats(all: VideoRequestRecord[]): PersonStats[] {
  const map = new Map<string, PersonStats>();
  const get = (key: string, name: string) => {
    let s = map.get(key);
    if (!s) {
      s = { key, name: name.trim(), requests: 0, published: 0, collabsStarted: 0, collabsJoined: 0, contributions: 0, collabVideos: 0 };
      map.set(key, s);
    }
    return s;
  };
  const keyOf = (id: string | undefined, name: string) => id ?? `name:${name.trim().toLowerCase()}`;
  for (const r of all) {
    if (r.status === 'declined') continue;
    const starterKey = keyOf(r.authorId, r.author);
    const starter = get(starterKey, r.author);
    starter.requests += 1;
    if (r.status === 'published') starter.published += 1;
    if (r.kind !== 'collab') continue;
    starter.collabsStarted += 1;
    const joined = new Set<string>();
    const names = new Map<string, string>([[starterKey, r.author]]);
    for (const c of r.contributions ?? []) {
      const k = keyOf(c.userId, c.name);
      names.set(k, c.name);
      get(k, c.name).contributions += 1;
      if (k !== starterKey) joined.add(k);
    }
    for (const k of joined) map.get(k)!.collabsJoined += 1;
    if (r.status === 'published') {
      for (const [k, n] of names) get(k, n).collabVideos += 1;
    }
  }
  return [...map.values()].sort((a, b) => b.collabVideos + b.published - (a.collabVideos + a.published));
}

/** Fields safe to show anyone (no private brief text). */
export function publicView(r: VideoRequestRecord): VideoRequestRecord {
  return {
    id: r.id,
    title: r.title,
    topicId: r.topicId,
    author: r.author,
    authorId: r.authorId,
    submittedAt: r.submittedAt,
    status: r.status,
    kind: r.kind ?? 'solo',
    note: r.note,
    brief: r.kind === 'collab' ? r.brief : undefined,
    contributions: r.contributions,
    startedAt: r.startedAt,
    finishedAt: r.finishedAt,
    stage: r.status === 'in_production' ? r.stage : undefined,
    videoUrl: r.videoUrl,
    posterUrl: r.posterUrl,
    tags: r.tags,
  };
}
