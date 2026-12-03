---
name: blender-visuals
description: Generates low-memory Blender Python scripts and renders 1080x1920 24fps 3D explainer scenes optimized for NVIDIA GTX 1650 (4 GB VRAM) and 16 GB RAM.
---

# Blender Visuals

## Purpose
Build and render lightweight, cinematic 3D scenes via headless Blender Python (`blender -b`) for scenes where 3D depth genuinely clarifies the concept (`preferred_renderer: "blender"`).

## Inputs
- Scene spec from `projects/<topic_slug>/scene_plan.json` (`scene_id`, `duration`, `palette`, `camera_movement`, `foreground`).

## Outputs
- Blender script: `projects/<topic_slug>/scenes/<scene_id>_blender.py`
- Rendered clip: `projects/<topic_slug>/renders/<scene_id>.mp4` (`1080x1920`, `24 FPS`, H.264).

## Hardware & Memory Constraints (GTX 1650 4 GB VRAM / 16 GB RAM)
1. **Render Engine**: Prefer **EEVEE** (`BLENDER_EEVEE_NEXT` or `BLENDER_EEVEE` depending on installed Blender version) for speed and low VRAM usage. Only use Cycles if strictly needed, capped at `32`–`64` samples with OpenImageDenoise on CPU or Optix/CUDA fallback.
2. **Low-Poly Geometry**: Keep subdivision levels `<= 2`, avoid dense boolean/fluid sims, and instance repeating objects (particles/atoms) instead of duplicating meshes.
3. **Output Settings**:
   - `scene.render.resolution_x = 1080`
   - `scene.render.resolution_y = 1920`
   - `scene.render.resolution_percentage = 100`
   - `scene.render.fps = 24`
   - `scene.frame_start = 1`, `scene.frame_end = int(round(duration * 24))`
   - `scene.render.image_settings.file_format = 'FFMPEG'`
   - `scene.render.ffmpeg.format = 'MPEG4'`, `codec = 'H264'`
4. **CPU Fallback**: If GPU init fails or VRAM < 4 GB free, fall back cleanly to CPU/EEVEE without crashing.

## Render Command
```powershell
blender -b -P projects/<topic_slug>/scenes/<scene_id>_blender.py
```

## Operational Rules
- **Clear Default Scene**: Always remove default Cube/Light/Camera at script start (`bpy.ops.wm.read_factory_settings(use_empty=True)`).
- **Cinematic Lighting**: Use a 3-point or rim-lit studio setup + dark/colored world background matching `palette.bg`.
- **Smooth Camera Motion**: Keyframe camera location/rotation with Bezier interpolation (`BEZIER`) matching `camera_movement`.
- **Reusable Materials**: Build procedural Principled BSDF materials in code (no heavy external 4K texture packs).
- **Do Not Overuse**: Only use Blender for scenes marked `blender`; do not force 3D onto 2D diagram scenes.

## Quality Checks
- [ ] `blender -b -P ...` exits with code `0` and produces `projects/<topic_slug>/renders/<scene_id>.mp4`.
- [ ] `ffprobe` confirms `1080x1920`, `24 fps`, and exact frame count `round(duration * 24)`.
- [ ] Peak VRAM stays under 4 GB and peak RAM stays well under 16 GB.
- [ ] Zero paid assets or cloud render farms used.
