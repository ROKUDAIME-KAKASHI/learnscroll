---
name: new-explainer-video
description: Use whenever the user asks for a NEW explainer video (any theme - cars, space, history, art, tech, math, or a new one). Writes the episode in the script.md format with a visual direction for every scene, builds a bespoke animation for every scene from its script, previews and checks it, then renders it with the local engine (HyperFrames, Kokoro voice, Whisper word-timed captions). Also use to re-render or fix an existing episode.
---

# New explainer video (fully animated, script-driven)

Every video is animated **shot by shot from its own script**: each scene gets a bespoke
animation, written for that episode in `episodes/<clip-id>.py` from the scene's line and visual
direction (step 5). New videos never reuse the shared animation library, so no two videos look
alike. **Never** make a new topic with
`main.py --topic "..."` alone: an unknown topic falls back to a generic template.

This workspace is the **Learnscroll root**. The engine lives in `free-explainer-engine/`, the scripts in
`web/scripts/output/`, and the app's videos in `web/public/videos/`. Run every command **from
`free-explainer-engine/`** (`cd free-explainer-engine` first) with its venv:
`.\.venv\Scripts\python.exe ...` (Windows PowerShell).

## 1. Pick the pack file and clip id

| Theme | File (in `web/scripts/output/`) | id prefix |
|---|---|---|
| Cars & engineering | `cars_space_scripts.md` | `cars` |
| Space & astronomy | `cars_space_scripts.md` | `space` |
| History | `history_art_scripts.md` | `hist` |
| Art | `history_art_scripts.md` | `art` |
| Technology | `tech_math_scripts.md` | `tech` |
| Math | `tech_math_scripts.md` | `math` |
| New theme | create `<theme>_scripts.md` in the same folder | short new prefix |

Get the next free id:
```powershell
.\.venv\Scripts\python.exe scripts\render_script_episodes.py --next-id cars
```

- **Voice**: the narrator persona comes from the clip id's theme (`engine/voice/personas.py`), so pick the id prefix that matches the theme. A brand-new theme needs its own entry in `THEME_PERSONAS` (voice + pace) so it doesn't sound like another series.

## 2. Get the facts right
Follow `script.md` at the Learnscroll root (the script template). Never invent statistics, quotes or
research. If a number is uncertain, leave it out or say "about".

## 3. Write the episode (append it to the pack file)

Copy this shape exactly: the heading format, the 7 timestamped voiceover bullets, and the 
7 matching visual-direction bullets. Keep it around 38 seconds and at most **3 spoken words per
second** per scene (a 5-second scene gets about 12-15 words).

**Retention rules (checked automatically by `--check`, see `engine/scripting/retention.py`)**:
- **Hook (0:00–0:04)**: the first sentence *is* the hook, at most ~16 words, no intro ("In this video", "Did you know", "Today we..." are flagged). Give it at least two of: a real number, a contradiction (*not / never / actually / yet*), a direct question, "you". Open a loop the viewer needs closed. *"Formula 1 cars race on tires with zero tread—completely bald rubber."*
- **Relatable (0:04–0:09)**: put it in the viewer's own life (their car, their phone, their room).
- **Curiosity build-up**: ask the question the hook created, out loud, ending in `?`.
- **Mid-video turn**: open the reveal with a re-hook: *"But here's the twist..."*, *"It turns out..."*, *"Here's the secret..."*. Without one, `--check` warns.
- **Lines**: spoken, short, at most ~20 words per sentence, no filler (*basically, kind of, interestingly...*).
- **Closing**: land the payoff in one quotable line (at most ~16 words), ideally echoing the hook's key word, then the next-episode teaser. Optional loop: end on a bridge clause (*"...and that is exactly why—"*) that flows back into the hook's first word when the reel loops.
- **Voice**: the narrator delivers by stage automatically (faster punchy hook, held beat after a `?`, a breath before the reveal, rising energy on short hook/reveal claims). Help it with punctuation: `?` for real questions, `—` for a beat, `.` to end short claims. Don't write `!` everywhere; the engine adds energy where it counts.

