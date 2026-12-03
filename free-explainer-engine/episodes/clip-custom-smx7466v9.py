"""Bespoke animations for clip-custom-smx7466v9: How Friction Actually Works

One function per scene, written from that scene's visual direction. Kit and rules: engine/visuals/kit.py
"""
from engine.visuals.kit import BLUE, GREEN, ORANGE, RED, WHITE, YEL, Scene, math  # noqa: F401

HEX_RED = "#ef4444"
HEX_ORANGE = "#f97316"
HEX_GREEN = "#34d399"
HEX_BLUE = "#38bdf8"
HEX_YEL = "#facc15"
HEX_SLATE = "#334155"


def _sawtooth_path(x0: float, y0: float, w: float, peaks: int, amp: float, up: bool = True) -> str:
    """Deterministic jagged surface path."""
    step = w / peaks
    pts = [f"M{x0:.1f} {y0:.1f}"]
    sign = -1 if up else 1
    for i in range(peaks):
        xm = x0 + (i + 0.5) * step
        xe = x0 + (i + 1) * step
        h = amp * (0.65 + 0.35 * ((i * 7 + 3) % 5) / 4.0)
        pts.append(f"L{xm:.1f} {y0 + sign * h:.1f} L{xe:.1f} {y0:.1f}")
    return " ".join(pts)


def scene_1(p, d, a, sc):
    """0-4s HOOK
    VO: Mirror-smooth steel isn't actually flat—microscopic ridges lock together and fight your push.
    Direction: A mirror-smooth steel block zooms in to reveal jagged microscopic peaks interlocking with the surface below.
    """
    s = Scene(p, d, a)
    s.define(
        f'<linearGradient id="{s.id("steel")}" x1="0" y1="0" x2="1" y2="1">'
        '<stop offset="0%" stop-color="#e2e8f0"/><stop offset="45%" stop-color="#94a3b8"/>'
        '<stop offset="100%" stop-color="#475569"/></linearGradient>'
        f'<clipPath id="{s.id("lens-clip")}"><circle cx="540" cy="960" r="245"/></clipPath>'
    )
    # Macro mirror-smooth steel block on flat plate
    s.add(
        f'<g id="{s.id("macro")}">'
        '<rect x="140" y="1020" width="800" height="44" rx="10" fill="#475569"/>'
        f'<rect id="{s.id("block")}" x="330" y="750" width="420" height="270" rx="18" fill="url(#{s.id("steel")})" stroke="#f8fafc" stroke-width="4"/>'
        '<line x1="370" y1="785" x2="540" y2="785" stroke="rgba(255,255,255,0.75)" stroke-width="8" stroke-linecap="round"/>'
        '</g>'
    )
    # Magnifying lens revealing interlocking microscopic ridges
    up_teeth = _sawtooth_path(260, 930, 560, 10, 58, up=False) + " L820 710 L260 710 Z"
    lo_teeth = _sawtooth_path(260, 995, 560, 10, 58, up=True) + " L820 1220 L260 1220 Z"
    s.add(
        f'<g id="{s.id("lens")}" opacity="0">'
        f'<g clip-path="url(#{s.id("lens-clip")})">'
        '<circle cx="540" cy="960" r="245" fill="#0f172a"/>'
        f'<path id="{s.id("lo-r")}" d="{lo_teeth}" fill="#64748b" stroke="#cbd5e1" stroke-width="4"/>'
        f'<path id="{s.id("up-r")}" d="{up_teeth}" fill="#94a3b8" stroke="#f8fafc" stroke-width="4"/>'
        + "".join(
            f'<circle id="{s.id(f"hot{i}")}" cx="{315 + i * 112}" cy="962" r="14" fill="{HEX_ORANGE}" opacity="0" {s.glow}/>'
            for i in range(5)
        )
        + "</g>"
        '<circle cx="540" cy="960" r="245" fill="none" stroke="#f8fafc" stroke-width="12"/>'
        '<line x1="715" y1="1135" x2="860" y2="1280" stroke="#cbd5e1" stroke-width="24" stroke-linecap="round"/>'
        "</g>"
    )
    s.arrow("push", 120, 885, 295, 885, YEL, width=14)
    s.enter("macro", {"y": 40}, at=0.05, dur=0.45)
    s.enter("push", {"x": -80}, at=0.25, dur=0.4)
    s.enter("lens", {"scale": 0.25, "svgOrigin": "540 960"}, at=d * 0.24, dur=0.55, ease="back.out(1.6)")
    # Teeth lock and strain against the push
    for i in range(5):
        s.to(f"hot{i}", {"opacity": 0.95}, at=d * 0.42 + i * 0.04, dur=0.25)
    s.loop("up-r", {"x": 10}, cycle=0.14, at=d * 0.45, ease="sine.inOut")
    s.loop("push", {"x": 14}, cycle=0.14, at=d * 0.45, ease="sine.inOut")
    return s.build()


