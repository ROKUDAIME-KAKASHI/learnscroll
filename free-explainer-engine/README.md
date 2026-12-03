# Free Local AI Explainer Video Engine

A 100% free, offline-capable local AI explainer video engine (`1080x1920`, `9:16`, `30 FPS`, H.264 + AAC) designed for Windows (Intel i5 / 16 GB RAM / GTX 1650 4 GB VRAM or CPU fallback). Zero paid APIs or cloud TTS.

## Stack
- **Voice**: Kokoro-82M local TTS (`kokoro` + `misaki[en]`, cached in `models/tts/`) with local SAPI fallback
- **Visuals**: Procedural 30 FPS motion graphics (Pillow + NumPy) drawn at 2x and downsampled for anti-aliasing, with real alpha blending, bloom, eased entrances and camera moves (zoom / pan per scene)
- **Music**: Procedural NumPy ambient/curiosity/documentary/tech/scientific background synthesis ducked below narration
- **Subtitles**: faster-whisper (local) transcribes the voiceover for word-level timing -> word-by-word highlighted captions + `.srt` (falls back to estimated timing)
- **Assembly**: Scene-by-scene FFmpeg rendering, then one final encode with cross-fade transitions, colour grade, vignette and film grain (`libx264` + `aac`)

## Folder layout
```
config.json          all settings (video, voice, music, render finish)
engine/              pipeline modules (research, scripting, voice, music, visuals, rendering, quality)
assets/fonts/        optional custom fonts (picked up before Segoe UI)
models/tts/          Kokoro-82M model weights (HF cache)
models/whisper/      faster-whisper base.en (word timing for captions)
cache/tts/           generated narration WAVs, reused when text+voice are unchanged (safe to delete)
projects/<slug>/     research brief + script JSON per video
output/              final .mp4 + .srt
scripts/             batch rendering into ../web/public/videos
tests/               pytest suite
```

## Look & feel (`config.json` -> `render`)
| key | default | effect |
|---|---|---|
| `supersample` | 2 | anti-aliasing factor (1 = fastest, 2 = smooth edges) |
| `bloom` | true | soft glow around bright shapes |
| `transition` / `transition_sec` | fade / 0.35 | any FFmpeg `xfade` transition between scenes |
| `grain` | 5 | film grain strength (0 = off) |
| `vignette` | true | darkened corners |
| `contrast` / `saturation` | 1.04 / 1.08 | colour grade |
| `lut_path` | "" | optional `.cube` LUT for a cinematic grade |

## Setup (Windows)
```powershell
cd free-explainer-engine
.\setup.ps1
```

## Two visual engines
| `--engine` | How | Speed | Look |
|---|---|---|---|
| `pillow` | Python/Pillow, 2x supersampled | ~2 min per 30 s video | clean motion graphics |
| `hyperframes` (default) | Each scene written as HTML + GSAP (+ Three.js 3D for space scenes), rendered frame-exact in headless Chrome by the HyperFrames CLI | slower (several minutes) | sharpest text, real 3D, smoother motion |

The HyperFrames project is kept in `projects/<slug>/hyperframes/` so you can open and tweak it in the HyperFrames preview. Telemetry is switched off for these renders (`HYPERFRAMES_NO_TELEMETRY=1`). Needs Node.js 22.19+; GSAP and Three.js are vendored in `engine/visuals/hyperframes_kit/lib/`.

## Agent skills
Installed for Claude Code (`.claude/skills/`) and Antigravity (`.agents/skills/`): `hyperframes`, `hyperframes-cli`, `media-use`, `ffmpeg`, `threejs-fundamentals`, `threejs-animation`, `threejs-geometry`, `threejs-lighting`, `threejs-materials`.

## Script-driven videos (script.md format)
The 60 episodes in `../web/scripts/output/*_scripts.md` (written to the `script.md` template) render
shot by shot from their own **scene-by-scene visual direction**:

- `engine/scripting/director.py` parses each episode (7 timed scenes: narration + visual direction)
  and picks an animation per scene from the direction text, with icons, numbers, years, comparison
  sides and step chains extracted from it.
- Animations live in `engine/visuals/hf_generic.py`, `hf_generic2.py` and `hf_topic_scenes.py`
  (comparisons, graphs, gauges, to-scale timelines, flows, waves, impacts, exploded layers, gears,
  black holes / solar system / spacetime, particles, maps, lock & key, equations, spirals, grids,
  crowds, bars, morphs, artworks, doors, networks, vehicles, rulers, icon bursts, end cards...).
- No scene is text on screen: only the hook shows a title; on-screen words are limited to numbers
  and 1-3 word tags. The subtitles carry the narration.
- `docs/script_visual_audit.md` lists all 420 scenes with the animation each one gets
  (regenerate: `.venv\Scripts\python.exe scripts\audit_script_visuals.py`). Tests fail if any scene
  has no animation or shows a sentence.

```powershell
.\.venv\Scripts\python.exe scripts\render_script_episodes.py --list
.\.venv\Scripts\python.exe scripts\render_script_episodes.py --ids clip-cars-2 clip-space-1
.\.venv\Scripts\python.exe scripts\render_script_episodes.py --all --copy-to-web
```

## CLI Usage
```powershell
.\.venv\Scripts\python.exe main.py --topic "How Does the Human Brain Store Memories?" --duration 45 --mood curiosity
.\.venv\Scripts\python.exe main.py --topic "Why Astronauts Float in Orbit" --engine hyperframes
```

## Local UI (Streamlit)
```powershell
.\.venv\Scripts\streamlit.exe run app.py
```

## Run Tests
```powershell
.\.venv\Scripts\python.exe -m pytest tests/ -v
```
