"""
LearnScroll 9:16 Video Generator
Generates real H.264 .mp4 vertical learning videos with Windows SAPI voiceover
and PIL-rendered kinetic lesson cards + synced captions via ffmpeg.

Usage:
  python scripts/generate_videos.py --flagship   # 1 clip per topic (12 videos)
  python scripts/generate_videos.py --all        # All approved clips in seed.ts
  python scripts/generate_videos.py --ids clip-code-1 clip-ai-1
"""

import argparse
import json
import os
import re
import subprocess
import sys
import tempfile
import wave
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
SEED_TS = ROOT / "src" / "data" / "seed.ts"
OUT_DIR = ROOT / "public" / "videos"

WIDTH, HEIGHT = 720, 1280

THEME_COLORS = {
    "code": ((15, 23, 42), (30, 58, 138), (56, 189, 248)),
    "finance": ((12, 10, 9), (6, 78, 59), (52, 211, 153)),
    "comms": ((12, 10, 9), (120, 53, 15), (251, 191, 36)),
    "ai": ((15, 10, 30), (76, 29, 149), (167, 139, 250)),
    "psych": ((24, 10, 24), (131, 24, 67), (244, 114, 182)),
    "career": ((12, 18, 32), (12, 74, 110), (56, 189, 248)),
    "productivity": ((24, 12, 8), (124, 45, 18), (251, 146, 60)),
    "design": ((10, 24, 24), (17, 94, 89), (45, 212, 191)),
    "business": ((15, 15, 35), (49, 46, 129), (129, 140, 248)),
    "health": ((10, 24, 16), (20, 83, 45), (74, 222, 128)),
    "data": ((10, 22, 30), (22, 78, 99), (34, 211, 238)),
    "writing": ((24, 20, 8), (113, 63, 18), (250, 204, 21)),
}


def load_font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    candidates = (
        ["C:/Windows/Fonts/segoeuib.ttf", "C:/Windows/Fonts/arialbd.ttf"]
        if bold
        else ["C:/Windows/Fonts/segoeui.ttf", "C:/Windows/Fonts/arial.ttf"]
    )
    for path in candidates:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def wrap_text(draw: ImageDraw.ImageDraw, text: str, font: ImageFont.ImageFont, max_width: int) -> list[str]:
    words = text.split()
    lines: list[str] = []
    current = ""
    for word in words:
        test = f"{current} {word}".strip()
        bbox = draw.textbbox((0, 0), test, font=font)
        if bbox[2] - bbox[0] <= max_width:
            current = test
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def make_gradient_bg(top_rgb: tuple[int, int, int], bottom_rgb: tuple[int, int, int]) -> Image.Image:
    base = Image.new("RGB", (WIDTH, HEIGHT))
    px = base.load()
    for y in range(HEIGHT):
        t = y / (HEIGHT - 1)
        r = int(top_rgb[0] * (1 - t) + bottom_rgb[0] * t)
        g = int(top_rgb[1] * (1 - t) + bottom_rgb[1] * t)
        b = int(top_rgb[2] * (1 - t) + bottom_rgb[2] * t)
        for x in range(WIDTH):
            px[x, y] = (r, g, b)
    return base


