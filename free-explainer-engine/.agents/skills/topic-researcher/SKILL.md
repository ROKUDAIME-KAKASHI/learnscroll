---
name: topic-researcher
description: Researches a user-supplied topic locally, defines a single learning objective, decomposes concepts, separates verified facts from uncertain claims, and produces a structured research brief for downstream scriptwriting.
---

# Topic Researcher

## Purpose
Transform a raw topic prompt into a fact-checked, structured `research_brief.json` (and optional `research_brief.md`) for a 9:16 educational explainer video without using paid APIs.

## Inputs
- `topic`: String describing the subject (e.g., "Why the sky is blue", "How CRISPR works").
- `target_audience`: Optional reading/comprehension level (default: general curious adult).
- `target_duration_sec`: Optional target video length in seconds (default: 45–60s).
- `project_dir`: `projects/<topic_slug>/`.

## Outputs
- `projects/<topic_slug>/research_brief.json` containing:
  - `topic`, `learning_objective` (strictly one clear objective per video)
  - `core_concepts`: ordered list of 3–5 logical concepts
  - `verified_facts`: list of concrete facts with source/basis notes
  - `uncertain_or_unverified`: list of claims requiring verification
  - `common_misconceptions`: list of `{misconception, correction}`
  - `everyday_analogies`: list of concrete, relatable analogies
  - `visual_opportunities`: suggested diagrams, timelines, or 3D/2D metaphors

## Operational Rules
1. **Zero Paid APIs & Offline Readiness**: Never call OpenAI, Anthropic, Perplexity, or any paid search/LLM API. Operate from local knowledge, local documents, or user-provided sources.
2. **Never Fabricate**: Never invent statistics, dates, percentages, quotes, or research citations. If an exact number is unknown, state the qualitative relationship or mark it under `uncertain_or_unverified`.
3. **Offline Verification Flagging**: When operating offline without external verification, explicitly tag any empirical claim that needs user/source confirmation in `uncertain_or_unverified` with `"needs_verification": true`.
4. **Single Learning Objective**: Narrow broad topics down to one sharp takeaway suitable for a ~45–75 second vertical video.
5. **Logical Decomposition**: Order `core_concepts` as a causal chain (Setup -> Mechanism -> Consequence/Application).

## Execution Steps
1. Parse `topic` and `project_dir`; create `projects/<topic_slug>/` if missing.
2. Define one concise `learning_objective` (1 sentence).
3. Break the topic into 3–5 sequential `core_concepts`.
4. List `common_misconceptions` and pair each with a clear `correction`.
5. Brainstorm 2–3 `everyday_analogies` grounded in physical, daily experiences.
6. Separate `verified_facts` from `uncertain_or_unverified` claims.
7. Write `projects/<topic_slug>/research_brief.json`.

## Quality Checks
- [ ] Exactly one `learning_objective` is defined.
- [ ] No fabricated statistics, studies, or citations appear in `verified_facts`.
- [ ] All unverified empirical claims are isolated in `uncertain_or_unverified`.
- [ ] At least 2 concrete analogies and 1 misconception are included.
- [ ] JSON is valid UTF-8 and parseable by `engine/scripting/`.
