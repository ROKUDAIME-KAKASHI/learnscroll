"""Bespoke animations for clip-custom-smx8pq2o6: Types of Clouds

One function per scene, written from that scene's visual direction. Kit and rules: engine/visuals/kit.py
"""
from engine.visuals.kit import BLUE, GREEN, ORANGE, RED, WHITE, YEL, Scene, math  # noqa: F401

HEX_ICE = "#e0f2fe"
HEX_SKY = "#38bdf8"
HEX_STRATUS = "#94a3b8"
HEX_STORM = "#334155"
HEX_DARK = "#1e293b"


def _cumulus(cx: float, cy: float, scale: float = 1.0, fill: str = "#f8fafc", stroke: str = "#bae6fd") -> str:
    return (
        f'<g transform="translate({cx:.1f},{cy:.1f}) scale({scale:.2f})">'
        f'<path d="M-130 38 C-162 38 -175 -10 -140 -30 C-135 -75 -85 -98 -45 -82 '
        f'C-25 -125 45 -125 65 -78 C108 -90 150 -58 140 -18 C175 0 165 38 130 38 Z" '
        f'fill="{fill}" stroke="{stroke}" stroke-width="6" stroke-linejoin="round"/>'
        "</g>"
    )


def _stratus(x: float, y: float, w: float, fill: str = HEX_STRATUS) -> str:
    return (
        f'<g>'
        f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="34" rx="17" fill="{fill}" opacity="0.9"/>'
        f'<rect x="{x + 36:.1f}" y="{y + 42:.1f}" width="{w - 60:.1f}" height="28" rx="14" fill="{fill}" opacity="0.65"/>'
        f'</g>'
    )


def _ice_crystal(cx: float, cy: float, r: float = 34, color: str = HEX_ICE) -> str:
    lines = []
    for k in range(3):
        ang = math.radians(k * 60)
        dx, dy = r * math.cos(ang), r * math.sin(ang)
        lines.append(
            f'<line x1="{cx - dx:.1f}" y1="{cy - dy:.1f}" x2="{cx + dx:.1f}" y2="{cy + dy:.1f}" '
            f'stroke="{color}" stroke-width="5" stroke-linecap="round"/>'
        )
    return "".join(lines) + f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="7" fill="{color}"/>'


def scene_1(p, d, a, sc):
    """0-4s HOOK
    VO: You see 10 cloud types—yet the highest ones aren't liquid.
    Direction: Altitude ruler climbing past `10` cloud silhouettes, transitioning from soft liquid puffs at the bottom to sharp ice-crystal cirrus wisps at the top.
    """
    s = Scene(p, d, a)
    # Left altitude ruler
    s.add('<line x1="210" y1="500" x2="210" y2="1340" stroke="rgba(255,255,255,0.35)" stroke-width="6" stroke-linecap="round"/>')
    for i in range(10):
        ty = 1310 - i * 88
        s.add(f'<line x1="185" y1="{ty}" x2="235" y2="{ty}" stroke="rgba(255,255,255,0.45)" stroke-width="4"/>')
    s.add(f'<circle id="{s.id("mk")}" cx="210" cy="1310" r="18" fill="{s.rgb(YEL)}" {s.glow}/>')
    s.counter("cnt", 210, 455, 10, at=0.15, dur=max(1.4, d * 0.65), suffix=" TYPES", size=44, color=YEL, start=1)

    # Bottom: liquid cumulus puff
    s.add(f'<g id="{s.id("low")}">{_cumulus(650, 1210, 1.05)}</g>')
    s.text("lbl_liq", 650, 1340, "LIQUID DROPLETS", 36, BLUE, 800)

    # Middle: mid-level puffs
    s.add(f'<g id="{s.id("mid")}">{_cumulus(560, 920, 0.72, "#e2e8f0", "#94a3b8")}{_cumulus(770, 940, 0.58, "#e2e8f0", "#94a3b8")}</g>')

    # Top: sharp ice-crystal cirrus wisps + crystal
    s.add(
        f'<path id="{s.id("w1")}" d="M430 640 Q580 570 790 610" fill="none" stroke="{HEX_ICE}" '
        'stroke-width="10" stroke-linecap="round" stroke-dasharray="400" stroke-dashoffset="400"/>'
        f'<path id="{s.id("w2")}" d="M470 690 Q640 635 840 670" fill="none" stroke="{HEX_ICE}" '
        'stroke-width="7" stroke-linecap="round" stroke-dasharray="400" stroke-dashoffset="400"/>'
    )
    s.add(f'<g id="{s.id("ice")}" {s.glow}>{_ice_crystal(850, 560, 38)}</g>')
    s.text("lbl_ice", 650, 520, "PURE ICE", 44, YEL, 900)

    s.enter("low", {"y": 40}, at=0.1, dur=0.45)
    s.enter("lbl_liq", {"opacity": 0}, at=0.2, dur=0.35)
    s.enter("mid", {"x": 50}, at=0.5, dur=0.45)
    s.to("mk", {"y": -810}, at=0.2, dur=max(1.4, d * 0.65), ease="power2.inOut")
    s.draw("w1", 400, at=d * 0.45, dur=0.6)
    s.draw("w2", 400, at=d * 0.52, dur=0.6)
    s.enter("ice", {"scale": 0.2, "svgOrigin": "850 560"}, at=d * 0.58, dur=0.45, ease="back.out(2.5)")
    s.enter("lbl_ice", {"scale": 0.6, "svgOrigin": "650 520"}, at=d * 0.62, dur=0.4, ease="back.out(2)")
    s.loop("ice", {"rotation": 45, "svgOrigin": "850 560"}, cycle=1.2, at=d * 0.72)
    return s.build()