def synthesize_tts(text: str, wav_path: Path) -> float:
    clean = (
        text.replace("\u2019", "'")
        .replace("\u2018", "'")
        .replace("\u201c", " ")
        .replace("\u201d", " ")
        .replace("\u2014", ", ")
        .replace("\u2013", "-")
    )
    env = os.environ.copy()
    env["LEARNSCROLL_TTS_TEXT"] = clean
    env["LEARNSCROLL_WAV_PATH"] = str(wav_path)
    ps_script = (
        "Add-Type -AssemblyName System.Speech; "
        "$s = New-Object System.Speech.Synthesis.SpeechSynthesizer; "
        "$s.Rate = 1; "
        "$s.SetOutputToWaveFile($env:LEARNSCROLL_WAV_PATH); "
        "$s.Speak($env:LEARNSCROLL_TTS_TEXT); "
        "$s.Dispose()"
    )
    subprocess.run(
        ["powershell", "-NoProfile", "-Command", ps_script],
        check=True,
        env=env,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    with wave.open(str(wav_path), "rb") as wf:
        frames = wf.getnframes()
        rate = wf.getframerate()
        return frames / float(rate)


def render_cue_frame(
    bg: Image.Image,
    accent: tuple[int, int, int],
    subtopic: str,
    title: str,
    hook: str,
    takeaways: list[str],
    active_takeaway_idx: int,
    caption_text: str,
) -> Image.Image:
    img = bg.copy().convert("RGBA")
    draw = ImageDraw.Draw(img)

    font_badge = load_font(22, bold=True)
    font_title = load_font(34, bold=True)
    font_hook = load_font(28, bold=False)
    font_item = load_font(24, bold=False)
    font_caption = load_font(28, bold=True)

    # Frosted lesson card
    card_x0, card_y0, card_x1, card_y1 = 44, 210, WIDTH - 44, 910
    draw.rounded_rectangle(
        [card_x0, card_y0, card_x1, card_y1],
        radius=32,
        fill=(255, 255, 255, 22),
        outline=(255, 255, 255, 48),
        width=2,
    )

    # Subtopic pill
    draw.rounded_rectangle(
        [card_x0 + 28, card_y0 + 28, card_x0 + 28 + 260, card_y0 + 68],
        radius=20,
        fill=(*accent, 55),
        outline=(*accent, 150),
        width=1,
    )
    draw.text((card_x0 + 44, card_y0 + 36), subtopic.upper()[:22], font=font_badge, fill=(255, 255, 255, 240))

    # Title
    y = card_y0 + 92
    for line in wrap_text(draw, title, font_title, WIDTH - 144)[:3]:
        draw.text((card_x0 + 28, y), line, font=font_title, fill=(255, 255, 255, 255))
        y += 42

    # Hook
    y += 12
    for line in wrap_text(draw, hook, font_hook, WIDTH - 144)[:3]:
        draw.text((card_x0 + 28, y), line, font=font_hook, fill=(220, 220, 230, 220))
        y += 36

    # Takeaways
    y += 24
    for idx, point in enumerate(takeaways[:3]):
        is_active = idx == active_takeaway_idx
        box_fill = (*accent, 55) if is_active else (255, 255, 255, 14)
        box_outline = (*accent, 210) if is_active else (255, 255, 255, 25)
        lines = wrap_text(draw, f"• {point}", font_item, WIDTH - 176)[:3]
        box_h = max(62, len(lines) * 30 + 24)
        if y + box_h > card_y1 - 20:
            break
        draw.rounded_rectangle(
            [card_x0 + 28, y, card_x1 - 28, y + box_h],
            radius=18,
            fill=box_fill,
            outline=box_outline,
            width=2 if is_active else 1,
        )
        ty = y + 12
        for line in lines:
            draw.text((card_x0 + 44, ty), line, font=font_item, fill=(255, 255, 255, 245 if is_active else 185))
            ty += 30
        y += box_h + 14

    # Bottom caption pill (above IG overlay safe area)
    cap_lines = wrap_text(draw, caption_text, font_caption, WIDTH - 120)[:3]
    if cap_lines:
        cap_h = len(cap_lines) * 36 + 28
        cap_y0 = 945
        draw.rounded_rectangle(
            [40, cap_y0, WIDTH - 40, cap_y0 + cap_h],
            radius=22,
            fill=(0, 0, 0, 195),
            outline=(255, 255, 255, 35),
            width=1,
        )
        cy = cap_y0 + 14
        for line in cap_lines:
            bbox = draw.textbbox((0, 0), line, font=font_caption)
            lw = bbox[2] - bbox[0]
            draw.text(((WIDTH - lw) // 2, cy), line, font=font_caption, fill=(255, 255, 255, 255))
            cy += 36

    return img.convert("RGB")


def parse_clips_via_node() -> list[dict]:
    """Use Node to evaluate SEED_CLIPS and pack clips cleanly into JSON."""
    node_code = (
        "const fs = require('fs');"
        "const path = require('path');"
        "const allClips = [];"
        "const extract = (file, varRegex) => {"
        "  const ts = fs.readFileSync(file, 'utf8');"
        "  const m = ts.match(varRegex);"
        "  if (!m) return [];"
        "  let body = m[1].replace(/\\.\\.\\.\\w+,?/g, '');"
        "  return eval(body);"
        "};"
        "allClips.push(...extract('src/data/seed.ts', /export const SEED_CLIPS: Clip\\[\\] = (\\[[\\s\\S]*?\\]);\\s*export const SEED_QUIZZES/));"
        "const packsDir = 'src/data/packs';"
        "if (fs.existsSync(packsDir)) {"
        "  for (const f of fs.readdirSync(packsDir)) {"
        "    if (f.endsWith('.ts')) {"
        "      allClips.push(...extract(path.join(packsDir, f), /export const \\w+_CLIPS: Clip\\[\\] = (\\[[\\s\\S]*?\\]);/));"
        "    }"
        "  }"
        "}"
        "console.log(JSON.stringify(allClips));"
    )
    res = subprocess.run(
        ["node", "-e", node_code],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
        check=True,
    )
    return json.loads(res.stdout)


def build_clip_mp4(clip: dict) -> Path:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    out_mp4 = OUT_DIR / f"{clip['id']}.mp4"
    theme = clip.get("visualTheme", "code")
    top_rgb, bottom_rgb, accent = THEME_COLORS.get(theme, THEME_COLORS["code"])
    bg = make_gradient_bg(top_rgb, bottom_rgb)

    captions = clip.get("captions", [])
    if not captions:
        captions = [{"startSec": 0, "endSec": 8, "text": clip["hookText"]}]

    takeaways = clip.get("keyTakeaways", [])

    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = Path(tmp)
        concat_lines = []

        for i, cue in enumerate(captions):
            wav_path = tmp_dir / f"cue_{i}.wav"
            png_path = tmp_dir / f"cue_{i}.png"
            seg_path = tmp_dir / f"seg_{i}.mp4"

            dur = synthesize_tts(cue["text"], wav_path)
            dur = max(2.0, dur + 0.35)

            active_idx = min(max(0, len(takeaways) - 1), i % max(1, len(takeaways)))
            frame = render_cue_frame(
                bg=bg,
                accent=accent,
                subtopic=clip.get("subtopic", "Learn"),
                title=clip["title"],
                hook=clip["hookText"],
                takeaways=takeaways,
                active_takeaway_idx=active_idx,
                caption_text=cue["text"],
            )
            frame.save(png_path)

            subprocess.run(
                [
                    "ffmpeg",
                    "-y",
                    "-loop", "1",
                    "-i", str(png_path),
                    "-i", str(wav_path),
                    "-t", f"{dur:.2f}",
                    "-c:v", "libx264",
                    "-preset", "veryfast",
                    "-tune", "stillimage",
                    "-pix_fmt", "yuv420p",
                    "-c:a", "aac",
                    "-b:a", "96k",
                    "-shortest",
                    str(seg_path),
                ],
                check=True,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
            concat_lines.append(f"file '{seg_path.as_posix()}'")

        concat_file = tmp_dir / "concat.txt"
        concat_file.write_text("\n".join(concat_lines), encoding="utf-8")

        subprocess.run(
            [
                "ffmpeg",
                "-y",
                "-f", "concat",
                "-safe", "0",
                "-i", str(concat_file),
                "-c", "copy",
                "-movflags", "+faststart",
                str(out_mp4),
            ],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )

    return out_mp4


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--flagship", action="store_true", help="Generate 1 clip per topic")
    parser.add_argument("--all", action="store_true", help="Generate all approved clips")
    parser.add_argument("--ids", nargs="*", help="Specific clip IDs to generate")
    args = parser.parse_args()

    clips = [c for c in parse_clips_via_node() if c.get("status") == "approved"]

    if args.ids:
        target_set = set(args.ids)
        selected = [c for c in clips if c["id"] in target_set]
    elif args.all:
        selected = clips
    else:
        # Default / --flagship: first clip per topic
        seen_topics = set()
        selected = []
        for c in clips:
            if c["topicId"] not in seen_topics:
                seen_topics.add(c["topicId"])
                selected.append(c)

    print(f"Generating {len(selected)} 9:16 MP4 videos into {OUT_DIR}...")
    for idx, clip in enumerate(selected, 1):
        target_mp4 = OUT_DIR / f"{clip['id']}.mp4"
        if target_mp4.exists() and target_mp4.stat().st_size > 10000:
            print(f"  [{idx}/{len(selected)}] {target_mp4.name} (cached)")
            continue
        out = build_clip_mp4(clip)
        size_kb = out.stat().st_size // 1024
        print(f"  [{idx}/{len(selected)}] {out.name} ({size_kb} KB)")
    print("Done!")


if __name__ == "__main__":
    main()
