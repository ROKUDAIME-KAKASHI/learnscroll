"""Bespoke animations for clip-tech-smxpv9m90: How GPS Finds You

One function per scene, written from that scene's visual direction. Kit and rules: engine/visuals/kit.py
"""
from engine.visuals.kit import BLUE, GREEN, ORANGE, RED, WHITE, YEL, Scene, math  # noqa: F401

HEX_BLUE, HEX_GREEN, HEX_RED, HEX_YEL, HEX_ORANGE = "#60a5fa", "#34d399", "#ef4444", "#facc15", "#fb923c"


def scene_1(p, d, a, sc):
    """0-4s HOOK
    VO: Your phone never pings GPS satellites—yet four pinpoint you within meters.
    Direction: Phone at bottom with a crossed-out upward arrow, while `4` satellites above beam downward pulses to pinpoint it.
    """
    s = Scene(p, d, a)
    # 4 satellites on an upper orbital arc
    sat_pos = [(190, 610), (415, 530), (665, 530), (890, 610)]
    s.add('<path d="M110 660 Q540 460 970 660" fill="none" stroke="rgba(255,255,255,0.18)" stroke-width="4" stroke-dasharray="12 10"/>')
    # Phone at bottom
    s.icon("phone", "ph", 540, 1270, 150, WHITE)
    s.add(f'<circle id="{s.id("ring")}" cx="540" cy="1270" r="115" fill="none" stroke="{HEX_BLUE}" stroke-width="6" opacity="0"/>')
    s.enter("ph", {"y": 40, "scale": 0.7, "svgOrigin": "540 1270"}, at=0.05, dur=0.4)

    # Crossed-out upward arrow (phone never pings up)
    s.arrow("up", 540, 1130, 540, 890, RED, width=10)
    s.enter("up", {"y": 40}, at=0.15, dur=0.3)
    s.add(f'<path id="{s.id("x1")}" d="M490 960 L590 1060" stroke="{HEX_RED}" stroke-width="14" stroke-linecap="round" stroke-dasharray="150" stroke-dashoffset="150"/>')
    s.add(f'<path id="{s.id("x2")}" d="M590 960 L490 1060" stroke="{HEX_RED}" stroke-width="14" stroke-linecap="round" stroke-dasharray="150" stroke-dashoffset="150"/>')
    s.draw("x1", 150, at=0.55, dur=0.25)
    s.draw("x2", 150, at=0.7, dur=0.25)
    s.to("up", {"opacity": 0.22}, at=0.75, dur=0.25)

    # 4 satellites beam downward pulses
    for i, (sx, sy) in enumerate(sat_pos):
        t0 = 0.35 + i * 0.14
        s.icon("satellite", f"sat{i}", sx, sy, 105, BLUE)
        s.enter(f"sat{i}", {"y": -40, "scale": 0.5, "svgOrigin": f"{sx} {sy}"}, at=t0, dur=0.4)
        length = math.hypot(540 - sx, 1180 - (sy + 45))
        s.add(f'<line id="{s.id(f"beam{i}")}" x1="{sx}" y1="{sy + 45}" x2="540" y2="1180" '
              f'stroke="{HEX_YEL}" stroke-width="5" stroke-dasharray="{length:.0f}" stroke-dashoffset="{length:.0f}" opacity="0.85"/>')
        bt = d * 0.42 + i * 0.14
        s.draw(f"beam{i}", length, at=bt, dur=0.55)
        s.loop(f"sat{i}", {"y": -10}, cycle=1.1, at=t0 + 0.5)

    s.text("lbl", 540, 800, "4 SATELLITES", 50, YEL, 900)
    s.enter("lbl", {"scale": 0.6, "svgOrigin": "540 800"}, at=d * 0.58, dur=0.35, ease="back.out(2)")
    s.to("ring", {"opacity": 0.9}, at=d * 0.65, dur=0.3)
    s.loop("ring", {"scale": 1.18, "opacity": 0.25, "svgOrigin": "540 1270"}, cycle=0.7, at=d * 0.7)
    return s.build()


