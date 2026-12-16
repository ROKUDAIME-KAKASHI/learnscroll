"""Bespoke animations for clip-custom-smxeoftrp: Why Fighter Jets Cost Over $80 Million

One function per scene, written from that scene's visual direction. Kit and rules: engine/visuals/kit.py
"""
from engine.visuals.kit import BLUE, GREEN, ORANGE, RED, WHITE, YEL, Scene, math  # noqa: F401

HEX_RED, HEX_ORANGE, HEX_GREEN, HEX_BLUE, HEX_YEL = (
    "#ef4444",
    "#f97316",
    "#34d399",
    "#38bdf8",
    "#facc15",
)


def _fighter_svg(key: str, s: Scene, x: float, y: float, scale: float = 1.0,
                 color: str = "#e2e8f0", flame: bool = True) -> None:
    """Top-down/banked sleek fighter jet silhouette centered near (x, y)."""
    flame_svg = (
        f'<polygon id="{s.id(key + "-flm")}" points="-95,0 -145,-12 -130,0 -145,12" '
        f'fill="{HEX_ORANGE}" opacity="0.9"/>'
        if flame else ""
    )
    s.add(
        f'<g id="{s.id(key)}">'
        f'<g transform="translate({x:.1f},{y:.1f}) scale({scale:.2f})">'
        f'{flame_svg}'
        # twin tail fins & fuselage + swept delta wings
        f'<path d="M115,0 L45,-18 L15,-22 L-55,-92 L-78,-92 L-55,-24 L-92,-28 L-102,-14 '
        f'L-90,0 L-102,14 L-92,28 L-55,24 L-78,92 L-55,92 L15,22 L45,18 Z" '
        f'fill="{color}" stroke="rgba(255,255,255,0.85)" stroke-width="3" stroke-linejoin="round"/>'
        # canopy
        f'<ellipse cx="48" cy="0" rx="26" ry="9" fill="{HEX_BLUE}" opacity="0.85"/>'
        f'</g></g>'
    )


def _airliner_svg(key: str, s: Scene, x: float, y: float, scale: float = 1.0,
                  color: str = "#cbd5e1") -> None:
    """Side/top-ish commercial airliner silhouette centered near (x, y)."""
    s.add(
        f'<g id="{s.id(key)}">'
        f'<g transform="translate({x:.1f},{y:.1f}) scale({scale:.2f})">'
        # fuselage
        f'<path d="M-160,-18 L110,-18 Q170,-18 185,0 Q170,18 110,18 L-145,18 L-175,-48 L-145,-48 L-120,-18 Z" '
        f'fill="{color}" stroke="rgba(255,255,255,0.85)" stroke-width="3" stroke-linejoin="round"/>'
        # swept wing
        f'<path d="M10,8 L-45,78 L-72,78 L-30,8 Z" fill="#94a3b8" stroke="rgba(255,255,255,0.6)" stroke-width="2"/>'
        # cockpit window
        f'<path d="M138,-10 L165,-4 L165,4 L138,4 Z" fill="{HEX_BLUE}"/>'
        f'</g></g>'
    )


