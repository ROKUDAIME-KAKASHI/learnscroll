"""Bespoke animations for clip-custom-smx8mba1h: Why Bengaluru Asset Prices Keep Surging

One function per scene, written from that scene's visual direction. Kit and rules: engine/visuals/kit.py
"""
from engine.visuals.kit import BLUE, GREEN, ORANGE, RED, WHITE, YEL, Scene, math  # noqa: F401

HEX_CYAN = "#38bdf8"
HEX_PURPLE = "#a855f7"
HEX_GOLD = "#facc15"
HEX_GREEN = "#34d399"
HEX_ORANGE = "#f97316"
HEX_SLATE = "#1e293b"


def _pin(s: Scene, key: str, x: float, y: float, color: str, scale: float = 1.0):
    """Map pin centered at (x, y) tip."""
    r = 26 * scale
    h = 62 * scale
    s.add(
        f'<g id="{s.id(key)}">'
        f'<path d="M{x:.1f} {y:.1f} C{x - r * 1.1:.1f} {y - h * 0.45:.1f} '
        f'{x - r:.1f} {y - h:.1f} {x:.1f} {y - h:.1f} '
        f'C{x + r:.1f} {y - h:.1f} {x + r * 1.1:.1f} {y - h * 0.45:.1f} {x:.1f} {y:.1f} Z" '
        f'fill="{color}" stroke="#ffffff" stroke-width="4"/>'
        f'<circle cx="{x:.1f}" cy="{y - h * 0.68:.1f}" r="{r * 0.36:.1f}" fill="#0f172a"/>'
        f'</g>'
    )


def _house(s: Scene, key: str, cx: float, by: float, w: float, h: float, fill: str, stroke: str = "#ffffff"):
    """Stylized house silhouette with base at by."""
    roof_h = h * 0.42
    body_h = h - roof_h
    x0, x1 = cx - w / 2, cx + w / 2
    ty = by - h
    ey = by - body_h
    s.add(
        f'<g id="{s.id(key)}">'
        f'<polygon points="{cx:.1f},{ty:.1f} {x1 + 10:.1f},{ey:.1f} {x0 - 10:.1f},{ey:.1f}" '
        f'fill="{fill}" stroke="{stroke}" stroke-width="5" stroke-linejoin="round"/>'
        f'<rect x="{x0:.1f}" y="{ey:.1f}" width="{w:.1f}" height="{body_h:.1f}" rx="8" '
        f'fill="{fill}" stroke="{stroke}" stroke-width="5"/>'
        f'<rect x="{cx - w * 0.16:.1f}" y="{by - body_h * 0.55:.1f}" width="{w * 0.32:.1f}" height="{body_h * 0.55:.1f}" '
        f'rx="4" fill="#0f172a" opacity="0.65"/>'
        f'</g>'
    )


