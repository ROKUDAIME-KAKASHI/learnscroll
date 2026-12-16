"""Bespoke animations for clip-custom-smx8kw93s: Why the Sky Is Blue

One function per scene, written from that scene's visual direction. Kit and rules: engine/visuals/kit.py
"""
from engine.visuals.kit import BLUE, GREEN, ORANGE, RED, WHITE, YEL, Scene, math  # noqa: F401

HEX_SKY = "#38bdf8"
HEX_DEEP = "#0284c7"
HEX_RED = "#ef4444"
HEX_ORANGE = "#f97316"
HEX_YEL = "#facc15"
RAINBOW = ["#ef4444", "#f97316", "#facc15", "#22c55e", "#38bdf8", "#3b82f6", "#a855f7"]


def _wave_path(x0: float, y0: float, length: float, amp: float, cycles: float, steps: int = 48) -> str:
    pts = []
    for i in range(steps + 1):
        t = i / steps
        x = x0 + t * length
        y = y0 + amp * math.sin(t * cycles * 2 * math.pi)
        pts.append(("M" if i == 0 else "L") + f"{x:.1f} {y:.1f}")
    return " ".join(pts)


def scene_1(p, d, a, sc):
    """0-4s HOOK
    VO: White sunlight carries 7 colors—yet clear air turns your sky blue.
    Direction: White sunbeam splitting into `7` rainbow bands through a prism, then flooding the upper sky with blue.
    """
    s = Scene(p, d, a)
    # Upper sky flood (starts hidden, swells after prism split)
    s.define(
        f'<radialGradient id="{s.id("skygrad")}" cx="50%" cy="35%" r="65%">'
        f'<stop offset="0%" stop-color="{HEX_SKY}" stop-opacity="0.75"/>'
        f'<stop offset="100%" stop-color="{HEX_DEEP}" stop-opacity="0.0"/>'
        f'</radialGradient>'
    )
    s.add(f'<ellipse id="{s.id("sky")}" cx="540" cy="680" rx="520" ry="340" fill="url(#{s.id("skygrad")})" opacity="0"/>')

    # Incoming white sunbeam
    s.add(f'<path id="{s.id("beam")}" d="M90 660 L440 830" stroke="#ffffff" stroke-width="24" stroke-linecap="round" '
          f'stroke-dasharray="400" stroke-dashoffset="400" {s.glow}/>')
    s.draw("beam", 400, at=0.1, dur=0.55)

    # Glass prism
    s.add(f'<polygon id="{s.id("prism")}" points="540,650 380,960 700,960" '
          f'fill="rgba(226,232,240,0.16)" stroke="rgba(255,255,255,0.9)" stroke-width="8" stroke-linejoin="round"/>')
    s.enter("prism", {"scale": 0.6, "svgOrigin": "540 840"}, at=0.05, dur=0.45, ease="back.out(1.8)")

    # 7 rainbow bands exiting prism
    for idx, col in enumerate(RAINBOW):
        y_end = 700 + idx * 54
        y_start = 795 + idx * 14
        w_len = 430
        s.add(f'<path id="{s.id(f"r{idx}")}" d="M605 {y_start} L990 {y_end}" stroke="{col}" '
              f'stroke-width="18" stroke-linecap="round" stroke-dasharray="{w_len}" stroke-dashoffset="{w_len}"/>')
        s.draw(f"r{idx}", w_len, at=0.55 + idx * 0.06, dur=0.5)

    # Counter "7"
    s.counter("n7", 540, 560, 7, at=0.5, dur=0.7, size=92, color=WHITE)

    # Blue floods upper sky around d * 0.52
    flood_at = max(1.4, d * 0.52)
    s.to("sky", {"opacity": 1, "scale": 1.08, "svgOrigin": "540 680"}, at=flood_at, dur=0.8, ease="power2.out")
    s.to("r4", {"strokeWidth": 34}, at=flood_at, dur=0.5)
    s.to("r5", {"strokeWidth": 34}, at=flood_at, dur=0.5)
    s.loop("sky", {"opacity": 0.72}, 0.8, at=flood_at + 0.8)
    return s.build()