def scene_2(p, d, a, sc):
    """4-9s RELATABLE_CONNECTION
    VO: Look outside, and each shape above you is a live weather forecast.
    Direction: Window frame looking out at drifting sky clouds transforming into live sun, breeze, and rain forecast icons.
    """
    s = Scene(p, d, a)
    # Sky backdrop inside window
    s.add('<rect x="190" y="490" width="700" height="540" rx="28" fill="rgba(56,189,248,0.14)"/>')
    # Drifting clouds inside window
    s.add(f'<g id="{s.id("c1")}">{_cumulus(380, 690, 0.85)}</g>')
    s.add(f'<g id="{s.id("c2")}">{_stratus(510, 820, 300)}</g>')

    # Window frame + crossbars
    s.add(
        '<rect x="190" y="490" width="700" height="540" rx="28" fill="none" stroke="rgba(255,255,255,0.85)" stroke-width="14"/>'
        '<line x1="540" y1="490" x2="540" y2="1030" stroke="rgba(255,255,255,0.45)" stroke-width="8"/>'
        '<line x1="190" y1="760" x2="890" y2="760" stroke="rgba(255,255,255,0.45)" stroke-width="8"/>'
    )

    # Three live forecast cards below window
    cards = [
        ("sun", 250, "FAIR", YEL),
        ("wind", 540, "BREEZE", BLUE),
        ("rain", 830, "RAIN", ORANGE),
    ]
    for i, (ico, cx, lbl, col) in enumerate(cards):
        s.add(
            f'<rect id="{s.id(f"card{i}")}" x="{cx - 115}" y="1120" width="230" height="230" rx="26" '
            'fill="rgba(255,255,255,0.08)" stroke="rgba(255,255,255,0.28)" stroke-width="4"/>'
        )
        if ico == "rain":
            s.add(
                f'<g id="{s.id(f"ic{i}")}">'
                f'{_cumulus(cx, 1195, 0.36, "#cbd5e1", HEX_SKY)}'
                f'<line x1="{cx - 26}" y1="1222" x2="{cx - 34}" y2="1246" stroke="{HEX_SKY}" stroke-width="6" stroke-linecap="round"/>'
                f'<line x1="{cx}" y1="1222" x2="{cx - 8}" y2="1246" stroke="{HEX_SKY}" stroke-width="6" stroke-linecap="round"/>'
                f'<line x1="{cx + 26}" y1="1222" x2="{cx + 18}" y2="1246" stroke="{HEX_SKY}" stroke-width="6" stroke-linecap="round"/>'
                '</g>'
            )
        else:
            s.icon(ico, f"ic{i}", cx, 1210, 96, col)
        s.text(f"lb{i}", cx, 1315, lbl, 34, WHITE, 800)
        at_t = 0.45 + i * max(0.7, d * 0.22)
        s.enter(f"card{i}", {"y": 50}, at=at_t, dur=0.45)
        s.enter(f"ic{i}", {"scale": 0.3, "svgOrigin": f"{cx} 1210"}, at=at_t + 0.1, dur=0.45, ease="back.out(2)")
        s.enter(f"lb{i}", {"opacity": 0}, at=at_t + 0.15, dur=0.35)
        s.loop(f"ic{i}", {"y": -10}, cycle=1.0 + i * 0.15, at=at_t + 0.6)

    s.enter("c1", {"x": -60}, at=0.1, dur=0.6)
    s.enter("c2", {"x": 60}, at=0.25, dur=0.6)
    s.loop("c1", {"x": 55}, cycle=1.8, at=0.7)
    s.loop("c2", {"x": -55}, cycle=2.0, at=0.85)
    return s.build()


