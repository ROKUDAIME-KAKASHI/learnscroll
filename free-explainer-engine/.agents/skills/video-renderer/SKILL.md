---
name: video-renderer
description: Orchestrates the end-to-end local 1080x1920 24fps explainer pipeline, rendering scenes individually and assembling narration, ducked music, and subtitles into the final H.264/AAC MP4.
---

> **Superseded:** to make or re-render a video, use the `new-explainer-video` skill (script.md-format episode, then `scripts/render_script_episodes.py`). This skill describes an older JSON workflow that the engine no longer runs.

# Video Renderer

## Purpose
Coordinate the complete local production pipeline from `config.json` and project artifacts to a final mobile-ready MP4 (`1080x1920`, `9:16`, `24 FPS`, H.264 + AAC) without exceeding 4 GB VRAM or 16 GB RAM.

## Inputs
- `config.json`
- `projects/<topic_slug>/script.json`
- `projects/<topic_slug>/scene_plan.json`
- `projects/<topic_slug>/audio/narration_full.wav`
- `projects/<topic_slug>/audio/music_ducked.wav`
- `projects/<topic_slug>/subtitles/captions.ass` (or `.srt`)

## Outputs
- Intermediate per-scene clips: `projects/<topic_slug>/renders/<scene_id>.mp4`
- Concatenated visual track: `projects/<topic_slug>/renders/visual_assembled.mp4`
- Mixed audio track: `projects/<topic_slug>/audio/final_mix.aac` (or `.wav`)
- Final deliverable: `output/<topic_slug>_final.mp4`

## Operational Rules
1. **Scene-by-Scene Processing (Low-Memory)**: Never load all scene frames into RAM at once. Render each scene independently to `renders/<scene_id>.mp4` (`1080x1920`, `24 fps`, `yuv420p`), then assemble via FFmpeg `concat` / `xfade` filtergraph.
2. **Exact Output Spec**:
   - Resolution: `1080x1920`
   - Frame rate: `24` fps (`-r 24`)
   - Video codec: H.264 (`-c:v libx264 -pix_fmt yuv420p -preset medium -crf 18`) — CPU `libx264` is deterministic and avoids 4 GB VRAM encoder limits; use `h264_nvenc` only if verified available.
   - Audio codec: AAC (`-c:a aac -b:a 192k -ar 48000` or `24000` matching source)
   - Faststart: `-movflags +faststart`
3. **Save Intermediate Files**: Preserve `renders/`, `audio/`, `subtitles/`, and `scenes/` for fast re-renders and debugging.
4. **Audio Mixing**: Mix `narration_full.wav` (0 dB reference) + `music_ducked.wav` via FFmpeg `amix=inputs=2:duration=first:dropout_transition=2` + `alimiter` to prevent clipping.
5. **Subtitle Burn-In**: Burn `captions.ass` (or `captions.srt`) during the final FFmpeg pass using `-vf "ass=..."` (escaping Windows colons/backslashes properly in FFmpeg filter strings).
6. **Zero Paid APIs**: 100% local FFmpeg + Python execution.

## Execution Pattern
```powershell
python main.py --project projects/<topic_slug> --output output/<topic_slug>_final.mp4
```

## Quality Checks
- [ ] `output/<topic_slug>_final.mp4` exists and is playable.
- [ ] `ffprobe` confirms: `width=1080`, `height=1920`, `r_frame_rate=24/1`, `codec_name=h264`, audio `codec_name=aac`.
- [ ] Video duration matches audio duration within `±0.2s` (no A/V desync).
- [ ] All intermediate files remain intact under `projects/<topic_slug>/`.