def scene_1(p, d, a, sc):
    """0-4s HOOK
    VO: Bengaluru home prices jumped over 40% in just a few years—yet buyers aren't slowing down.
    Direction: An apartment skyline silhouette rises as a glowing price gauge climbs past `+40%` while buyer pins keep snapping onto the map.
    """
    s = Scene(p, d, a)
    # Baseline ground
    s.add('<line x1="120" y1="1260" x2="960" y2="1260" stroke="rgba(255,255,255,0.35)" stroke-width="6" stroke-linecap="round"/>')

    # 5 apartment towers rising from baseline
    towers = [
        ("t1", 160, 120, 250, "#334155"),
        ("t2", 310, 130, 360, "#475569"),
        ("t3", 470, 140, 440, "#0284c7"),
        ("t4", 640, 130, 330, "#475569"),
        ("t5", 800, 120, 270, "#334155"),
    ]
    for idx, (key, tx, tw, th, col) in enumerate(towers):
        ty = 1260 - th
        win_rows = []
        for wy in range(ty + 34, 1230, 52):
            for wx in (tx + 24, tx + tw - 52):
                win_rows.append(f'<rect x="{wx}" y="{wy}" width="26" height="28" rx="4" fill="rgba(250,204,21,0.75)"/>')
        s.add(
            f'<g id="{s.id(key)}">'
            f'<rect x="{tx}" y="{ty}" width="{tw}" height="{th}" rx="12" fill="{col}" stroke="rgba(255,255,255,0.8)" stroke-width="5"/>'
            + "".join(win_rows)
            + "</g>"
        )
        s.enter(key, {"scaleY": 0, "transformOrigin": "50% 100%"}, at=0.08 * idx, dur=0.55, ease="back.out(1.4)")

    # Glowing price gauge arc at top
    arc_len = 440
    s.add(
        f'<path d="M320 670 A220 220 0 0 1 760 670" fill="none" stroke="rgba(255,255,255,0.14)" stroke-width="26" stroke-linecap="round"/>'
        f'<path id="{s.id("gauge")}" d="M320 670 A220 220 0 0 1 760 670" fill="none" stroke="{HEX_GOLD}" stroke-width="26" '
        f'stroke-linecap="round" stroke-dasharray="{arc_len}" stroke-dashoffset="{arc_len}" {s.glow}/>'
    )
    s.draw("gauge", arc_len, at=0.25, dur=d * 0.55, ease="power2.out")
    s.counter("pct", 540, 640, 40, at=0.25, dur=d * 0.55, prefix="+", suffix="%", size=104, color=YEL)
    s.text("lbl", 540, 710, "HOME PRICES", 34, WHITE, 700)
    s.enter("lbl", {"y": 15}, at=0.2, dur=0.4)

    # Buyer pins snapping onto towers
    pins = [
        ("p1", 220, 995, HEX_GREEN, 0.45),
        ("p2", 540, 805, HEX_GOLD, 0.75),
        ("p3", 705, 915, HEX_ORANGE, 1.05),
        ("p4", 375, 885, HEX_CYAN, 1.35),
    ]
    for key, px, py, col, t_at in pins:
        _pin(s, key, px, py, col, scale=0.95)
        s.enter(key, {"y": -40}, at=t_at, dur=0.45, ease="back.out(2.2)")
        s.loop(key, {"y": -12}, cycle=0.85, at=t_at + 0.5)

    return s.build()


def scene_2(p, d, a, sc):
    """4-9s RELATABLE_CONNECTION
    VO: If you rent a flat or dream of buying one there, every neighborhood feels pricier.
    Direction: A rent receipt and house key sit on a balance scale as price tags tick upward across neighborhood pins.
    """
    s = Scene(p, d, a)
    # Balance scale base + fulcrum
    s.add(
        '<polygon points="540,1210 475,1340 605,1340" fill="#475569" stroke="rgba(255,255,255,0.8)" stroke-width="6" stroke-linejoin="round"/>'
        '<rect x="390" y="1340" width="300" height="28" rx="14" fill="rgba(255,255,255,0.75)"/>'
    )
    # Tilting beam group with receipt (left) and key (right)
    beam_inner = (
        # Beam bar
        '<line x1="220" y1="1080" x2="860" y2="1080" stroke="#e2e8f0" stroke-width="14" stroke-linecap="round"/>'
        '<circle cx="540" cy="1080" r="20" fill="#facc15" stroke="#0f172a" stroke-width="5"/>'
        # Left pan + rent receipt
        '<line x1="240" y1="1080" x2="240" y2="1150" stroke="rgba(255,255,255,0.6)" stroke-width="5"/>'
        '<path d="M140 1150 L340 1150 L315 1178 L165 1178 Z" fill="rgba(255,255,255,0.85)"/>'
        '<rect x="175" y="920" width="130" height="150" rx="10" fill="#f8fafc" stroke="#38bdf8" stroke-width="6"/>'
        '<line x1="198" y1="960" x2="282" y2="960" stroke="#334155" stroke-width="8" stroke-linecap="round"/>'
        '<line x1="198" y1="992" x2="266" y2="992" stroke="#64748b" stroke-width="7" stroke-linecap="round"/>'
        '<line x1="198" y1="1024" x2="274" y2="1024" stroke="#64748b" stroke-width="7" stroke-linecap="round"/>'
        # Right pan + house key
        '<line x1="840" y1="1080" x2="840" y2="1150" stroke="rgba(255,255,255,0.6)" stroke-width="5"/>'
        '<path d="M740 1150 L940 1150 L915 1178 L765 1178 Z" fill="rgba(255,255,255,0.85)"/>'
        '<circle cx="800" cy="1005" r="34" fill="none" stroke="#facc15" stroke-width="14"/>'
        '<line x1="834" y1="1005" x2="918" y2="1005" stroke="#facc15" stroke-width="14" stroke-linecap="round"/>'
        '<line x1="876" y1="1005" x2="876" y2="1036" stroke="#facc15" stroke-width="12" stroke-linecap="round"/>'
        '<line x1="904" y1="1005" x2="904" y2="1032" stroke="#facc15" stroke-width="12" stroke-linecap="round"/>'
    )
    s.group("scale", beam_inner)
    s.enter("scale", {"y": 40}, at=0.15, dur=0.55)
    s.to("scale", {"rotation": -6, "svgOrigin": "540 1080"}, at=0.7, dur=0.7, ease="power2.inOut")
    s.loop("scale", {"rotation": 6, "svgOrigin": "540 1080"}, cycle=1.3, at=1.4)

    s.text("rent-lbl", 240, 885, "RENT", 36, BLUE, 800)
    s.text("buy-lbl", 840, 885, "BUY", 36, YEL, 800)
    s.enter("rent-lbl", {"opacity": 0}, at=0.3, dur=0.4)
    s.enter("buy-lbl", {"opacity": 0}, at=0.45, dur=0.4)

    # Neighborhood pins & rising price tags above
    spots = [
        ("n1", 230, 680, HEX_CYAN, "+15%", 0.4),
        ("n2", 540, 620, HEX_GOLD, "+22%", 0.8),
        ("n3", 850, 680, HEX_ORANGE, "+30%", 1.2),
    ]
    for key, sx, sy, col, tag, t_at in spots:
        _pin(s, key, sx, sy, col, scale=1.05)
        s.enter(key, {"scale": 0.2, "svgOrigin": f"{sx} {sy}"}, at=t_at, dur=0.45, ease="back.out(2.2)")
        s.text(key + "t", sx, sy - 95, tag, 44, WHITE, 900)
        s.enter(key + "t", {"y": 24}, at=t_at + 0.15, dur=0.45)
        s.loop(key + "t", {"y": -14}, cycle=0.95, at=t_at + 0.65)

    return s.build()


