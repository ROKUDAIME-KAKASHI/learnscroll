// Runs before `next build` (npm "prebuild"). Writes src/data/video-index.json: every video in public/videos
// and poster in public/posters, as site paths. On Vercel the public/ folder is served by the CDN but isn't on
// the server functions' disk, so /api/videos uses this list instead of reading the folder.
import { existsSync, mkdirSync, readdirSync, writeFileSync } from 'node:fs';
import path from 'node:path';

const root = path.resolve(path.dirname(new URL(import.meta.url).pathname.replace(/^\/([A-Za-z]:)/, '$1')), '..');
const videosDir = path.join(root, 'public', 'videos');
const postersDir = path.join(root, 'public', 'posters');

const index = {};
function walk(dir, rel) {
  for (const e of readdirSync(dir, { withFileTypes: true })) {
    if (e.isDirectory()) walk(path.join(dir, e.name), `${rel}${e.name}/`);
    else if (e.name.toLowerCase().endsWith('.mp4')) index[e.name.slice(0, -4)] = { video: `/videos/${rel}${e.name}` };
  }
}
if (existsSync(videosDir)) walk(videosDir, '');
if (existsSync(postersDir)) {
  for (const f of readdirSync(postersDir)) {
    const id = f.slice(0, -4);
    if (f.toLowerCase().endsWith('.jpg') && index[id]) index[id].poster = `/posters/${f}`;
  }
}

mkdirSync(path.join(root, 'src', 'data'), { recursive: true });
writeFileSync(path.join(root, 'src', 'data', 'video-index.json'), JSON.stringify(index, null, 2) + '\n');
console.log(`video index: ${Object.keys(index).length} videos`);
