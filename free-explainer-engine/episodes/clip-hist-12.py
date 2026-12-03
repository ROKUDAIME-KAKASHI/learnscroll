"""Bespoke animations for clip-hist-12: Why Ancient Roman Roads Lasted 2,000 Years"""
from engine.visuals.kit import BLUE, GREEN, ORANGE, RED, WHITE, YEL, Scene, math  # noqa: F401

HEX_YEL, HEX_RED, HEX_BLUE, HEX_GREEN = "#fbbf24", "#ef4444", "#38bdf8", "#34d399"


def scene_1(p, d, a, sc):
    s = Scene(p, d, a)
    s.counter("yr", 540, 620, 2000, at=0.2, dur=1.4, suffix=" YRS", size=80, color=YEL)
    s.add(f'<path id="{s.id("arch")}" d="M200 920 Q540 820 880 920" fill="none" stroke="{HEX_YEL}" stroke-width="24" stroke-linecap="round"/>')
    s.text("mod", 540, 1180, "MODERN: 10 YRS", 44, RED, 900)
    s.enter("arch", {"scaleX": 0, "transformOrigin": "50% 50%"}, at=0.2, dur=0.6)
    s.loop("arch", {"opacity": 0.65}, 0.8, at=1.0)
    return s.build()


def scene_2(p, d, a, sc):
    s = Scene(p, d, a)
    s.add(f'<rect id="{s.id("sl")}" x="200" y="920" width="680" height="120" rx="14" fill="rgba(255,255,255,0.16)" stroke="#fff" stroke-width="6"/>')
    s.add(f'<path id="{s.id("crk")}" d="M540 920 L520 970 L555 1000 L535 1040" fill="none" stroke="{HEX_RED}" stroke-width="10"/>')
    s.icon("drop", "drp", 540, 680, 120, BLUE)
    s.enter("sl", {"opacity": 0}, at=0.05, dur=0.3)
    s.to("drp", {"y": 210}, at=0.2, dur=0.8, ease="power2.in")
    s.loop("crk", {"strokeWidth": 16}, 0.5, at=1.0)
    return s.build()


def scene_3(p, d, a, sc):
    s = Scene(p, d, a)
    s.add(f'<rect id="{s.id("bx")}" x="240" y="760" width="600" height="220" rx="20" fill="rgba(251,191,36,0.18)" stroke="#fff" stroke-width="6"/>')
    s.text("dry", 540, 885, "DRY STONE", 48, YEL, 900)
    s.text("qm", 540, 1160, "HOW?", 96, BLUE, 900)
    s.enter("bx", {"scale": 0.5, "svgOrigin": "540 870"}, at=0.1, dur=0.4)
    s.enter("dry", {"opacity": 0}, at=0.3, dur=0.3)
    s.loop("qm", {"scale": 1.12, "svgOrigin": "540 1160"}, 0.6, at=0.4)
    return s.build()


def scene_4(p, d, a, sc):
    s = Scene(p, d, a)
    cols = ("#94a3b8", "#cbd5e1", "#eab308", "#f59e0b")
    for k, col in enumerate(cols):
        y = 1080 - k * 95
        s.add(f'<rect id="{s.id(f"l{k}")}" x="220" y="{y}" width="640" height="75" rx="12" fill="{col}" opacity="0.85"/>')
        s.enter(f"l{k}", {"y": -40}, at=0.2 + k * 0.45, dur=0.5)
    s.text("lay", 540, 1240, "4 STONE LAYERS", 48, WHITE, 900)
    s.loop("l3", {"opacity": 0.6}, 0.7, at=2.2)
    return s.build()


def scene_5(p, d, a, sc):
    s = Scene(p, d, a)
    s.add(f'<path id="{s.id("ar")}" d="M180 960 Q540 820 900 960" fill="none" stroke="{HEX_YEL}" stroke-width="22" stroke-linecap="round"/>')
    s.arrow("dl", 440, 820, 220, 1020, BLUE, 12)
    s.arrow("dr", 640, 820, 860, 1020, BLUE, 12)
    s.text("cam", 540, 1180, "CAMBER DRAINAGE", 48, BLUE, 900)
    s.enter("ar", {"scaleX": 0, "transformOrigin": "50% 50%"}, at=0.1, dur=0.4)
    s.loop("dl", {"x": -20, "y": 14}, 0.7, at=0.3)
    s.loop("dr", {"x": 20, "y": 14}, 0.7, at=0.3)
    return s.build()


def scene_6(p, d, a, sc):
    s = Scene(p, d, a)
    s.add('<path d="M160 980 Q540 880 920 980" fill="none" stroke="#fff" stroke-width="16"/>')
    s.icon("gear", "whl", 300, 860, 140, YEL)
    s.text("dry", 540, 620, "DRY FOR CENTURIES", 48, GREEN, 900)
    s.enter("dry", {"y": -20}, at=0.1, dur=0.4)
    s.enter("whl", {"scale": 0.4, "svgOrigin": "300 860"}, at=0.1, dur=0.3)
    s.to("whl", {"x": 480, "rotation": 360, "svgOrigin": "300 860"}, at=0.2, dur=d - 0.4, ease="none")
    return s.build()