def scene_3(p, d, a, sc):
    """9-14s CURIOSITY_BUILD_UP
    VO: So what is actually pushing land and apartment prices across Bengaluru so fast?
    Direction: A city map grid splits into land parcels and apartment blocks with pulsing upward arrows and a central question mark.
    """
    s = Scene(p, d, a)
    # 3x3 city map grid
    gx, gy, cell, gap = 250, 620, 175, 22
    grid_lines = []
    for i in range(4):
        offset = i * (cell + gap) - gap / 2
        grid_lines.append(
            f'<line x1="{gx - 20}" y1="{gy + offset:.0f}" x2="{gx + 3 * (cell + gap) - gap + 20}" y2="{gy + offset:.0f}" '
            f'stroke="rgba(255,255,255,0.22)" stroke-width="4"/>'
        )
        grid_lines.append(
            f'<line x1="{gx + offset:.0f}" y1="{gy - 20}" x2="{gx + offset:.0f}" y2="{gy + 3 * (cell + gap) - gap + 20}" '
            f'stroke="rgba(255,255,255,0.22)" stroke-width="4"/>'
        )
    s.add("".join(grid_lines))

    # Populate 8 outer cells (center cell reserved for big ?)
    cell_defs = [
        (0, 0, "land", HEX_GREEN),
        (1, 0, "apt", HEX_CYAN),
        (2, 0, "land", HEX_GREEN),
        (0, 1, "apt", HEX_CYAN),
        (2, 1, "apt", HEX_CYAN),
        (0, 2, "land", HEX_GREEN),
        (1, 2, "apt", HEX_CYAN),
        (2, 2, "land", HEX_GREEN),
    ]
    for idx, (col_i, row_i, kind, col) in enumerate(cell_defs):
        cx = gx + col_i * (cell + gap)
        cy = gy + row_i * (cell + gap)
        k = f"c{idx}"
        if kind == "land":
            s.add(
                f'<rect id="{s.id(k)}" x="{cx}" y="{cy}" width="{cell}" height="{cell}" rx="18" '
                f'fill="{s.rgba(GREEN, 0.25)}" stroke="{col}" stroke-width="5"/>'
            )
            s.enter(k, {"scale": 0.4, "svgOrigin": f"{cx + cell / 2:.0f} {cy + cell / 2:.0f}"}, at=0.12 + idx * 0.08, dur=0.45)
        else:
            s.add(
                f'<g id="{s.id(k)}">'
                f'<rect x="{cx + 18}" y="{cy + 20}" width="{cell - 36}" height="{cell - 30}" rx="14" '
                f'fill="{s.rgba(BLUE, 0.35)}" stroke="{col}" stroke-width="5"/>'
                f'<rect x="{cx + 42}" y="{cy + 46}" width="32" height="32" rx="5" fill="#facc15"/>'
                f'<rect x="{cx + 100}" y="{cy + 46}" width="32" height="32" rx="5" fill="#facc15"/>'
                f'</g>'
            )
            s.enter(k, {"scaleY": 0, "transformOrigin": f"{cx + cell / 2:.0f}px {cy + cell:.0f}px"}, at=0.2 + idx * 0.08, dur=0.5)

    # Pulsing upward arrows on left and right flanks
    for idx, ax in enumerate((145, 935)):
        ak = f"arr{idx}"
        s.arrow(ak, ax, 1080, ax, 760, color=YEL, width=12)
        s.enter(ak, {"y": 60}, at=0.5 + idx * 0.15, dur=0.5)
        s.loop(ak, {"y": -26}, cycle=0.75, at=1.0 + idx * 0.15)

    # Central question mark badge
    qcx, qcy = gx + 1 * (cell + gap) + cell / 2, gy + 1 * (cell + gap) + cell / 2
    s.add(
        f'<g id="{s.id("qmark")}" {s.glow}>'
        f'<circle cx="{qcx:.0f}" cy="{qcy:.0f}" r="94" fill="#0f172a" stroke="{HEX_GOLD}" stroke-width="8"/>'
        f'</g>'
    )
    s.text("qt", qcx, qcy + 36, "?", 112, YEL, 900)
    s.enter("qmark", {"scale": 0.2, "svgOrigin": f"{qcx:.0f} {qcy:.0f}"}, at=d * 0.38, dur=0.55, ease="back.out(2.5)")
    s.enter("qt", {"scale": 0.2, "svgOrigin": f"{qcx:.0f} {qcy:.0f}"}, at=d * 0.38, dur=0.55, ease="back.out(2.5)")
    s.loop("qmark", {"scale": 1.07, "svgOrigin": f"{qcx:.0f} {qcy:.0f}"}, cycle=0.9, at=d * 0.52)
    s.loop("qt", {"scale": 1.07, "svgOrigin": f"{qcx:.0f} {qcy:.0f}"}, cycle=0.9, at=d * 0.52)

    return s.build()


