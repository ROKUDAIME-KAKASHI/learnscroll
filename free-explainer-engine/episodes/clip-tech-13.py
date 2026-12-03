"""Bespoke animations for clip-tech-13: Why E-Ink Screens Use Zero Power to Hold Text"""
from engine.visuals.kit import BLUE, GREEN, ORANGE, RED, WHITE, YEL, Scene, math  # noqa: F401

HEX_YEL, HEX_BLUE, HEX_GREEN, HEX_RED = "#fbbf24", "#38bdf8", "#34d399", "#ef4444"


def scene_1(p, d, a, sc):
    s = Scene(p, d, a)
    s.add(f'<rect id="{s.id("er")}" x="280" y="540" width="520" height="660" rx="36" fill="#e2e8f0" stroke="#fff" stroke-width="8"/>')
    s.text("pg", 540, 860, "CRISP PAGE", 56, "#0f172a", 900)
    s.counter("wt", 540, 1320, 0, at=0.2, dur=1.0, suffix=" WATTS", size=64, color=GREEN, start=5)
    s.enter("er", {"scale": 0.7, "svgOrigin": "540 870"}, at=0.05, dur=0.4)
    s.loop("wt", {"scale": 1.06, "svgOrigin": "540 1320"}, 0.8, at=1.3)
    return s.build()


def scene_2(p, d, a, sc):
    s = Scene(p, d, a)
    s.icon("battery", "bat", 540, 820, 220, RED)
    s.add(f'<rect id="{s.id("lv")}" x="490" y="750" width="100" height="140" rx="12" fill="{HEX_RED}"/>')
    s.text("dr", 540, 1140, "CONSTANT DRAIN", 48, RED, 900)
    s.enter("bat", {"scale": 0.5, "svgOrigin": "540 820"}, at=0.05, dur=0.35)
    s.to("lv", {"scaleY": 0.15, "transformOrigin": "50% 100%"}, at=0.3, dur=1.8)
    s.loop("bat", {"opacity": 0.55}, 0.6, at=2.1)
    return s.build()


def scene_3(p, d, a, sc):
    s = Scene(p, d, a)
    s.add(f'<rect id="{s.id("sc")}" x="280" y="620" width="520" height="440" rx="28" fill="#f1f5f9"/>')
    s.text("txt", 540, 850, "POWER OFF", 56, "#0f172a", 900)
    s.text("qm", 540, 1220, "HOW?", 96, YEL, 900)
    s.enter("sc", {"scale": 0.6, "svgOrigin": "540 840"}, at=0.05, dur=0.35)
    s.enter("txt", {"opacity": 0}, at=0.25, dur=0.3)
    s.loop("qm", {"scale": 1.1, "svgOrigin": "540 1220"}, 0.6, at=0.4)
    return s.build()


def scene_4(p, d, a, sc):
    s = Scene(p, d, a)
    for k, x in enumerate((320, 540, 760)):
        s.add(f'<circle cx="{x}" cy="860" r="88" fill="rgba(255,255,255,0.12)" stroke="#fff" stroke-width="6"/>')
        s.add(f'<circle id="{s.id(f"b{k}")}" cx="{x - 24}" cy="835" r="22" fill="#0f172a" stroke="#fff" stroke-width="3"/>')
        s.add(f'<circle id="{s.id(f"w{k}")}" cx="{x + 24}" cy="885" r="22" fill="#fff"/>')
        s.loop(f"b{k}", {"y": -14}, 0.7, at=0.2 + k * 0.15)
        s.loop(f"w{k}", {"y": 14}, 0.7, at=0.2 + k * 0.15)
    s.text("mc", 540, 1160, "PIGMENT CAPSULES", 46, BLUE, 900)
    return s.build()


def scene_5(p, d, a, sc):
    s = Scene(p, d, a)
    s.add('<circle cx="540" cy="820" r="160" fill="rgba(255,255,255,0.12)" stroke="#fff" stroke-width="8"/>')
    s.add(f'<circle id="{s.id("bk")}" cx="540" cy="880" r="46" fill="#0f172a" stroke="#fff" stroke-width="5"/>')
    s.add(f'<rect id="{s.id("el")}" x="380" y="1060" width="320" height="36" rx="12" fill="{HEX_YEL}"/>')
    s.text("lk", 540, 1220, "LOCKED IN PLACE", 48, GREEN, 900)
    s.to("bk", {"y": -110}, at=0.35, dur=0.7, ease="power2.out")
    s.to("el", {"opacity": 0.25}, at=1.1, dur=0.4)
    s.loop("lk", {"scale": 1.05, "svgOrigin": "540 1220"}, 0.7, at=1.4)
    return s.build()


def scene_6(p, d, a, sc):
    s = Scene(p, d, a)
    s.icon("bolt", "blt", 540, 720, 150, YEL)
    s.text("ch", 540, 960, "PAGE TURN ONLY", 46, GREEN, 900)
    s.enter("ch", {"y": 20}, at=0.1, dur=0.35)
    s.from_to("blt", {"opacity": 1, "scale": 1.2, "svgOrigin": "540 720"}, {"opacity": 0.15, "scale": 0.9, "svgOrigin": "540 720"}, at=0.3, dur=1.0)
    s.loop("ch", {"opacity": 0.6}, 0.8, at=1.2)
    return s.build()
