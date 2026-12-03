"""Procedural, per-video royalty-free soundtrack synthesizer (NumPy + soundfile).

Generates 10 distinct musical styles (varied BPM, scales/modes, chord progressions,
Karplus-Strong plucks, woody marimba, Rhodes e-piano, analog pads, sub-bass, and
micro-percussion) deterministically seeded by `seed_key` (clip_id/topic) so every
video has its own unique soundtrack and sectional energy arc.
"""
import hashlib
from pathlib import Path
import numpy as np
import soundfile as sf


def _adsr(n: int, sr: int, attack: float = 0.01, decay: float = 0.25) -> np.ndarray:
    env = np.ones(n, dtype=np.float32)
    a_n = min(n, max(1, int(attack * sr)))
    env[:a_n] = np.linspace(0.0, 1.0, a_n, dtype=np.float32)
    t = np.arange(n, dtype=np.float32) / sr
    env *= np.exp(-t / max(0.05, decay))
    return env


def _add_tone(buf: np.ndarray, start_sec: float, freq: float, dur_sec: float, sr: int, timbre: str, amp: float) -> None:
    start_idx = int(start_sec * sr)
    n = int(dur_sec * sr)
    if start_idx >= len(buf) or n <= 0:
        return
    n = min(n, len(buf) - start_idx)
    t = np.arange(n, dtype=np.float32) / sr

    if timbre == "marimba":
        w = np.sin(2 * np.pi * freq * t) + 0.35 * np.sin(2 * np.pi * freq * 3.98 * t) * np.exp(-t / 0.04)
        w *= _adsr(n, sr, attack=0.004, decay=0.22)
    elif timbre == "rhodes":
        w = (
            np.sin(2 * np.pi * freq * t)
            + 0.28 * np.sin(2 * np.pi * freq * 3.0 * t) * np.exp(-t / 0.12)
            + 0.12 * np.sin(2 * np.pi * freq * 5.0 * t) * np.exp(-t / 0.05)
        )
        w *= (0.85 + 0.15 * np.sin(2 * np.pi * 3.5 * t)) * _adsr(n, sr, attack=0.012, decay=0.75)
    elif timbre == "pluck":
        w = (
            np.sin(2 * np.pi * freq * t)
            + 0.55 * np.sin(4 * np.pi * freq * t) * np.exp(-t / 0.14)
            + 0.28 * np.sin(6 * np.pi * freq * t) * np.exp(-t / 0.08)
        )
        w *= _adsr(n, sr, attack=0.004, decay=0.20)
    elif timbre == "arp":
        w = (
            np.sin(2 * np.pi * freq * t)
            + 0.45 * np.sin(4 * np.pi * freq * t)
            + 0.20 * np.sin(6 * np.pi * freq * t)
            + 0.10 * np.sin(2 * np.pi * freq * 1.004 * t)
        )
        w *= _adsr(n, sr, attack=0.015, decay=0.28)
    elif timbre == "pad":
        w = (
            np.sin(2 * np.pi * freq * t)
            + 0.35 * np.sin(2 * np.pi * freq * 1.003 * t)
            + 0.25 * np.sin(np.pi * freq * t)
        )
        w *= _adsr(n, sr, attack=0.25, decay=1.4)
    else:  # sub / bass
        w = np.tanh(1.3 * np.sin(2 * np.pi * freq * t) + 0.25 * np.sin(4 * np.pi * freq * t))
        w *= _adsr(n, sr, attack=0.015, decay=0.45)

    buf[start_idx : start_idx + n] += (w * amp).astype(np.float32)


def _add_perc(buf: np.ndarray, start_sec: float, sr: int, kind: str, rng: np.random.Generator, amp: float) -> None:
    start_idx = int(start_sec * sr)
    dur = 0.14 if kind == "kick" else 0.05
    n = min(int(dur * sr), len(buf) - start_idx)
    if start_idx >= len(buf) or n <= 0:
        return
    t = np.arange(n, dtype=np.float32) / sr
    if kind == "kick":
        f = 105.0 * np.exp(-t / 0.035) + 42.0
        w = np.sin(2 * np.pi * np.cumsum(f) / sr) * _adsr(n, sr, attack=0.002, decay=0.06)
    elif kind == "rim":
        w = (np.sin(2 * np.pi * 880.0 * t) + 0.4 * rng.standard_normal(n).astype(np.float32)) * _adsr(n, sr, 0.001, 0.025)
    else:  # shaker
        noise = rng.standard_normal(n).astype(np.float32)
        w = np.diff(noise, prepend=0.0) * _adsr(n, sr, 0.004, 0.022)
    buf[start_idx : start_idx + n] += (w * amp).astype(np.float32)