def scene_2(p, d, a, sc):
    """4-9s RELATABLE_CONNECTION
    VO: Every time you open a map, that blue dot locks onto your street.
    Direction: City street grid with a glowing blue dot snapping onto an intersection.
    """
    s = Scene(p, d, a)
    # Map frame & city blocks
    s.add(f'<g id="{s.id("grid")}">'
          '<rect x="130" y="500" width="820" height="840" rx="36" fill="rgba(15,23,42,0.85)" stroke="rgba(255,255,255,0.28)" stroke-width="6"/>')
    for bx, by, bw, bh in [
        (175, 550, 170, 150), (390, 550, 210, 150), (645, 550, 260, 150),
        (175, 745, 170, 210), (390, 745, 210, 210), (645, 745, 260, 210),
        (175, 1005, 170, 280), (390, 1005, 210, 280), (645, 1005, 260, 280),
    ]:
        s.add(f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="14" fill="rgba(148,163,184,0.14)"/>')
    # Streets
    for y in (722, 980):
        s.add(f'<line x1="145" y1="{y}" x2="935" y2="{y}" stroke="rgba(255,255,255,0.35)" stroke-width="14"/>')
    for x in (368, 622):
        s.add(f'<line x1="{x}" y1="515" x2="{x}" y2="1325" stroke="rgba(255,255,255,0.35)" stroke-width="14"/>')
    s.add('</g>')
    s.enter("grid", {"scale": 0.92, "svgOrigin": "540 920"}, at=0.05, dur=0.5)

    # Target intersection is (622, 980)
    s.add(f'<circle id="{s.id("halo")}" cx="622" cy="980" r="64" fill="{s.rgba(BLUE, 0.25)}" opacity="0"/>')
    s.add(f'<circle id="{s.id("dot")}" cx="280" cy="640" r="24" fill="{HEX_BLUE}" stroke="#fff" stroke-width="6" {s.glow}/>')
    s.enter("dot", {"scale": 0.2, "svgOrigin": "280 640"}, at=0.25, dur=0.35)
    # Dot moves along grid then snaps to intersection (622, 980) => dx=342, dy=340
    s.to("dot", {"x": 88, "y": 82}, at=0.65, dur=d * 0.22, ease="power1.inOut")
    s.to("dot", {"x": 342, "y": 340}, at=0.65 + d * 0.22, dur=d * 0.25, ease="back.out(1.8)")

    lock_at = 0.65 + d * 0.45
    s.icon("pin", "pin", 622, 900, 96, YEL)
    s.enter("pin", {"y": -45, "scale": 0.4, "svgOrigin": "622 900"}, at=lock_at, dur=0.4, ease="back.out(2.4)")
    s.to("halo", {"opacity": 1}, at=lock_at, dur=0.25)
    s.loop("halo", {"scale": 1.6, "opacity": 0.15, "svgOrigin": "622 980"}, cycle=0.85, at=lock_at + 0.25)
    s.text("lk", 622, 1085, "LOCKED", 42, BLUE, 900)
    s.enter("lk", {"y": 15}, at=lock_at + 0.15, dur=0.35)
    return s.build()


def scene_3(p, d, a, sc):
    """9-14s CURIOSITY_BUILD_UP
    VO: If your phone only listens, how does space know where you are?
    Direction: Phone receiving one-way waves from orbit, with a pulsing question mark between Earth and space.
    """
    s = Scene(p, d, a)
    # Earth horizon
    s.add('<path d="M80 1380 Q540 1210 1000 1380 L1000 1440 L80 1440 Z" fill="rgba(52,211,153,0.16)" stroke="rgba(52,211,153,0.65)" stroke-width="6"/>')
    s.icon("phone", "ph", 540, 1230, 130, WHITE)
    s.enter("ph", {"y": 30}, at=0.1, dur=0.4)

    # Orbit & satellite above
    s.add('<path d="M140 560 Q540 450 940 560" fill="none" stroke="rgba(255,255,255,0.22)" stroke-width="4" stroke-dasharray="10 10"/>')
    s.icon("satellite", "sat", 540, 520, 120, BLUE)
    s.enter("sat", {"x": -180, "y": 40}, at=0.1, dur=0.8, ease="power2.out")
    s.loop("sat", {"x": 45}, cycle=1.5, at=0.95)

    # One-way downward signal waves
    for i, y_pos in enumerate((660, 740, 820)):
        w_half = 55 + i * 26
        s.add(f'<path id="{s.id(f"wv{i}")}" d="M{540 - w_half} {y_pos} Q540 {y_pos + 36} {540 + w_half} {y_pos}" '
              f'fill="none" stroke="{HEX_BLUE}" stroke-width="7" stroke-linecap="round" opacity="0"/>')
        s.to(f"wv{i}", {"opacity": 0.85, "y": 30}, at=0.5 + i * 0.25, dur=0.45)
        s.loop(f"wv{i}", {"y": 65, "opacity": 0.2}, cycle=0.9, at=1.0 + i * 0.25)

    # Pulsing question mark between Earth and space
    s.add(f'<circle id="{s.id("qbg")}" cx="540" cy="950" r="95" fill="rgba(250,204,21,0.14)" stroke="{HEX_YEL}" stroke-width="5" opacity="0"/>')
    s.text("qm", 540, 995, "?", 150, YEL, 900)
    s.enter("qbg", {"scale": 0.3, "svgOrigin": "540 950"}, at=d * 0.42, dur=0.45, ease="back.out(2)")
    s.enter("qm", {"scale": 0.2, "svgOrigin": "540 950"}, at=d * 0.45, dur=0.45, ease="back.out(2.5)")
    s.loop("qm", {"scale": 1.12, "svgOrigin": "540 950"}, cycle=0.75, at=d * 0.6)
    return s.build()


def scene_4(p, d, a, sc):
    """14-23s CORE_EXPLANATION
    VO: Twenty thousand kilometers up, satellites beam radio timestamps at light speed. Your phone times each signal to measure distance.
    Direction: Satellite at `20,200 km` altitude sending a light-speed pulse down to a phone timer that converts elapsed time into distance.
    """
    s = Scene(p, d, a)
    # Satellite top-left + altitude label
    s.icon("satellite", "sat", 260, 560, 130, BLUE)
    s.enter("sat", {"x": -60, "y": -30}, at=0.1, dur=0.5)
    s.loop("sat", {"y": -10}, cycle=1.4, at=0.7)
    s.text("alt", 600, 575, "20,200 km", 56, BLUE, 900)
    s.enter("alt", {"x": 40}, at=0.25, dur=0.45)

    # Light-speed beam from (310, 610) to phone at (790, 1080)
    length = math.hypot(790 - 310, 1080 - 610)
    s.add(f'<line id="{s.id("beam")}" x1="310" y1="610" x2="790" y2="1080" stroke="{HEX_YEL}" stroke-width="8" '
          f'stroke-dasharray="{length:.0f}" stroke-dashoffset="{length:.0f}" {s.glow}/>')
    s.add(f'<circle id="{s.id("pulse")}" cx="310" cy="610" r="20" fill="{HEX_YEL}" opacity="0" {s.glow}/>')
    s.icon("phone", "ph", 800, 1140, 140, WHITE)
    s.enter("ph", {"y": 30}, at=0.15, dur=0.45)

    beam_at = d * 0.2
    beam_dur = d * 0.34
    s.draw("beam", length, at=beam_at, dur=beam_dur, ease="power1.inOut")
    s.to("pulse", {"opacity": 1}, at=beam_at, dur=0.1)
    s.to("pulse", {"x": 480, "y": 470}, at=beam_at, dur=beam_dur, ease="power1.inOut")
    s.loop("pulse", {"scale": 1.35, "opacity": 0.35, "svgOrigin": "790 1080"}, cycle=0.7, at=beam_at + beam_dur)

    # Phone timer -> distance readout on bottom-left
    s.add(f'<rect id="{s.id("card")}" x="140" y="980" width="420" height="360" rx="28" fill="rgba(15,23,42,0.85)" stroke="rgba(255,255,255,0.28)" stroke-width="5"/>')
    s.enter("card", {"scale": 0.85, "svgOrigin": "350 1160"}, at=d * 0.22, dur=0.4)
    s.icon("clock", "clk", 220, 1075, 72, YEL)
    s.enter("clk", {"scale": 0.4, "svgOrigin": "220 1075"}, at=d * 0.26, dur=0.35)
    s.counter("ms", 385, 1095, 67.4, at=d * 0.28, dur=beam_dur, suffix=" ms", size=58, color=YEL, decimals=1)
    s.arrow("conv", 350, 1135, 350, 1210, GREEN, width=8)
    s.enter("conv", {"y": -15}, at=d * 0.6, dur=0.3)
    s.counter("dist", 350, 1290, 20200, at=d * 0.64, dur=d * 0.26, suffix=" km", size=58, color=GREEN, decimals=0)
    return s.build()


def scene_5(p, d, a, sc):
    """23-29s THE_BIG_REVEAL
    VO: Here's the secret: three satellites intersect to locate you, and a fourth syncs your clock.
    Direction: Three overlapping distance circles converging on a point, then a `4th` satellite snapping a jittery clock into alignment.
    """
    s = Scene(p, d, a)
    # 3 satellites and their overlapping distance circles intersecting at (470, 840)
    sats = [
        (300, 610, 286, HEX_BLUE, "c1"),
        (650, 620, 284, HEX_GREEN, "c2"),
        (460, 1080, 240, HEX_ORANGE, "c3"),
    ]
    for i, (sx, sy, rad, col, key) in enumerate(sats):
        circ = 2 * math.pi * rad
        s.add(f'<circle id="{s.id(key)}" cx="{sx}" cy="{sy}" r="{rad}" fill="none" stroke="{col}" stroke-width="6" '
              f'stroke-dasharray="{circ:.1f}" stroke-dashoffset="{circ:.1f}" opacity="0.85"/>')
        s.icon("satellite", f"sat{i}", sx, sy, 88, WHITE)
        t0 = 0.15 + i * 0.42
        s.enter(f"sat{i}", {"scale": 0.4, "svgOrigin": f"{sx} {sy}"}, at=t0, dur=0.35)
        s.draw(key, circ, at=t0 + 0.1, dur=0.75)

    # Intersection point
    s.add(f'<circle id="{s.id("ix")}" cx="470" cy="840" r="22" fill="{HEX_YEL}" stroke="#fff" stroke-width="5" opacity="0" {s.glow}/>')
    s.to("ix", {"opacity": 1}, at=d * 0.36, dur=0.3)
    s.loop("ix", {"scale": 1.25, "svgOrigin": "470 840"}, cycle=0.6, at=d * 0.42)

    # Jittery clock at bottom-right snapped into sync by 4th satellite
    s.icon("clock", "clk", 440, 1300, 110, RED)
    s.enter("clk", {"scale": 0.5, "svgOrigin": "440 1300"}, at=d * 0.35, dur=0.35)
    s.from_to("clk", {"x": -8}, {"x": 8, "repeat": 7, "yoyo": True}, at=d * 0.42, dur=0.07, ease="none")

    s.icon("satellite", "sat4", 840, 560, 115, YEL)
    s.text("lbl4", 840, 480, "4TH", 44, YEL, 900)
    s.enter("sat4", {"scale": 0.3, "svgOrigin": "840 560"}, at=d * 0.55, dur=0.4, ease="back.out(2)")
    s.enter("lbl4", {"y": 15}, at=d * 0.58, dur=0.3)

    beam_len = math.hypot(840 - 470, 1250 - 610)
    s.add(f'<line id="{s.id("b4")}" x1="840" y1="610" x2="470" y2="1250" stroke="{HEX_GREEN}" stroke-width="7" '
          f'stroke-dasharray="{beam_len:.0f}" stroke-dashoffset="{beam_len:.0f}" {s.glow}/>')
    s.draw("b4", beam_len, at=d * 0.62, dur=0.45)

    s.icon("check", "ok", 620, 1300, 96, GREEN)
    s.enter("ok", {"scale": 0.2, "svgOrigin": "620 1300"}, at=d * 0.74, dur=0.35, ease="back.out(2.5)")
    s.loop("sat4", {"y": -12}, cycle=1.0, at=d * 0.7)
    return s.build()


def scene_6(p, d, a, sc):
    """29-34s REAL_WORLD_APPLICATION
    VO: Just one microsecond of clock error shifts your position by three hundred meters.
    Direction: A clock ticking off by `1 µs` while the blue dot slides `300 m` down a scale bar.
    """
    s = Scene(p, d, a)
    # Top: Clock drifting off by +1 us
    s.icon("clock", "clk", 330, 660, 150, RED)
    s.enter("clk", {"scale": 0.5, "svgOrigin": "330 660"}, at=0.1, dur=0.4)
    s.loop("clk", {"rotation": 8, "svgOrigin": "330 660"}, cycle=0.45, at=0.5)
    s.counter("us", 660, 685, 1, at=0.35, dur=d * 0.5, prefix="+", suffix=" µs", size=84, color=RED, decimals=0)

    # Bottom: Scale bar 0 m -> 300 m
    s.add('<line x1="200" y1="1080" x2="880" y2="1080" stroke="rgba(255,255,255,0.45)" stroke-width="10" stroke-linecap="round"/>')
    for x, lbl in ((200, "0 m"), (427, "100 m"), (653, "200 m"), (880, "300 m")):
        s.add(f'<line x1="{x}" y1="1055" x2="{x}" y2="1105" stroke="#fff" stroke-width="6"/>')
    s.text("m0", 200, 1165, "0 m", 38, WHITE, 700)
    s.text("m300", 880, 1165, "300 m", 40, RED, 900)

    s.add(f'<rect id="{s.id("trail")}" x="200" y="1073" width="680" height="14" rx="7" fill="{HEX_RED}"/>')
    s.set("trail", {"scaleX": 0, "transformOrigin": "0% 50%"}, 0)
    s.to("trail", {"scaleX": 1, "transformOrigin": "0% 50%"}, at=0.4, dur=d * 0.55, ease="power2.inOut")

    s.add(f'<circle id="{s.id("dot")}" cx="200" cy="1080" r="28" fill="{HEX_BLUE}" stroke="#fff" stroke-width="6" {s.glow}/>')
    s.enter("dot", {"scale": 0.3, "svgOrigin": "200 1080"}, at=0.15, dur=0.35)
    s.to("dot", {"x": 680}, at=0.4, dur=d * 0.55, ease="power2.inOut")
    s.loop("dot", {"scale": 1.18, "svgOrigin": "200 1080"}, cycle=0.65, at=0.4 + d * 0.55)

    s.counter("err", 540, 1295, 300, at=0.4, dur=d * 0.55, suffix=" m", size=82, color=RED, decimals=0)
    return s.build()


def scene_7(p, d, a, sc):
    """34-38s STRONG_CLOSING
    VO: By listening to four space clocks, your phone finds you anywhere.
    Direction: Next-episode card.
    """
    s = Scene(p, d, a)
    # Globe centered with 4 orbiting satellites locked onto a pin
    s.icon("globe", "glb", 540, 930, 260, BLUE)
    s.enter("glb", {"scale": 0.6, "svgOrigin": "540 930"}, at=0.05, dur=0.5, ease="back.out(1.6)")

    corners = [(230, 620), (850, 620), (230, 1240), (850, 1240)]
    for i, (sx, sy) in enumerate(corners):
        s.icon("satellite", f"s{i}", sx, sy, 96, YEL)
        s.enter(f"s{i}", {"scale": 0.2, "svgOrigin": f"{sx} {sy}"}, at=0.15 + i * 0.1, dur=0.4, ease="back.out(2)")
        length = math.hypot(540 - sx, 930 - sy)
        s.add(f'<line id="{s.id(f"l{i}")}" x1="{sx}" y1="{sy}" x2="540" y2="930" stroke="{HEX_GREEN}" stroke-width="4" '
              f'stroke-dasharray="{length:.0f}" stroke-dashoffset="{length:.0f}" opacity="0.75"/>')
        s.draw(f"l{i}", length, at=0.35 + i * 0.1, dur=0.5)
        s.loop(f"s{i}", {"y": -10}, cycle=1.1, at=0.8)

    s.icon("pin", "pin", 540, 900, 100, GREEN)
    s.enter("pin", {"y": -30, "scale": 0.3, "svgOrigin": "540 900"}, at=d * 0.45, dur=0.4, ease="back.out(2.4)")
    s.text("end", 540, 1380, "4 SPACE CLOCKS", 48, WHITE, 900)
    s.enter("end", {"y": 20}, at=d * 0.55, dur=0.4)
    return s.build()