def scene_1(p, d, a, sc):
    """0-4s HOOK
    VO: One fighter jet costs over 80 million dollars—not for luxury seats, but pure survival.
    Direction: A sleek fighter jet silhouette banks sharply upward as a price counter climbs to `$80M+`.
    """
    s = Scene(p, d, a)
    # Altitude/speed grid lines
    for i in range(5):
        yy = 620 + i * 165
        s.add(f'<line id="{s.id(f"gl{i}")}" x1="120" y1="{yy}" x2="960" y2="{yy}" '
              f'stroke="rgba(255,255,255,0.08)" stroke-width="3" stroke-dasharray="16 14"/>')
        s.enter(f"gl{i}", {"opacity": 0}, at=0.05 * i, dur=0.3)

    # Contrail curve drawn behind the climbing jet
    s.add(f'<path id="{s.id("trail")}" d="M160,1260 Q400,1120 670,770" fill="none" '
          f'stroke="{HEX_BLUE}" stroke-width="10" stroke-linecap="round" opacity="0.7" '
          f'stroke-dasharray="760" stroke-dashoffset="760" {s.glow}/>')
    s.draw("trail", 760, at=0.15, dur=min(1.6, d * 0.55), ease="power2.out")

    # Fighter jet banking sharply upward
    _fighter_svg("jet", s, 210, 1230, scale=1.55, color="#e2e8f0", flame=True)
    s.set("jet", {"rotation": -15, "svgOrigin": "210 1230"}, 0)
    s.enter("jet", {"opacity": 0, "scale": 0.6, "svgOrigin": "210 1230"}, at=0.0, dur=0.35)
    s.to("jet", {"x": 450, "y": -440, "rotation": -42, "svgOrigin": "210 1230"},
         at=0.2, dur=min(1.7, d * 0.55), ease="power2.out")
    s.loop("jet", {"y": -458}, cycle=0.7, at=min(1.9, d * 0.6))
    s.loop("jet-flm", {"scaleX": 1.35, "opacity": 0.55, "transformOrigin": "100% 50%"}, cycle=0.14, at=0.2, ease="none")

    # Price counter climbing to $80M+
    s.add(f'<rect id="{s.id("pbox")}" x="290" y="455" width="500" height="140" rx="28" '
          f'fill="rgba(15,23,42,0.75)" stroke="{HEX_YEL}" stroke-width="5" {s.glow}/>')
    s.enter("pbox", {"scale": 0.7, "svgOrigin": "540 525"}, at=0.1, dur=0.4, ease="back.out(2)")
    s.counter("price", 500, 548, 80, at=0.25, dur=max(1.4, d * 0.65), prefix="$", suffix="M", size=86, color=YEL)
    s.text("plus", 662, 548, "+", 86, YEL, 900)
    s.enter("plus", {"scale": 0.2, "svgOrigin": "662 520"}, at=0.25 + max(1.4, d * 0.65), dur=0.3, ease="back.out(3)")
    return s.build()