def scene_4(p, d, a, sc):
    """14-23s CORE_EXPLANATION
    VO: Global tech centers keep bringing high-paying jobs into the city. Meanwhile, buildable land near offices is tight, so demand outpaces supply.
    Direction: Tech hub towers emit incoming job badges into a narrow land box, causing stacked home blocks to press upward as supply tightens.
    """
    s = Scene(p, d, a)
    # Left: Tech hub towers
    s.add(
        f'<g id="{s.id("tech")}">'
        f'<rect x="110" y="760" width="110" height="460" rx="14" fill="#0284c7" stroke="#fff" stroke-width="5"/>'
        f'<rect x="235" y="670" width="130" height="550" rx="14" fill="#0369a1" stroke="#fff" stroke-width="5"/>'
        f'<line x1="135" y1="840" x2="195" y2="840" stroke="#7dd3fc" stroke-width="8"/>'
        f'<line x1="135" y1="900" x2="195" y2="900" stroke="#7dd3fc" stroke-width="8"/>'
        f'<line x1="265" y1="760" x2="335" y2="760" stroke="#7dd3fc" stroke-width="8"/>'
        f'<line x1="265" y1="820" x2="335" y2="820" stroke="#7dd3fc" stroke-width="8"/>'
        f'</g>'
    )
    s.text("tech-lbl", 238, 1285, "TECH JOBS", 34, BLUE, 800)
    s.enter("tech", {"scaleY": 0, "transformOrigin": "238px 1220px"}, at=0.1, dur=0.6)
    s.enter("tech-lbl", {"opacity": 0}, at=0.3, dur=0.4)

    # Incoming job badges flying from tech hub into land box
    for i in range(4):
        jk = f"job{i}"
        jy = 790 + (i % 2) * 110
        s.add(
            f'<g id="{s.id(jk)}">'
            f'<rect x="380" y="{jy}" width="84" height="54" rx="14" fill="{HEX_GOLD}" stroke="#fff" stroke-width="4"/>'
            f'<circle cx="422" cy="{jy + 27}" r="11" fill="#0f172a"/>'
            f'</g>'
        )
        t_start = 0.5 + i * (d * 0.14)
        s.from_to(jk, {"x": -40, "opacity": 0}, {"x": 220, "opacity": 1}, at=t_start, dur=0.75, ease="power2.out")
        s.to(jk, {"opacity": 0, "y": 40}, at=t_start + 0.78, dur=0.35)

    # Right: Narrow land box with squeezing walls
    s.add(f'<rect id="{s.id("wall-l")}" x="560" y="760" width="22" height="460" rx="8" fill="{HEX_ORANGE}"/>')
    s.add(f'<rect id="{s.id("wall-r")}" x="920" y="760" width="22" height="460" rx="8" fill="{HEX_ORANGE}"/>')
    s.add('<line x1="550" y1="1220" x2="952" y2="1220" stroke="#fff" stroke-width="8" stroke-linecap="round"/>')
    s.text("land-lbl", 751, 1285, "SCARCE LAND", 34, ORANGE, 800)
    s.enter("wall-l", {"opacity": 0}, at=0.25, dur=0.4)
    s.enter("wall-r", {"opacity": 0}, at=0.25, dur=0.4)
    s.enter("land-lbl", {"opacity": 0}, at=0.35, dur=0.4)

    # Squeeze walls inward midway as supply tightens
    s.to("wall-l", {"x": 45}, at=d * 0.45, dur=0.8, ease="power2.inOut")
    s.to("wall-r", {"x": -45}, at=d * 0.45, dur=0.8, ease="power2.inOut")

    # Stacked home blocks inside the box pressing upward
    for i in range(4):
        hk = f"hb{i}"
        hy = 1130 - i * 86
        s.add(
            f'<rect id="{s.id(hk)}" x="625" y="{hy}" width="252" height="72" rx="12" '
            f'fill="{HEX_GREEN if i < 2 else HEX_GOLD}" stroke="#fff" stroke-width="4"/>'
        )
        s.enter(hk, {"y": -80, "opacity": 0}, at=0.6 + i * (d * 0.12), dur=0.45, ease="bounce.out")
        # Press upward as walls squeeze
        s.to(hk, {"y": -(i + 1) * 24}, at=d * 0.52, dur=0.9, ease="power2.out")
        s.loop(hk, {"y": -(i + 1) * 24 - 12}, cycle=0.75, at=d * 0.68)

    # Upward demand arrow above stack
    s.arrow("up-dem", 751, 740, 751, 560, color=RED, width=14)
    s.text("dem-lbl", 751, 520, "DEMAND > SUPPLY", 36, RED, 900)
    s.enter("up-dem", {"y": 40}, at=d * 0.5, dur=0.5)
    s.enter("dem-lbl", {"opacity": 0}, at=d * 0.55, dur=0.4)
    s.loop("up-dem", {"y": -18}, cycle=0.7, at=d * 0.65)

    return s.build()


