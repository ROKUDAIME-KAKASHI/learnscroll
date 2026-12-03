---
name: hook-generator
description: Generates at least five distinct opening hooks (curiosity, contradiction, mystery, relatable scenario, surprising fact) from a research brief and selects the strongest 3-second opener.
---

# Hook Generator

## Purpose
Produce high-retention opening hooks (first 3 seconds of the video) from `research_brief.json` without fabricating facts or using paid APIs.

## Inputs
- `projects/<topic_slug>/research_brief.json`

## Outputs
- `projects/<topic_slug>/hooks.json` containing:
  - `candidates`: at least 5 objects, one for each required category:
    1. `curiosity`
    2. `contradiction`
    3. `mystery`
    4. `relatable_scenario`
    5. `surprising_fact`
  - Each candidate includes: `category`, `text` (max ~10–12 words, <= 3.5s spoken), `visual_cue`, `retention_rationale`.
  - `selected_hook`: `{category, text, selection_reason}`

## Operational Rules
1. **Never Fabricate Surprising Facts**: Every `surprising_fact` or `contradiction` hook must be strictly grounded in `verified_facts` or `common_misconceptions` from `research_brief.json`. If no verified surprising statistic exists, frame a verified counter-intuitive mechanism instead.
2. **3-Second Constraint**: A viewer must hear the full hook within 3 seconds at ~150 WPM (roughly 7–11 words).
3. **Zero Generic Openers**: Ban "Did you know...", "Welcome back", "Today we're talking about...", or "Have you ever wondered...".
4. **Immediate Pattern Interrupt**: Lead with the tension, paradox, or vivid image in the very first 4 words.
5. **Local-Only**: Generate and score locally with zero external API calls.

## Selection Criteria
Score each candidate (1–5) on:
- **Clarity**: Understood instantly with zero jargon.
- **Curiosity Gap**: Forces the viewer to stay for the next sentence.
- **Visualizability**: Pairs cleanly with a striking first-frame visual.
Select the highest-scoring candidate and document why it outperforms the others in `selection_reason`.

## Quality Checks
- [ ] At least 5 hook candidates exist, covering all 5 required categories.
- [ ] Selected hook is <= 12 words and speaks cleanly in <= 3.5 seconds.
- [ ] No fabricated numbers, studies, or unverified claims.
- [ ] `hooks.json` is valid JSON and includes `selected_hook.selection_reason`.
