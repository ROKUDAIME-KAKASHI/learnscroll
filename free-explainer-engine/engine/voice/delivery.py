"""Energetic narration delivery for Kokoro.

Kokoro has no emotion knob, so energy comes from the three things it does respond to:
  1. pace    - per-stage speed (hooks fast and punchy, the reveal a touch slower so it lands)
  2. rhythm  - each sentence is synthesised on its own, Kokoro's dead air is trimmed, and
               deliberate beats are inserted (a held pause after a question, a breath before the twist)
  3. intonation - a short declarative hook / reveal line is voiced with "!" so it rises instead of
               trailing off. Only the *spoken* text changes; captions keep the script's wording.

Everything here is deterministic, so the TTS cache stays valid between runs.
"""
from __future__ import annotations

import re
from dataclasses import dataclass

import numpy as np

DELIVERY_VERSION = "energetic-v1"  # part of the TTS cache key; bump when the delivery changes


@dataclass(frozen=True)
class StageDelivery:
    speed: float          # multiplied with config voice.speed
    lead_in: float        # silence before the scene's first word (a beat before a twist)
    exclaim_first: bool   # voice the first short claim with rising energy
    exclaim_last: bool
    tail_slow: float      # speed multiplier for the very last sentence (1.0 = none)


_DEFAULT = StageDelivery(1.06, 0.0, False, False, 1.0)
STAGE_DELIVERY: list[tuple[tuple[str, ...], StageDelivery]] = [
    (("HOOK",), StageDelivery(1.12, 0.0, True, False, 1.0)),
    (("RELATABLE",), StageDelivery(1.08, 0.0, False, False, 1.0)),
    (("CURIOSITY", "TENSION", "QUESTION"), StageDelivery(1.06, 0.0, False, False, 1.0)),
    (("CORE", "EXPLANATION", "MECHANISM"), StageDelivery(1.04, 0.0, False, False, 1.0)),
    (("REVEAL", "TWIST"), StageDelivery(1.02, 0.28, False, True, 1.0)),
    (("APPLICATION", "REAL_WORLD", "EXAMPLE"), StageDelivery(1.08, 0.0, False, False, 1.0)),
    (("CLOSING", "TAKEAWAY", "PAYOFF"), StageDelivery(1.02, 0.0, False, False, 0.95)),
]

# held silence after each sentence, by its closing punctuation
_GAP = {"?": 0.30, "!": 0.20, ".": 0.16, ";": 0.12, ":": 0.12}


def stage_delivery(stage: str) -> StageDelivery:
    s = (stage or "").upper()
    for keys, d in STAGE_DELIVERY:
        if any(k in s for k in keys):
            return d
    return _DEFAULT


def split_sentences(text: str) -> list[str]:
    """Split narration into spoken sentences, keeping their punctuation. Decimals stay intact."""
    text = re.sub(r"\s+", " ", text.strip())
    parts = re.split(r"(?<=[.!?;])\s+(?=[A-Z0-9\"'$])", text)
    return [p.strip() for p in parts if p.strip()]


def _exclaim(sentence: str) -> str:
    """'They never stop falling.' -> 'They never stop falling!' for short declarative claims only."""
    words = sentence.split()
    if sentence.endswith(".") and 3 <= len(words) <= 14 and not re.search(r"\b(e\.g|i\.e|etc)\.$", sentence):
        return sentence[:-1] + "!"
    return sentence


def spoken_sentences(narration: str, stage: str) -> list[tuple[str, float, float]]:
    """[(spoken text, speed multiplier, gap after in seconds)] for one scene."""
    d = stage_delivery(stage)
    sents = split_sentences(narration) or [narration.strip()]
    out = []
    for i, s in enumerate(sents):
        first, last = i == 0, i == len(sents) - 1
        if (first and d.exclaim_first) or (last and d.exclaim_last):
            s = _exclaim(s)
        speed = d.speed * (d.tail_slow if (last and len(sents) > 1) else 1.0)
        gap = 0.0 if last else _GAP.get(s[-1], 0.14)
        out.append((s, speed, gap))
    return out


def trim_silence(audio: np.ndarray, sr: int, threshold: float = 0.012, keep: float = 0.04) -> np.ndarray:
    """Cut Kokoro's leading/trailing dead air (keeps `keep` s so consonants are not clipped)."""
    if len(audio) == 0:
        return audio
    win = max(1, int(sr * 0.01))
    env = np.convolve(np.abs(audio), np.ones(win) / win, mode="same")
    idx = np.where(env > threshold)[0]
    if len(idx) == 0:
        return audio
    pad = int(sr * keep)
    return audio[max(0, idx[0] - pad): min(len(audio), idx[-1] + pad)]
