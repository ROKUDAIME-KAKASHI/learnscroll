---
name: local-voice
description: Synthesizes natural, scene-level English narration locally using Kokoro-82M with CPU support, pause management, speed control, audio normalization, and local caching.
---

# Local Voice (Kokoro-82M)

## Purpose
Generate high-quality, natural-sounding narration audio for every scene in `script.json` 100% locally using **Kokoro-82M** (zero cloud TTS, zero paid APIs).

## Inputs
- `projects/<topic_slug>/script.json`
- Local model weights in `models/tts/` (Kokoro-82M ONNX/PyTorch weights + voice packs).
- Voice config from `config.json` (`voice_id`, `default_speed`, `sample_rate`: 24000 or 48000 Hz).

## Outputs
- Scene WAVs: `projects/<topic_slug>/audio/voice/<scene_id>.wav`
- Combined narration track: `projects/<topic_slug>/audio/narration_full.wav`
- Timing manifest: `projects/<topic_slug>/audio/audio_manifest.json` containing per-scene `start_sec`, `end_sec`, `speech_duration_sec`, `pause_after_sec`, `total_duration_sec`, `sample_rate`, and `cache_hash`.

## Operational Rules
1. **Strictly Local**: Use `kokoro` / `kokoro-onnx` locally with eSpeak NG phonemizer if required. **Never** fall back to ElevenLabs, OpenAI TTS, Google Cloud TTS, or Edge/Azure cloud TTS.
2. **CPU-First Reliability**: Run Kokoro-82M on CPU by default (`device="cpu"` or `CPUExecutionProvider`) so all 4 GB VRAM remains free for rendering and execution never fails on GPU driver quirks.
3. **Scene-Level Generation & Caching**: Hash `(narration_text, voice_id, speaking_rate)` to cache WAVs locally; skip re-synthesis if cached file exists and matches hash.
4. **Pronunciation & Pacing**:
   - Normalize acronyms/numbers before synthesis if needed.
   - Apply scene `speaking_rate` (default `1.0`).
   - Append exact silence (`pause_after_sec`) after each scene's speech segment.
5. **Voice Consistency & Normalization**: Use one consistent `voice_id` across the entire video. Peak/LUFS-normalize each clip (e.g., `-16 LUFS` target or `-1.5 dBTP` peak) so volume is uniform across scenes.
6. **Disk Space Check**: Before downloading Kokoro-82M weights (if missing), verify sufficient free disk space in `models/tts/`.

## Execution Pattern
Run via `engine/voice/kokoro_tts.py` (or project CLI):
```powershell
python -m engine.voice.kokoro_tts --script projects/<topic_slug>/script.json --out projects/<topic_slug>/audio
```

## Quality Checks
- [ ] Every scene in `script.json` has a valid non-empty WAV file and entry in `audio_manifest.json`.
- [ ] Audio sample rate is `24000` Hz or `48000` Hz, mono/stereo consistent, no clipping (`peak <= -1.0 dBFS`).
- [ ] No cloud network requests made during synthesis.
- [ ] Measured durations in `audio_manifest.json` are passed to `visual-director` / `subtitle-generator` / `video-renderer`.
