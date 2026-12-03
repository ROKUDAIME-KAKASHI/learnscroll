import json
import subprocess
from pathlib import Path
from typing import Any


def validate_output_mp4(
    mp4_path: Path,
    expected_width: int = 1080,
    expected_height: int = 1920,
    expected_fps: int = 30,
) -> dict[str, Any]:
    """Inspect rendered MP4 with ffprobe and verify dimensions, codecs, fps, and duration."""
    if not mp4_path.exists():
        raise FileNotFoundError(f"Output MP4 missing: {mp4_path}")

    cmd = [
        "ffprobe",
        "-v", "error",
        "-show_entries", "stream=codec_type,codec_name,width,height,r_frame_rate,sample_rate",
        "-show_entries", "format=duration,size",
        "-of", "json",
        str(mp4_path),
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, check=True)
    info = json.loads(res.stdout)

    streams = info.get("streams", [])
    v_stream = next((s for s in streams if s.get("codec_type") == "video"), None)
    a_stream = next((s for s in streams if s.get("codec_type") == "audio"), None)

    if not v_stream:
        raise AssertionError("No video stream found in output MP4.")
    if not a_stream:
        raise AssertionError("No audio stream found in output MP4.")

    w = int(v_stream["width"])
    h = int(v_stream["height"])
    if w != expected_width or h != expected_height:
        raise AssertionError(f"Expected {expected_width}x{expected_height}, got {w}x{h}")

    num, den = map(int, v_stream["r_frame_rate"].split("/"))
    fps = round(num / max(1, den))
    if fps != expected_fps:
        raise AssertionError(f"Expected {expected_fps} FPS, got {fps} FPS")

    duration = float(info["format"]["duration"])
    if duration <= 1.0:
        raise AssertionError(f"Output duration too short: {duration}s")

    return {
        "path": str(mp4_path),
        "width": w,
        "height": h,
        "fps": fps,
        "video_codec": v_stream.get("codec_name"),
        "audio_codec": a_stream.get("codec_name"),
        "duration_sec": round(duration, 2),
        "size_kb": round(int(info["format"]["size"]) / 1024, 1),
    }
