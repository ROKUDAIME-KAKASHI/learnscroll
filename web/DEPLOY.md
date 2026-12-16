# Hosting LearnScroll (Vercel + Neon, studio on your PC)

The website and its data run online all the time. Videos are still made on the studio PC
(Antigravity + the explainer engine), only while that PC is on.

```
students ──> Vercel (Next.js app) ──> Neon Postgres  (accounts, progress, requests, collaborations, quality, studio)
                    │                        ▲
                    │ plays videos from      │ claims jobs, reports back (STUDIO_TOKEN)
                    ▼                        │
              Vercel Blob  <──── uploads ── studio PC: watch_requests.py --remote  ->  agy  ->  engine
```

- Studio off: requests wait. Students see "Studio offline. It starts automatically when the studio is back."
- Studio on: it checks in every 30 s, takes approved requests one at a time (about 5 min each so far),
  uploads the video and poster, and the lesson appears for everyone.
- Review: once hosted, every request and collaboration waits in **Admin → Requests** until you approve it.
  Keep this on. The studio runs an AI agent with full access to your PC, and approving is your check that
  a student's text is a real lesson topic and not an attempt to make the agent do something else.

## Accounts

- Learners sign up with name, email and password. Passwords are stored only as scrypt hashes; sessions are
  random tokens in an httpOnly cookie (30 days), stored hashed in `ls_sessions`.
- Each account's progress (topics, streak, XP, saves, likes, watched lessons, quiz answers) is saved in
  `ls_user_state` and loads on any device the person signs in on.
- Requests and collaborations record the account id, so credit and the collaboration numbers belong to the
  person, not the name. Guests can watch and learn but need an account to request or collaborate; upgrading
  keeps their guest progress.
- Admins: list admin emails in `ADMIN_EMAILS` (comma-separated). Signed in with one of them, Admin -> Requests
  works without the ADMIN_TOKEN.

## One-time setup

1. **Neon**: create a project at neon.tech and copy the connection string (`postgresql://...sslmode=require`).
   The app creates its tables (`ls_users`, `ls_sessions`, `ls_user_state`, `ls_requests`, `ls_clip_counters`, `ls_kv`) on first use.
2. **Secrets**: make two long random strings, for example in PowerShell:
   `$b = New-Object byte[] 32; [Security.Cryptography.RandomNumberGenerator]::Create().GetBytes($b); ($b | % { $_.ToString('x2') }) -join ''`
   (run it twice). One is `STUDIO_TOKEN`, one is `ADMIN_TOKEN`.
3. **Vercel**: import the `web/` folder as a project (framework: Next.js, root directory: `web`).
   Add `DATABASE_URL`, `STUDIO_TOKEN`, `ADMIN_TOKEN` and `ADMIN_EMAILS` (your email) under Settings → Environment Variables.
4. **Blob storage**: in Vercel → Storage, create a Blob store and connect it to the project. Copy its
   `BLOB_READ_WRITE_TOKEN`.
5. **Move the existing videos** (public/videos is about 260 MB, too big to ship with every deploy), from `web/`:
   ```powershell
   $env:BLOB_READ_WRITE_TOKEN = "<token>"
   npm run posters
   npm run upload-videos
   ```
   This writes `src/data/video-manifest.json`. Commit it. Then add a `web/.vercelignore` containing
   `public/videos` so the raw files stay off Vercel, and deploy.
6. **Move existing requests** (optional): the 12 published student videos are covered by step 5.
   Their credits live in `scripts/requests/requests.json`; re-create collaborations in the app if needed.

## Running the studio

Easiest: put `LS_STUDIO_URL`, `STUDIO_TOKEN` and `BLOB_READ_WRITE_TOKEN` in `web/.env.studio` (see
`.env.example`; the file is gitignored). Then `npm run dev` in `web/` starts the site and the studio worker
together (worker output is prefixed `[studio]`); `npm run dev:site` starts the site alone.

Alternatively, run the worker by hand on the studio PC, from `free-explainer-engine/`:

```powershell
$env:STUDIO_TOKEN = "<same as on Vercel>"
$env:BLOB_READ_WRITE_TOKEN = "<blob token>"
.\.venv\Scripts\python.exe scripts\watch_requests.py --remote https://<your-app>.vercel.app
```

Leave it running. Stop it with Ctrl+C; anything not started stays in the queue.

How the worker builds videos:

- **Parallel jobs**: up to 2 requests at once (`--parallel N` or `LS_STUDIO_PARALLEL`, 1 to 3). Scripts and
  animations run side by side, but only one render runs at a time (a lock file in
  `web/scripts/requests/.render.lock`), so a finished animation waits for the render slot.
- **One agent run per job**: the agent writes the script (if the brief has none) and the animations, and stops
  once `--check` passes. The worker then previews (flagging any scene that draws nothing), renders and publishes
  in plain Python, so no tokens are spent waiting on renders. If a check or the render fails, the agent gets one
  short fix-up run with only the error. `LS_BUILD_MODEL` picks the model (default: the CLI's own);
  `--timeout` (default 1500 s) covers the whole job.
- **Token report**: with agy, each job's token use (fresh input, re-read input, output, model calls) is read from
  agy's own conversation records, logged, and sent as `tokens` on `done`/`failed` (local mode: `requests.json`).
  The admin Overview shows the average per video.
- **Voice recorded early**: as soon as the script appears in the brief, the worker records the narration and Whisper caption
  timings (`render_script_episodes.py --prewarm-voice <id>`) while the animations are built; the render then
  finds them cached. Set `LS_EARLY_VOICE=0` to turn it off.
- **Stage timings**: each job reports seconds per stage (`timings` on `done`/`failed`; local mode writes them
  into `requests.json`). The admin Overview's "Where the time goes" card averages the last 30 published lessons.
- **Progress shown in the app**: Writing the script, Building animations, Waiting for the render slot,
  Recording the voice, Timing captions, Rendering the video, Publishing. The worker writes
  `web/scripts/requests/progress/<clip-id>.json` and reports changes every ~3 s (`POST /api/studio/jobs`
  `{action: "progress", id, stage}`; the app ignores it unless the request is in production).
- The heartbeat now lists every busy request (`busy: string[]`, plus the old comma-joined `busyWith`), so deploy the
  app before running a new worker against it (an old app ignores progress calls with "unknown action", which the
  worker only logs).

## Local mode (no hosting)

With no `DATABASE_URL` / `STUDIO_TOKEN`, everything works as before on the studio PC: data lives in
`web/scripts/requests/*.json`, a new request starts the worker automatically, and there is no review step
(set `LS_REVIEW_REQUESTS=1` to turn review on locally too).

## Known limits

- No email verification or password reset yet: that needs an email-sending service. Until then, a person who
  forgets their password has to make a new account (an admin can't see or recover passwords).
- Sign-in throttling (8 tries per 15 minutes) is kept per server instance; add a shared limit before a big launch.
- Discussion comments are saved to each person's account but are not yet visible to other learners.
  The quality score uses anonymous, rate-limited signals from everyone, but someone determined could still inflate a lesson.
- Lessons rendered outside the request flow (new packs) need `npm run upload-videos` and a redeploy to show up.
