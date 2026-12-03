---
name: explainer-scriptwriter
description: Writes conversational, scene-level vertical video explainer scripts following the 7-stage storytelling framework from a research brief, optimized for Kokoro-82M local TTS.
---

> **Superseded:** to make or re-render a video, use the `new-explainer-video` skill (script.md-format episode, then `scripts/render_script_episodes.py`). This skill describes an older JSON workflow that the engine no longer runs.

# Explainer Scriptwriter

## Purpose
Convert `research_brief.json` and a selected hook into a scene-by-scene narration script (`script.json`) ready for voice synthesis, visual direction, and captioning.

## Inputs
- `projects/<topic_slug>/research_brief.json`
- `projects/<topic_slug>/hooks.json` (selected winning hook)
- Target pacing: ~140–160 words per minute (roughly 2.4 words/sec) for clear mobile comprehension.

## Outputs
- `projects/<topic_slug>/script.json` with:
  - `title`, `learning_objective`, `total_estimated_duration_sec`
  - `scenes`: ordered list of scene objects:
    - `scene_id` (e.g., `"scene_01"`)
    - `stage`: one of `HOOK`, `RELATABLE_CONNECTION`, `CURIOSITY_GAP`, `CORE_EXPLANATION`, `BIG_REVEAL`, `REAL_WORLD_APPLICATION`, `MEMORABLE_CLOSING`
    - `narration`: clean spoken text (no markdown, no stage directions)
    - `pause_after_sec`: float (e.g., `0.25`–`0.6`)
    - `speaking_rate`: float (default `1.0`, range `0.9`–`1.15`)
    - `emphasis_words`: list of key terms for subtitles/visuals
    - `estimated_duration_sec`: float

## Storytelling Framework (Mandatory Order)
1. **HOOK** (0–3s): Stop the scroll immediately using the selected hook from `hook-generator`.
2. **RELATABLE CONNECTION**: Anchor the hook to something the viewer experiences or already knows.
3. **CURIOSITY GAP**: Pose the core tension/question without giving away the answer yet.
4. **CORE EXPLANATION**: Deliver the mechanism step-by-step using simple words and an analogy from `research_brief.json`.
5. **BIG REVEAL**: Deliver the "aha!" insight that resolves the curiosity gap.
6. **REAL-WORLD APPLICATION**: Show why it matters or where it shows up in daily life/technology.
7. **MEMORABLE CLOSING**: End with a punchy, lasting takeaway (no generic "like and subscribe" filler).

## Operational Rules
- **Zero Paid APIs**: Generate and refine locally; never call external LLM APIs.
- **No Robotic AI Phrasing**: Ban phrases like "In today's fast-paced world", "Have you ever wondered", "Let's dive in", "In conclusion", "Delve into", "Fascinatingly".
- **No Generic Introductions**: Start directly with the hook in the first 3 seconds.
- **Short Spoken Sentences**: Keep sentences under 14 words where possible. Write for the ear, not the eye.
- **TTS-Friendly Text**: Spell out symbols/abbreviations as spoken (e.g., "percent" instead of "%", "three D" or "3D" tested for Kokoro-82M clarity) and avoid nested parentheses.
- **One Learning Objective**: Cut any tangential facts that do not serve the single `learning_objective`.

## Quality Checks
- [ ] All 7 storytelling stages are present in exact order.
- [ ] First scene (`HOOK`) is speakable in <= 3.5 seconds (~8–10 words).
- [ ] Zero banned AI cliché phrases appear in `narration`.
- [ ] Every fact in `narration` traces back to `research_brief.json` `verified_facts`.
- [ ] `script.json` validates against `engine/scripting/` schema.
