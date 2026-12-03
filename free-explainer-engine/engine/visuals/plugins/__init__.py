"""Free local animation plugin registry for HyperFrames scenes.

Any module in this package can register scene generators with:
    @register_animation("name", triggers=[r"keyword1", r"keyword2"])

Every generator has signature `(p: str, d: float, a: tuple[int, int, int], scene) -> tuple[str, str, str]`
returning `(markup, css, js)` for the 1080x1920 GSAP/SVG canvas.
"""
from typing import Callable

PLUGIN_SCENES: dict[str, Callable] = {}
PLUGIN_RULES: list[tuple[str, str]] = []


def register_animation(name: str, triggers: list[str] | None = None):
    """Decorator to register an animation plugin and optional director regex triggers."""
    def _wrap(fn: Callable):
        PLUGIN_SCENES[name] = fn
        for pat in (triggers or []):
            PLUGIN_RULES.append((pat, name))
        return fn
    return _wrap


def load_all_plugins() -> dict[str, Callable]:
    from engine.visuals.plugins import (  # noqa: F401
        cars_mechanics,
        physics_motion,
        custom_topics,
        dynamic_composer,
        science_tech,
        space_cosmos,
    )
    return PLUGIN_SCENES
