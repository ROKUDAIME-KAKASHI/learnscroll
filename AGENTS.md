# LearnScroll workspace

- `free-explainer-engine/`: local video engine (Python). Its own notes: `free-explainer-engine/AGENTS.md`.
- `web/`: the LearnScroll app (Next.js 16; read `web/AGENTS.md` before changing it).
- `web/scripts/output/*_scripts.md`: the episode scripts (written to `script.md`).

**Making a new video?** Use the `new-explainer-video` skill (`.agents/skills/new-explainer-video/SKILL.md`):
write the episode in script.md format with a visual direction per scene, build a bespoke animation
for every scene (`free-explainer-engine/episodes/<clip-id>.py`), preview and check it, then render it.
