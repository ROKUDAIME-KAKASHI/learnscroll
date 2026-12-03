"""Audit: which animation does every scene of every script episode get?

    .venv\\Scripts\\python.exe scripts\\audit_script_visuals.py            # writes docs/script_visual_audit.md

Fails (exit 1) if any scene has no direction, or would fall back to a text-only visual.
"""
import collections
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from engine.scripting.director import build_project_from_episode, parse_script_md  # noqa: E402

PACKS = sorted((ROOT.parent / "web" / "scripts" / "output").glob("*_scripts.md"))
TEXT_ONLY = {"kinetic_text", "particles", "typography_kinetic"}


def main() -> int:
    lines = ["# Script visual audit", "", "Every scene of every episode, the visual direction from the script, and the animation it gets.", ""]
    counts: collections.Counter = collections.Counter()
    problems = []
    total = 0
    for pack in PACKS:
        eps = parse_script_md(pack)
        lines += [f"## {pack.name} ({len(eps)} episodes)", ""]
        for cid, ep in eps.items():
            proj = build_project_from_episode(ep)
            lines += [f"### {cid}: {ep.title}", "", "| # | time | visual direction | animation |", "|---|---|---|---|"]
            if len(ep.scenes) != 7:
                problems.append(f"{cid}: {len(ep.scenes)} scenes parsed (expected 7)")
            for sc, raw in zip(ep.scenes, proj["scenes"]):
                total += 1
                vt = raw["visual_type"]
                var = raw["params"].get("variant")
                counts[vt] += 1
                if not sc.direction:
                    problems.append(f"{cid} scene {raw['id']}: no visual direction parsed")
                if vt in TEXT_ONLY:
                    problems.append(f"{cid} scene {raw['id']}: text-only visual {vt}")
                d = sc.direction.replace("|", "/")
                lines.append(f"| {raw['id']} | {int(sc.start)}-{int(sc.end)}s | {d} | **{vt}**{' (' + var + ')' if var else ''} |")
            lines.append("")
    head = ["## Summary", "", f"- Scenes audited: **{total}**", f"- Text-only scenes: **{sum(1 for p in problems if 'text-only' in p)}**",
            f"- Problems: **{len(problems)}**", "", "| animation | scenes |", "|---|---|"]
    head += [f"| {k} | {v} |" for k, v in counts.most_common()]
    if problems:
        head += ["", "### Problems", ""] + [f"- {p}" for p in problems]
    out = ROOT / "docs" / "script_visual_audit.md"
    out.parent.mkdir(exist_ok=True)
    out.write_text("\n".join(lines[:4] + head + [""] + lines[4:]), encoding="utf-8")
    print(f"{total} scenes, {len(problems)} problems -> {out}")
    for k, v in counts.most_common():
        print(f"  {k:16} {v}")
    for p in problems[:20]:
        print("  !", p)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