def scene_2(p, d, a, sc):
    """4-9s RELATABLE_CONNECTION
    VO: When you board an airliner, it carries hundreds of people for decades at steady cruise.
    Direction: A wide commercial airliner glides level across the frame, revealing rows of `200+` passenger seats inside.
    """
    s = Scene(p, d, a)
    # Soft drifting clouds
    for i, (cx, cy, w) in enumerate(((220, 620, 210), (780, 560, 250), (320, 1210, 260), (830, 1150, 190))):
        s.add(f'<rect id="{s.id(f"cld{i}")}" x="{cx}" y="{cy}" width="{w}" height="46" rx="23" '
              f'fill="rgba(255,255,255,0.12)"/>')
        s.enter(f"cld{i}", {"opacity": 0}, at=0.1 * i, dur=0.4)
        s.loop(f"cld{i}", {"x": -45}, cycle=1.6 + 0.2 * i, at=0.3, ease="none")

    # Wide commercial airliner fuselage + cutaway cabin
    s.add(f'<g id="{s.id("plane")}">')
    # Wings & tail
    s.add('<path d="M510,820 L380,620 L450,620 L610,820 Z" fill="#64748b"/>'
          '<path d="M510,940 L370,1160 L445,1160 L610,940 Z" fill="#94a3b8" stroke="rgba(255,255,255,0.5)" stroke-width="3"/>'
          '<path d="M165,830 L105,710 L175,710 L245,830 Z" fill="#94a3b8"/>')
    # Main fuselage body
    s.add('<path d="M140,820 L780,820 Q920,820 960,885 Q920,950 780,950 L140,950 Q110,950 110,885 Q110,820 140,820 Z" '
          'fill="#e2e8f0" stroke="#ffffff" stroke-width="6"/>')
    # Cockpit
    s.add(f'<path d="M870,842 L935,868 L935,888 L870,888 Z" fill="{HEX_BLUE}"/>')
    # Cutaway window strip
    s.add(f'<rect id="{s.id("cab")}" x="210" y="844" width="600" height="82" rx="18" '
          f'fill="#0f172a" stroke="{HEX_BLUE}" stroke-width="4"/>')
    s.add('</g>')

    # Rows of passenger seats inside the cutaway (2 rows x 15 seats)
    s.add(f'<g id="{s.id("seats")}">')
    for r in range(2):
        for c in range(15):
            sx = 232 + c * 38
            sy = 858 + r * 34
            s.add(f'<rect id="{s.id(f"st{r}_{c}")}" x="{sx}" y="{sy}" width="24" height="22" rx="5" fill="{HEX_BLUE}"/>')
    s.add('</g>')

    s.enter("plane", {"x": -520}, at=0.1, dur=1.1, ease="power2.out")
    s.enter("seats", {"x": -520}, at=0.1, dur=1.1, ease="power2.out")
    for r in range(2):
        for c in range(15):
            s.enter(f"st{r}_{c}", {"opacity": 0, "scale": 0.2, "svgOrigin": f"{244 + c * 38} {869 + r * 34}"},
                    at=0.8 + c * 0.06 + r * 0.03, dur=0.25)

    s.counter("cnt", 495, 1300, 200, at=0.9, dur=max(1.3, d * 0.45), suffix="+", size=84, color=BLUE)
    s.text("lbl", 540, 1375, "PASSENGER SEATS", 40, WHITE, 800)
    s.enter("lbl", {"y": 20}, at=1.1, dur=0.4)

    # Steady cruise gentle bob
    s.loop("plane", {"y": -10}, cycle=1.2, at=1.3)
    s.loop("seats", {"y": -10}, cycle=1.2, at=1.3)
    return s.build()