def scene_2(p, d, a, sc):
    """4-9s RELATABLE_CONNECTION
    VO: Look up at noon, and you see a bright blue dome overhead.
    Direction: Person standing on grass looking up at a bright blue sky dome with a glowing noon sun.
    """
    s = Scene(p, d, a)
    s.define(
        f'<linearGradient id="{s.id("domeg")}" x1="0%" y1="0%" x2="0%" y2="100%">'
        f'<stop offset="0%" stop-color="{HEX_DEEP}" stop-opacity="0.85"/>'
        f'<stop offset="100%" stop-color="{HEX_SKY}" stop-opacity="0.25"/>'
        f'</linearGradient>'
    )
    # Sky dome arc
    s.add(f'<path id="{s.id("dome")}" d="M80 1240 A460 660 0 0 1 1000 1240 Z" fill="url(#{s.id("domeg")})" '
          f'stroke="{HEX_SKY}" stroke-width="6"/>')
    s.enter("dome", {"scaleY": 0.1, "transformOrigin": "50% 100%"}, at=0.1, dur=0.8, ease="power3.out")

    # Noon sun at zenith
    s.add(f'<g id="{s.id("sun")}">'
          f'<circle cx="540" cy="600" r="68" fill="{HEX_YEL}" {s.glow}/>'
          f'<circle cx="540" cy="600" r="96" fill="none" stroke="rgba(250,204,21,0.45)" stroke-width="6" stroke-dasharray="16 14"/>'
          f'</g>')
    s.enter("sun", {"scale": 0.2, "svgOrigin": "540 600"}, at=0.35, dur=0.6, ease="back.out(2)")
    s.loop("sun", {"scale": 1.08, "svgOrigin": "540 600"}, 1.1, at=1.0)

    # Soft drifting clouds
    s.add(f'<g id="{s.id("c1")}" opacity="0.8">'
          f'<ellipse cx="290" cy="790" rx="70" ry="30" fill="#ffffff"/>'
          f'<ellipse cx="330" cy="775" rx="46" ry="26" fill="#ffffff"/></g>')
    s.add(f'<g id="{s.id("c2")}" opacity="0.75">'
          f'<ellipse cx="780" cy="850" rx="64" ry="26" fill="#ffffff"/>'
          f'<ellipse cx="745" cy="836" rx="40" ry="22" fill="#ffffff"/></g>')
    s.enter("c1", {"x": -60}, at=0.5, dur=0.7)
    s.enter("c2", {"x": 60}, at=0.6, dur=0.7)
    s.loop("c1", {"x": 38}, 1.8, at=1.2)
    s.loop("c2", {"x": -34}, 1.9, at=1.3)

    # Grass hill & person looking up
    s.add(f'<path id="{s.id("hill")}" d="M60 1290 Q540 1200 1020 1290 L1020 1420 L60 1420 Z" fill="#16a34a"/>')
    s.enter("hill", {"y": 80}, at=0.1, dur=0.5)
    s.add(f'<g id="{s.id("person")}">'
          f'<circle cx="540" cy="1115" r="26" fill="#ffffff"/>'
          f'<path d="M510 1250 L520 1152 Q540 1142 560 1152 L570 1250 Z" fill="#ffffff"/>'
          f'</g>')
    s.enter("person", {"y": 40}, at=0.3, dur=0.5)
    # Gaze line upward toward sky
    s.add(f'<line id="{s.id("gaze")}" x1="540" y1="1080" x2="540" y2="730" stroke="rgba(255,255,255,0.45)" '
          f'stroke-width="5" stroke-dasharray="12 14"/>')
    s.enter("gaze", {"scaleY": 0, "transformOrigin": "50% 100%"}, at=0.8, dur=0.7)
    s.loop("gaze", {"opacity": 0.25}, 0.8, at=1.5)
    return s.build()