def scene_5(p, d, a, sc):
    """23-29s THE_BIG_REVEAL
    VO: Here's the twist: metro lines multiply it. Homes near stations command up to a 20% premium.
    Direction: A glowing metro train glides along an elevated track, lifting nearby house values by `+20%` as it passes each station.
    """
    s = Scene(p, d, a)
    track_len = 880
    # Elevated track + pillars
    for px in (240, 540, 840):
        s.add(f'<rect x="{px - 10}" y="1060" width="20" height="210" rx="6" fill="rgba(255,255,255,0.28)"/>')
    s.add(
        f'<line x1="100" y1="1060" x2="980" y2="1060" stroke="rgba(255,255,255,0.2)" stroke-width="18" stroke-linecap="round"/>'
        f'<line id="{s.id("track")}" x1="100" y1="1060" x2="980" y2="1060" stroke="{HEX_PURPLE}" stroke-width="12" '
        f'stroke-linecap="round" stroke-dasharray="{track_len}" stroke-dashoffset="{track_len}" {s.glow}/>'
    )
    s.draw("track", track_len, at=0.1, dur=0.7, ease="power2.out")

    # 3 station nodes + houses above them
    stations = [
        ("s1", 240, 0.28),
        ("s2", 540, 0.50),
        ("s3", 840, 0.72),
    ]
    for idx, (sk, sx, frac) in enumerate(stations):
        s.add(f'<circle id="{s.id(sk + "n")}" cx="{sx}" cy="1060" r="18" fill="#fff" stroke="{HEX_PURPLE}" stroke-width="6"/>')
        _house(s, sk + "h", sx, 930, 120, 115, HEX_CYAN)
        s.text(sk + "p", sx, 735, "+20%", 44, YEL, 900)
        s.set(sk + "p", {"opacity": 0}, 0)
        s.enter(sk + "h", {"y": 30}, at=0.2 + idx * 0.1, dur=0.45)

        hit_t = d * frac
        s.to(sk + "h", {"y": -55}, at=hit_t, dur=0.5, ease="back.out(2)")
        s.to(sk + "p", {"opacity": 1, "y": -25}, at=hit_t + 0.1, dur=0.4, ease="power2.out")
        s.loop(sk + "h", {"y": -67}, cycle=0.9, at=hit_t + 0.55)

    # Glowing metro train gliding across
    s.add(
        f'<g id="{s.id("train")}" {s.glow}>'
        f'<rect x="90" y="994" width="190" height="54" rx="22" fill="{HEX_GOLD}" stroke="#fff" stroke-width="5"/>'
        f'<rect x="115" y="1008" width="38" height="22" rx="5" fill="#0f172a"/>'
        f'<rect x="166" y="1008" width="38" height="22" rx="5" fill="#0f172a"/>'
        f'<rect x="217" y="1008" width="38" height="22" rx="5" fill="#0f172a"/>'
        f'</g>'
    )
    s.enter("train", {"x": -90}, at=0.2, dur=0.4)
    s.to("train", {"x": 690}, at=0.45, dur=d * 0.72, ease="power1.inOut")
    s.loop("train", {"y": -4}, cycle=0.4, at=0.5)

    return s.build()


