"""Check and render episodes written in the script.md format (web/scripts/output/*_scripts.md).

Every scene's animation is chosen from that scene's "visual direction" by
engine/scripting/director.py, so each video follows its own script shot by shot.

    .venv\\Scripts\\python.exe scripts\\render_script_episodes.py --list
    .venv\\Scripts\\python.exe scripts\\render_script_episodes.py --next-id cars
    .venv\\Scripts\\python.exe scripts\\render_script_episodes.py --scaffold clip-cars-16   (bespoke animation file)
    .venv\\Scripts\\python.exe scripts\\render_script_episodes.py --check --ids clip-cars-11
    .venv\\Scripts\\python.exe scripts\\render_script_episodes.py --preview --ids clip-cars-11 (contact sheet)
    .venv\\Scripts\\python.exe scripts\\render_script_episodes.py --ids clip-cars-11 --copy-to-web
    .venv\\Scripts\\python.exe scripts\\render_script_episodes.py --pack cars_space
    .venv\\Scripts\\python.exe scripts\\render_script_episodes.py --file my_scripts.md --check --all
"""
import argparse
import contextlib
import json
import os
import re
import shutil
import subprocess
from datetime import datetime, timezone
import sys
import threading
import time
from pathlib import Path

if os.name == "nt":
    import msvcrt
else:
    import fcntl

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from engine.config_loader import load_config  # noqa: E402
from engine.rendering.pipeline import prewarm_voice, run_pipeline  # noqa: E402
from engine.scripting.retention import lint_script  # noqa: E402
from engine.scripting.director import build_project_from_episode, parse_script_md  # noqa: E402
from engine.scripting.tags import save_tags, tags_for_episode  # noqa: E402
from engine.scene_planner.planner import plan_scenes  # noqa: E402
from engine.visuals import bespoke  # noqa: E402
from engine.visuals import looks  # noqa: E402
from engine.voice.personas import persona_for  # noqa: E402

SCRIPTS_DIR = ROOT.parent / "web" / "scripts" / "output"
WEB_VIDEOS_DIR = ROOT.parent / "web" / "public" / "videos"
REQUESTS_DIR = ROOT.parent / "web" / "scripts" / "requests"   # student requests from the app's Create tab
REQUEST_STATUSES = ("queued", "in_production", "published", "declined")
SPECIFIC_HINT = ("generic close-up (hero). Describe what MOVES: a comparison (A vs. B), a graph/curve, a gauge/needle/"
                 "counter, a flow (A -> B -> C), an exploded cross-section (X + Y + Z), gears, waves, an impact, "
                 "a timeline with years, a map pin, particles (air/rain/heat/molecules)...")


def pack_files(file: str | None = None, pack: str | None = None) -> list[Path]:
    if file:
        return [Path(file)]
    if pack == "requests":
        return sorted((REQUESTS_DIR / "queue").glob("*.md"))
    return [f for f in sorted(SCRIPTS_DIR.glob("*_scripts.md")) if not pack or f.name.startswith(pack)]


# ---------------------------------------------------------------- locks and progress stages

# What the studio is doing for a clip, in order (the app shows these; see web/src/lib/requestTypes.ts).
STAGES = ("script", "animating", "waiting_render", "voice", "captions", "rendering", "publishing")
PROGRESS_DIR = REQUESTS_DIR / "progress"
RENDER_LOCK_FILE = REQUESTS_DIR / ".render.lock"
INDEX_LOCK_FILE = REQUESTS_DIR / ".index.lock"
_INDEX_THREAD_LOCK = threading.Lock()


