---
name: quality-checker
description: Runs automated verification across facts, script, hook, audio, captions, visuals, and final MP4 technical specs—reporting only actually executed checks.
---

# Quality Checker

## Purpose
Verify every stage of the generated explainer video and produce a truthful, evidence-backed `quality_report.json` (and console summary) before declaring a video complete.

## Inputs
- `projects/<topic_slug>/research_brief.json`
- `projects/<topic_slug>/hooks.json`
- `projects/<topic_slug>/script.json`
- `projects/<topic_slug>/scene_plan.json`
- `projects/<topic_slug>/audio/audio_manifest.json`, `narration_full.wav`, `music_ducked.wav`
- `projects/<topic_slug>/subtitles/captions.srt`, `captions.ass`
- `output/<topic_slug>_final.mp4`

## Outputs
- `projects/<topic_slug>/quality_report.json` with per-check `status` (`PASS` | `FAIL` | `WARN` | `NOT_RUN`), `details`, and `blocking_issues`.

## Mandatory Checks
1. **Missing Files**: Verify all required project artifacts and `output/<topic_slug>_final.mp4` exist and have non-zero size.
2. **Factual Consistency**: Verify `script.json` and `hooks.json` claims trace to `research_brief.json` `verified_facts` and no `uncertain_or_unverified` claim is presented as settled fact.
3. **Script Clarity & Hook Quality**: Verify all 7 storytelling stages are present, hook speaks in `<= 3.5s`, and zero banned AI cliché phrases appear.
4. **Audio Quality**: Run FFmpeg `volumedetect` / Python check on `narration_full.wav` and `music_ducked.wav` — confirm no clipping (`max_volume <= -0.5 dB`), no dead silence > 2s, and music RMS is well below narration RMS.
5. **Caption Timing**: Parse `captions.srt`/`captions.ass` — confirm monotonic timestamps, no overlaps, max 2 lines/cue, and alignment with `audio_manifest.json`.
6. **Visual Consistency**: Confirm every scene in `scene_plan.json` has a rendered clip in `renders/<scene_id>.mp4` at `1080x1920`, `24 fps`.
7. **Final Video Technical Specs**: Run `ffprobe -v error -show_format -show_streams -of json output/<topic_slug>_final.mp4` and assert:
   - Video stream: `1080x1920`, `24 fps`, `h264`
   - Audio stream: `aac`, sample rate `24000` or `48000`
   - Playback duration matches `audio_manifest.json` total duration within `±0.25s`
8. **Rendering Errors**: Inspect logs/stderr from Manim, Blender, and FFmpeg for non-zero exit codes, missing frames, or black-frame segments (`blackdetect`).

## Strict Honesty Rule
- **Never claim a test or check passed without actually executing it.**
- If a tool (e.g., `ffprobe` or `blender`) was not run, mark its check `NOT_RUN` with the reason, never `PASS`.

## Execution Pattern
```powershell
python -m engine.quality.checker --project projects/<topic_slug> --video output/<topic_slug>_final.mp4
```

## Quality Checks
- [ ] `quality_report.json` written with real measured values from `ffprobe` / file checks.
- [ ] Zero `FAIL` items on blocking checks before final delivery.
- [ ] Any `WARN` or `NOT_RUN` item is explicitly surfaced to the user.