def scene_3(p, d, a, sc):
    """9-14s CURIOSITY_BUILD_UP
    VO: So why does a single-seat jet cost almost as much as a giant airliner?
    Direction: A balance scale tips dramatically as a tiny `1-seat` fighter jet matches a huge airliner in cost.
    """
    s = Scene(p, d, a)
    # Central fulcrum stand
    s.add('<polygon points="540,980 480,1260 600,1260" fill="rgba(255,255,255,0.22)" stroke="#fff" stroke-width="5"/>'
          '<rect x="380" y="1260" width="320" height="26" rx="13" fill="rgba(255,255,255,0.75)"/>')

    # Beam group pivoting around (540, 980)
    s.add(f'<g id="{s.id("beam")}">'
          f'<line x1="200" y1="980" x2="880" y2="980" stroke="#fff" stroke-width="14" stroke-linecap="round"/>'
          f'<circle cx="540" cy="980" r="22" fill="{HEX_YEL}"/>'
          f'</g>')

    # Left side: Huge airliner
    s.add(f'<g id="{s.id("leftpan")}">'
          f'<line x1="220" y1="980" x2="220" y2="880" stroke="rgba(255,255,255,0.5)" stroke-width="5"/>'
          f'<rect x="110" y="870" width="220" height="16" rx="8" fill="#cbd5e1"/>')
    _airliner_svg("bigair", s, 220, 810, scale=0.82, color="#cbd5e1")
    s.text("airlbl", 220, 700, "AIRLINER", 38, BLUE, 800)
    s.add('</g>')

    # Right side: Tiny 1-seat fighter jet
    s.add(f'<g id="{s.id("rightpan")}">'
          f'<line x1="860" y1="980" x2="860" y2="880" stroke="rgba(255,255,255,0.5)" stroke-width="5"/>'
          f'<rect x="750" y="870" width="220" height="16" rx="8" fill="#cbd5e1"/>')
    _fighter_svg("tinyjet", s, 860, 815, scale=0.68, color="#f8fafc", flame=False)
    s.text("jetlbl", 860, 700, "1-SEAT JET", 38, YEL, 800)
    s.add('</g>')

    # Initial dramatic tip: airliner heavy on left (-18 deg), then swings to level (0 deg) as cost matches
    s.set("beam", {"rotation": -18, "svgOrigin": "540 980"}, 0)
    s.set("leftpan", {"y": 102}, 0)
    s.set("rightpan", {"y": -102}, 0)

    s.enter("beam", {"opacity": 0}, at=0.05, dur=0.35)
    s.enter("leftpan", {"opacity": 0}, at=0.1, dur=0.35)
    s.enter("rightpan", {"opacity": 0}, at=0.1, dur=0.35)

    # Price tags appear and balance the scale
    s.text("costL", 220, 495, "$80M+", 56, WHITE, 900)
    s.text("costR", 860, 495, "$80M+", 56, YEL, 900)
    s.enter("costL", {"scale": 0.4, "svgOrigin": "220 495"}, at=0.5, dur=0.4, ease="back.out(2)")
    s.enter("costR", {"scale": 0.4, "svgOrigin": "860 495"}, at=0.8, dur=0.4, ease="back.out(2)")

    swing_at = 1.15
    s.to("beam", {"rotation": 4, "svgOrigin": "540 980"}, at=swing_at, dur=0.9, ease="power2.inOut")
    s.to("leftpan", {"y": -22}, at=swing_at, dur=0.9, ease="power2.inOut")
    s.to("rightpan", {"y": 22}, at=swing_at, dur=0.9, ease="power2.inOut")

    s.to("beam", {"rotation": 0, "svgOrigin": "540 980"}, at=swing_at + 0.9, dur=0.6, ease="elastic.out(1, 0.5)")
    s.to("leftpan", {"y": 0}, at=swing_at + 0.9, dur=0.6, ease="elastic.out(1, 0.5)")
    s.to("rightpan", {"y": 0}, at=swing_at + 0.9, dur=0.6, ease="elastic.out(1, 0.5)")

    # Subtle live balance micro-oscillation at the end
    s.loop("beam", {"rotation": 2.5, "svgOrigin": "540 980"}, cycle=1.1, at=swing_at + 1.55)
    s.loop("leftpan", {"y": -12}, cycle=1.1, at=swing_at + 1.55)
    s.loop("rightpan", {"y": 12}, cycle=1.1, at=swing_at + 1.55)
    return s.build()


