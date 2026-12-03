---
name: visual-director
description: Converts each script scene into a concrete 1080x1920 9:16 24fps visual production specification, assigning the optimal local renderer (Manim, Blender, SVG, Pillow, or procedural graphics).
---

> **Superseded:** to make or re-render a video, use the `new-explainer-video` skill (script.md-format episode, then `scripts/render_script_episodes.py`). This skill describes an older JSON workflow that the engine no longer runs.

# Visual Director

## Purpose
Translate `script.json` into `scene_plan.json` so every scene is an engaging, educational motion-graphics sequence—never a static slideshow—tailored to 1080x1920 (9:16, 24 FPS) and 4 GB VRAM hardware limits.

## Inputs
- `projects/<topic_slug>/script.json`
- `projects/<topic_slug>/research_brief.json`
- Optional measured audio durations from `local-voice` (`audio_manifest.json`)

## Outputs
- `projects/<topic_slug>/scene_plan.json` containing a list of scene specifications. Every scene MUST specify:
  - `scene_id`
  - `scene_objective`: what the viewer must visually understand
  - `visual_metaphor`: concrete diagram, physical analogy, or motion concept
  - `composition`: 9:16 vertical layout (safe zones: top 150px clear, bottom 320px clear for captions/UI)
  - `background`: color palette / gradient / subtle grid or texture
  - `foreground`: primary animated elements, diagrams, or 3D objects
  - `camera_movement`: e.g., `slow_push_in`, `pan_up`, `orbit_15deg`, `static_locked`
  - `animation`: step-by-step motion choreography synced to narration beats
  - `transition`: e.g., `crossfade_0.25s`, `whip_pan_up`, `morph_cut`, `hard_cut`
  - `on_screen_text`: short kinetic callout labels (max 3–5 words; never duplicate full subtitles)
  - `duration`: float in seconds (matching audio duration + pause)
  - `required_assets`: list of generated/local fonts, icons, or textures
  - `preferred_renderer`: one of `manim`, `blender`, `svg`, `pillow`, `procedural`

## Renderer Selection Rules
- **`manim`**: Equations, graphs, geometric proofs, timelines, flowcharts, scientific/vector diagrams, step-by-step concept reveals.
- **`blender`**: True 3D spatial relationships, physical objects, planetary/molecular/mechanical cutaways (use sparingly; low-poly only for GTX 1650 4 GB VRAM).
- **`pillow` / `procedural`**: Particle fields, kinetic typography, waveforms, data counters, stylized HUD/infographic overlays, fast background motion.
- **`svg`**: Clean vector icon animations and crisp flat-design diagrams.
- **Never force Blender into every scene.** Mix renderers per scene for visual variety and fast render times.

## Hardware & Visual Standards
- Canvas: `1080x1920` (9:16), `24 FPS`.
- Consistent color palette across all scenes (define `palette` at top of `scene_plan.json`: `bg`, `primary`, `secondary`, `accent`, `text`).
- Maintain mobile-safe margins: keep key focal elements inside `x: [80, 1000]`, `y: [180, 1520]`.
- Zero paid stock/video APIs; all visuals must be locally generated.

## Quality Checks
- [ ] Every scene in `script.json` has a complete entry with all 12 required fields.
- [ ] Every `preferred_renderer` is one of `manim`, `blender`, `svg`, `pillow`, `procedural`.
- [ ] No scene relies on static text-on-background slides; every scene has explicit `animation` and `camera_movement`.
- [ ] Safe zones (bottom 320px for captions) are respected in `composition`.