def scene_2(p, d, a, sc):
    """4-9s RELATABLE_CONNECTION
    VO: You feel that grip every time your sneakers bite pavement or car brakes lock.
    Direction: A sneaker sole grips textured pavement on the left while a spinning brake rotor clamps shut on the right.
    """
    s = Scene(p, d, a)
    s.add('<line x1="540" y1="470" x2="540" y2="1380" stroke="rgba(255,255,255,0.22)" stroke-width="4" stroke-dasharray="14 12"/>')

    # Left: Sneaker sole biting textured pavement
    pave = _sawtooth_path(75, 1170, 410, 12, 22, up=True) + " L485 1270 L75 1270 Z"
    s.add(f'<path d="{pave}" fill="#475569" stroke="#94a3b8" stroke-width="3"/>')
    s.add(
        f'<g id="{s.id("shoe")}">'
        '<path d="M110 930 L270 930 L345 1030 L455 1045 C470 1050 475 1085 450 1095 L110 1095 Z" fill="#38bdf8" stroke="#f8fafc" stroke-width="6"/>'
        '<path d="M110 1095 L455 1095 L455 1125 L420 1125 L405 1145 L375 1125 L340 1125 L325 1145 L295 1125 L260 1125 L245 1145 L215 1125 L180 1125 L165 1145 L135 1125 L110 1125 Z" fill="#f8fafc"/>'
        "</g>"
    )
    s.add(f'<rect id="{s.id("grip-glow")}" x="115" y="1140" width="335" height="22" rx="11" fill="{HEX_GREEN}" opacity="0" {s.glow}/>')
    s.text("lbl-l", 280, 620, "SNEAKER GRIP", 40, GREEN, 800)

    # Right: Spinning brake rotor + clamping caliper
    cx, cy = 795, 930
    rotor_holes = "".join(
        f'<circle cx="{cx + 105 * math.cos(k * math.pi / 4):.1f}" cy="{cy + 105 * math.sin(k * math.pi / 4):.1f}" r="14" fill="#0f172a"/>'
        for k in range(8)
    )
    s.add(
        f'<g id="{s.id("rotor")}">'
        f'<circle cx="{cx}" cy="{cy}" r="165" fill="#94a3b8" stroke="#e2e8f0" stroke-width="8"/>'
        f'<circle cx="{cx}" cy="{cy}" r="52" fill="#1e293b" stroke="#cbd5e1" stroke-width="6"/>'
        f'{rotor_holes}</g>'
    )
    s.add(
        f'<g id="{s.id("caliper")}">'
        f'<path d="M{cx - 55} {cy - 195} L{cx + 55} {cy - 195} L{cx + 68} {cy - 110} L{cx - 68} {cy - 110} Z" fill="{HEX_RED}" stroke="#fecaca" stroke-width="5"/>'
        "</g>"
    )
    s.add(f'<circle id="{s.id("heat")}" cx="{cx}" cy="{cy - 145}" r="48" fill="{HEX_ORANGE}" opacity="0" {s.glow}/>')
    s.text("lbl-r", 795, 620, "BRAKE LOCK", 40, RED, 800)

    # Animations
    s.enter("lbl-l", {"y": -20}, at=0.1, dur=0.4)
    s.enter("lbl-r", {"y": -20}, at=0.25, dur=0.4)
    s.from_to("shoe", {"y": -110, "rotation": -10, "svgOrigin": "280 1040"}, {"y": 24, "rotation": 0}, at=0.2, dur=d * 0.3, ease="power2.in")
    s.to("grip-glow", {"opacity": 0.9}, at=0.2 + d * 0.28, dur=0.25)
    s.loop("shoe", {"x": 8}, cycle=0.45, at=d * 0.55)

    s.to("rotor", {"rotation": 540, "svgOrigin": f"{cx} {cy}"}, at=0.0, dur=d * 0.58, ease="none")
    s.from_to("caliper", {"y": -42}, {"y": 6}, at=d * 0.48, dur=0.28, ease="power3.in")
    s.to("heat", {"opacity": 0.85}, at=d * 0.54, dur=0.2)
    s.loop("caliper", {"x": 4}, cycle=0.1, at=d * 0.62, until=d * 0.95)
    return s.build()