def scene_4(p, d, a, sc):
    """14-23s CORE_EXPLANATION
    VO: Airliners cruise smoothly, while fighters pull 9 Gs past the speed of sound. Their engines and titanium frames survive extreme heat and crushing force.
    Direction: The fighter jet pulls into a tight loop as a G-meter spikes to `9 G` and shockwaves form at `Mach 1.6+`.
    """
    s = Scene(p, d, a)
    # Tight loop track in upper-left/center
    s.add(f'<circle id="{s.id("looppath")}" cx="350" cy="760" r="190" fill="none" '
          f'stroke="rgba(56,189,248,0.28)" stroke-width="8" stroke-dasharray="18 14"/>')
    s.enter("looppath", {"scale": 0.4, "svgOrigin": "350 760"}, at=0.1, dur=0.5)

    # Fighter jet orbiting the loop
    s.add(f'<g id="{s.id("orb")}">')
    _fighter_svg("loopjet", s, 350, 570, scale=0.85, color="#f8fafc", flame=True)
    s.add('</g>')
    s.enter("orb", {"opacity": 0}, at=0.2, dur=0.3)
    s.to("orb", {"rotation": 360, "svgOrigin": "350 760"}, at=0.3, dur=max(2.0, d * 0.45), ease="power1.inOut")
    s.loop("orb", {"rotation": 720, "svgOrigin": "350 760"}, cycle=2.2, at=0.3 + max(2.0, d * 0.45), ease="none")

    # G-meter gauge (top-right)
    gx, gy, gr = 770, 770, 165
    def pt(frac, rr=gr):
        ang = math.radians(180 + 180 * frac)
        return gx + rr * math.cos(ang), gy + rr * math.sin(ang)
    x0, y0 = pt(0)
    x1, y1 = pt(1)
    arc_len = math.pi * gr
    s.add(f'<path d="M{x0:.0f} {y0:.0f} A{gr} {gr} 0 0 1 {x1:.0f} {y1:.0f}" fill="none" '
          f'stroke="rgba(255,255,255,0.15)" stroke-width="28" stroke-linecap="round"/>')
    s.add(f'<path id="{s.id("garc")}" d="M{x0:.0f} {y0:.0f} A{gr} {gr} 0 0 1 {x1:.0f} {y1:.0f}" fill="none" '
          f'stroke="{HEX_RED}" stroke-width="28" stroke-linecap="round" '
          f'stroke-dasharray="{arc_len:.1f}" stroke-dashoffset="{arc_len:.1f}" {s.glow}/>')
    s.counter("gval", gx, gy - 15, 9, at=0.6, dur=max(1.6, d * 0.4), suffix=" G", size=74, color=RED, start=1)
    s.from_to("garc", {"attr": {"stroke-dashoffset": arc_len}}, {"attr": {"stroke-dashoffset": arc_len * 0.1}},
              at=0.6, dur=max(1.6, d * 0.4), ease="power2.out")

    # Supersonic Mach 1.6+ shockwaves (lower half)
    s.add(f'<g id="{s.id("mach")}">')
    _fighter_svg("mjet", s, 540, 1210, scale=1.25, color="#e2e8f0", flame=True)
    # Shockwave Mach cones
    for k, dx in enumerate((0, 75, 150)):
        op = 0.85 - k * 0.25
        s.add(f'<path id="{s.id(f"sw{k}")}" d="M{370 - dx},1030 L{695 - dx},1210 L{370 - dx},1390" '
              f'fill="none" stroke="{HEX_YEL}" stroke-width="{8 - k * 2}" stroke-linecap="round" opacity="{op}" {s.glow}/>')
        s.enter(f"sw{k}", {"scale": 0.4, "opacity": 0, "svgOrigin": "695 1210"},
                at=max(1.4, d * 0.35) + k * 0.15, dur=0.45, ease="power2.out")
        s.loop(f"sw{k}", {"x": -18, "opacity": 0.25}, cycle=0.45, at=max(2.0, d * 0.45) + k * 0.1, ease="none")
    s.add('</g>')
    s.enter("mjet", {"x": -220}, at=max(1.0, d * 0.25), dur=0.7, ease="power2.out")

    s.text("mlbl", 540, 1420, "MACH 1.6+", 58, YEL, 900)
    s.enter("mlbl", {"scale": 0.5, "svgOrigin": "540 1420"}, at=max(1.8, d * 0.42), dur=0.4, ease="back.out(2)")
    s.loop("mjet", {"y": -8}, cycle=0.35, at=max(2.0, d * 0.45), ease="none")
    return s.build()


