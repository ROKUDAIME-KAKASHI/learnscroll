import hashlib
import os
import subprocess
import wave
from dataclasses import dataclass
from pathlib import Path
import numpy as np
import soundfile as sf

from engine.voice.delivery import DELIVERY_VERSION, spoken_sentences, stage_delivery, trim_silence


@dataclass
class VoiceSegment:
    scene_id: int
    text: str
    wav_path: Path
    duration_sec: float
    sample_rate: int
    engine_used: str


_KOKORO_PIPELINES: dict[str, object] = {}


def _get_kokoro_pipeline(lang_code: str, cache_dir: Path):
    """One pipeline per accent: 'a' = American English, 'b' = British English."""
    if lang_code not in _KOKORO_PIPELINES:
        os.environ.setdefault("HF_HOME", str(cache_dir.resolve()))
        from kokoro import KPipeline  # type: ignore
        _KOKORO_PIPELINES[lang_code] = KPipeline(lang_code=lang_code)
    return _KOKORO_PIPELINES[lang_code]


def voice_lang(voice: str, default: str = "a") -> str:
    """Kokoro voice ids start with their accent: af_/am_ American, bf_/bm_ British."""
    return voice[0] if voice[:1] in ("a", "b") and voice[1:2] in ("f", "m") else default


def _normalize_audio(audio: np.ndarray, target_rms: float = 0.12) -> np.ndarray:
    rms = float(np.sqrt(np.mean(np.square(audio)))) if len(audio) > 0 else 0.0
    if rms > 1e-6:
        audio = audio * (target_rms / rms)
    return np.clip(audio, -0.98, 0.98).astype(np.float32)


def _sapi_fallback_wav(text: str, out_wav: Path, target_sr: int = 24000) -> float:
    clean = (
        text.replace("\u2019", "'")
        .replace("\u2018", "'")
        .replace("\u201c", " ")
        .replace("\u201d", " ")
        .replace("\u2014", ", ")
    )
    raw_wav = out_wav.with_suffix(".sapi.wav")
    env = os.environ.copy()
    env["FREE_ENG_TTS_TEXT"] = clean
    env["FREE_ENG_TTS_WAV"] = str(raw_wav)
    ps = (
        "Add-Type -AssemblyName System.Speech; "
        "$s = New-Object System.Speech.Synthesis.SpeechSynthesizer; "
        "$s.Rate = 1; "
        "$s.SetOutputToWaveFile($env:FREE_ENG_TTS_WAV); "
        "$s.Speak($env:FREE_ENG_TTS_TEXT); "
        "$s.Dispose()"
    )
    subprocess.run(["powershell", "-NoProfile", "-Command", ps], check=True, env=env)
    data, sr = sf.read(str(raw_wav), dtype="float32")
    if data.ndim > 1:
        data = data.mean(axis=1)
    if sr != target_sr and len(data) > 0:
        x_old = np.linspace(0, 1, len(data))
        x_new = np.linspace(0, 1, int(len(data) * target_sr / sr))
        data = np.interp(x_new, x_old, data).astype(np.float32)
    data = _normalize_audio(data)
    sf.write(str(out_wav), data, target_sr)
    if raw_wav.exists():
        raw_wav.unlink()
    return len(data) / float(target_sr)


def synthesize_scene_voice(
    scene_id: int,
    text: str,
    cache_dir: Path,
    voice: str = "af_heart",
    lang_code: str = "a",
    speed: float = 1.0,
    pause_sec: float = 0.25,
    sample_rate: int = 24000,
    prefer_kokoro: bool = True,
    model_dir: Path | None = None,
    stage: str = "",
    energetic: bool = True,
    persona=None,
) -> VoiceSegment:
    """Synthesize a single scene's narration locally with caching.

    With `energetic` (default) the line is delivered per story stage: punchier pace on the hook,
    tight sentence rhythm with held beats, and a breath before the reveal (engine/voice/delivery.py).
    """
    cache_dir.mkdir(parents=True, exist_ok=True)
    style = f"{DELIVERY_VERSION}|{stage_delivery(stage)}" if energetic else "flat"
    if persona is not None:
        voice = persona.voice
        style += "|" + persona.key()
    p_speed, p_gap, p_lead = (persona.speed, persona.gap, persona.lead) if persona is not None else (1.0, 1.0, 1.0)
    digest = hashlib.sha256(f"{voice}|{speed}|{pause_sec}|{style}|{text}".encode("utf-8")).hexdigest()[:16]
    wav_path = cache_dir / f"scene_{scene_id}_{digest}.wav"

    if wav_path.exists() and wav_path.stat().st_size > 1000:
        with wave.open(str(wav_path), "rb") as wf:
            dur = wf.getnframes() / float(wf.getframerate())
        return VoiceSegment(scene_id, text, wav_path, dur, sample_rate, "cached")

    engine_used = "kokoro-82m"
    if prefer_kokoro:
        try:
            pipe = _get_kokoro_pipeline(voice_lang(voice, lang_code), model_dir or cache_dir)
            chunks = []
            if energetic:
                lead = stage_delivery(stage).lead_in * p_lead
                if lead > 0:
                    chunks.append(np.zeros(int(sample_rate * lead), dtype=np.float32))
                for sent, mult, gap in spoken_sentences(text, stage):
                    parts = [np.asarray(a, dtype=np.float32) for _, _, a in pipe(sent, voice=voice, speed=speed * mult * p_speed)]
                    if parts:
                        chunks.append(trim_silence(np.concatenate(parts), sample_rate))
                    if gap > 0:
                        chunks.append(np.zeros(int(sample_rate * gap * p_gap), dtype=np.float32))
            else:
                for _, _, audio in pipe(text, voice=voice, speed=speed * p_speed):
                    chunks.append(np.asarray(audio, dtype=np.float32))
            if not any(len(c) for c in chunks):
                raise RuntimeError("Kokoro returned empty audio.")
            audio_arr = np.concatenate(chunks)
            audio_arr = _normalize_audio(audio_arr)
            if pause_sec > 0:
                pad = np.zeros(int(sample_rate * pause_sec), dtype=np.float32)
                audio_arr = np.concatenate([audio_arr, pad])
            sf.write(str(wav_path), audio_arr, sample_rate)
            dur = len(audio_arr) / float(sample_rate)
            return VoiceSegment(scene_id, text, wav_path, dur, sample_rate, engine_used)
        except Exception:
            engine_used = "sapi-local-fallback"
    else:
        engine_used = "sapi-local-fallback"

    dur = _sapi_fallback_wav(text, wav_path, target_sr=sample_rate)
    if pause_sec > 0:
        data, sr = sf.read(str(wav_path), dtype="float32")
        pad = np.zeros(int(sr * pause_sec), dtype="float32")
        data = np.concatenate([data, pad])
        sf.write(str(wav_path), data, sr)
        dur = len(data) / float(sr)
    return VoiceSegment(scene_id, text, wav_path, dur, sample_rate, engine_used)
