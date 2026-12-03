// Uploads rendered videos (and posters) to Vercel Blob so the hosted app can play them.
// Needs BLOB_READ_WRITE_TOKEN (Vercel dashboard -> Storage -> Blob -> your store -> .env.local).
//
//   node scripts/upload-video.mjs <clip-id> <video.mp4> [poster.jpg]
//       -> prints {"videoUrl": "...", "posterUrl": "..."} (used by the studio worker in --remote mode)
//   node scripts/upload-video.mjs --all
//       -> uploads everything in public/videos (+ public/posters) and writes src/data/video-manifest.json,
//          so the existing library plays on Vercel. Commit the manifest, then deploy.
import { put } from '@vercel/blob';
import { readFile, readdir, writeFile } from 'node:fs/promises';
import { existsSync } from 'node:fs';
import path from 'node:path';

const root = path.resolve(path.dirname(new URL(import.meta.url).pathname.replace(/^\/([A-Za-z]:)/, '$1')), '..');

if (!process.env.BLOB_READ_WRITE_TOKEN) {
  console.error('Set BLOB_READ_WRITE_TOKEN first (Vercel -> Storage -> Blob).');
  process.exit(1);
}

async function upload(file, key, contentType) {
  const blob = await put(key, await readFile(file), {
    access: 'public',
    contentType,
    addRandomSuffix: false,
    allowOverwrite: true,
    cacheControlMaxAge: 60 * 60 * 24 * 30,
  });
  return blob.url;
}

async function one(id, videoPath, posterPath) {
  const videoUrl = await upload(videoPath, `videos/${id}.mp4`, 'video/mp4');
  const posterUrl = posterPath && existsSync(posterPath) ? await upload(posterPath, `posters/${id}.jpg`, 'image/jpeg') : undefined;
  return { videoUrl, posterUrl };
}

async function* mp4s(dir) {
  for (const e of await readdir(dir, { withFileTypes: true })) {
    const p = path.join(dir, e.name);
    if (e.isDirectory()) yield* mp4s(p);
    else if (e.name.toLowerCase().endsWith('.mp4')) yield p;
  }
}

if (process.argv[2] === '--all') {
  const manifestPath = path.join(root, 'src', 'data', 'video-manifest.json');
  const manifest = existsSync(manifestPath) ? JSON.parse(await readFile(manifestPath, 'utf8')) : {};
  let n = 0;
  for await (const file of mp4s(path.join(root, 'public', 'videos'))) {
    const id = path.basename(file, '.mp4');
    if (manifest[id] && !process.argv.includes('--force')) continue;
    const { videoUrl, posterUrl } = await one(id, file, path.join(root, 'public', 'posters', `${id}.jpg`));
    manifest[id] = posterUrl ? { video: videoUrl, poster: posterUrl } : { video: videoUrl };
    await writeFile(manifestPath, JSON.stringify(manifest, null, 2) + '\n');
    n += 1;
    console.log(`uploaded ${id}`);
  }
  console.log(`done: ${n} uploaded, ${Object.keys(manifest).length} in src/data/video-manifest.json`);
} else {
  const [id, video, poster] = process.argv.slice(2);
  if (!id || !video) {
    console.error('usage: node scripts/upload-video.mjs <clip-id> <video.mp4> [poster.jpg] | --all');
    process.exit(1);
  }
  console.log(JSON.stringify(await one(id, video, poster)));
}
