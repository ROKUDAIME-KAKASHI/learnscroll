"""Bespoke animations for clip-cars-18: How Airbags Inflate Faster Than You Blink"""
from engine.visuals.kit import BLUE, GREEN, ORANGE, RED, WHITE, YEL, Scene, math  # noqa: F401

HEX_YEL, HEX_RED, HEX_GREEN, HEX_BLUE = "#fbbf24", "#ef4444", "#34d399", "#38bdf8"


def scene_1(p, d, a, sc):
    s = Scene(p, d, a)
    s.add(f'<ellipse id="{s.id("bag")}" cx="540" cy="840" rx="260" ry="220" fill="rgba(255,255,255,0.16)" stroke="#fff" stroke-width="10"/>')
    s.counter("ms", 540, 860, 30, at=0.15, dur=0.7, suffix=" ms", size=88, color=YEL)
    s.text("blink", 540, 1200, "BLINK: 150 ms", 48, BLUE, 900)
    s.from_to("bag", {"scale": 0.1, "svgOrigin": "540 840"}, {"scale": 1.0, "svgOrigin": "540 840"}, at=0.15, dur=0.45, ease="back.out(2)")
    s.enter("blink", {"y": 20}, at=0.7, dur=0.4)
    s.loop("bag", {"scale": 1.03, "svgOrigin": "540 840"}, 0.7, at=1.0)
    return s.build()


def scene_2(p, d, a, sc):
    s = Scene(p, d, a)
    s.add('<circle cx="540" cy="880" r="240" fill="none" stroke="#cbd5e1" stroke-width="26"/>')
    s.add('<circle cx="540" cy="880" r="95" fill="rgba(255,255,255,0.12)" stroke="#fff" stroke-width="6"/>')
    s.add(f'<rect id="{s.id("fold")}" x="490" y="840" width="100" height="80" rx="14" fill="{HEX_BLUE}"/>')
    s.text("wait", 540, 1220, "READY INSIDE", 48, BLUE, 800)
    s.enter("fold", {"scale": 0.3, "svgOrigin": "540 880"}, at=0.2, dur=0.4)
    s.enter("wait", {"y": 20}, at=0.5, dur=0.4)
    s.loop("fold", {"opacity": 0.55}, 0.9, at=0.8)
    return s.build()


def scene_3(p, d, a, sc):
    s = Scene(p, d, a)
    s.text("slow", 540, 620, "PUMP TOO SLOW", 48, RED, 900)
    s.add('<rect x="240" y="760" width="600" height="56" rx="28" fill="rgba(255,255,255,0.12)"/>')
    s.add(f'<rect id="{s.id("bar")}" x="240" y="760" width="180" height="56" rx="28" fill="{HEX_RED}"/>')
    s.icon("clock", "clk", 540, 1020, 140, YEL)
    s.enter("slow", {"y": -20}, at=0.1, dur=0.3)
    s.to("bar", {"width": 260}, at=0.3, dur=1.5, ease="power1.out")
    s.loop("clk", {"rotation": 15, "svgOrigin": "540 1020"}, 0.4, at=0.5)
    return s.build()


def scene_4(p, d, a, sc):
    s = Scene(p, d, a)
    s.add('<rect x="340" y="640" width="400" height="440" rx="36" fill="rgba(255,255,255,0.08)" stroke="#fff" stroke-width="6"/>')
    s.add(f'<circle id="{s.id("pel")}" cx="540" cy="860" r="64" fill="{HEX_YEL}" {s.glow}/>')
    s.text("chem", 540, 1180, "CHEMICAL PELLET", 48, YEL, 900)
    s.enter("pel", {"scale": 0.2, "svgOrigin": "540 860"}, at=0.2, dur=0.5, ease="back.out(2)")
    s.enter("chem", {"y": 20}, at=0.6, dur=0.4)
    s.loop("pel", {"scale": 1.15, "svgOrigin": "540 860"}, 0.55, at=0.9)
    return s.build()


def scene_5(p, d, a, sc):
    s = Scene(p, d, a)
    s.add(f'<circle id="{s.id("spk")}" cx="540" cy="1080" r="36" fill="{HEX_RED}" {s.glow}/>')
    s.add(f'<ellipse id="{s.id("bag")}" cx="540" cy="760" rx="270" ry="210" fill="rgba(56,189,248,0.22)" stroke="{HEX_BLUE}" stroke-width="10"/>')
    s.text("n2", 540, 770, "NITROGEN GAS", 52, WHITE, 900)
    s.set("n2", {"opacity": 0}, 0)
    t_pop = 0.3
    s.from_to("spk", {"scale": 0.5, "svgOrigin": "540 1080"}, {"scale": 2.2, "opacity": 0.2, "svgOrigin": "540 1080"}, at=t_pop, dur=0.4)
    s.from_to("bag", {"scale": 0.08, "svgOrigin": "540 1020"}, {"scale": 1.0, "svgOrigin": "540 1020"}, at=t_pop + 0.08, dur=0.35, ease="back.out(2)")
    s.set("n2", {"opacity": 1}, t_pop + 0.25)
    s.loop("bag", {"scale": 1.04, "svgOrigin": "540 760"}, 0.6, at=t_pop + 0.5)
    return s.build()


def scene_6(p, d, a, sc):
    s = Scene(p, d, a)
    s.add(f'<ellipse id="{s.id("bag")}" cx="540" cy="860" rx="260" ry="200" fill="rgba(52,211,153,0.18)" stroke="{HEX_GREEN}" stroke-width="10"/>')
    s.arrow("v1", 300, 940, 160, 1020, GREEN, 10)
    s.arrow("v2", 780, 940, 920, 1020, GREEN, 10)
    s.icon("person", "hd", 540, 620, 150, WHITE)
    s.text("soft", 540, 1200, "SOFT CUSHION", 48, GREEN, 900)
    s.to("hd", {"y": 140}, at=0.2, dur=0.8, ease="power2.out")
    s.to("bag", {"scaleY": 0.8, "svgOrigin": "540 860"}, at=0.4, dur=0.8)
    s.loop("v1", {"x": -18, "y": 10}, 0.5, at=0.6)
    s.loop("v2", {"x": 18, "y": 10}, 0.5, at=0.6)
    return s.build()