def scene_3(p, d, a, sc):
    """9-14s CURIOSITY_BUILD_UP
    VO: If sunlight is white and air is invisible, why is the sky blue?
    Direction: White sunbeam passing through transparent air molecules labeled `AIR`, with a pulsing question mark turning blue.
    """
    s = Scene(p, d, a)
    # White sunbeam across center (no s.glow on horizontal line, which has 0 bbox height)
    s.add(f'<line id="{s.id("ray")}" x1="90" y1="780" x2="990" y2="780" stroke="#ffffff" stroke-width="18" '
          f'stroke-linecap="round" stroke-dasharray="920" stroke-dashoffset="920" opacity="0.92"/>')
    s.draw("ray", 920, at=0.15, dur=0.9)

    # Transparent air molecules
    mol_pos = [(310, 700), (430, 860), (540, 720), (650, 850), (770, 710)]
    for i, (mx, my) in enumerate(mol_pos):
        s.add(f'<g id="{s.id(f"m{i}")}">'
              f'<circle cx="{mx - 14}" cy="{my}" r="22" fill="rgba(255,255,255,0.08)" stroke="rgba(255,255,255,0.65)" stroke-width="4"/>'
              f'<circle cx="{mx + 14}" cy="{my}" r="22" fill="rgba(255,255,255,0.08)" stroke="rgba(255,255,255,0.65)" stroke-width="4"/>'
              f'</g>')
        s.enter(f"m{i}", {"scale": 0.2, "svgOrigin": f"{mx} {my}"}, at=0.35 + i * 0.1, dur=0.45, ease="back.out(2)")
        s.loop(f"m{i}", {"y": -10 if i % 2 == 0 else 10}, 1.1 + i * 0.1, at=0.9 + i * 0.1)

    s.text("airlbl", 540, 590, "AIR", 52, WHITE, 800)
    s.enter("airlbl", {"y": -20}, at=0.4, dur=0.4)

    # Pulsing question mark turning blue
    s.text("qmark", 540, 1210, "?", 240, WHITE, 900)
    s.enter("qmark", {"scale": 0.2, "svgOrigin": "540 1140"}, at=0.9, dur=0.5, ease="back.out(2.5)")
    s.to("qmark", {"fill": HEX_SKY, "scale": 1.12, "svgOrigin": "540 1140"}, at=max(1.8, d * 0.5), dur=0.6)
    s.loop("qmark", {"scale": 1.0, "svgOrigin": "540 1140"}, 0.7, at=max(2.4, d * 0.65))
    return s.build()


