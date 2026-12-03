import 'server-only';
import { spawn } from 'child_process';
import { closeSync, existsSync, openSync } from 'fs';
import path from 'path';
import { isRemoteStudio } from '@/lib/server/store';

/**
 * Local mode only: start the explainer worker on this machine to drain the queue.
 * The Python script guards against concurrent runs via a PID lockfile.
 * Hosted mode does nothing here: the studio PC polls /api/studio/next instead.
 */
export function triggerRequestWorker(): void {
  if (isRemoteStudio()) return;
  const engineDir = path.resolve(process.cwd(), '..', 'free-explainer-engine');
  const scriptPath = path.join(engineDir, 'scripts', 'watch_requests.py');
  if (!existsSync(scriptPath)) return;

  const venvPython =
    process.platform === 'win32'
      ? path.join(engineDir, '.venv', 'Scripts', 'python.exe')
      : path.join(engineDir, '.venv', 'bin', 'python');
  const pythonBin = existsSync(venvPython) ? venvPython : 'python';

  let logFd: number | undefined;
  try {
    logFd = openSync(path.join(process.cwd(), 'scripts', 'requests', 'worker.log'), 'a');
    const child = spawn(pythonBin, [scriptPath, '--drain'], {
      cwd: engineDir,
      detached: true,
      windowsHide: true,
      stdio: ['ignore', logFd, logFd],
    });
    child.unref();
  } catch {
    // best effort: the request stays queued and the next trigger picks it up
  } finally {
    if (logFd !== undefined) {
      try {
        closeSync(logFd);
      } catch {
        // ignore
      }
    }
  }
}