```markdown
---

## Episode 11 (`clip-cars-11`): How Cruise Control Holds Your Speed

1. **Video title**: How Cruise Control Holds Your Speed
2. **Central idea**: One sentence.
3. **Target audience**: General audience (Beginner, 38 sec)
4. **Complete voiceover script with timestamps**:
   - **0:00–0:04 (Hook)**: ...
   - **0:04–0:09 (Relatable Connection)**: ...
   - **0:09–0:14 (Curiosity Build-up)**: ...
   - **0:14–0:23 (Core Explanation)**: ...
   - **0:23–0:29 (The Big Reveal)**: ...
   - **0:29–0:34 (Real-World Application)**: ...
   - **0:34–0:38 (Strong Closing)**: ...
5. **Scene-by-scene visual direction**:
   - `0:00–0:04`: ...
   - `0:04–0:09`: ...
   - `0:09–0:14`: ...
   - `0:14–0:23`: ...
   - `0:23–0:29`: ...
   - `0:29–0:34`: ...
   - `0:34–0:38`: Next-episode card.
6. **On-screen text and captions**: same lines as the voiceover (captions are generated automatically).
7. **Background music and sound-effect suggestions**: ...
8. **Final takeaway**: ...
9. **Suggested next episode**: ...
10. **Tags**: plate-tectonics, volcanoes, geology, earth-science
```

**Tags** are 4-7 lowercase concept words (hyphens, no spaces) the app uses to find related lessons. Reuse words
already in `web/src/data/clip-tags.json` where they fit (a broad field like `physics`, `history` or `space`,
then the specific ideas). If you leave the line out, the render picks tags automatically, less accurately.

## 4. Write the visual direction for each scene (the animation brief)

One sentence per scene describing **what moves**: the objects, what they do, and the real numbers
(in backticks with units: `` `4.2 V` ``, `` `28,000 km/h` ``). No text, title cards or bullet lists on
screen (the subtitles carry the words). The last scene may be a "Next-episode card".

## 5. Build a bespoke animation for every scene (required)

Every new video gets **its own animations**, designed from its own script. Don't reuse the shared
animation library (compare / gauge / bars / flow_chain...). The library only covers old episodes
listed in `episodes/LEGACY.txt`. For a new episode, `--check` reports an ERROR and rendering is
blocked for any scene without a bespoke animation, except a final next-episode card.

1. Scaffold the episode's animation file (one stub per scene, each with its line and direction):
   ```powershell
   .\.venv\Scripts\python.exe scripts\render_script_episodes.py --scaffold clip-cars-16
   ```
2. Fill in `episodes/clip-cars-16.py`, one function per scene, `scene_N(p, d, a, sc)`, using the
   kit in `engine/visuals/kit.py`. A complete worked example is `episodes/clip-tech-7.py`.
   The scaffold also picks the video's **look** (chalkboard, blueprint, coloured pencil, woodcut,
   risograph, terminal, whiteboard, neon, Swiss poster, pop art or the classic midnight) from the
   script's content, avoiding looks recent videos used. Its `LOOK:` line at the top of the file says
   how to draw for it. Keep to the kit colours (WHITE, YEL, BLUE, GREEN, RED, ORANGE): the renderer
   turns them into the look's own ink and colours. `--look <clip-id> [look]` shows or changes it.
   ```python
   def scene_4(p, d, a, sc):          # d = this scene's real narration length in seconds
       s = Scene(p, d, a)             # canvas 1080x1920; keep the action in y = 420..1450
       s.add(f'<rect id="{s.id("anode")}" x="770" y="660" width="140" height="560" rx="16" fill="#475569"/>')
       s.icon("battery", "cell", 540, 900, 160)          # line icons: see hf_archetypes.ICONS
       s.enter("cell", {"scale": 0.3, "svgOrigin": "540 900"}, at=0.2, dur=0.5)
       s.to("anode", {"fill": "#ef4444"}, at=d * 0.7, dur=0.4)
       s.loop("cell", {"y": -12}, cycle=0.8, at=1.0)    # repeats until the scene ends
       s.counter("v", 540, 520, 4.2, at=0.4, dur=d * 0.7, suffix=" V", decimals=1, start=3.0)
       return s.build()
   ```
   Kit calls: `add` (raw SVG; give moving parts `id=s.id("name")`), `define` (gradients/clips),
   `icon`, `text` (max 4 words), `counter`, `arrow`, `enter`, `to`, `from_to`, `set`, `loop`, `draw`
   (stroke reveal), `raw_js`, plus colours `YEL RED BLUE GREEN ORANGE WHITE` and `s.glow`.
