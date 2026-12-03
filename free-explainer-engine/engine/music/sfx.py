"""Procedural sound design for explainer reels (100% synthesized, no samples, no licences).

Placed on the real scene boundaries (from the voice durations), following the story beats:
  hook start      -> sub "boom" impact (attention grab in the first frame)
  every scene cut -> airy whoosh that peaks on the cut
  into the reveal -> rising tension riser, then a hit exactly when the twist lands
  closing         -> soft two-note chime
Deterministic for a given seed, so re-renders sound identical.
"""
from __future__ import annotations

import hashlib
from pathlib import Path

import numpy as np
import soundfile as sf


def _env(n: int, attack: float, sr: int) -> np.ndarray:
    a = min(n, max(1, int(attack * sr)))
    e = np.ones(n, dtype=np.float32)
    e[:a] = np.linspace(0, 1, a)
    return e


def _sweep_noise(rng: np.random.Generator, n: int, f0: float, f1: float, sr: int) -> np.ndarray:
    """White noise through a one-pole low-pass whose cutoff sweeps f0 -> f1 (a 'whoosh' colour)."""
    noise = rng.standard_normal(n).astype(np.float32)
    cut = np.geomspace(max(f0, 40), max(f1, 40), n)
    alpha = 1 - np.exp(-2 * np.pi * cut / sr)
    out = np.empty(n, dtype=np.float32)
    y = 0.0
    for i in range(n):
        y += alpha[i] * (noise[i] - y)
        out[i] = y
    return out - np.convolve(out, np.ones(64) / 64, mode="same")  # strip rumble


def whoosh(rng, sr: int, dur: float = 0.5) -> np.ndarray:
    n = int(dur * sr)
    half = n // 2
    x = np.concatenate([_sweep_noise(rng, half, 400, 6000, sr), _sweep_noise(rng, n - half, 6000, 500, sr)])
    t = np.linspace(0, 1, n)
    env = np.sin(np.pi * t) ** 2.2                      # swell in, peak in the middle, fade out
    return _norm(x * env, 0.5)


def boom(rng, sr: int, dur: float = 0.9) -> np.ndarray:
    n = int(dur * sr)
    t = np.arange(n) / sr
    f = 70 * np.exp(-t * 3) + 38                          # pitch drops: the "drop" in a trailer hit
    sub = np.sin(2 * np.pi * np.cumsum(f) / sr) * np.exp(-t * 4.5)
    click = rng.standard_normal(n) * np.exp(-t * 60) * 0.35
    return _norm((sub + click) * _env(n, 0.004, sr), 0.9)


def riser(rng, sr: int, dur: float = 1.2) -> np.ndarray:
    n = int(dur * sr)
    t = np.arange(n) / sr
    f = 220 * (2 ** (t / dur * 1.6))                      # climbs ~1.6 octaves
    tone = 0.35 * np.sin(2 * np.pi * np.cumsum(f) / sr)
    air = _sweep_noise(rng, n, 300, 7000, sr)
    env = (t / dur) ** 2.4
    return _norm((tone + _norm(air, 0.6)) * env, 0.45)


def hit(rng, sr: int) -> np.ndarray:
    n = int(0.6 * sr)
    t = np.arange(n) / sr
    body = np.sin(2 * np.pi * 95 * t) * np.exp(-t * 9)
    snap = _sweep_noise(rng, n, 5000, 900, sr) * np.exp(-t * 25)
    return _norm(body + 0.8 * _norm(snap, 1.0), 0.75)


def chime(sr: int) -> np.ndarray:
    n = int(1.4 * sr)
    t = np.arange(n) / sr
    x = np.zeros(n, dtype=np.float32)
    for k, (f, t0) in enumerate(((880.0, 0.0), (1318.5, 0.12))):
        tt = np.clip(t - t0, 0, None)
        on = (t >= t0).astype(np.float32)
        x += on * (np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(4 * np.pi * f * tt)) * np.exp(-tt * 3.2) * (0.8 if k else 1.0)
    return _norm(x * _env(n, 0.003, sr), 0.35)


def _norm(x: np.ndarray, peak: float) -> np.ndarray:
    m = float(np.max(np.abs(x))) if len(x) else 0.0
    return (x * (peak / m)).astype(np.float32) if m > 1e-9 else x.astype(np.float32)


def _place(track: np.ndarray, clip: np.ndarray, start_sec: float, sr: int, gain: float = 1.0) -> None:
    s = int(round(start_sec * sr))
    if s < 0:
        clip, s = clip[-s:], 0
    e = min(len(track), s + len(clip))
    if e > s:
        track[s:e] += clip[: e - s] * gain


def build_sfx_track(stages: list[str], durations: list[float], out_wav: Path, sample_rate: int = 44100,
                    seed_key: str = "", volume: float = 0.5) -> Path:
    """Write the SFX layer as a wav exactly as long as the narration."""
    sr = sample_rate
    seed = int.from_bytes(hashlib.sha256(seed_key.encode("utf-8")).digest()[:4], "little")  # stable across runs
    rng = np.random.default_rng(seed)
    total = sum(durations)
    track = np.zeros(int(total * sr) + sr, dtype=np.float32)
    starts = np.concatenate([[0.0], np.cumsum(durations)[:-1]])

    _place(track, boom(rng, sr), 0.02, sr, 0.9)
    for i, (stage, t0) in enumerate(zip(stages, starts)):
        if i == 0:
            continue
        st = (stage or "").upper()
        if "REVEAL" in st or "TWIST" in st:
            r = riser(rng, sr, 1.2)
            _place(track, r, t0 - len(r) / sr, sr, 0.8)
            _place(track, hit(rng, sr), t0, sr, 0.9)
        else:
            w = whoosh(rng, sr, 0.5)
            _place(track, w, t0 - len(w) / sr / 2, sr, 0.7)
        if i == len(stages) - 1:
            _place(track, chime(sr), t0 + 0.15, sr, 0.8)

    track = track[: int(total * sr)] * volume
    out_wav.parent.mkdir(parents=True, exist_ok=True)
    sf.write(str(out_wav), np.clip(track, -0.99, 0.99), sr)
    return out_wav
