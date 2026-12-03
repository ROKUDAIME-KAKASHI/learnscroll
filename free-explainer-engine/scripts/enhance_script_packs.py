"""Normalize and enhance the episode script packs (web/scripts/output/*_scripts.md).

1. Re-emits every episode in ONE canonical layout (the cars & space style), whatever variant
   it was written in (### headings, [0:00–0:05] Stage:, **0:00–0:05:** ...).
2. Rewrites the visual directions that only described a static object, so every scene names
   motion the visual director can animate (see the new-explainer-video skill).
Narration, captions and every other section are carried over unchanged.

    .venv\\Scripts\\python.exe scripts\\enhance_script_packs.py           # writes packs, backs up originals
    .venv\\Scripts\\python.exe scripts\\enhance_script_packs.py --dry-run
"""
import argparse
import re
import shutil
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from engine.scripting.director import _bullets, parse_script_md  # noqa: E402

SCRIPTS_DIR = ROOT.parent / "web" / "scripts" / "output"
STAGE_NAMES = ["Hook", "Relatable Connection", "Curiosity Build-up", "Core Explanation", "The Big Reveal",
               "Real-World Application", "Strong Closing"]
SECTION_TITLES = {1: "Video title", 2: "Central idea", 3: "Target audience", 4: "Complete voiceover script with timestamps",
                  5: "Scene-by-scene visual direction", 6: "On-screen text and captions",
                  7: "Background music and sound-effect suggestions", 8: "Final takeaway", 9: "Suggested next episode"}