def scene_6(p, d, a, sc):
    """29-34s REAL_WORLD_APPLICATION
    VO: In Whitefield and North Bengaluru, transit links push apartments past ₹10,000 per square foot.
    Direction: Split city map highlighting Whitefield on the east and the airport corridor on the north, with price counters climbing past `₹10,000/sq ft`.
    """
    s = Scene(p, d, a)
    # Outer ring road circle shifted left so counters sit cleanly on the right
    ring_len = 1508
    s.add(
        f'<circle cx="370" cy="960" r="240" fill="rgba(255,255,255,0.03)" stroke="rgba(255,255,255,0.18)" stroke-width="10"/>'
        f'<circle id="{s.id("ring")}" cx="370" cy="960" r="240" fill="none" stroke="{HEX_CYAN}" stroke-width="8" '
        f'stroke-dasharray="{ring_len}" stroke-dashoffset="{ring_len}"/>'
    )
    s.draw("ring", ring_len, at=0.1, dur=0.9, ease="power2.out")

    # Transit link lines from city center (370, 960) to North (370, 620) and East/Whitefield (610, 960)
    s.add(
        f'<line id="{s.id("ln-n")}" x1="370" y1="960" x2="370" y2="620" stroke="{HEX_PURPLE}" stroke-width="10" '
        f'stroke-dasharray="340" stroke-dashoffset="340" {s.glow}/>'
        f'<line id="{s.id("ln-e")}" x1="370" y1="960" x2="610" y2="960" stroke="{HEX_GOLD}" stroke-width="10" '
        f'stroke-dasharray="240" stroke-dashoffset="240" {s.glow}/>'
    )
    s.draw("ln-n", 340, at=0.35, dur=0.6)
    s.draw("ln-e", 240, at=0.5, dur=0.6)

    # Center hub
    s.add(f'<circle id="{s.id("hub")}" cx="370" cy="960" r="24" fill="#fff"/>')
    s.enter("hub", {"scale": 0.2, "svgOrigin": "370 960"}, at=0.2, dur=0.4)

    # North Bengaluru node + counter
    s.add(f'<circle id="{s.id("nn")}" cx="370" cy="620" r="34" fill="{HEX_PURPLE}" stroke="#fff" stroke-width="5"/>')
    s.text("nlbl", 370, 555, "NORTH BLR", 38, WHITE, 800)
    s.enter("nn", {"scale": 0.2, "svgOrigin": "370 620"}, at=0.6, dur=0.45, ease="back.out(2)")
    s.enter("nlbl", {"opacity": 0}, at=0.65, dur=0.35)
    s.counter("nc", 810, 645, 10000, at=0.7, dur=d * 0.5, prefix="₹", suffix="+", size=60, color=YEL, start=6500)
    s.text("nsq", 810, 690, "PER SQ FT", 28, WHITE, 700)
    s.enter("nsq", {"opacity": 0}, at=0.8, dur=0.35)

    # Whitefield (East) node + counter
    s.add(f'<circle id="{s.id("en")}" cx="610" cy="960" r="34" fill="{HEX_GOLD}" stroke="#fff" stroke-width="5"/>')
    s.text("elbl", 810, 930, "WHITEFIELD", 38, WHITE, 800)
    s.enter("en", {"scale": 0.2, "svgOrigin": "610 960"}, at=0.75, dur=0.45, ease="back.out(2)")
    s.enter("elbl", {"opacity": 0}, at=0.8, dur=0.35)
    s.counter("ec", 810, 1020, 12000, at=0.85, dur=d * 0.5, prefix="₹", suffix="+", size=60, color=GREEN, start=7500)
    s.text("esq", 810, 1065, "PER SQ FT", 28, WHITE, 700)
    s.enter("esq", {"opacity": 0}, at=0.95, dur=0.35)

    s.loop("nn", {"scale": 1.12, "svgOrigin": "370 620"}, cycle=0.8, at=1.2)
    s.loop("en", {"scale": 1.12, "svgOrigin": "610 960"}, cycle=0.8, at=1.35)

    return s.build()


