// `npm run dev`: starts the Next dev server and, when web/.env.studio is filled in, the studio worker
// that keeps the hosted app showing "Studio online". Plain Node, no dependencies.
//
// The studio settings (LS_STUDIO_URL, STUDIO_TOKEN, BLOB_READ_WRITE_TOKEN) go ONLY to the worker.
// If STUDIO_TOKEN reached Next, the local site would flip into hosted mode (isRemoteStudio).
import { spawn, spawnSync } from "node:child_process";
import { existsSync, readFileSync } from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const webDir = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const engineDir = path.resolve(webDir, "..", "free-explainer-engine");
const isWin = process.platform === "win32";
// Optional worker tuning, also read from .env.studio: LS_STUDIO_PARALLEL (jobs at once, 1-3),
// LS_SCRIPT_MODEL / LS_BUILD_MODEL (model names for the script and build agent runs).
const STUDIO_KEYS = ["LS_STUDIO_URL", "STUDIO_TOKEN", "BLOB_READ_WRITE_TOKEN", "LS_STUDIO_PARALLEL", "LS_SCRIPT_MODEL", "LS_BUILD_MODEL"];

function parseEnvFile(file) {
  const out = {};
  if (!existsSync(file)) return out;
  for (const raw of readFileSync(file, "utf8").split(/\r?\n/)) {
    const line = raw.trim();
    if (!line || line.startsWith("#")) continue;
    const m = line.match(/^(?:export\s+)?([A-Za-z_][A-Za-z0-9_]*)\s*=\s*(.*)$/);
    if (!m) continue;
    let v = m[2].trim();
    if (v.length >= 2 && (v[0] === '"' || v[0] === "'") && v.endsWith(v[0])) v = v.slice(1, -1);
    else v = v.replace(/\s+#.*$/, "");
    out[m[1]] = v;
  }
  return out;
}

const fileEnv = parseEnvFile(path.join(webDir, ".env.studio"));
const studio = {};
for (const k of STUDIO_KEYS) {
  const v = (fileEnv[k] ?? process.env[k] ?? "").trim();
  if (v) studio[k] = v;
}

// Next gets the parent env minus the studio keys.
const nextEnv = { ...process.env };
for (const k of STUDIO_KEYS) delete nextEnv[k];

let shuttingDown = false;
let worker = null;
let nextProc = null;

function killTree(child) {
  if (!child || child.exitCode !== null || child.killed && !isWin) return;
  try {
    if (isWin) spawnSync("taskkill", ["/pid", String(child.pid), "/T", "/F"], { stdio: "ignore" });
    else child.kill("SIGTERM");
  } catch {}
}

function shutdown(code) {
  if (shuttingDown) return;
  shuttingDown = true;
  killTree(worker);
  killTree(nextProc);
  process.exit(code);
}

// --- Next dev server ---
const nextBin = path.join(webDir, "node_modules", "next", "dist", "bin", "next");
nextProc = spawn(process.execPath, [nextBin, "dev", ...process.argv.slice(2)], {
  cwd: webDir,
  env: nextEnv,
  stdio: "inherit",
});
nextProc.on("exit", (code, signal) => shutdown(code ?? (signal ? 1 : 0)));
nextProc.on("error", (e) => {
  console.error(`[dev] could not start next: ${e.message}`);
  shutdown(1);
});

// --- Studio worker ---
const python = path.join(engineDir, ".venv", isWin ? "Scripts" : "bin", isWin ? "python.exe" : "python");
const configured = studio.LS_STUDIO_URL && studio.STUDIO_TOKEN;

function pipeLines(stream, out) {
  let buf = "";
  stream.setEncoding("utf8");
  stream.on("data", (chunk) => {
    buf += chunk;
    const lines = buf.split(/\r?\n/);
    buf = lines.pop();
    for (const l of lines) out.write(`[studio] ${l}\n`);
  });
  stream.on("end", () => {
    if (buf) out.write(`[studio] ${buf}\n`);
  });
}

let restarts = 0;
function startWorker() {
  const parallelArgs = /^\d+$/.test(studio.LS_STUDIO_PARALLEL ?? "") ? ["--parallel", studio.LS_STUDIO_PARALLEL] : [];
  worker = spawn(
    python,
    [path.join("scripts", "watch_requests.py"), "--remote", studio.LS_STUDIO_URL, ...parallelArgs],
    {
      cwd: engineDir,
      env: { ...process.env, ...studio, PYTHONUNBUFFERED: "1", PYTHONIOENCODING: "utf-8" },
      stdio: ["ignore", "pipe", "pipe"],
    },
  );
  pipeLines(worker.stdout, process.stdout);
  pipeLines(worker.stderr, process.stderr);
  const started = Date.now();
  worker.on("error", (e) => console.error(`[studio] could not start: ${e.message}`));
  worker.on("exit", (code) => {
    if (shuttingDown) return;
    console.error(`[studio] worker exited (code ${code}).`);
    // Simple backoff restart; a worker that ran a while resets the counter.
    if (Date.now() - started > 60_000) restarts = 0;
    if (restarts >= 3) {
      console.error("[studio] giving up after repeated failures; the site keeps running. Restart `npm run dev` to retry.");
      return;
    }
    const delay = 5000 * 2 ** restarts++;
    console.error(`[studio] restarting in ${delay / 1000}s...`);
    setTimeout(() => !shuttingDown && startWorker(), delay);
  });
}

// Windows only: opens the Antigravity desktop app (the studio also uses its `agy` command) unless it is already running.
// Launched detached and with nextEnv, so the studio secrets are not passed to it and it survives this launcher stopping.
function openAntigravity() {
  if (!isWin) return;
  const exe =
    fileEnv.ANTIGRAVITY_EXE ??
    process.env.ANTIGRAVITY_EXE ??
    path.join(process.env.LOCALAPPDATA ?? "", "Programs", "antigravity", "Antigravity.exe");
  const running = spawnSync("tasklist", ["/FI", "IMAGENAME eq Antigravity.exe", "/NH"], { encoding: "utf8" });
  if (/Antigravity\.exe/i.test(String(running.stdout ?? ""))) {
    console.log("[dev] Antigravity is already open.");
    return;
  }
  if (!existsSync(exe)) {
    console.log(`[dev] Antigravity not found at ${exe}; the studio will still use the agy command.`);
    return;
  }
  console.log("[dev] Opening Antigravity...");
  try {
    const child = spawn(exe, [], { detached: true, stdio: "ignore", windowsHide: false, env: nextEnv });
    child.on("error", (e) => console.error(`[dev] could not open Antigravity: ${e.message}`));
    child.unref();
  } catch (e) {
    console.error(`[dev] could not open Antigravity: ${e.message}`);
  }
}

if (!configured) {
  console.log("[dev] Studio worker not started: fill in LS_STUDIO_URL and STUDIO_TOKEN in web/.env.studio (see .env.example).");
} else if (!existsSync(python)) {
  console.warn(`[dev] Studio worker not started: Python venv not found at ${python}`);
} else {
  if (!studio.BLOB_READ_WRITE_TOKEN) {
    console.warn("[dev] BLOB_READ_WRITE_TOKEN is not set: finished videos will fail to upload.");
  }
  openAntigravity();
  startWorker();
}

process.on("SIGINT", () => shutdown(0));
process.on("SIGTERM", () => shutdown(0));
if (isWin) process.on("SIGBREAK", () => shutdown(0));
process.on("exit", () => {
  killTree(worker);
  killTree(nextProc);
});