def _midi_hz(midi: float) -> float:
    return 440.0 * (2.0 ** ((midi - 69.0) / 12.0))


# 10 distinct musical styles (scales in semitones, BPM range, chord progressions, timbres, groove)
_STYLES: dict[str, dict] = {
    "technology": {"bpm": (112, 124), "scale": [0, 2, 3, 5, 7, 9, 10], "chords": [[0, 2, 4], [5, 0, 2], [2, 4, 6], [6, 1, 3]], "lead": "arp", "pad": "pad", "perc": "kick_hat"},
    "cyber_pulse": {"bpm": (96, 108), "scale": [0, 1, 3, 5, 7, 8, 10], "chords": [[0, 2, 4], [1, 3, 5], [6, 1, 3], [0, 2, 4]], "lead": "arp", "pad": "pad", "perc": "kick_hat"},
    "scientific": {"bpm": (84, 96), "scale": [0, 2, 4, 6, 7, 9, 11], "chords": [[0, 2, 4], [1, 3, 5], [4, 6, 1], [0, 2, 4]], "lead": "marimba", "pad": "pad", "perc": "rim"},
    "curiosity": {"bpm": (102, 116), "scale": [0, 2, 4, 5, 7, 9, 10], "chords": [[0, 2, 4], [4, 6, 1], [3, 5, 0], [0, 2, 4]], "lead": "pluck", "pad": "rhodes", "perc": "rim"},
    "educational": {"bpm": (78, 88), "scale": [0, 2, 4, 7, 9], "chords": [[2, 4, 0], [3, 0, 2], [1, 3, 4], [0, 2, 4]], "lead": "rhodes", "pad": "pad", "perc": "shaker"},
    "documentary": {"bpm": (68, 78), "scale": [0, 2, 3, 5, 7, 8, 11], "chords": [[0, 2, 4], [3, 5, 0], [5, 0, 2], [4, 6, 1]], "lead": "rhodes", "pad": "pad", "perc": "kick"},
    "ambient": {"bpm": (62, 72), "scale": [0, 2, 4, 7, 9, 11], "chords": [[0, 2, 4], [4, 1, 2], [5, 0, 2], [3, 0, 2]], "lead": "marimba", "pad": "pad", "perc": "none"},
    "momentum": {"bpm": (116, 128), "scale": [0, 2, 4, 5, 7, 9, 11], "chords": [[0, 2, 4], [4, 6, 1], [5, 0, 2], [3, 5, 0]], "lead": "pluck", "pad": "rhodes", "perc": "kick_hat"},
    "mystery": {"bpm": (82, 94), "scale": [0, 2, 3, 5, 7, 9, 10], "chords": [[0, 2, 4], [3, 5, 0], [5, 0, 2], [4, 1, 2]], "lead": "marimba", "pad": "rhodes", "perc": "rim"},
    "acoustic_folk": {"bpm": (92, 104), "scale": [0, 2, 4, 5, 7, 9, 10], "chords": [[0, 2, 4], [3, 5, 0], [5, 0, 2], [4, 6, 1]], "lead": "pluck", "pad": "pad", "perc": "shaker"},
}

_STYLE_NAMES = list(_STYLES.keys())


