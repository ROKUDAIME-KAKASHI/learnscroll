"""Subtitle cues from the generated voiceover.

Preferred path: faster-whisper transcribes each scene WAV locally with word-level
timestamps, so every caption (and every highlighted word) lands exactly when it is
spoken. Fallback: split the script text and spread it by character count.
"""
import json
import os
import re
from dataclasses import dataclass, field
from pathlib import Path

from engine.voice.kokoro_tts import VoiceSegment


@dataclass
class SubtitleCue:
    index: int
    start_sec: float
    end_sec: float
    text: str
    # (word, start_sec, end_sec) in absolute video time; empty when timing is estimated
    words: list[tuple[str, float, float]] = field(default_factory=list)


_WHISPER = None


def _get_whisper(model_name: str, model_dir: Path):
    global _WHISPER
    if _WHISPER is None:
        from faster_whisper import WhisperModel  # type: ignore

        model_dir.mkdir(parents=True, exist_ok=True)
        _WHISPER = WhisperModel(model_name, device="cpu", compute_type="int8", download_root=str(model_dir))
    return _WHISPER


def _norm(w: str) -> str:
    return re.sub(r"[^a-z0-9]", "", w.lower())


def _align_to_script(script_words: list[str], heard: list[tuple[str, float, float]]) -> list[tuple[str, float, float]]:
    """Keep the script's spelling/punctuation, take timing from what Whisper heard."""
    if not heard:
        return []
    if len(script_words) == len(heard):
        return [(sw, s, e) for sw, (_, s, e) in zip(script_words, heard)]
    # Greedy match on normalised text; unmatched script words borrow neighbour timing.
    out: list[tuple[str, float, float]] = []
    j = 0
    for sw in script_words:
        key = _norm(sw)
        hit = None
        for k in range(j, min(j + 4, len(heard))):
            hk = _norm(heard[k][0])
            if key and (hk == key or hk.startswith(key) or key.startswith(hk)):
                hit = k
                break
        if hit is not None:
            out.append((sw, heard[hit][1], heard[hit][2]))
            j = hit + 1
        else:
            prev_end = out[-1][2] if out else heard[min(j, len(heard) - 1)][1]
            nxt = heard[min(j, len(heard) - 1)]
            out.append((sw, prev_end, max(prev_end + 0.05, nxt[1] if nxt[1] > prev_end else prev_end + 0.2)))
    return out


def _script_words(text: str) -> list[str]:
    # "tread—they" -> "tread—", "they" so each spoken word gets its own timing
    return re.sub(r"([—–])(?=\S)", r"\1 ", text).split()


def _words_cache_path(seg: VoiceSegment, model_name: str) -> Path:
    # the WAV name already carries a digest of text + voice + delivery, so this never goes stale
    return Path(seg.wav_path).with_name(f"{Path(seg.wav_path).stem}.{re.sub(r'[^a-z0-9.]+', '-', model_name.lower())}.words.json")


def _heard_words(seg: VoiceSegment, model_name: str, model_dir: Path) -> list[tuple[str, float, float]]:
    """Whisper's words for one scene WAV (times from the WAV's start), cached beside the WAV."""
    cache = _words_cache_path(seg, model_name)
    try:
        return [(str(w), float(a), float(b)) for w, a, b in json.loads(cache.read_text(encoding="utf-8"))]
    except (OSError, ValueError, TypeError):
        pass
    model = _get_whisper(model_name, model_dir)
    segments, _ = model.transcribe(
        str(seg.wav_path), language="en", word_timestamps=True, beam_size=1, vad_filter=False,
        initial_prompt=seg.text,
    )
    heard = [(w.word.strip(), float(w.start), float(w.end)) for s in segments for w in (s.words or []) if w.word.strip()]
    try:
        tmp = cache.with_name(cache.name + f".{os.getpid()}.tmp")
        tmp.write_text(json.dumps(heard), encoding="utf-8")
        os.replace(tmp, cache)
    except OSError:
        pass
    return heard