def scene_5(p, d, a, sc):
    """23-29s THE_BIG_REVEAL
    VO: But here's the twist—you aren't just buying metal. You're paying for stealth coatings and a flying supercomputer.
    Direction: Radar waves hit the jet's angled skin and scatter away while glowing sensor nodes light up inside the nose cone.
    """
    s = Scene(p, d, a)
    # Stealth fighter profile/planform in center-right
    s.add(f'<g id="{s.id("stealth")}">'
          f'<path d="M840,900 L560,730 L420,620 L340,620 L380,780 L250,750 L230,820 L300,900 '
          f'L230,980 L250,1050 L380,1020 L340,1180 L420,1180 L560,1070 Z" '
          f'fill="#1e293b" stroke="#94a3b8" stroke-width="6" stroke-linejoin="round"/>'
          f'</g>')
    s.enter("stealth", {"x": 120, "opacity": 0}, at=0.1, dur=0.6, ease="power2.out")

    # Incoming radar waves from left that hit angled skin and scatter away
    for i, (ry, ang_y) in enumerate(((810, 520), (900, 610), (990, 1280))):
        hit_x = 520 if i != 1 else 620
        s.add(f'<path id="{s.id(f"in{i}")}" d="M110,{ry} Q180,{ry - 25} 250,{ry} T390,{ry} L{hit_x},{ry}" '
              f'fill="none" stroke="{HEX_RED}" stroke-width="6" stroke-dasharray="500" stroke-dashoffset="500"/>')
        s.add(f'<path id="{s.id(f"out{i}")}" d="M{hit_x},{ry} L{hit_x - 160},{ang_y}" '
              f'fill="none" stroke="{HEX_ORANGE}" stroke-width="5" stroke-dasharray="14 10" opacity="0"/>')
        t0 = 0.45 + i * 0.25
        s.draw(f"in{i}", 500, at=t0, dur=0.65, ease="none")
        s.from_to(f"out{i}", {"opacity": 0.9, "scale": 0.2, "svgOrigin": f"{hit_x} {ry}"},
                  {"opacity": 0.15, "scale": 1.15, "svgOrigin": f"{hit_x} {ry}"}, at=t0 + 0.55, dur=0.65)
        s.loop(f"out{i}", {"opacity": 0.8}, cycle=0.7, at=t0 + 1.25)

    # Glowing sensor nodes & circuit lines inside the nose cone (supercomputer)
    nodes = [(790, 900), (725, 865), (725, 935), (655, 840), (655, 900), (655, 960)]
    edges = [(0, 1), (0, 2), (1, 3), (1, 4), (2, 4), (2, 5)]
    base_t = max(1.4, d * 0.38)
    for k, (a_i, b_i) in enumerate(edges):
        x1, y1 = nodes[a_i]
        x2, y2 = nodes[b_i]
        s.add(f'<line id="{s.id(f"ed{k}")}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" '
              f'stroke="{HEX_BLUE}" stroke-width="5" stroke-dasharray="140" stroke-dashoffset="140" {s.glow}/>')
        s.draw(f"ed{k}", 140, at=base_t + k * 0.12, dur=0.35)

    for k, (nx, ny) in enumerate(nodes):
        s.add(f'<circle id="{s.id(f"nd{k}")}" cx="{nx}" cy="{ny}" r="14" fill="{HEX_BLUE}" {s.glow}/>')
        s.enter(f"nd{k}", {"scale": 0, "svgOrigin": f"{nx} {ny}"}, at=base_t + k * 0.1, dur=0.3, ease="back.out(3)")
        s.loop(f"nd{k}", {"scale": 1.35, "opacity": 0.55, "svgOrigin": f"{nx} {ny}"}, cycle=0.65, at=base_t + 0.7 + k * 0.08)

    s.text("slbl", 540, 1340, "STEALTH + SENSORS", 46, BLUE, 900)
    s.enter("slbl", {"y": 25}, at=base_t + 0.3, dur=0.45)
    return s.build()