# (clip id, scene number) -> direction that describes motion (same idea as the original)
REWRITES: dict[tuple[str, int], str] = {
    ("clip-cars-1", 1): "Mirror-smooth F1 slick tire vs. a grooved street tire, the slick's grip bar filling to `100%`.",
    ("clip-cars-2", 2): "Folded front fender vs. an intact fender, a repair-cost counter climbing beside the bent metal.",
    ("clip-cars-2", 6): "Exploded cross-section: front crumple zone + rigid safety cage + rear crumple zone, the cage glowing green while the bumper compresses.",
    ("clip-cars-5", 4): "Four-stroke cylinder cycle: intake -> compression -> power -> exhaust, torque arriving late at low RPM.",
    ("clip-cars-5", 5): "Glowing stator coils spin the magnetic rotor at `0 RPM` while a torque gauge needle jumps straight to max.",
    ("clip-cars-6", 1): "Foot slams the brake pedal; a pulse races wheel-speed sensor -> ABS computer -> brake caliper.",
    ("clip-cars-6", 5): "Caliper-pressure graph oscillating as ABS valves open and close dozens of times per second.",
    ("clip-cars-7", 1): "Air streaming over an F1 car driving upside-down on a tunnel ceiling, downforce pinning it in place.",
    ("clip-cars-7", 4): "Airflow streamlines rushing under the floor tunnels, air accelerating into deep-blue low-pressure zones.",
    ("clip-cars-8", 6): "Window-breaker impact: the tempered side pane shatters into harmless pebble cubes.",
    ("clip-cars-10", 6): "Wind-tunnel air flowing smoothly over flush door handles, aero wheel covers and a teardrop tail.",
    ("clip-space-9", 6): "Blue glow around the setting sun vs. the butterscotch daytime Mars sky, a rover silhouette below.",
    ("clip-hist-1", 3): "Timeline: Great Pyramid built `2560 BCE`, Cleopatra visiting around `50 BCE`, the pyramid already ancient.",
    ("clip-hist-3", 3): "Macro zoom: Roman mortar with tiny white lime specks vs. smooth modern concrete.",
    ("clip-hist-3", 7): "Sunlight sweeping through the Pantheon oculus onto a clean end card.",
    ("clip-hist-4", 6): "Side-by-side bars: British naval firepower vs. the palace defenses, the gap glaring.",
    ("clip-hist-6", 1): "Cartoon horned helmet morphing into a smooth iron Viking helmet as a red myth stamp slams down.",
    ("clip-hist-6", 3): "Question mark bobbing over a Norse longship rocking on ocean waves.",
    ("clip-hist-6", 4): "Exploded cross-section of the Gjermundbu helmet: iron dome + spectacle guard + leather liner.",
    ("clip-hist-6", 7): "Horned opera helmet vs. smooth iron battle helmet, the real one glowing.",
    ("clip-hist-7", 7): "Silk Road nodes in Chang'an, Samarkand, Baghdad and Venice wiring up as trade lines light across Eurasia.",
    ("clip-hist-8", 2): "Dictionary pop-up `Napoleon Complex` morphing into a tiny caricature of Napoleon.",
    ("clip-hist-10", 3): "Rows of papyrus cubbies emptying one by one while a scroll counter ticks down.",
    ("clip-hist-10", 7): "A single preserved scroll glowing as a clean end card fades in.",
    ("clip-art-1", 4): "Silhouette of Vincenzo Peruggia: the frame lifted off the wall, leaving four empty hooks.",
    ("clip-art-1", 6): "Newspapers flying in as the painting travels Florence -> Paris, crowds following it home.",
    ("clip-art-1", 7): "*Mona Lisa* painting under a sweeping museum spotlight as camera flashes pop.",
    ("clip-art-2", 2): "Cream swirling into dark coffee: turbulent particles spinning into smaller and smaller eddies.",
    ("clip-art-4", 2): "A grid of city lights blurring into soft bokeh circles as the lens defocuses.",
    ("clip-art-4", 5): "Camera obscura: window light -> lens -> image projected on the wall, highlights blooming.",
    ("clip-art-4", 6): "Paint mixing on an artist's palette as brushstrokes lay window light onto the canvas.",
    ("clip-art-4", 7): "Sunlit Delft interior with light sweeping across it, fading into the end card.",
    ("clip-art-5", 2): "Railway tracks converging on a glowing vanishing point as a train travels into the distance.",
    ("clip-art-5", 3): "Brunelleschi's mirror test: painted panel vs. the real Florence Baptistery, matching line for line.",
    ("clip-art-5", 7): "Perspective lines converging on one glowing vanishing point, then the end card.",
    ("clip-art-6", 2): "Sidewalk chalk drawing morphing from a flat smear into a deep 3D hole as the camera walks around it.",
    ("clip-art-6", 3): "Pan across *The Ambassadors* painting: silk robes, celestial globe and lute, then down to the strange smear.",
    ("clip-art-6", 5): "The stretched smear morphing into a crisp three-dimensional skull (`Memento Mori`) as the viewing angle sharpens.",
    ("clip-art-6", 6): "Anamorphic projection: skull -> stretched smear -> viewer's eye at a sharp angle.",
    ("clip-art-7", 1): "Balance scale: gold coins vs. a bowl of ultramarine powder, the blue side outweighing the gold.",
    ("clip-art-7", 3): "A blue stone travels Afghan lapis mines -> Venice -> Florentine workshop.",
    ("clip-art-7", 5): "Lapis stone morphing into fine ultramarine powder, then into a glowing blue robe.",
    ("clip-art-7", 6): "Pigment price bars: ultramarine towering over vermilion and earth tones.",
    ("clip-art-7", 7): "A single ultramarine brushstroke sweeping across the end card.",
    ("clip-art-8", 4): "Pan across the *Science and Charity* (1897) painting: lifelike doctor, nun and patient in a spotlight.",
    ("clip-art-8", 7): "A realistic portrait morphing into a bold minimalist line drawing in one fluid stroke.",
    ("clip-art-9", 2): "Viewfinder grid cropping a figure off the edge of the frame, crop lines sliding into place.",
    ("clip-art-10", 1): "Subject centered vs. subject on a rule-of-thirds intersection, the off-center frame lighting up.",
    ("clip-tech-3", 2): "Hard-drive platter spinning and the actuator arm jittering, then a crash scratch as the drive drops.",
    ("clip-tech-3", 3): "Exploded cross-section of an M.2 SSD: controller + NAND flash cells + circuit board, no moving parts.",
    ("clip-tech-4", 7): "Noise wave and anti-noise wave cancelling into a calm flat line.",
    ("clip-tech-6", 2): "LCD vs. OLED in a dark room: the LCD's grey backlight glow vs. OLED pixels switching fully off.",
    ("clip-tech-8", 3): "GPS satellites orbiting Earth: three distance spheres intersect, a fourth satellite fixes the clock error.",
    ("clip-tech-9", 7): "A light pulse bouncing down a glass fiber hallway as the end card fades in.",
    ("clip-tech-10", 2): "Grid of CAPTCHA tiles: crosswalks, buses and bicycles lighting up as they are selected.",
    ("clip-tech-10", 3): "Millions of clicks -> labeled images -> neural network training data.",
    ("clip-math-2", 3): "Three game-show doors under a spotlight, a question mark bouncing between them.",
    ("clip-math-3", 1): "Leading-digit bars: `30.1%` start with 1, `17.6%` with 2, `12.5%` with 3, only `4.6%` with 9.",
    ("clip-math-3", 6): "A real column of numbers vs. a fabricated flat column, an audit scanner flagging the fake.",
    ("clip-math-4", 5): "Number line zooming in between `0.999...` and `1`, the gap shrinking to zero.",
    ("clip-math-6", 7): "Pizza slice folding along its crust, a curvature grid bending with it, then the end card.",
    ("clip-math-7", 5): "`e^(iπ) = -1`: a dot sweeps a `180°` half-turn on the unit circle, then `+1` slides it onto `0`.",
    ("clip-math-9", 5): "Big applicant bubbles in low-acceptance departments vs. small bubbles in easy ones, pulling the average down.",
}


def _secs_ts(s: float) -> str:
    return f"{int(s) // 60}:{int(s) % 60:02d}"