def scene_4(p, d, a, sc):
    """14-23s CORE_EXPLANATION
    VO: White light blends long red waves with short blue waves. When it hits tiny nitrogen and oxygen molecules, short blue waves bounce in every direction.
    Direction: Long `650 nm` red wave passing straight past tiny air molecules while a short `450 nm` blue wave bounces off them in every direction.
    """
    s = Scene(p, d, a)
    # Labels
    s.text("rlbl", 210, 560, "650 nm", 46, RED, 900)
    s.text("blbl", 210, 990, "450 nm", 46, (56, 189, 248), 900)
    s.enter("rlbl", {"x": -40}, at=0.2, dur=0.4)
    s.enter("blbl", {"x": -40}, at=0.4, dur=0.4)

    # Long red wave (2.5 cycles across 820px) passing straight past molecules
    red_d = _wave_path(130, 680, 820, 44, 2.5, steps=60)
    s.add(f'<path id="{s.id("rwave")}" d="{red_d}" fill="none" stroke="{HEX_RED}" stroke-width="12" '
          f'stroke-linecap="round" stroke-dasharray="1050" stroke-dashoffset="1050"/>')
    s.draw("rwave", 1050, at=0.3, dur=1.6, ease="power1.inOut")

    # Molecules in red lane (red passes right past)
    for i, (mx, my) in enumerate([(520, 635), (690, 725)]):
        s.add(f'<circle id="{s.id(f"rm{i}")}" cx="{mx}" cy="{my}" r="16" fill="rgba(255,255,255,0.22)" stroke="#ffffff" stroke-width="3"/>')
        s.enter(f"rm{i}", {"scale": 0, "svgOrigin": f"{mx} {my}"}, at=0.5 + i * 0.15, dur=0.35)

    # Short blue wave entering to hit central molecule cluster
    blue_d = _wave_path(130, 1110, 410, 32, 4.5, steps=60)
    s.add(f'<path id="{s.id("bwave")}" d="{blue_d}" fill="none" stroke="{HEX_SKY}" stroke-width="12" '
          f'stroke-linecap="round" stroke-dasharray="700" stroke-dashoffset="700" {s.glow}/>')
    s.draw("bwave", 700, at=1.1, dur=1.2, ease="power2.out")

    # Central nitrogen/oxygen molecules in blue lane
    s.add(f'<g id="{s.id("bmol")}">'
          f'<circle cx="536" cy="1110" r="22" fill="rgba(56,189,248,0.25)" stroke="#ffffff" stroke-width="4"/>'
          f'<circle cx="568" cy="1110" r="22" fill="rgba(56,189,248,0.25)" stroke="#ffffff" stroke-width="4"/>'
          f'</g>')
    s.text("moltxt", 435, 1215, "N2 / O2", 34, WHITE, 800)
    s.enter("bmol", {"scale": 0.2, "svgOrigin": "552 1110"}, at=0.8, dur=0.45, ease="back.out(2)")
    s.enter("moltxt", {"opacity": 0}, at=0.95, dur=0.4)

    # Scattered blue rays bouncing in every direction
    scatter_at = max(2.2, d * 0.38)
    angles = (-135, -75, -25, 25, 75, 135)
    for idx, ang_deg in enumerate(angles):
        ang = math.radians(ang_deg)
        x1 = 552 + 34 * math.cos(ang)
        y1 = 1110 + 34 * math.sin(ang)
        x2 = 552 + 280 * math.cos(ang)
        y2 = 1110 + 280 * math.sin(ang)
        s.arrow(f"sc{idx}", x1, y1, x2, y2, color=(56, 189, 248), width=8)
        s.enter(f"sc{idx}", {"scale": 0.1, "svgOrigin": f"{x1:.0f} {y1:.0f}"}, at=scatter_at + idx * 0.08, dur=0.5, ease="back.out(1.7)")
        s.loop(f"sc{idx}", {"opacity": 0.45}, 0.65, at=scatter_at + 0.7 + idx * 0.05)

    # Flash on impact
    s.add(f'<circle id="{s.id("flash")}" cx="552" cy="1110" r="40" fill="none" stroke="{HEX_SKY}" stroke-width="8" opacity="0"/>')
    s.from_to("flash", {"scale": 0.4, "opacity": 0.9, "svgOrigin": "552 1110"},
              {"scale": 3.0, "opacity": 0, "svgOrigin": "552 1110"}, at=scatter_at, dur=0.7)
    return s.build()