def scene_6(p, d, a, sc):
    """29-34s REAL_WORLD_APPLICATION
    VO: Plus, airlines buy thousands of planes, while militaries build only hundreds—splitting massive research bills.
    Direction: A long factory line stamps out `1,000+` airliners on one side while a small bay assembles `100` fighters on the other.
    """
    s = Scene(p, d, a)
    # Top half: Long airliner factory conveyor line (1,000+)
    s.text("top_t", 540, 480, "AIRLINER FACTORY", 42, BLUE, 900)
    s.add('<rect x="110" y="690" width="860" height="24" rx="12" fill="rgba(255,255,255,0.2)"/>')
    for i in range(5):
        ax = 210 + i * 165
        _airliner_svg(f"fa{i}", s, ax, 635, scale=0.42, color="#93c5fd")
        s.enter(f"fa{i}", {"x": -120, "opacity": 0}, at=0.15 + i * 0.18, dur=0.45, ease="power2.out")
        s.loop(f"fa{i}", {"x": 35}, cycle=0.9, at=1.2 + i * 0.05)

    s.counter("cnt_air", 500, 810, 1000, at=0.3, dur=max(1.4, d * 0.5), suffix="+", size=76, color=BLUE)

    # Divider
    s.add('<line x1="140" y1="885" x2="940" y2="885" stroke="rgba(255,255,255,0.18)" stroke-width="4" stroke-dasharray="14 12"/>')

    # Bottom half: Small fighter assembly bay (100)
    s.text("bot_t", 540, 965, "FIGHTER BAY", 42, YEL, 900)
    s.add('<rect x="330" y="1025" width="420" height="220" rx="22" fill="rgba(255,255,255,0.05)" '
          'stroke="rgba(250,204,21,0.5)" stroke-width="5"/>')
    _fighter_svg("fb1", s, 540, 1135, scale=0.95, color="#fde047", flame=False)
    s.enter("fb1", {"scale": 0.4, "svgOrigin": "540 1135"}, at=0.6, dur=0.55, ease="back.out(2)")
    s.loop("fb1", {"scale": 1.04, "svgOrigin": "540 1135"}, cycle=1.1, at=1.2)

    s.counter("cnt_jet", 540, 1345, 100, at=0.7, dur=max(1.2, d * 0.45), size=76, color=YEL)
    s.text("rd", 540, 1415, "HIGH R&D SHARE", 36, ORANGE, 800)
    s.enter("rd", {"y": 20}, at=1.1, dur=0.4)
    return s.build()


def scene_7(p, d, a, sc):
    """34-38s STRONG_CLOSING
    VO: Every dollar in that 80-million-dollar jet buys speed, stealth, and survival.
    Direction: Next-episode card.
    """
    s = Scene(p, d, a)
    # Hero badge card
    s.add(f'<rect id="{s.id("card")}" x="140" y="500" width="800" height="860" rx="44" '
          f'fill="rgba(15,23,42,0.82)" stroke="{HEX_BLUE}" stroke-width="6" {s.glow}/>')
    s.enter("card", {"scale": 0.85, "svgOrigin": "540 930"}, at=0.05, dur=0.45, ease="back.out(1.6)")

    _fighter_svg("hero", s, 540, 660, scale=1.25, color="#f8fafc", flame=True)
    s.enter("hero", {"y": 40, "opacity": 0}, at=0.15, dur=0.45)
    s.loop("hero", {"y": -10}, cycle=1.0, at=0.7)

    # Three pillars: SPEED, STEALTH, SURVIVAL
    pillars = (("p1", 840, "SPEED", BLUE), ("p2", 940, "STEALTH", YEL), ("p3", 1040, "SURVIVAL", RED))
    for k, yy, label, col in pillars:
        s.text(k, 540, yy, label, 64, col, 900)
        s.enter(k, {"scale": 0.6, "svgOrigin": f"540 {yy}"}, at=0.35 + (yy - 840) / 350, dur=0.35, ease="back.out(2.2)")

    # Next-episode teaser at bottom of card
    s.add(f'<rect id="{s.id("nxtbg")}" x="210" y="1160" width="660" height="125" rx="24" '
          f'fill="rgba(56,189,248,0.14)" stroke="{HEX_BLUE}" stroke-width="3"/>')
    s.text("nxt1", 540, 1210, "NEXT EPISODE", 32, BLUE, 800)
    s.text("nxt2", 540, 1258, "STEALTH VS RADAR", 44, WHITE, 900)
    s.enter("nxtbg", {"y": 25}, at=1.1, dur=0.4)
    s.enter("nxt1", {"opacity": 0}, at=1.2, dur=0.3)
    s.enter("nxt2", {"opacity": 0}, at=1.25, dur=0.35)
    s.loop("nxtbg", {"opacity": 0.65}, cycle=0.9, at=1.6)
    return s.build()