def scene_3(p, d, a, sc):
    """9-14s CURIOSITY_BUILD_UP
    VO: So why can a heavy block slide easier once it finally starts moving?
    Direction: A force arrow pushes a heavy block, stalling against a tall red bar before breaking loose into motion.
    """
    s = Scene(p, d, a)
    # Track
    s.add('<rect x="90" y="1060" width="900" height="24" rx="12" fill="#475569"/>')
    # Heavy block
    s.add(
        f'<g id="{s.id("blk")}">'
        '<rect x="260" y="830" width="240" height="230" rx="20" fill="#64748b" stroke="#f8fafc" stroke-width="7"/>'
        '<line x1="295" y1="870" x2="465" y2="870" stroke="#94a3b8" stroke-width="10" stroke-linecap="round"/>'
        "</g>"
    )
    # Tall red static barrier bar
    s.add(f'<rect id="{s.id("bar")}" x="520" y="690" width="56" height="370" rx="14" fill="{HEX_RED}" {s.glow}/>')
    s.text("bar-lbl", 548, 645, "STATIC", 36, RED, 800)
    s.arrow("force", 100, 945, 245, 945, YEL, width=16)
    s.text("qmark", 540, 520, "WHY EASIER?", 54, YEL, 900)

    s.enter("qmark", {"scale": 0.5, "svgOrigin": "540 520"}, at=0.1, dur=0.45, ease="back.out(2)")
    s.enter("force", {"x": -60}, at=0.2, dur=0.4)
    # Strain against red barrier
    s.loop("blk", {"x": 8}, cycle=0.12, at=0.45, until=d * 0.56)
    s.loop("force", {"x": 12}, cycle=0.12, at=0.45, until=d * 0.56)
    # Break loose! Red bar drops into short green sliding bar, block glides right
    s.to("bar", {"scaleY": 0.25, "fill": HEX_GREEN, "transformOrigin": "50% 100%"}, at=d * 0.58, dur=0.35, ease="power3.out")
    s.to("bar-lbl", {"opacity": 0}, at=d * 0.56, dur=0.2)
    s.to("blk", {"x": 360}, at=d * 0.62, dur=d * 0.35, ease="power2.out")
    s.to("force", {"x": 360}, at=d * 0.62, dur=d * 0.35, ease="power2.out")
    return s.build()


def scene_4(p, d, a, sc):
    """14-23s CORE_EXPLANATION
    VO: Two surfaces touch only at tiny high spots called asperities. At rest, those peaks weld together—static friction. Pushing harder breaks them free.
    Direction: Magnified asperity peaks press together and form glowing micro-welds, then shear apart as the upper block slides right.
    """
    s = Scene(p, d, a)
    # Lower plate with 4 distinct asperity peaks
    lo_d = "M90 1200 L90 1050 L210 1050 L270 910 L330 1050 L450 1050 L510 910 L570 1050 L690 1050 L750 910 L810 1050 L990 1050 L990 1200 Z"
    up_d = "M90 610 L990 610 L990 760 L810 760 L750 900 L690 760 L570 760 L510 900 L450 760 L330 760 L270 900 L210 760 L90 760 Z"
    s.add(f'<path id="{s.id("lo")}" d="{lo_d}" fill="#475569" stroke="#cbd5e1" stroke-width="5"/>')
    s.add(f'<path id="{s.id("up")}" d="{up_d}" fill="#64748b" stroke="#f8fafc" stroke-width="5"/>')

    # Glowing micro-weld spots at the 3 touching peaks (x=270, 510, 750, y=905)
    for idx, wx in enumerate((270, 510, 750)):
        s.add(f'<circle id="{s.id(f"w{idx}")}" cx="{wx}" cy="905" r="24" fill="{HEX_ORANGE}" opacity="0" {s.glow}/>')
        s.add(f'<circle id="{s.id(f"sp{idx}")}" cx="{wx}" cy="905" r="40" fill="none" stroke="{HEX_YEL}" stroke-width="6" opacity="0"/>')

    s.text("lbl-asp", 540, 535, "ASPERITIES", 48, BLUE, 900)
    s.text("lbl-weld", 540, 1295, "MICRO-WELDS", 44, ORANGE, 800)
    s.arrow("push", 70, 685, 220, 685, YEL, width=14)

    # Sequence timed to narration
    s.from_to("up", {"y": -70}, {"y": 0}, at=0.15, dur=d * 0.22, ease="power2.out")
    s.enter("lbl-asp", {"y": -20}, at=0.25, dur=0.45)
    # Welds form at rest
    for idx in range(3):
        s.to(f"w{idx}", {"opacity": 0.95, "scale": 1.15, "svgOrigin": f"{270 + idx * 240} 905"}, at=d * 0.34 + idx * 0.06, dur=0.35)
    s.enter("lbl-weld", {"y": 20}, at=d * 0.38, dur=0.4)
    # Push arrow enters & strains
    s.enter("push", {"x": -60}, at=d * 0.56, dur=0.35)
    s.loop("up", {"x": 8}, cycle=0.1, at=d * 0.6, until=d * 0.72)
    # Shear & break free!
    for idx in range(3):
        wx = 270 + idx * 240
        s.from_to(f"sp{idx}", {"scale": 0.3, "opacity": 1, "svgOrigin": f"{wx} 905"}, {"scale": 1.6, "opacity": 0}, at=d * 0.72, dur=0.4)
        s.to(f"w{idx}", {"opacity": 0}, at=d * 0.73, dur=0.2)
    s.to("up", {"x": 210}, at=d * 0.74, dur=d * 0.24, ease="power2.out")
    s.to("push", {"x": 210}, at=d * 0.74, dur=d * 0.24, ease="power2.out")
    return s.build()