def scene_3(p, d, a, sc):
    """9-14s CURIOSITY_BUILD_UP
    VO: How do just four Latin words decode every cloud in the sky?
    Direction: Four glowing badge cards (`STRATUS`, `CUMULUS`, `CIRRUS`, `NIMBUS`) orbiting a pulsing question mark in the sky.
    """
    s = Scene(p, d, a)
    cx, cy = 540, 920
    s.add(f'<circle id="{s.id("ring")}" cx="{cx}" cy="{cy}" r="110" fill="rgba(250,204,21,0.12)" stroke="{s.rgb(YEL)}" stroke-width="6"/>')
    s.text("qmark", cx, cy + 44, "?", 130, YEL, 900)
    s.enter("ring", {"scale": 0.3, "svgOrigin": f"{cx} {cy}"}, at=0.1, dur=0.5, ease="back.out(2)")
    s.enter("qmark", {"scale": 0.3, "svgOrigin": f"{cx} {cy}"}, at=0.15, dur=0.5, ease="back.out(2.5)")
    s.loop("ring", {"scale": 1.12, "svgOrigin": f"{cx} {cy}"}, cycle=0.9, at=0.7)

    badges = [
        ("STRATUS", "LAYER", 280, 620, HEX_STRATUS),
        ("CUMULUS", "HEAP", 800, 620, "#f8fafc"),
        ("CIRRUS", "WISP", 280, 1220, HEX_ICE),
        ("NIMBUS", "RAIN", 800, 1220, HEX_SKY),
    ]
    for i, (word, mean, bx, by, col) in enumerate(badges):
        s.add(
            f'<line id="{s.id(f"ln{i}")}" x1="{cx}" y1="{cy}" x2="{bx}" y2="{by}" '
            'stroke="rgba(255,255,255,0.22)" stroke-width="4" stroke-dasharray="10 10"/>'
        )
        s.add(
            f'<g id="{s.id(f"bg{i}")}" {s.glow}>'
            f'<rect x="{bx - 165}" y="{by - 82}" width="330" height="164" rx="28" '
            f'fill="rgba(15,23,42,0.88)" stroke="{col}" stroke-width="5"/>'
            '</g>'
        )
        s.text(f"w{i}", bx, by - 8, word, 44, WHITE, 900)
        s.text(f"m{i}", bx, by + 48, mean, 30, YEL, 800)

        t0 = 0.35 + i * max(0.45, (d - 1.2) / 4)
        s.enter(f"ln{i}", {"opacity": 0}, at=t0, dur=0.35)
        s.enter(f"bg{i}", {"scale": 0.4, "svgOrigin": f"{bx} {by}"}, at=t0, dur=0.45, ease="back.out(2)")
        s.enter(f"w{i}", {"y": 15}, at=t0 + 0.08, dur=0.35)
        s.enter(f"m{i}", {"y": 15}, at=t0 + 0.14, dur=0.35)
        s.loop(f"bg{i}", {"y": -14 if i % 2 == 0 else 14}, cycle=1.1 + i * 0.12, at=t0 + 0.55)
    return s.build()


