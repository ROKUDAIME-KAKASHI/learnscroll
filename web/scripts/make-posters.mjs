// Builds a poster thumbnail (public/posters/<clip-id>.jpg) for every rendered video in public/videos.
// Grids and feed cards show these instead of a black first frame.
//   node scripts/make-posters.mjs          only videos without a poster (or with a newer video)
//   node scripts/make-posters.mjs --force  rebuild all
import { spawnSync } from 'node:child_process';
import { existsSync, mkdirSync, readdirSync, statSync } from 'node:fs';
import path from 'node:path';

const root = path.resolve(path.dirname(new URL(import.meta.url).pathname.replace(/^\/([A-Za-z]:)/, '$1')), '..');
const videosDir = path.join(root, 'public', 'videos');
const postersDir = path.join(root, 'public', 'posters');
const force = process.argv.includes('--force');
const AT_SEC = '2.2'; // past the first cut, so the hook visual and title are on screen

function* mp4s(dir) {
  for (const entry of readdirSync(dir, { withFileTypes: true })) {
    const p = path.join(dir, entry.name);
    if (entry.isDirectory()) yield* mp4s(p);
    else if (entry.name.toLowerCase().endsWith('.mp4')) yield p;
  }
}

mkdirSync(postersDir, { recursive: true });
let made = 0;
let skipped = 0;
for (const video of mp4s(videosDir)) {
  const id = path.basename(video, '.mp4');
  const out = path.join(postersDir, `${id}.jpg`);
  if (!force && existsSync(out) && statSync(out).mtimeMs >= statSync(video).mtimeMs) {
    skipped += 1;
    continue;
  }
  const r = spawnSync('ffmpeg', ['-y', '-loglevel', 'error', '-ss', AT_SEC, '-i', video, '-frames:v', '1',
    '-vf', 'scale=432:-2', '-q:v', '5', out], { stdio: 'inherit' });
  if (r.status === 0) made += 1;
  else console.error(`failed: ${id}`);
}
console.log(`posters: ${made} made, ${skipped} up to date -> ${postersDir}`);