def scene_5(p, d, a, sc):
    """23-29s THE_BIG_REVEAL
    VO: Here's the secret: blue light scatters over five times more than red light—filling the sky.
    Direction: Comparison meter showing blue scattering jumping `5×` higher than red as blue light fills the atmosphere.
    """
    s = Scene(p, d, a)
    # Atmospheric glow ring behind meter
    s.add(f'<circle id="{s.id("atmo")}" cx="540" cy="920" r="390" fill="rgba(56,189,248,0.12)" '
          f'stroke="rgba(56,189,248,0.45)" stroke-width="6" opacity="0"/>')

    # Baseline
    s.add('<line x1="200" y1="1280" x2="880" y2="1280" stroke="rgba(255,255,255,0.5)" stroke-width="6"/>')

    # Red bar (1x = 120px)
    s.add(f'<rect id="{s.id("rbar")}" x="280" y="1160" width="160" height="120" rx="18" fill="{HEX_RED}"/>')
    s.text("rlbl", 360, 1345, "RED", 44, RED, 900)
    s.text("rval", 360, 1125, "1x", 52, RED, 900)
    s.enter("rbar", {"scaleY": 0, "transformOrigin": "50% 100%"}, at=0.25, dur=0.6)
    s.enter("rval", {"y": 30}, at=0.5, dur=0.4)

    # Blue bar (5x+ = 620px)
    s.add(f'<rect id="{s.id("bbar")}" x="640" y="660" width="160" height="620" rx="18" fill="{HEX_SKY}" {s.glow}/>')
    s.text("blbl", 720, 1345, "BLUE", 44, (56, 189, 248), 900)
    s.counter("bval", 720, 620, 5, at=0.7, dur=max(1.2, d * 0.45), suffix="x", size=86, color=(56, 189, 248), start=1)
    s.enter("bbar", {"scaleY": 0, "transformOrigin": "50% 100%"}, at=0.7, dur=max(1.2, d * 0.45), ease="power3.out")

    # Blue atmosphere particles filling the sky
    fill_at = max(1.6, d * 0.48)
    s.to("atmo", {"opacity": 1, "scale": 1.04, "svgOrigin": "540 920"}, at=fill_at, dur=0.8)
    s.loop("atmo", {"opacity": 0.65}, 0.9, at=fill_at + 0.8)
    for idx in range(8):
        ang = idx * (2 * math.pi / 8)
        px = 540 + 350 * math.cos(ang)
        py = 920 + 350 * math.sin(ang)
        s.add(f'<circle id="{s.id(f"p{idx}")}" cx="{px:.0f}" cy="{py:.0f}" r="14" fill="{HEX_SKY}" opacity="0"/>')
        s.to(f"p{idx}", {"opacity": 0.9}, at=fill_at + idx * 0.06, dur=0.35)
        s.loop(f"p{idx}", {"scale": 1.5, "svgOrigin": f"{px:.0f} {py:.0f}"}, 0.8, at=fill_at + 0.5)
    return s.build()


def scene_6(p, d, a, sc):
    """29-34s REAL_WORLD_APPLICATION
    VO: At sunset, light travels further, scattering blue away and leaving glowing red skies.
    Direction: Low horizon sun sending a long beam through a thick atmosphere layer, scattering blue upward while red-orange reaches the viewer.
    """
    s = Scene(p, d, a)
    s.define(
        f'<linearGradient id="{s.id("sunsetg")}" x1="0%" y1="0%" x2="100%" y2="0%">'
        f'<stop offset="0%" stop-color="#ffffff"/>'
        f'<stop offset="45%" stop-color="{HEX_ORANGE}"/>'
        f'<stop offset="100%" stop-color="{HEX_RED}"/>'
        f'</linearGradient>'
    )
    # Thick curved atmosphere layer & Earth horizon
    s.add(f'<path id="{s.id("atmo")}" d="M60 1120 Q540 930 1020 1120 L1020 1280 Q540 1090 60 1280 Z" '
          f'fill="rgba(56,189,248,0.16)" stroke="rgba(56,189,248,0.45)" stroke-width="4"/>')
    s.add(f'<path id="{s.id("earth")}" d="M60 1280 Q540 1090 1020 1280 L1020 1440 L60 1440 Z" fill="#1e293b"/>')
    s.enter("atmo", {"opacity": 0}, at=0.1, dur=0.5)

    # Low horizon sun on left
    s.add(f'<circle id="{s.id("sun")}" cx="170" cy="1080" r="74" fill="{HEX_ORANGE}" {s.glow}/>')
    s.enter("sun", {"scale": 0.3, "svgOrigin": "170 1080"}, at=0.15, dur=0.5, ease="back.out(2)")

    # Long beam through thick atmosphere to viewer on right
    s.add(f'<path id="{s.id("beam")}" d="M235 1070 L880 1140" stroke="url(#{s.id("sunsetg")})" stroke-width="20" '
          f'stroke-linecap="round" stroke-dasharray="680" stroke-dashoffset="680"/>')
    s.draw("beam", 680, at=0.45, dur=1.4, ease="power2.out")

    # Blue scattering upward along the path
    for idx, bx in enumerate((360, 490, 620)):
        by = 1082 + idx * 14
        s.arrow(f"bs{idx}", bx, by, bx - 20 + idx * 15, by - 220, color=(56, 189, 248), width=8)
        s.enter(f"bs{idx}", {"scale": 0.1, "svgOrigin": f"{bx} {by}"}, at=0.8 + idx * 0.25, dur=0.5, ease="back.out(1.8)")
        s.loop(f"bs{idx}", {"y": -18}, 0.8, at=1.5 + idx * 0.2)

    # Viewer eye on right receiving red-orange light
    s.add(f'<g id="{s.id("eye")}">'
          f'<path d="M840 1140 Q895 1095 950 1140 Q895 1185 840 1140 Z" fill="rgba(239,68,68,0.25)" stroke="#ffffff" stroke-width="6"/>'
          f'<circle cx="895" cy="1140" r="18" fill="{HEX_RED}"/>'
          f'</g>')
    s.enter("eye", {"scale": 0.3, "svgOrigin": "895 1140"}, at=0.6, dur=0.5, ease="back.out(2)")
    s.loop("sun", {"scale": 1.07, "svgOrigin": "170 1080"}, 1.0, at=1.2)
    return s.build()


