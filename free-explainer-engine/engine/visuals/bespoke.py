"""Bespoke per-episode animations: `episodes/<clip-id>.py` with `scene_1(p, d, a, sc)` ... `scene_7`.

A scene that has a bespoke function is rendered with it instead of the shared animation library.
New episodes must be fully bespoke (only a closing next-episode card may use the shared end card);
episodes listed in `episodes/LEGACY.txt` predate this rule and may still fall back to the library.
"""
from __future__ import annotations

import importlib.util
import re
from functools import lru_cache
from pathlib import Path
from typing import Callable

from engine.config_loader import ROOT_DIR

EPISODES_DIR = ROOT_DIR / "episodes"
PREFIX = "bespoke:"


def episode_file(clip_id: str) -> Path:
    return EPISODES_DIR / f"{clip_id}.py"


@lru_cache(maxsize=None)
def _load(clip_id: str, mtime: float) -> dict[int, Callable]:
    path = episode_file(clip_id)
    spec = importlib.util.spec_from_file_location(f"episode_{re.sub(r'[^a-z0-9]', '_', clip_id)}", path)
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    out = {}
    for name in dir(mod):
        m = re.fullmatch(r"scene_(\d+)", name)
        if m and callable(getattr(mod, name)):
            out[int(m.group(1))] = getattr(mod, name)
    return out


def scene_functions(clip_id: str) -> dict[int, Callable]:
    path = episode_file(clip_id)
    if not clip_id or not path.exists():
        return {}
    return _load(clip_id, path.stat().st_mtime)


def vtype_for(clip_id: str, n: int) -> str:
    return f"{PREFIX}{clip_id}:{n}"


def resolve(vtype: str) -> Callable | None:
    """'bespoke:clip-tech-7:3' -> the scene_3 function of episodes/clip-tech-7.py"""
    if not vtype.startswith(PREFIX):
        return None
    clip_id, _, n = vtype[len(PREFIX):].rpartition(":")
    return scene_functions(clip_id).get(int(n))


@lru_cache(maxsize=1)
def legacy_ids() -> frozenset[str]:
    f = EPISODES_DIR / "LEGACY.txt"
    if not f.exists():
        return frozenset()
    return frozenset(l.strip() for l in f.read_text(encoding="utf-8").splitlines() if l.strip() and not l.startswith("#"))


def requires_bespoke(clip_id: str) -> bool:
    return clip_id not in legacy_ids()


def lint_scene(fn: Callable, scene, dur: float = 6.0) -> list[str]:
    """Run one bespoke scene and check it animates, stays deterministic and keeps text short."""
    issues = []
    try:
        markup, _css, js = fn("lint-s9", dur, (52, 211, 153), scene)
    except Exception as e:  # noqa: BLE001 - report any authoring error
        return [f"raises {type(e).__name__}: {e}"]
    if not markup or "<svg" not in markup and "<div" not in markup:
        issues.append("returns no SVG/HTML markup")
    if js.count("tl.") < 3:
        issues.append("barely animated (fewer than 3 timeline tweens)")
    if re.search(r"Math\.random|Date\.now|new Date", js):
        issues.append("not deterministic (Math.random / Date)")
    for t in re.findall(r"<text[^>]*>([^<]*)</text>", markup):
        if len(t.split()) > 4:
            issues.append(f"on-screen text '{t[:40]}' is longer than 4 words")
    return issues