def scene_7(p, d, a, sc):
    """34-38s STRONG_CLOSING
    VO: When jobs, scarce land, and transit collide, Bengaluru prices don't just rise—they compound.
    Direction: Next-episode card.
    """
    s = Scene(p, d, a)
    # 3 converging pillars (Jobs, Land, Metro) -> Next Episode card
    nodes = [
        ("p1", 240, 640, "JOBS", HEX_CYAN),
        ("p2", 540, 560, "LAND", HEX_ORANGE),
        ("p3", 840, 640, "METRO", HEX_PURPLE),
    ]
    for idx, (pk, px, py, lbl, col) in enumerate(nodes):
        s.add(f'<circle id="{s.id(pk)}" cx="{px}" cy="{py}" r="54" fill="{col}" stroke="#fff" stroke-width="5"/>')
        s.text(pk + "t", px, py + 12, lbl, 30, WHITE, 900)
        s.enter(pk, {"scale": 0.2, "svgOrigin": f"{px} {py}"}, at=0.1 + idx * 0.1, dur=0.45, ease="back.out(2)")
        s.enter(pk + "t", {"opacity": 0}, at=0.15 + idx * 0.1, dur=0.4)
        s.arrow(pk + "a", px, py + 65, 540, 860, color=YEL, width=7)
        s.enter(pk + "a", {"opacity": 0}, at=0.35 + idx * 0.08, dur=0.4)

    # Next-episode card
    s.add(
        f'<g id="{s.id("card")}" {s.glow}>'
        f'<rect x="170" y="880" width="740" height="320" rx="34" fill="rgba(15,23,42,0.92)" stroke="{HEX_GOLD}" stroke-width="6"/>'
        f'</g>'
    )
    s.text("next-tag", 540, 965, "NEXT EPISODE", 34, YEL, 800)
    s.text("next-t1", 540, 1055, "RENT VS BUY", 62, WHITE, 900)
    s.text("next-t2", 540, 1130, "IN TECH CITIES", 46, BLUE, 800)

    s.enter("card", {"scale": 0.82, "y": 40, "svgOrigin": "540 1040"}, at=0.5, dur=0.55, ease="back.out(1.6)")
    s.enter("next-tag", {"opacity": 0}, at=0.65, dur=0.35)
    s.enter("next-t1", {"opacity": 0}, at=0.75, dur=0.35)
    s.enter("next-t2", {"opacity": 0}, at=0.85, dur=0.35)
    s.loop("card", {"scale": 1.025, "svgOrigin": "540 1040"}, cycle=1.1, at=1.1)

    return s.build()