def scene_4(p, d, a, sc):
    """14-23s CORE_EXPLANATION
    VO: Flat stratus blankets sit below 2 kilometers. Puffy cumulus heaps mean fair weather, while icy cirrus wisps curl above 6 kilometers.
    Direction: Three-tier altitude chart: flat stratus sheet below `2 km`, puffy cumulus heap in the middle, and wispy ice-crystal cirrus curling above `6 km`.
    """
    s = Scene(p, d, a)
    # Altitude dividers
    for yy, lbl in ((710, "6 KM"), (1100, "2 KM")):
        s.add(f'<line x1="120" y1="{yy}" x2="960" y2="{yy}" stroke="rgba(255,255,255,0.28)" stroke-width="4" stroke-dasharray="14 10"/>')
        s.text(f"alt{lbl[0]}", 185, yy - 18, lbl, 34, YEL, 900)

    # Tier 1 (< 2 km): Flat Stratus
    s.add(f'<g id="{s.id("st")}">{_stratus(250, 1210, 580)}{_stratus(340, 1300, 440, "#64748b")}</g>')
    s.text("t_st", 540, 1175, "STRATUS", 42, WHITE, 900)
    s.enter("st", {"x": -120}, at=0.2, dur=0.75)
    s.enter("t_st", {"opacity": 0}, at=0.3, dur=0.4)
    s.loop("st", {"x": 30}, cycle=1.8, at=1.0)

    # Tier 2 (2-6 km): Puffy Cumulus + Sun
    s.icon("sun", "sun", 760, 840, 120, YEL)
    s.add(f'<g id="{s.id("cu")}" {s.glow}>{_cumulus(500, 940, 1.15)}</g>')
    s.text("t_cu", 500, 1055, "CUMULUS", 42, WHITE, 900)
    t_cu = max(2.2, d * 0.34)
    s.enter("sun", {"scale": 0.3, "svgOrigin": "760 840"}, at=t_cu, dur=0.5, ease="back.out(2)")
    s.enter("cu", {"scale": 0.4, "svgOrigin": "500 940"}, at=t_cu + 0.1, dur=0.6, ease="back.out(1.8)")
    s.enter("t_cu", {"opacity": 0}, at=t_cu + 0.25, dur=0.4)
    s.loop("cu", {"y": -14}, cycle=1.4, at=t_cu + 0.8)

    # Tier 3 (> 6 km): Icy Cirrus wisps
    s.add(
        f'<path id="{s.id("ci1")}" d="M270 570 Q460 470 720 520 Q800 535 840 495" fill="none" stroke="{HEX_ICE}" '
        'stroke-width="11" stroke-linecap="round" stroke-dasharray="680" stroke-dashoffset="680"/>'
        f'<path id="{s.id("ci2")}" d="M320 635 Q520 555 770 595" fill="none" stroke="{HEX_ICE}" '
        'stroke-width="8" stroke-linecap="round" stroke-dasharray="540" stroke-dashoffset="540"/>'
    )
    s.add(f'<g id="{s.id("cice")}" {s.glow}>{_ice_crystal(840, 560, 32)}</g>')
    s.text("t_ci", 540, 465, "CIRRUS", 42, HEX_ICE, 900)
    t_ci = max(4.5, d * 0.64)
    s.draw("ci1", 680, at=t_ci, dur=0.85)
    s.draw("ci2", 540, at=t_ci + 0.2, dur=0.75)
    s.enter("cice", {"scale": 0.2, "svgOrigin": "840 560"}, at=t_ci + 0.4, dur=0.45, ease="back.out(2.5)")
    s.enter("t_ci", {"opacity": 0}, at=t_ci + 0.2, dur=0.4)
    s.loop("cice", {"rotation": 45, "svgOrigin": "840 560"}, cycle=1.1, at=t_ci + 0.9)
    return s.build()


