import argparse
import json
from pathlib import Path

from engine.rendering.pipeline import run_pipeline
from engine.scripting.director import build_project_from_episode, find_episode, parse_script_md


def main():
    parser = argparse.ArgumentParser(
        description="Free Local AI Explainer Video Engine",
        epilog="A topic that matches a written script episode (web/scripts/output/*_scripts.md) renders that script "
               "shot by shot from its visual direction. Other topics use the built-in template.",
    )
    parser.add_argument("--topic", help="Topic (or a clip id such as clip-cars-2)")
    parser.add_argument("--script-md", help="Render an episode from this script.md-format file")
    parser.add_argument("--episode", help="Clip id inside --script-md, e.g. clip-cars-11")
    parser.add_argument("--duration", type=int, default=45, help="Target duration in seconds (template topics)")
    parser.add_argument("--voice", default=None, help="Kokoro voice ID; default: the theme narrator persona (engine/voice/personas.py)")
    parser.add_argument("--mood", default=None, help="Music mood (curiosity, scientific, ambient, educational, documentary, technology)")
    parser.add_argument("--no-kokoro", action="store_true", help="Force local SAPI fallback instead of Kokoro")
    parser.add_argument("--engine", choices=["pillow", "hyperframes"], help="Visual renderer (default: config.json render.engine)")
    parser.add_argument("--template", action="store_true", help="Ignore script episodes and use the built-in template")
    args = parser.parse_args()

    episode = None
    if args.script_md:
        eps = parse_script_md(Path(args.script_md))
        if not args.episode or args.episode not in eps:
            parser.error(f"--episode must be one of: {', '.join(eps)}")
        episode = eps[args.episode]
    elif args.topic and not args.template:
        episode = find_episode(args.topic)
    if not episode and not args.topic:
        parser.error("pass --topic, or --script-md with --episode")

    project = build_project_from_episode(episode, voice=args.voice, mood=args.mood) if episode else None
    if episode:
        from engine.visuals import bespoke
        missing = [s["id"] for s in project["scenes"]
                   if not s["visual_type"].startswith(bespoke.PREFIX)
                   and not (s["id"] == len(project["scenes"]) and s["visual_type"] == "end_card")]
        if missing and bespoke.requires_bespoke(episode.clip_id):
            parser.error(f"{episode.clip_id} needs bespoke animations for scenes {missing}: run "
                         f"scripts\\render_script_episodes.py --scaffold {episode.clip_id}, write them, then --check")
        print(f"Using script episode {episode.clip_id}: {episode.title}", flush=True)
    result = run_pipeline(
        topic=episode.title if episode else args.topic,
        duration_target=args.duration,
        voice=args.voice,
        mood=args.mood,
        prefer_kokoro=not args.no_kokoro,
        progress_cb=lambda msg: print(msg, flush=True),
        engine=args.engine,
        project=project,
        slug=episode.clip_id if episode else None,
    )
    print("\n=== EXPORT COMPLETE ===")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