def scene_5(p, d, a, sc):
    """23-29s THE_BIG_REVEAL
    VO: But here's the twist: moving peaks skim the tops, dropping sliding friction by about 25%.
    Direction: Upper surface peaks skim across lower peaks while a friction gauge drops by `25%` from `1.00` to `0.75`.
    """
    s = Scene(p, d, a)
    # Skimming peaks in upper half
    lo_skim = _sawtooth_path(120, 820, 840, 12, 46, up=True) + " L960 880 L120 880 Z"
    up_skim = _sawtooth_path(140, 725, 520, 7, 42, up=False) + " L660 600 L140 600 Z"
    s.add(f'<path d="{lo_skim}" fill="#475569" stroke="#94a3b8" stroke-width="4"/>')
    s.add(f'<path id="{s.id("skim")}" d="{up_skim}" fill="#38bdf8" stroke="#e0f2fe" stroke-width="4"/>')
    s.add(f'<line id="{s.id("trail")}" x1="160" y1="772" x2="900" y2="772" stroke="{HEX_GREEN}" stroke-width="6" stroke-dasharray="16 12" opacity="0.7"/>')

    # Friction gauge bar in lower half
    s.add('<rect x="190" y="1060" width="700" height="64" rx="32" fill="rgba(255,255,255,0.1)" stroke="rgba(255,255,255,0.3)" stroke-width="4"/>')
    s.add(f'<rect id="{s.id("gbar")}" x="200" y="1070" width="680" height="44" rx="22" style="fill:{HEX_ORANGE}" {s.glow}/>')
    s.text("g-lbl", 540, 1010, "FRICTION FORCE", 38, WHITE, 800)
    s.counter("g-val", 420, 1240, 0.75, at=d * 0.38, dur=d * 0.42, start=1.00, decimals=2, size=82, color=GREEN)
    s.text("pct", 690, 1240, "-25%", 72, YEL, 900)
    s.set("pct", {"opacity": 0}, 0)

    # Skim right continuously with gentle crest-bounce
    s.from_to("skim", {"x": -40}, {"x": 260}, at=0.1, dur=d * 0.85, ease="none")
    s.loop("skim", {"y": -14}, cycle=0.22, at=0.15)
    # Gauge drops from 100% to 75%
    s.from_to("gbar", {"scaleX": 1.0, "transformOrigin": "0% 50%"}, {"scaleX": 0.75, "fill": HEX_GREEN, "transformOrigin": "0% 50%"},
              at=d * 0.38, dur=d * 0.42, ease="power2.out")
    s.enter("pct", {"scale": 0.4, "svgOrigin": "690 1240"}, at=d * 0.58, dur=0.4, ease="back.out(2.2)")
    return s.build()