@contextlib.contextmanager
def file_lock(path: Path, poll: float = 0.5, on_wait=None):
    """Exclusive cross-process (and cross-thread) lock on `path`; blocks by polling until it is free.

    Uses msvcrt.locking on Windows and fcntl.flock elsewhere. Both conflict between separate file
    handles, so two threads in one process contend exactly like two processes. The lock dies with the
    process, so a crashed worker never leaves it held. `on_wait()` is called once when we have to wait.
    """
    path.parent.mkdir(parents=True, exist_ok=True)
    fh = open(path, "a+b")
    waited = False
    try:
        while True:
            try:
                if os.name == "nt":
                    fh.seek(0)
                    msvcrt.locking(fh.fileno(), msvcrt.LK_NBLCK, 1)
                else:
                    fcntl.flock(fh.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
                break
            except OSError:
                if not waited:
                    waited = True
                    if on_wait:
                        on_wait()
                time.sleep(poll)
        try:
            yield
        finally:
            try:
                if os.name == "nt":
                    fh.seek(0)
                    msvcrt.locking(fh.fileno(), msvcrt.LK_UNLCK, 1)
                else:
                    fcntl.flock(fh.fileno(), fcntl.LOCK_UN)
            except OSError:
                pass
    finally:
        fh.close()


PROGRESS_LOCK_FILE = PROGRESS_DIR / ".progress.lock"
_PROGRESS_THREAD_LOCK = threading.Lock()
TIMING_KEYS = STAGES + ("voice_early", "total")


def _read_progress(clip_id: str) -> dict:
    try:
        data = json.loads((PROGRESS_DIR / f"{clip_id}.json").read_text(encoding="utf-8"))
        return data if isinstance(data, dict) else {}
    except (OSError, ValueError):
        return {}


def write_stage(clip_id: str, stage: str) -> None:
    """Record a clip's current stage in web/scripts/requests/progress/<clip-id>.json.

    The file holds {stage, at, history: [[stage, at], ...]}; the history gives each stage's duration
    (stage_timings). Repeating the current stage is a no-op, so its start time is kept.
    """
    if stage not in STAGES:
        return
    PROGRESS_DIR.mkdir(parents=True, exist_ok=True)
    dest = PROGRESS_DIR / f"{clip_id}.json"
    with _PROGRESS_THREAD_LOCK, file_lock(PROGRESS_LOCK_FILE, poll=0.05):
        data = _read_progress(clip_id)
        if data.get("stage") == stage:
            return
        now = time.time()
        history = [h for h in data.get("history", []) if isinstance(h, list) and len(h) == 2]
        history.append([stage, now])
        tmp = dest.with_name(f"{clip_id}.{os.getpid()}.{threading.get_ident()}.tmp")
        tmp.write_text(json.dumps({"stage": stage, "at": now, "history": history}), encoding="utf-8")
        for _ in range(5):  # a reader may hold the file for a moment on Windows
            try:
                os.replace(tmp, dest)
                return
            except OSError:
                time.sleep(0.05)
        try:
            tmp.unlink()
        except OSError:
            pass


def stage_timings(clip_id: str, started_at: float | None = None, ended_at: float | None = None) -> dict[str, float]:
    """Seconds spent in each stage so far ({stage: s, ..., total: s}), from the progress history.

    A stage lasts until the next one starts; the last one until `ended_at` (default now). Repeats add up.
    """
    history = [(h[0], float(h[1])) for h in _read_progress(clip_id).get("history", [])
               if isinstance(h, list) and len(h) == 2 and h[0] in STAGES]
    end = ended_at or time.time()
    out: dict[str, float] = {}
    for i, (stage, at) in enumerate(history):
        nxt = history[i + 1][1] if i + 1 < len(history) else end
        out[stage] = out.get(stage, 0.0) + max(0.0, nxt - at)
    first = started_at or (history[0][1] if history else None)
    if first is not None:
        out["total"] = max(0.0, end - first)
    return {k: round(v, 1) for k, v in out.items()}


def set_request_timings(clip_id: str, timings: dict[str, float]) -> bool:
    """Local mode: store a finished request's stage timings in requests.json (the admin page averages them)."""
    clean = {k: round(float(v), 1) for k, v in timings.items() if k in TIMING_KEYS and 0 <= float(v) <= 7200}
    index_file = REQUESTS_DIR / "requests.json"
    with _INDEX_THREAD_LOCK, file_lock(INDEX_LOCK_FILE, poll=0.1):
        if not index_file.exists():
            return False
        index = json.loads(index_file.read_text(encoding="utf-8"))
        hit = False
        for rec in index:
            if rec.get("id") == clip_id:
                rec["timings"] = clean
                hit = True
        if hit:
            index_file.write_text(json.dumps(index, indent=2) + "\n", encoding="utf-8")
        return hit


TAGS_LOCK_FILE = REQUESTS_DIR / ".tags.lock"
LOOKS_LOCK_FILE = REQUESTS_DIR / ".looks.lock"


def ensure_look(ep, look_id: str | None = None) -> "looks.Look":
    """The video's visual look: chosen once from its script (and what recent videos used), then kept.
    Only new (bespoke, non-legacy) episodes get one; `look_id` overrides the choice."""
    text = " ".join([ep.title] + [f"{sc.narration} {sc.direction}" for sc in ep.scenes])
    REQUESTS_DIR.mkdir(parents=True, exist_ok=True)
    with file_lock(LOOKS_LOCK_FILE, poll=0.1):
        return looks.assign_look(ep.clip_id, text, look_id=look_id)


def episode_tags(clip_id: str) -> list[str]:
    """Concept tags for a finished video: the script's own **Tags** line, else worked out from similar
    already-tagged videos and the words its narration uses."""
    corpus: dict[str, str] = {}
    titles: dict[str, str] = {}
    target = None
    for f in pack_files() + pack_files(pack="requests"):
        for cid, ep in parse_script_md(f).items():
            titles.setdefault(cid, ep.title)
            corpus.setdefault(cid, ep.title + " " + " ".join(s.narration for s in ep.scenes))
        text = f.read_text(encoding="utf-8")
        if target is None and f"(`{clip_id}`)" in text:
            target = next((p for p in re.split(r"\n(?=## Episode )", text) if f"(`{clip_id}`)" in p[:300]), None)
    if clip_id not in corpus:
        return []
    return tags_for_episode(clip_id, titles[clip_id], corpus[clip_id], target or "", corpus=corpus)


def record_tags(clip_id: str) -> list[str]:
    """Save a finished video's tags to web/src/data/clip-tags.json and its request record (local mode)."""
    tags = episode_tags(clip_id)
    if not tags:
        return []
    with file_lock(TAGS_LOCK_FILE, poll=0.1):
        save_tags(clip_id, tags)
    index_file = REQUESTS_DIR / "requests.json"
    with _INDEX_THREAD_LOCK, file_lock(INDEX_LOCK_FILE, poll=0.1):
        if index_file.exists():
            index = json.loads(index_file.read_text(encoding="utf-8"))
            hit = False
            for rec in index:
                if rec.get("id") == clip_id:
                    rec["tags"] = tags
                    hit = True
            if hit:
                index_file.write_text(json.dumps(index, indent=2) + "\n", encoding="utf-8")
    return tags


def voice_lock_file(clip_id: str) -> Path:
    """Held while a clip's voice is recorded early, and by its render, so the two never write the same WAV."""
    return REQUESTS_DIR / f".voice-{clip_id}.lock"


def read_stage(clip_id: str) -> str | None:
    """The clip's last recorded stage, or None (missing/corrupt/unknown file)."""
    try:
        stage = json.loads((PROGRESS_DIR / f"{clip_id}.json").read_text(encoding="utf-8")).get("stage")
    except (OSError, ValueError, AttributeError):
        return None
    return stage if stage in STAGES else None


def clear_stage(clip_id: str) -> None:
    with _PROGRESS_THREAD_LOCK:
        try:
            (PROGRESS_DIR / f"{clip_id}.json").unlink()
        except OSError:
            pass


_PIPELINE_STAGE = re.compile(r"^\s*\[(\d+)(?:[a-z]|-\d+)?\]")


def stage_for_pipeline_message(msg: str) -> str | None:
    """Map a run_pipeline progress message ('[7] Generating local voiceover...') to a stage.

    Steps: 7/8/8b voice + music + sfx -> voice; 9 subtitles -> captions; 6 (HyperFrames/Pillow render),
    10 assembly, 11-12 quality check -> rendering. Anything else (plain log lines) -> None.
    """
    m = _PIPELINE_STAGE.match(str(msg))
    if not m:
        return None
    return {"7": "voice", "8": "voice", "9": "captions", "6": "rendering", "10": "rendering", "11": "rendering"}.get(m.group(1))


def set_request_stage(clip_id: str, stage: str) -> bool:
    """Local mode: show the clip's current stage in requests.json (only while it is in_production)."""
    if stage not in STAGES:
        return False
    index_file = REQUESTS_DIR / "requests.json"
    with _INDEX_THREAD_LOCK, file_lock(INDEX_LOCK_FILE, poll=0.1):
        if not index_file.exists():
            return False
        index = json.loads(index_file.read_text(encoding="utf-8"))
        hit = False
        for rec in index:
            if rec.get("id") == clip_id and rec.get("status") == "in_production" and rec.get("stage") != stage:
                rec["stage"] = stage
                hit = True
        if hit:
            index_file.write_text(json.dumps(index, indent=2) + "\n", encoding="utf-8")
        return hit


def set_request_status(clip_id: str, status: str, note: str = "") -> bool:
    """Update a student request's status (shown to the student in the app's Create tab).

    Read-modify-write on requests.json is serialized with a thread lock and a cross-process file lock,
    because several worker threads and the agent's own `--set-status` calls can write it at once.
    """
    index_file = REQUESTS_DIR / "requests.json"
    with _INDEX_THREAD_LOCK, file_lock(INDEX_LOCK_FILE, poll=0.1):
        if not index_file.exists():
            return False
        index = json.loads(index_file.read_text(encoding="utf-8"))
        hit = False
        now = datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")
        for rec in index:
            if rec.get("id") == clip_id:
                if status == "in_production" and rec.get("status") != "in_production":
                    rec["startedAt"] = now  # the app's "being made" timer and build-time estimate use these
                    rec.pop("finishedAt", None)
                    rec.pop("stage", None)
                if status in ("published", "declined") and not rec.get("finishedAt"):
                    rec["finishedAt"] = now
                if status != "in_production":
                    rec.pop("stage", None)  # a stage only means something while it is being made
                rec["status"] = status
                if note:
                    rec["note"] = note[:120]
                hit = True
        if hit:
            index_file.write_text(json.dumps(index, indent=2) + "\n", encoding="utf-8")
        return hit


def load(files: list[Path]):
    eps = {}
    for f in files:
        eps.update(parse_script_md(f))
    return eps


def next_id(prefix: str) -> str:
    nums = [int(m.group(1)) for f in pack_files() for m in re.finditer(rf"`clip-{re.escape(prefix)}-(\d+)`", f.read_text(encoding="utf-8"))]
    return f"clip-{prefix}-{(max(nums) + 1) if nums else 1}"


def check_episode(ep) -> tuple[list[str], list[str]]:
    """(errors, warnings) for one episode. Errors block rendering."""
    errors, warns = [], []
    if len(ep.scenes) != 7:
        errors.append(f"{len(ep.scenes)} timed scenes parsed (need 7: Hook ... Strong Closing)")
    proj = build_project_from_episode(ep)
    for sc, raw in zip(ep.scenes, proj["scenes"]):
        n = raw["id"]
        if not sc.narration:
            errors.append(f"scene {n}: no voiceover line")
        if not sc.direction:
            errors.append(f"scene {n}: no visual direction for this time window")
        secs = max(1.0, sc.end - sc.start)
        wps = len(sc.narration.split()) / secs
        if wps > 3.4:
            warns.append(f"scene {n}: {wps:.1f} words/sec is too fast to narrate in {secs:.0f}s (aim <= 3)")
        if raw["visual_type"] == "hero" and n != 1:
            warns.append(f"scene {n}: '{sc.direction[:70]}' -> {SPECIFIC_HINT}")
        if raw["visual_type"] == "end_card" and n != len(ep.scenes):
            warns.append(f"scene {n}: end card before the last scene")
    warns += [f"retention: {w}" for w in lint_script([(sc.stage, sc.narration, sc.end - sc.start) for sc in ep.scenes])]

    # bespoke animations: every scene of a new episode gets its own, written from its direction
    custom = bespoke.scene_functions(ep.clip_id)
    planned = {sc.id: sc for sc in plan_scenes(proj)}
    for raw in proj["scenes"]:
        n = raw["id"]
        fn = custom.get(n)
        if fn is not None:
            secs = max(2.0, ep.scenes[n - 1].end - ep.scenes[n - 1].start)
            errors += [f"scene {n} bespoke: {i}" for i in bespoke.lint_scene(fn, planned[n], secs)]
            continue
        closing_card = n == len(proj["scenes"]) and raw["visual_type"] == "end_card"
        if closing_card:
            continue
        msg = (f"scene {n} uses the shared '{raw['visual_type']}' animation; write scene_{n}() in "
               f"episodes/{ep.clip_id}.py (run --scaffold {ep.clip_id})")
        (errors if bespoke.requires_bespoke(ep.clip_id) else warns).append(msg)
    return errors, warns


def scaffold(ep) -> Path:
    """Create episodes/<clip-id>.py with one stub per scene, each documenting its script lines.
    Also picks the video's look and writes its style brief at the top of the file."""
    path = bespoke.episode_file(ep.clip_id)
    if path.exists():
        raise SystemExit(f"{path} already exists; edit it instead")
    path.parent.mkdir(parents=True, exist_ok=True)
    look = ensure_look(ep)
    out = [f'"""Bespoke animations for {ep.clip_id}: {ep.title}',
           "",
           "One function per scene, written from that scene's visual direction. Kit and rules: engine/visuals/kit.py",
           "",
           looks.brief_line(look),
           '"""', "from engine.visuals.kit import BLUE, GREEN, ORANGE, RED, WHITE, YEL, Scene, math  # noqa: F401", ""]
    for i, sc in enumerate(ep.scenes, 1):
        out += ["", f"def scene_{i}(p, d, a, sc):",
                f'    """{int(sc.start)}-{int(sc.end)}s {sc.stage}',
                f"    VO: {sc.narration}",
                f"    Direction: {sc.direction}",
                '    """',
                "    s = Scene(p, d, a)",
                "    # TODO: draw this scene's own objects with s.add/s.icon and move them with s.enter/s.to/s.loop",
                "    return s.build()", ""]
    path.write_text("\n".join(out), encoding="utf-8")
    return path


def preview(cid: str, ep) -> Path:
    """Contact sheet of every scene (2 frames each) at the script's timings; no voice or render."""
    from engine.visuals.hyperframes_renderer import build_hyperframes_project, run_hyperframes
    proj = build_project_from_episode(ep)
    scenes = plan_scenes(proj)
    durs = [max(2.0, sc.end - sc.start) for sc in ep.scenes]
    out = ROOT / "cache" / "preview" / cid
    build_hyperframes_project(scenes, durs, [], out, fps=30, transition_sec=0.0)
    times, t0 = [], 0.0
    for dd in durs:
        times += [f"{t0 + min(1.0, dd * 0.3):.2f}", f"{t0 + dd * 0.8:.2f}"]
        t0 += dd
    res = run_hyperframes(out, ["snapshot", "--at", ",".join(times)], str(load_config()["render"].get("hyperframes_cli_version", "0.10.2")))
    runs = sorted((out / ".hyperframes" / "artifacts" / "snapshots").glob("*/"), key=lambda f: f.stat().st_mtime)
    frames = sorted(runs[-1].glob("frame-*.png")) if runs else []
    if res.returncode != 0 or len(frames) < len(times):
        raise SystemExit(f"preview failed:\n{(res.stdout + res.stderr)[-2000:]}")
    # grid: one column per scene, early frame on top, late frame below
    import subprocess
    dest = ROOT / "output" / "previews" / f"{cid}.jpg"
    dest.parent.mkdir(parents=True, exist_ok=True)
    n = len(durs)
    cmd = ["ffmpeg", "-y", "-loglevel", "error"]
    for f in frames[: 2 * n]:
        cmd += ["-i", str(f)]
    scaled = "".join(f"[{i}]scale=270:-1[f{i}];" for i in range(2 * n))
    top = "".join(f"[f{2 * k}]" for k in range(n)) + f"hstack={n}[top];"
    bot = "".join(f"[f{2 * k + 1}]" for k in range(n)) + f"hstack={n}[bot];"
    cmd += ["-filter_complex", scaled + top + bot + "[top][bot]vstack=2", "-q:v", "3", str(dest)]
    subprocess.run(cmd, check=True)
    return dest


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--ids", nargs="*", help="clip ids, e.g. clip-space-1")
    ap.add_argument("--pack", help="cars_space | history_art | tech_math | requests (student requests from the app)")
    ap.add_argument("--set-status", nargs=2, metavar=("CLIP_ID", "STATUS"),
                    help=f"set a student request's status: {', '.join(REQUEST_STATUSES)}")
    ap.add_argument("--note", default="", help="short note shown to the student with --set-status (e.g. why it was declined)")
    ap.add_argument("--file", help="a specific *_scripts.md file (default: all packs in web/scripts/output)")
    ap.add_argument("--all", action="store_true", help="every episode in the selected files")
    ap.add_argument("--list", action="store_true", help="list episodes and their scene animations")
    ap.add_argument("--check", action="store_true", help="validate format + show each scene's animation; no render")
    ap.add_argument("--next-id", metavar="PREFIX", help="print the next free clip id for a prefix (cars, space, hist, art, tech, math...)")
    ap.add_argument("--scaffold", metavar="CLIP_ID", help="create episodes/<clip-id>.py with a bespoke-animation stub per scene")
    ap.add_argument("--look", nargs="+", metavar=("CLIP_ID", "LOOK"),
                    help=f"show (or set) a new video's look: {', '.join(looks.LOOKS)}. Chosen automatically from the script")
    ap.add_argument("--preview", action="store_true", help="contact sheet of every scene's animation (no voice, no render)")
    ap.add_argument("--prewarm-voice", metavar="CLIP_ID",
                    help="record the narration and caption timings now (cached), so the later render skips them")
    ap.add_argument("--copy-to-web", action="store_true", help="copy finished mp4s to web/public/videos/<clip-id>.mp4")
    ap.add_argument("--engine", choices=["hyperframes", "pillow"], default="hyperframes")
    args = ap.parse_args()

    if args.set_status:
        cid, status = args.set_status
        if status not in REQUEST_STATUSES:
            ap.error(f"status must be one of {', '.join(REQUEST_STATUSES)}")
        print("updated" if set_request_status(cid, status, args.note) else f"{cid} is not a student request")
        return 0
    if args.next_id:
        print(next_id(args.next_id))
        return 0
    eps = load(pack_files(args.file, args.pack))
    if args.scaffold:
        if args.scaffold not in eps:
            ap.error(f"{args.scaffold} not found in the script packs; write the episode first")
        path = scaffold(eps[args.scaffold])
        print(f"created {path}\n{looks.brief_line(ensure_look(eps[args.scaffold]))}")
        return 0
    if args.look:
        cid = args.look[0]
        if cid not in eps:
            ap.error(f"{cid} not found in the script packs; write the episode first")
        want = args.look[1] if len(args.look) > 1 else None
        if want and want not in looks.LOOKS:
            ap.error(f"look must be one of {', '.join(looks.LOOKS)}")
        print(looks.brief_line(ensure_look(eps[cid], want)))
        return 0
    if args.prewarm_voice:
        cid = args.prewarm_voice
        if cid not in eps:
            ap.error(f"{cid} not found in the script packs; write the episode first")
        errors, _ = check_episode(eps[cid])
        script_errors = [e for e in errors if "anim" not in e.lower() and "bespoke" not in e.lower()]
        if script_errors:
            print(f"skip {cid}: " + "; ".join(script_errors))
            return 1
        t0 = time.time()
        with file_lock(voice_lock_file(cid)):
            info = prewarm_voice(build_project_from_episode(eps[cid], voice=persona_for(cid).voice), slug=cid)
        print(json.dumps({**info, "elapsed": round(time.time() - t0, 1)}))
        return 0
    if args.list:
        for cid, ep in eps.items():
            proj = build_project_from_episode(ep)
            print(f"{cid:16} {ep.title[:60]}")
            print("                 " + " | ".join(s["visual_type"] for s in proj["scenes"]))
        return 0
    ids = args.ids or (list(eps) if (args.all or args.pack or args.file) else [])
    if not ids:
        ap.error("pass --ids, --pack, --file or --all (or --list / --next-id)")

    if args.preview:
        for cid in ids:
            print(f"{cid}: {preview(cid, eps[cid])}")
        return 0

    if args.check:
        bad = 0
        for cid in ids:
            if cid not in eps:
                print(f"ERROR {cid}: not found (episode heading must be: ## Episode N (`{cid}`): Title)")
                bad += 1
                continue
            ep = eps[cid]
            errors, warns = check_episode(ep)
            proj = build_project_from_episode(ep)
            print(f"\n{cid}: {ep.title}")
            for sc, raw in zip(ep.scenes, proj["scenes"]):
                var = raw["params"].get("variant")
                print(f"  {raw['id']}. {int(sc.start):>2}-{int(sc.end):<2}s {raw['visual_type'] + (':' + var if var else ''):<22} <- {sc.direction[:80]}")
            for e in errors:
                print(f"  ERROR   {e}")
            for w in warns:
                print(f"  WARNING {w}")
            bad += bool(errors)
        print("\nOK" if not bad else f"\n{bad} episode(s) have errors")
        return 1 if bad else 0

    for i, cid in enumerate(ids):
        if cid not in eps:
            print(f"skip {cid}: not found")
            continue
        ep = eps[cid]
        errors, _ = check_episode(ep)
        if errors:
            print(f"skip {cid}: " + "; ".join(errors))
            continue
        voice = None  # the theme's narrator persona picks the voice (engine/voice/personas.py)
        proj = build_project_from_episode(ep, voice=persona_for(cid).voice)
        print(f"\n=== {cid}: {ep.title} ===", flush=True)
        def on_progress(m: str, _cid: str = cid) -> None:
            print(m, flush=True)
            stage = stage_for_pipeline_message(m)
            if stage:
                write_stage(_cid, stage)

        # One render at a time across all workers/jobs (voice + captions + HyperFrames use the CPU hard);
        # scripts and animations for other jobs keep going while this waits.
        with file_lock(voice_lock_file(cid), on_wait=lambda _cid=cid: print(f"{_cid}: waiting for its early voice recording...", flush=True)), \
             file_lock(RENDER_LOCK_FILE, on_wait=lambda _cid=cid: (write_stage(_cid, "waiting_render"),
                                                                  print(f"{_cid}: waiting for the render slot...", flush=True))):
            res = run_pipeline(topic=ep.title, voice=voice, project=proj, slug=cid, engine=args.engine,
                               progress_cb=on_progress)
        print(json.dumps(res["qc"], indent=2))
        print(f"video: {res['mp4_path']}")
        if args.copy_to_web:
            WEB_VIDEOS_DIR.mkdir(parents=True, exist_ok=True)
            shutil.copy2(res["mp4_path"], WEB_VIDEOS_DIR / f"{cid}.mp4")
            print(f"copied -> {WEB_VIDEOS_DIR / (cid + '.mp4')}")
            # poster thumbnail for the app's grids and feed (same frame as web/scripts/make-posters.mjs)
            posters_dir = WEB_VIDEOS_DIR.parent / "posters"
            posters_dir.mkdir(parents=True, exist_ok=True)
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "2.2", "-i", str(WEB_VIDEOS_DIR / f"{cid}.mp4"),
                            "-frames:v", "1", "-vf", "scale=432:-2", "-q:v", "5", str(posters_dir / f"{cid}.jpg")],
                           check=False)
            tags = record_tags(cid)
            if tags:
                print(f"tags: {', '.join(tags)}")
            if set_request_status(cid, "published"):
                print("student request marked published (it now shows in Reels with the author's name)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
