---
name: music-composer
description: Composes original, royalty-free instrumental background music locally using NumPy procedural synthesis, MIDI/PrettyMIDI, and FluidSynth with scene-level mood transitions and narration ducking.
---

# Music Composer

## Purpose
Generate original, copyright-free instrumental background music locally that matches the video's emotional arc and stays cleanly underneath the narration.

## Inputs
- `projects/<topic_slug>/script.json` (stages & tone)
- `projects/<topic_slug>/audio/audio_manifest.json` (exact scene start/end times and total duration)
- Mood preset: `cinematic_ambient`, `documentary`, `scientific`, `technology`, `suspense`, or `educational`.
- Optional local SoundFont in `assets/soundfonts/*.sf2` (properly licensed, e.g., CC0/MIT/GPL).

## Outputs
- Raw music track: `projects/<topic_slug>/audio/music_raw.wav` (`48000` Hz or `24000` Hz matching narration)
- Ducked music track: `projects/<topic_slug>/audio/music_ducked.wav` (automated volume envelope synced to narration).

## Operational Rules
1. **Zero Copyrighted Material / Zero Paid APIs**: Never use copyrighted melodies, commercial loops, or paid music APIs (Suno, Udio, etc.). All notes, chords, and textures are generated procedurally in Python.
2. **Local Synthesis Stack**:
   - Generate harmonic progressions, arpeggios, pads, and subtle pulse via **NumPy** procedural synthesis and/or **PrettyMIDI** -> **FluidSynth** using a local `.sf2` SoundFont.
   - Provide a pure-NumPy fallback if FluidSynth/SoundFont is unavailable so offline generation never fails.
3. **Scene-Level Mood Changes**:
   - `HOOK` / `CURIOSITY_GAP`: subtle tension/pulse.
   - `CORE_EXPLANATION`: steady, unobtrusive rhythmic bed.
   - `BIG_REVEAL`: harmonic lift (brighter chord voicing / gentle swell).
   - `MEMORABLE_CLOSING`: warm resolution and smooth 1.5s fade-out.
4. **Narration Intelligibility (Mandatory Ducking)**:
   - Keep music `-18 dB` to `-24 dB` below narration during active speech.
   - Smoothly swell music slightly (`+3 dB` to `+4 dB`) during inter-scene pauses, then duck smoothly (`attack ~150ms`, `release ~400ms`) before the next spoken word.

## Execution Pattern
```powershell
python -m engine.music.composer --manifest projects/<topic_slug>/audio/audio_manifest.json --mood scientific --out projects/<topic_slug>/audio
```

## Quality Checks
- [ ] `music_ducked.wav` matches total duration of `narration_full.wav` within `±0.05s`.
- [ ] Sample rate matches narration (`24000` or `48000` Hz) with zero clipping.
- [ ] Music level stays well below narration during speech segments (verified by RMS comparison).
- [ ] Clean fade-in (0.3s) and fade-out (1.5s) with no clicks or pops.