3. The quality bar for each scene:
   - **Show this line's idea as a little physical story.** Use the actual objects from the
     direction (a graphite anode filling with ions, a rubber band that snaps), not a generic chart
     or icon grid.
   - **Time the motion to the narration.** Things happen in the order they're said, spread over
     `d` (use `d * 0.3`, `d * 0.7`...), and something is still moving at the end of the scene.
   - **Keep numbers true and to scale.** Counters land on the script's real values, and bars or
     gauges are proportional.
   - **Give each scene its own composition.** Don't repeat a layout from another scene or episode.
   - **No sentences on screen.** At most 4 words per text element, and only where a label truly
     helps.
4. Look at it before rendering. This builds every scene and writes a contact sheet (one column
   per scene, early frame on top, late frame below):
   ```powershell
   .\.venv\Scripts\python.exe scripts\render_script_episodes.py --preview --ids clip-cars-16
   ```
   Open `output/previews/clip-cars-16.jpg` and fix anything that's empty, overlapping, off-canvas
   or doesn't match its line.

## 6. Check before rendering (required)
```powershell
.\.venv\Scripts\python.exe scripts\render_script_episodes.py --check --ids clip-cars-16
```
- Every scene must show `bespoke:clip-cars-16:N`. Fix every `ERROR`: missing scenes, scenes that
  barely animate, randomness, or text over 4 words.
- Fix `words/sec` warnings by shortening the line, and `retention:` warnings by sharpening the
  hook, the twist or the payoff.
Repeat until it prints `OK`.

## 7. Render
```powershell
.\.venv\Scripts\python.exe scripts\render_script_episodes.py --ids clip-cars-16
```
This takes a few minutes: Kokoro voice with per-stage energy, Whisper captions, sound effects, a
HyperFrames render in headless Chrome, and the FFmpeg finish. Add `--copy-to-web` to also
publish it to `../web/public/videos/`. The output is `output/clip-cars-16.mp4`.

Before reporting done, check the QC block it prints (1080x1920, 30 fps, duration), then extract
a frame per scene and look at it:
```powershell
ffmpeg -y -ss 6 -i output/clip-cars-16.mp4 -frames:v 1 frame6.png
```

## Student video requests (from the app's Create tab)

Students write a 7-part script in the app. The app checks it with local rules (structure, length,
hook, safety: no links, contact details or banned words; same rules as `engine/scripting/retention.py`).
A passing script is queued as `../web/scripts/requests/queue/<clip-id>.md` (script.md format, ids like
`clip-health-s<code>`), and its status is recorded in `../web/scripts/requests/requests.json`.
The local check can't verify facts. **Fact-check every request before making it.**

```powershell
.\.venv\Scripts\python.exe scripts\render_script_episodes.py --pack requests --list
.\.venv\Scripts\python.exe scripts\render_script_episodes.py --set-status clip-health-s123 in_production --note "Fact-checked"
.\.venv\Scripts\python.exe scripts\render_script_episodes.py --pack requests --scaffold clip-health-s123
.\.venv\Scripts\python.exe scripts\render_script_episodes.py --pack requests --preview --ids clip-health-s123
.\.venv\Scripts\python.exe scripts\render_script_episodes.py --pack requests --check --ids clip-health-s123
.\.venv\Scripts\python.exe scripts\render_script_episodes.py --pack requests --ids clip-health-s123 --copy-to-web
```
Requests are new videos, so they need bespoke animations like any other (step 5). Rendering with
`--copy-to-web` marks the request `published`, and it then shows in Reels as "Written by <student>". To
turn one down: `--set-status <id> declined --note "<short reason>"` (the student sees the note).

## Rules
- Keep HyperFrames telemetry off (the engine already sets `HYPERFRAMES_NO_TELEMETRY=1`).
- Fix animations in `episodes/<clip-id>.py`, not in the generated `projects/<id>/hyperframes/`
  HTML, then re-render.
- Animations must be deterministic: no `Math.random`, no `Date`. The kit refuses them.
- The web app's clip list (`../web/src/data/*.ts`) is separate. Only register a new clip there
  if the user asks.