def _transcribe_words(seg: VoiceSegment, offset: float, model_name: str, model_dir: Path) -> list[tuple[str, float, float]]:
    heard = [(w, offset + a, offset + b) for w, a, b in _heard_words(seg, model_name, model_dir)]
    return _align_to_script(_script_words(seg.text), heard)


def _group_words(words: list[tuple[str, float, float]], max_words: int, max_chars: int) -> list[list[tuple[str, float, float]]]:
    """Short punchy caption groups, breaking early after punctuation."""
    groups, cur = [], []
    for w in words:
        cur.append(w)
        text = " ".join(x[0] for x in cur)
        if len(cur) >= max_words or len(text) >= max_chars or re.search(r"[.!?,;:—]$", w[0]):
            groups.append(cur)
            cur = []
    if cur:
        groups.append(cur)
    # fold a lone trailing word back into the previous caption instead of flashing it alone
    if len(groups) > 1 and len(groups[-1]) == 1:
        merged = groups[-2] + groups[-1]
        if len(" ".join(x[0] for x in merged)) <= max_chars + 10:
            groups[-2:] = [merged]
    return groups


def build_subtitles_from_voice(
    segments: list[VoiceSegment],
    max_words_per_cue: int = 7,
    word_timing: bool = False,
    whisper_model: str = "base.en",
    model_dir: Path | None = None,
    max_chars_per_cue: int = 32,
) -> list[SubtitleCue]:
    """Build caption cues; with `word_timing` every cue carries per-word times from Whisper."""
    cues: list[SubtitleCue] = []
    cursor = 0.0
    cue_idx = 1

    for seg in segments:
        words = seg.text.split()
        if not words:
            cursor += seg.duration_sec
            continue

        timed: list[tuple[str, float, float]] = []
        if word_timing:
            try:
                timed = _transcribe_words(seg, cursor, whisper_model, model_dir or Path("models/whisper"))
            except Exception:
                timed = []

        if timed:
            seg_end = cursor + seg.duration_sec
            groups = _group_words(timed, min(max_words_per_cue, 5), max_chars_per_cue)
            for gi, g in enumerate(groups):
                start = g[0][1]
                # hold each caption until the next one starts (no flicker in pauses)
                end = groups[gi + 1][0][1] if gi + 1 < len(groups) else seg_end
                cues.append(SubtitleCue(cue_idx, start, max(end, start + 0.3), " ".join(w[0] for w in g), list(g)))
                cue_idx += 1
        else:
            chunks = [" ".join(words[i: i + max_words_per_cue]) for i in range(0, len(words), max_words_per_cue)]
            total_chars = sum(len(c) for c in chunks) or 1
            seg_start = cursor
            for chunk in chunks:
                dur = max(0.6, seg.duration_sec * len(chunk) / total_chars)
                cues.append(SubtitleCue(cue_idx, seg_start, min(cursor + seg.duration_sec, seg_start + dur), chunk))
                seg_start += dur
                cue_idx += 1
        cursor += seg.duration_sec

    return cues


def _fmt_srt_time(seconds: float) -> str:
    ms = int(round((seconds % 1.0) * 1000))
    total_sec = int(seconds)
    if ms == 1000:
        total_sec, ms = total_sec + 1, 0
    s = total_sec % 60
    m = (total_sec // 60) % 60
    h = total_sec // 3600
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def export_srt(cues: list[SubtitleCue], out_srt: Path) -> Path:
    out_srt.parent.mkdir(parents=True, exist_ok=True)
    lines: list[str] = []
    for cue in cues:
        lines.append(str(cue.index))
        lines.append(f"{_fmt_srt_time(cue.start_sec)} --> {_fmt_srt_time(cue.end_sec)}")
        lines.append(cue.text)
        lines.append("")
    out_srt.write_text("\n".join(lines), encoding="utf-8")
    return out_srt
