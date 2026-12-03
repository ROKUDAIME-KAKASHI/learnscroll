---
name: manim-animator
description: Generates and renders 1080x1920 9:16 24fps Manim Community Edition scenes for scientific, mathematical, and conceptual explainer diagrams with reusable vertical components.
---

# Manim Animator

## Purpose
Create clean, vertical-first scientific, mathematical, and conceptual animations using Manim Community Edition (`manim`) for scenes assigned `preferred_renderer: "manim"` in `scene_plan.json`.

## Inputs
- Scene spec from `projects/<topic_slug>/scene_plan.json` (`scene_id`, `duration`, `palette`, `animation`, `on_screen_text`).
- Optional shared helpers in `engine/visuals/manim_components.py`.

## Outputs
- Scene script: `projects/<topic_slug>/scenes/<scene_id>_manim.py`
- Rendered clip: `projects/<topic_slug>/renders/<scene_id>.mp4` (`1080x1920`, `24 FPS`, H.264, silent or ready for muxing).

## Vertical Configuration (Mandatory)
Configure Manim explicitly for 9:16 vertical output (`1080x1920`, `24 FPS`) in `manim.cfg` or via CLI/config:
```python
config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24
```
- Keep focal diagrams within `y in [-5.0, 5.5]` and `x in [-3.8, 3.8]` so they stay clear of the top margin and bottom caption zone (`y < -5.3`).

## Render Command
```powershell
manim render -r 1080,1920 --fps 24 --format mp4 -o <scene_id>.mp4 projects/<topic_slug>/scenes/<scene_id>_manim.py <SceneClassName>
```
For quick draft checks on 16 GB RAM, use `-ql` (low quality) first, then render final at `-r 1080,1920 --fps 24`.

## Operational Rules
1. **Readable Labels**: Minimum font size `28`–`36` in Manim units scaled for mobile; high contrast against `palette.bg`.
2. **Smooth Motion**: Use `rate_func=smooth` or `rush_from` / `there_and_back`; avoid jarring linear snaps.
3. **Exact Duration Sync**: Pad or scale `self.wait(...)` and `run_time` so total scene duration matches `scene_plan.duration` within `±0.1s`.
4. **No LaTeX Dependency Trap**: Prefer `Text(...)` with local bundled fonts over `Tex`/`MathTex` unless MiKTeX/TeXLive is verified installed on the Windows host.
5. **Reusable Components**: Factor recurring badges, arrows, callout boxes, and timelines into `engine/visuals/manim_components.py`.
6. **Hardware Safety**: Render one scene per process to keep RAM well under 16 GB.

## Quality Checks
- [ ] Output MP4 exists at `projects/<topic_slug>/renders/<scene_id>.mp4`.
- [ ] `ffprobe` confirms `1080x1920`, `24 fps`, and duration within `±0.15s` of target.
- [ ] No text or diagram elements overlap the bottom 320px caption safe zone.
- [ ] Zero paid APIs or external network calls used.
