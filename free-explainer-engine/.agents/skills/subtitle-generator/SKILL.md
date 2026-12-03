---
name: subtitle-generator
description: Generates synchronized SRT and ASS/styled captions from narration audio and script timing with mobile-safe 9:16 placement and optional word-level highlighting.
---

# Subtitle Generator

## Purpose
Produce accurate, mobile-readable, scene-synchronized captions (`.srt` and optional `.ass` with active word highlighting) for 1080x1920 vertical video.

## Inputs
- `projects/<topic_slug>/script.json`
- `projects/<topic_slug>/audio/audio_manifest.json`
- `projects/<topic_slug>/audio/narration_full.wav` (only if word-level forced alignment via local `faster-whisper` / `whisper` is requested)

## Outputs
- `projects/<topic_slug>/subtitles/captions.srt`
- `projects/<topic_slug>/subtitles/captions.ass` (styled for `1080x1920` with bold readable font, dark outline/box, and optional `\kf`/`\k` word highlighting)
- `projects/<topic_slug>/subtitles/word_timings.json`

## Operational Rules
1. **No Unnecessary Transcription Pass**: Per `engine.md`, do NOT run a separate Whisper transcription pass when exact scene/segment timing is already available from `audio_manifest.json` + `script.json`. Only invoke local `faster-whisper` (CPU `int8` or small/base model) when exact word-level timestamps are needed and not provided by the TTS engine.
2. **Accurate Narration Text**: Caption text must match `script.json` verbatim (do not let ASR hallucinate/misspell technical terms—align ASR timings back onto the known `script.json` words if ASR is used).
3. **Mobile-Safe Placement (1080x1920)**:
   - Place captions in the lower-middle safe zone: `MarginV = 340`–`420` (well above TikTok/Reels/Shorts bottom UI bars, and clear of central diagrams).
   - Max `2` lines per cue, max `~28–32` characters per line.
4. **Readable Typography**:
   - Use a bundled local sans-serif font from `assets/fonts/` (e.g., Inter, Montserrat, Roboto Bold).
   - Font size `~62–72` in 1080x1920 ASS PlayRes, thick dark outline (`Outline=4`) + subtle drop shadow (`Shadow=2`) for legibility over any background.
5. **Zero Paid APIs**: Never call cloud transcription APIs.

## Execution Pattern
```powershell
python -m engine.subtitles.generator --script projects/<topic_slug>/script.json --manifest projects/<topic_slug>/audio/audio_manifest.json --out projects/<topic_slug>/subtitles
```

## Quality Checks
- [ ] `captions.srt` and `captions.ass` exist, are non-empty UTF-8, and have monotonically increasing timestamps.
- [ ] All cues fall within `[0, total_duration_sec]` and match scene boundaries in `audio_manifest.json`.
- [ ] No single line exceeds 36 characters or 2 lines per cue.
- [ ] Captions sit inside the mobile-safe zone (`y` between `1350` and `1600` on 1080x1920).