def generate_background_music(
    duration_sec: float,
    out_wav: Path,
    mood: str = "curiosity",
    sample_rate: int = 24000,
    volume_db: float = -18.0,
    seed_key: str | None = None,
) -> Path:
    """Synthesize a unique, topic-seeded royalty-free soundtrack using NumPy."""
    out_wav.parent.mkdir(parents=True, exist_ok=True)
    n_samples = max(sample_rate, int(duration_sec * sample_rate))
    signal = np.zeros(n_samples, dtype=np.float32)

    key_str = seed_key or mood or "default"
    seed = int.from_bytes(hashlib.sha256(key_str.encode("utf-8")).digest()[:4], "little")
    rng = np.random.default_rng(seed)

    # Pick style: honor mood when no seed_key, or blend seed_key so every video sounds distinct
    if seed_key:
        style_name = _STYLE_NAMES[seed % len(_STYLE_NAMES)]
    else:
        style_name = mood if mood in _STYLES else "curiosity"
    st = _STYLES[style_name]

    bpm = float(rng.integers(st["bpm"][0], st["bpm"][1] + 1))
    beat_sec = 60.0 / bpm
    step_sec = beat_sec / 2.0  # eighth-note grid
    root_midi = int(rng.integers(55, 67))  # G3..F#4
    scale = st["scale"]
    chords = st["chords"]
    motif = [int(rng.integers(0, len(scale))) for _ in range(8)]

    def _deg_freq(deg: int, oct_shift: int = 0) -> float:
        octv, idx = divmod(deg, len(scale))
        return _midi_hz(root_midi + scale[idx] + 12 * (octv + oct_shift))

    # Render bar-by-bar with sectional energy arc (intro -> core -> lift -> resolve)
    cur = 0.0
    step_idx = 0
    while cur < duration_sec:
        pct = cur / max(1.0, duration_sec)
        bar = (step_idx // 8) % len(chords)
        chord = chords[bar]
        sub = step_idx % 8

        # Pad chord on beat 0 of each bar
        if sub == 0:
            for d_idx in chord:
                _add_tone(signal, cur, _deg_freq(d_idx, 0), beat_sec * 3.8, sample_rate, st["pad"], 0.14)

        # Bass on beat 0 & 4 (active in core + lift)
        if 0.10 <= pct <= 0.92 and sub in (0, 4):
            bass_deg = chord[0] if sub == 0 else chord[1 % len(chord)]
            _add_tone(signal, cur, _deg_freq(bass_deg, -1), beat_sec * 1.6, sample_rate, "sub", 0.24)

        # Lead motif (lifts an octave during 70%-90% reveal)
        if pct <= 0.94 and (sub % 2 == 0 or rng.random() > 0.35):
            oct_up = 1 if (0.70 <= pct <= 0.90 and sub % 2 == 0) else 0
            deg = chord[sub % len(chord)] if sub % 2 == 0 else motif[sub]
            vel = 0.16 + 0.05 * float(rng.random())
            _add_tone(signal, cur, _deg_freq(deg, oct_up), step_sec * 1.4, sample_rate, st["lead"], vel)

        # Micro-percussion groove
        if 0.12 <= pct <= 0.88 and st["perc"] != "none":
            if st["perc"] == "kick_hat":
                if sub in (0, 4):
                    _add_perc(signal, cur, sample_rate, "kick", rng, 0.22)
                elif sub % 2 == 1:
                    _add_perc(signal, cur, sample_rate, "shaker", rng, 0.08)
            elif st["perc"] == "kick" and sub == 0:
                _add_perc(signal, cur, sample_rate, "kick", rng, 0.22)
            elif st["perc"] == "rim" and sub in (2, 6):
                _add_perc(signal, cur, sample_rate, "rim", rng, 0.11)
            elif st["perc"] == "shaker" and sub % 2 == 1:
                _add_perc(signal, cur, sample_rate, "shaker", rng, 0.09)

        cur += step_sec
        step_idx += 1

    # Subtle tap-delay warmth
    delay_s = int(0.18 * sample_rate)
    if delay_s < n_samples:
        signal[delay_s:] += 0.16 * signal[:-delay_s]

    peak = float(np.max(np.abs(signal))) or 1.0
    signal = (signal / peak) * (10.0 ** (volume_db / 20.0))

    fade_len = min(n_samples // 4, int(sample_rate * 0.7))
    if fade_len > 0:
        signal[:fade_len] *= np.linspace(0.0, 1.0, fade_len, dtype=np.float32)
        signal[-fade_len:] *= np.linspace(1.0, 0.0, fade_len, dtype=np.float32)

    sf.write(str(out_wav), signal.astype(np.float32), sample_rate)
    return out_wav