def scene_7(p, d, a, sc):
    """34-38s STRONG_CLOSING
    VO: The sky isn't blue—it's scattered white sunlight reaching your eyes.
    Direction: Next-episode card.
    """
    s = Scene(p, d, a)
    # White sunray from top-left scattering blue toward viewer eye
    s.add(f'<line id="{s.id("wray")}" x1="180" y1="540" x2="540" y2="740" stroke="#ffffff" stroke-width="18" '
          f'stroke-linecap="round" stroke-dasharray="430" stroke-dashoffset="430" {s.glow}/>')
    s.draw("wray", 430, at=0.1, dur=0.55)

    for idx, (x2, y2) in enumerate(((430, 930), (540, 930), (650, 930))):
        s.arrow(f"ray{idx}", 540, 740, x2, y2, color=(56, 189, 248), width=9)
        s.enter(f"ray{idx}", {"scale": 0.2, "svgOrigin": "540 740"}, at=0.55 + idx * 0.1, dur=0.45)

    s.add(f'<g id="{s.id("eye")}">'
          f'<path d="M430 1010 Q540 935 650 1010 Q540 1085 430 1010 Z" fill="rgba(56,189,248,0.22)" stroke="#ffffff" stroke-width="8"/>'
          f'<circle cx="540" cy="1010" r="28" fill="{HEX_SKY}"/>'
          f'</g>')
    s.enter("eye", {"scale": 0.3, "svgOrigin": "540 1010"}, at=0.4, dur=0.5, ease="back.out(2)")

    # Next-episode card
    s.add(f'<g id="{s.id("card")}">'
          f'<rect x="190" y="1180" width="700" height="165" rx="28" fill="rgba(15,23,42,0.85)" '
          f'stroke="{HEX_SKY}" stroke-width="5" {s.glow}/>'
          f'</g>')
    s.text("nxt", 540, 1245, "NEXT EPISODE", 34, (56, 189, 248), 800)
    s.text("sub", 540, 1305, "RED SUNSETS", 48, WHITE, 900)
    s.enter("card", {"y": 60}, at=0.8, dur=0.5, ease="power3.out")
    s.enter("nxt", {"y": 60}, at=0.8, dur=0.5, ease="power3.out")
    s.enter("sub", {"y": 60}, at=0.8, dur=0.5, ease="power3.out")
    s.loop("card", {"scale": 1.02, "svgOrigin": "540 1262"}, 0.9, at=1.6)
    return s.build()