def _sections(chunk: str) -> dict[int, str]:
    """Numbered sections 1-9 in either '1. **Title**: value' or '### 1. Title' style."""
    lines = chunk.splitlines()
    marks = []
    for i, ln in enumerate(lines):
        m = re.match(r"^\s*(?:#+\s*)?(\d)\.\s*(?:\*\*)?([^*:\n]+)(?:\*\*)?\s*:?\s*(.*)$", ln)
        if m and 1 <= int(m.group(1)) <= 9 and any(w in m.group(2).lower() for w in
                                                    ("title", "idea", "audience", "voiceover", "visual", "on-screen", "music", "takeaway", "next")):
            marks.append((i, int(m.group(1)), m.group(3)))
    out = {}
    for k, (i, num, inline) in enumerate(marks):
        end = marks[k + 1][0] if k + 1 < len(marks) else len(lines)
        body = [inline] + lines[i + 1:end]
        text = "\n".join(body).strip()
        text = re.sub(r"\n-{3,}\s*$", "", text).strip()
        out[num] = text
    return out


def _one_line(text: str) -> str:
    text = re.sub(r"^\s*-\s*", "", text, flags=re.M).replace("**", "")
    parts = [p.strip() for p in text.splitlines() if p.strip()]
    return "; ".join(parts)


def normalize_episode(chunk: str) -> tuple[str, str]:
    head = re.match(r"## Episode (\d+) \(`([^`]+)`\):\s*(.+)", chunk)
    num, cid, title = head.group(1), head.group(2), head.group(3).strip()
    sec = _sections(chunk)
    vo = _bullets(sec.get(4, ""))
    vd = _bullets(sec.get(5, ""))
    cap = _bullets(sec.get(6, ""))
    out = [f"## Episode {num} (`{cid}`): {title}", ""]
    out.append(f"1. **{SECTION_TITLES[1]}**: {_one_line(sec.get(1, title)) or title}")
    for n in (2, 3):
        out.append(f"{n}. **{SECTION_TITLES[n]}**: {_one_line(sec.get(n, ''))}")
    out.append(f"4. **{SECTION_TITLES[4]}**:")
    for i, (s, e, stage, text) in enumerate(vo):
        st = STAGE_NAMES[i] if i < len(STAGE_NAMES) else (stage or "Scene")
        out.append(f"   - **{_secs_ts(s)}–{_secs_ts(e)} ({st})**: {text}")
    out.append(f"5. **{SECTION_TITLES[5]}**:")
    for i, (s, e, _, text) in enumerate(vd):
        text = REWRITES.get((cid, i + 1), text)
        out.append(f"   - `{_secs_ts(s)}–{_secs_ts(e)}`: {text}")
    out.append(f"6. **{SECTION_TITLES[6]}**:")
    if cap:
        for (s, e, _, text) in cap:
            out.append(f"   - `{_secs_ts(s)}–{_secs_ts(e)}`: {text}")
    else:
        out.append(f"   - {_one_line(sec.get(6, ''))}")
    for n in (7, 8, 9):
        out.append(f"{n}. **{SECTION_TITLES[n]}**: {_one_line(sec.get(n, ''))}")
    return cid, "\n".join(out)


def enhance_file(path: Path) -> str:
    text = path.read_text(encoding="utf-8")
    parts = re.split(r"\n(?=## Episode )", text)
    header = parts[0].rstrip()
    header = re.sub(r"\n-{3,}\s*$", "", header).rstrip()
    episodes = [normalize_episode(p.strip())[1] for p in parts[1:]]
    note = ("\n\n> Normalized and enhanced by `free-explainer-engine/scripts/enhance_script_packs.py`: one layout for every "
            "episode, and every visual direction describes motion the engine animates (audit: "
            "`free-explainer-engine/docs/script_visual_audit.md`).")
    return header + ("" if "enhance_script_packs" in header else note) + "\n\n---\n\n" + "\n\n---\n\n".join(episodes) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    packs = sorted(SCRIPTS_DIR.glob("*_scripts.md"))
    backup = SCRIPTS_DIR / f"_backup_{date.today().isoformat()}"
    for p in packs:
        before = parse_script_md(p)
        new_text = enhance_file(p)
        tmp = p.with_suffix(".tmp.md")
        tmp.write_text(new_text, encoding="utf-8")
        after = parse_script_md(tmp)
        tmp.unlink()
        # safety: same episodes, same narration, same timings; directions change only where rewritten
        assert list(before) == list(after), f"{p.name}: episode list changed"
        changed = 0
        for cid in before:
            b, a = before[cid], after[cid]
            assert len(b.scenes) == len(a.scenes) == 7, (cid, len(b.scenes), len(a.scenes))
            for i, (sb, sa) in enumerate(zip(b.scenes, a.scenes), 1):
                assert sb.narration == sa.narration, (cid, i, "narration changed")
                assert (sb.start, sb.end) == (sa.start, sa.end), (cid, i, "timing changed")
                if sb.direction != sa.direction:
                    assert (cid, i) in REWRITES, (cid, i, "direction changed unexpectedly")
                    changed += 1
        print(f"{p.name}: {len(after)} episodes OK, {changed} directions enhanced")
        if not args.dry_run:
            backup.mkdir(exist_ok=True)
            if not (backup / p.name).exists():
                shutil.copy2(p, backup / p.name)
            p.write_text(new_text, encoding="utf-8")
    if not args.dry_run:
        print(f"originals backed up in {backup}")


if __name__ == "__main__":
    main()