def scene_6(p, d, a, sc):
    """29-34s REAL_WORLD_APPLICATION
    VO: That's why anti-lock brakes pulse—keeping tires rolling on peak grip instead of skidding.
    Direction: An anti-lock brake wheel pulses rapidly, keeping tire tread in the green grip zone instead of skidding.
    """
    s = Scene(p, d, a)
    # Road
    s.add('<rect x="80" y="1140" width="580" height="22" rx="11" fill="#475569"/>')
    # Tire + spokes wheel
    wx, wy = 360, 920
    spokes = "".join(
        f'<line x1="{wx}" y1="{wy}" x2="{wx + 125 * math.cos(k * math.pi / 3):.1f}" y2="{wy + 125 * math.sin(k * math.pi / 3):.1f}" stroke="#cbd5e1" stroke-width="10" stroke-linecap="round"/>'
        for k in range(6)
    )
    s.add(
        f'<g id="{s.id("wheel")}">'
        f'<circle cx="{wx}" cy="{wy}" r="210" fill="#1e293b" stroke="#94a3b8" stroke-width="16" stroke-dasharray="28 14"/>'
        f'<circle cx="{wx}" cy="{wy}" r="135" fill="#0f172a" stroke="#e2e8f0" stroke-width="8"/>'
        f'{spokes}<circle cx="{wx}" cy="{wy}" r="34" fill="#e2e8f0"/></g>'
    )
    # Pulsing brake pad
    s.add(f'<rect id="{s.id("pad")}" x="{wx + 115}" y="{wy - 65}" width="46" height="130" rx="12" fill="{HEX_ORANGE}" {s.glow}/>')
    s.text("abs-lbl", 360, 620, "ABS PULSING", 42, GREEN, 900)

    # Vertical Grip Meter on the right
    mx, my, mw, mh = 770, 660, 90, 500
    s.add(f'<rect x="{mx}" y="{my}" width="{mw}" height="{mh}" rx="24" fill="rgba(255,255,255,0.08)" stroke="#94a3b8" stroke-width="5"/>')
    s.add(f'<rect x="{mx + 10}" y="{my + 35}" width="{mw - 20}" height="185" rx="14" fill="{HEX_GREEN}" opacity="0.85"/>')
    s.add(f'<rect x="{mx + 10}" y="{my + 360}" width="{mw - 20}" height="125" rx="14" fill="{HEX_RED}" opacity="0.8"/>')
    s.text("pk-lbl", mx + 45, my - 35, "PEAK GRIP", 32, GREEN, 800)
    s.text("sk-lbl", mx + 45, my + mh + 55, "SKID", 32, RED, 800)
    s.add(f'<polygon id="{s.id("ptr")}" points="{mx - 42},{my + 125} {mx - 6},{my + 105} {mx - 6},{my + 145}" fill="{HEX_YEL}"/>')

    # Wheel keeps rolling while ABS pad pulses rapidly and pointer stays in green zone
    s.to("wheel", {"rotation": 720, "svgOrigin": f"{wx} {wy}"}, at=0.0, dur=d, ease="none")
    s.loop("pad", {"x": -18, "fill": HEX_RED}, cycle=0.18, at=0.2)
    s.loop("ptr", {"y": 55}, cycle=0.18, at=0.2)
    return s.build()


def scene_7(p, d, a, sc):
    """34-38s STRONG_CLOSING
    VO: Friction isn't a flaw—it's the microscopic grip that lets us move.
    Direction: Microscopic peaks lock and launch a runner forward, fading into a next-episode card.
    """
    s = Scene(p, d, a)
    # Ground with glowing grip teeth
    teeth = _sawtooth_path(120, 1130, 840, 16, 22, up=True)
    s.add(f'<g id="{s.id("stage")}"><path d="{teeth}" fill="none" stroke="{HEX_GREEN}" stroke-width="7" {s.glow}/>')
    s.icon("person", "runner", 260, 970, 210, WHITE)
    s.add(f'<circle id="{s.id("spark")}" cx="260" cy="1115" r="24" fill="{HEX_YEL}" opacity="0" {s.glow}/></g>')

    # Next-episode card
    s.add(
        f'<g id="{s.id("next")}" opacity="0">'
        '<rect x="190" y="760" width="700" height="320" rx="36" fill="rgba(15,23,42,0.9)" stroke="#38bdf8" stroke-width="6"/>'
        "</g>"
    )
    s.text("n1", 540, 875, "NEXT EPISODE", 38, BLUE, 800)
    s.text("n2", 540, 975, "ANTI-LOCK BRAKES", 54, WHITE, 900)
    s.set("n1", {"opacity": 0}, 0).set("n2", {"opacity": 0}, 0)

    s.enter("runner", {"x": -60}, at=0.05, dur=0.35)
    s.to("spark", {"opacity": 0.95}, at=0.2, dur=0.2)
    s.to("runner", {"x": 520, "y": -15}, at=0.25, dur=d * 0.45, ease="power2.out")
    s.to("spark", {"opacity": 0}, at=0.5, dur=0.25)
    # Transition to next-episode card
    s.to("stage", {"opacity": 0.15}, at=d * 0.52, dur=0.3)
    s.to("next", {"opacity": 1}, at=d * 0.56, dur=0.3)
    s.to("n1", {"opacity": 1}, at=d * 0.60, dur=0.25)
    s.to("n2", {"opacity": 1}, at=d * 0.64, dur=0.25)
    return s.build()
