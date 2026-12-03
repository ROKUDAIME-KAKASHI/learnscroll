import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from engine.rendering.pipeline import run_pipeline

WEB_VIDEOS_DIR = ROOT.parent / "web" / "public" / "videos"

MAIN_TOPICS = [
    ("clip-code-1", "Why Variables Are Labels, Not Boxes", "technology", "am_adam"),
    ("clip-fin-1", "Why You Need an Emergency Fund Before Investing", "educational", "af_heart"),
    ("clip-comm-1", "The PREP Framework for Clear Speaking", "educational", "am_adam"),
    ("clip-ai-1", "How Role, Context, and Format Fix AI Prompts", "technology", "af_heart"),
    ("clip-psych-1", "First-Principles Thinking vs Reasoning by Analogy", "curiosity", "am_adam"),
    ("clip-career-1", "The XYZ Formula for High-Impact Resume Bullets", "educational", "af_heart"),
    ("clip-prod-1", "The 2-Minute Rule to Beat Procrastination", "ambient", "am_adam"),
    ("clip-design-1", "Visual Hierarchy: Guiding the Viewer's Eye", "curiosity", "af_heart"),
    ("clip-biz-1", "CAC vs LTV: The Ratio That Decides If a Startup Survives", "documentary", "am_adam"),
    ("clip-health-1", "Why Waiting 90 Minutes for Morning Coffee Prevents Crashes", "scientific", "af_heart"),
    ("clip-data-1", "Why XLOOKUP Replaces VLOOKUP", "technology", "am_adam"),
    ("clip-writing-1", "Active Voice vs Passive Voice in Writing", "educational", "af_heart"),
    ("clip-cars-1", "Why Formula 1 Tires Have Zero Tread", "curiosity", "am_adam"),
    ("clip-space-1", "Why Astronauts Float in Orbit (Free Fall, Not Zero Gravity)", "scientific", "af_heart"),
    ("clip-tech-1", "Why 99% of Internet Traffic Travels Under the Ocean", "technology", "am_adam"),
    ("clip-math-1", "The Birthday Paradox: Why 23 People Give a 50% Match", "scientific", "af_heart"),
    ("clip-hist-1", "Cleopatra Lived Closer to the iPhone Than the Great Pyramid", "documentary", "am_adam"),
    ("clip-art-1", "How the 1911 Theft Made the Mona Lisa Famous", "curiosity", "af_heart"),
]


def main():
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--force", action="store_true", help="Re-render even if cached")
    parser.add_argument("--ids", nargs="*", help="Only render specific clip IDs")
    args = parser.parse_args()

    targets = MAIN_TOPICS
    if args.ids:
        id_set = set(args.ids)
        targets = [t for t in MAIN_TOPICS if t[0] in id_set]

    WEB_VIDEOS_DIR.mkdir(parents=True, exist_ok=True)
    results = []
    for idx, (clip_id, topic, mood, voice) in enumerate(targets, 1):
        theme = clip_id.split("-")[1] if "-" in clip_id else clip_id
        theme_web_dir = WEB_VIDEOS_DIR / theme
        theme_out_dir = ROOT / "output" / theme
        theme_web_dir.mkdir(parents=True, exist_ok=True)
        theme_out_dir.mkdir(parents=True, exist_ok=True)
        target_web_mp4 = theme_web_dir / f"{clip_id}.mp4"
        if not args.force and target_web_mp4.exists() and target_web_mp4.stat().st_size > 100_000:
            print(f"[{idx}/{len(targets)}] {theme}/{clip_id}.mp4 (cached)", flush=True)
            continue

        print(f"[{idx}/{len(targets)}] Generating {theme}/{clip_id}: {topic}...", flush=True)
        res = run_pipeline(
            topic=topic,
            duration_target=35,
            voice=voice,
            mood=mood,
            prefer_kokoro=True,
        )
        shutil.copy2(res["mp4_path"], target_web_mp4)
        shutil.copy2(res["mp4_path"], theme_out_dir / f"{clip_id}.mp4")
        if res.get("srt_path"):
            shutil.copy2(res["srt_path"], theme_out_dir / f"{clip_id}.srt")
        qc = res["qc"]
        print(
            f"    -> {theme}/{target_web_mp4.name} ({qc['duration_sec']}s, {qc['size_kb']} KB, {res['voice_engine']})",
            flush=True,
        )
        results.append({"theme": theme, "clip_id": clip_id, **qc})

    print(f"\nCompleted {len(targets)} main topic videos!", flush=True)
    print(json.dumps(results, indent=2), flush=True)


if __name__ == "__main__":
    main()