def scene_5(p, d, a, sc):
    """23-29s THE_BIG_REVEAL
    VO: Here's the twist: add nimbus for rain, and cumulus explodes into a 12-kilometer storm tower.
    Direction: Fair-weather cumulus cloud surging upward with a `NIMBUS` lightning flash into a dark `12 km` cumulonimbus anvil tower with pouring rain.
    """
    s = Scene(p, d, a)
    # Initial fair cumulus at base
    s.add(f'<g id="{s.id("base")}">{_cumulus(540, 1080, 1.1)}</g>')
    s.enter("base", {"scale": 0.5, "svgOrigin": "540 1080"}, at=0.1, dur=0.45, ease="back.out(1.8)")

    # NIMBUS badge + lightning bolt triggers the surge
    s.text("nb", 540, 480, "+ NIMBUS", 52, YEL, 900)
    s.enter("nb", {"y": -30, "scale": 0.6, "svgOrigin": "540 480"}, at=0.5, dur=0.4, ease="back.out(2)")

    # Towering 12 km cumulonimbus anvil (hidden until surge)
    s.add(
        f'<g id="{s.id("anvil")}" opacity="0">'
        '<path d="M220 560 Q540 520 860 560 Q890 650 720 675 L660 1020 Q740 1120 660 1150 '
        'L390 1150 Q310 1120 400 1020 L360 675 Q190 650 220 560 Z" '
        f'fill="{HEX_STORM}" stroke="#94a3b8" stroke-width="8" stroke-linejoin="round"/>'
        '</g>'
    )
    # Lightning bolt
    s.add(
        f'<path id="{s.id("bolt")}" d="M560 920 L495 1070 L555 1070 L505 1230 L615 1030 L550 1030 Z" '
        f'fill="{s.rgb(YEL)}" opacity="0" {s.glow}/>'
    )
    # Pouring rain streaks
    for i, rx in enumerate((380, 450, 520, 610, 680)):
        s.add(f'<line id="{s.id(f"rn{i}")}" x1="{rx}" y1="1165" x2="{rx - 22}" y2="1245" '
              f'stroke="{HEX_SKY}" stroke-width="8" stroke-linecap="round" opacity="0"/>')

    s.counter("km", 840, 540, 12, at=d * 0.32, dur=max(1.0, d * 0.35), suffix=" KM", size=54, color=YEL, start=2)

    surge = max(1.1, d * 0.3)
    s.to("base", {"opacity": 0, "scale": 1.25, "svgOrigin": "540 1080"}, at=surge, dur=0.35)
    s.from_to("anvil", {"opacity": 0, "scaleY": 0.25, "transformOrigin": "50% 100%"},
              {"opacity": 1, "scaleY": 1, "transformOrigin": "50% 100%"}, at=surge, dur=0.85, ease="back.out(1.4)")
    s.to("bolt", {"opacity": 1}, at=surge + 0.55, dur=0.12)
    s.loop("bolt", {"opacity": 0.2}, cycle=0.28, at=surge + 0.7)
    for i in range(5):
        s.to(f"rn{i}", {"opacity": 0.9}, at=surge + 0.65 + i * 0.05, dur=0.15)
        s.loop(f"rn{i}", {"y": 140, "x": -38}, cycle=0.55 + (i % 2) * 0.1, at=surge + 0.8 + i * 0.05)
    return s.build()


def scene_6(p, d, a, sc):
    """29-34s REAL_WORLD_APPLICATION
    VO: Spot a towering anvil or gray stratus early, and you'll predict rain yourself.
    Direction: Observer with binoculars spotting a distant anvil cloud and gray stratus layer as an umbrella pops open ahead of raindrops.
    """
    s = Scene(p, d, a)
    # Distant storm anvil + low gray stratus in upper right
    s.add(
        f'<g id="{s.id("storm")}">'
        '<path d="M510 510 Q700 480 890 510 Q905 570 795 585 L770 730 L610 730 L595 585 Q495 570 510 510 Z" '
        f'fill="{HEX_STORM}" stroke="#94a3b8" stroke-width="6"/>'
        f'{_stratus(460, 745, 440, "#64748b")}'
        '</g>'
    )
    s.enter("storm", {"x": 80}, at=0.1, dur=0.55)

    # Sightlines from observer (bottom-left) to storm
    s.icon("person", "obs", 220, 1260, 150, WHITE)
    s.add(f'<line id="{s.id("eye1")}" x1="270" y1="1170" x2="560" y2="620" stroke="{s.rgb(YEL)}" '
          'stroke-width="5" stroke-dasharray="14 12" opacity="0"/>')
    s.enter("obs", {"x": -40}, at=0.15, dur=0.45)
    s.to("eye1", {"opacity": 0.8}, at=0.45, dur=0.35)

    # Umbrella popping open in center-right before raindrops arrive
    s.add(
        f'<g id="{s.id("umb")}" {s.glow}>'
        '<path d="M480 1120 A160 130 0 0 1 800 1120 Q720 1095 640 1120 Q560 1095 480 1120 Z" '
        f'fill="{s.rgb(BLUE)}" stroke="#e0f2fe" stroke-width="6"/>'
        '<path d="M640 1120 L640 1290 A28 28 0 0 1 584 1290" fill="none" stroke="#f8fafc" stroke-width="10" stroke-linecap="round"/>'
        '</g>'
    )
    s.enter("umb", {"scale": 0.15, "svgOrigin": "640 1140"}, at=max(0.8, d * 0.35), dur=0.5, ease="back.out(2.2)")

    # Raindrops falling toward umbrella
    for i, rx in enumerate((530, 620, 700, 780)):
        s.add(f'<circle id="{s.id(f"dr{i}")}" cx="{rx}" cy="840" r="9" fill="{HEX_SKY}" opacity="0"/>')
        t_drop = max(1.0, d * 0.45) + i * 0.1
        s.to(f"dr{i}", {"opacity": 1}, at=t_drop, dur=0.15)
        s.loop(f"dr{i}", {"y": 210}, cycle=0.65, at=t_drop + 0.1)
    return s.build()


def scene_7(p, d, a, sc):
    """34-38s STRONG_CLOSING
    VO: The sky isn't random—every cloud shape writes the weather ahead.
    Direction: Next-episode card.
    """
    s = Scene(p, d, a)
    # Three cloud silhouettes floating above horizon arc
    s.add(f'<g id="{s.id("c_cu")}" {s.glow}>{_cumulus(540, 650, 1.0)}</g>')
    s.add(f'<g id="{s.id("c_st")}">{_stratus(210, 820, 260, "#94a3b8")}</g>')
    s.add(f'<path id="{s.id("c_ci")}" d="M670 810 Q780 760 890 795" fill="none" stroke="{HEX_ICE}" '
          'stroke-width="10" stroke-linecap="round" stroke-dasharray="280" stroke-dashoffset="280"/>')

    # Next-episode card
    s.add('<rect x="190" y="1060" width="700" height="220" rx="30" fill="rgba(255,255,255,0.08)" stroke="rgba(255,255,255,0.28)" stroke-width="4"/>')
    s.text("next", 540, 1135, "NEXT EPISODE", 34, YEL, 800)
    s.text("ntitle", 540, 1215, "WHY CLOUDS FLOAT", 44, WHITE, 900)

    s.enter("c_cu", {"scale": 0.5, "svgOrigin": "540 650"}, at=0.1, dur=0.55, ease="back.out(1.8)")
    s.enter("c_st", {"x": -60}, at=0.25, dur=0.5)
    s.draw("c_ci", 280, at=0.3, dur=0.6)
    s.loop("c_cu", {"y": -16}, cycle=1.1, at=0.65)
    s.loop("c_st", {"x": 24}, cycle=1.3, at=0.75)
    s.enter("next", {"y": 20}, at=0.45, dur=0.4)
    s.enter("ntitle", {"y": 20}, at=0.55, dur=0.45)
    return s.build()
