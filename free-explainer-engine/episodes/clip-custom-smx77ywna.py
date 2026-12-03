"""Bespoke animations for clip-custom-smx77ywna: Why Your Zodiac Sign Shifted

One function per scene, written from that scene's visual direction. Kit and rules: engine/visuals/kit.py
"""
from engine.visuals.kit import BLUE, GREEN, ORANGE, RED, WHITE, YEL, Scene, math  # noqa: F401

HEX_GOLD = "#fbbf24"
HEX_BLUE = "#60a5fa"
HEX_DARK = "#0f172a"
HEX_INDIGO = "#818cf8"
HEX_ORANGE = "#f97316"
HEX_GREEN = "#34d399"


def _star_ring(s: Scene, key: str, cx: float, cy: float, r: float, count: int = 12, color: str = "#e2e8f0"):
    """Draw a ring of `count` deterministic mini-constellations around (cx, cy)."""
    parts = [f'<circle cx="{cx}" cy="{cy}" r="{r:.1f}" fill="none" stroke="rgba(255,255,255,0.16)" stroke-width="3" stroke-dasharray="10 12"/>']
    for i in range(count):
        ang = math.radians(i * (360 / count) - 90)
        bx = cx + r * math.cos(ang)
        by = cy + r * math.sin(ang)
        # 3 deterministic star points per constellation
        p1x, p1y = bx + 18 * math.cos(ang + 0.8), by + 18 * math.sin(ang + 0.8)
        p2x, p2y = bx + 26 * math.cos(ang - 0.7), by + 26 * math.sin(ang - 0.7)
        parts.append(
            f'<path d="M{p1x:.1f} {p1y:.1f} L{bx:.1f} {by:.1f} L{p2x:.1f} {p2y:.1f}" '
            f'fill="none" stroke="rgba(226,232,240,0.45)" stroke-width="3" stroke-linecap="round"/>'
            f'<circle cx="{bx:.1f}" cy="{by:.1f}" r="7" fill="{color}"/>'
            f'<circle cx="{p1x:.1f}" cy="{p1y:.1f}" r="4.5" fill="{color}" opacity="0.85"/>'
            f'<circle cx="{p2x:.1f}" cy="{p2y:.1f}" r="4.5" fill="{color}" opacity="0.85"/>'
        )
    s.add(f'<g id="{s.id(key)}">{"".join(parts)}</g>')


def scene_1(p, d, a, sc):
    """0-4s HOOK
    VO: Your zodiac sign doesn't match the stars—it's off by 30 degrees.
    Direction: A glowing zodiac wheel rotates `30°` out of alignment with a starry constellation ring behind it.
    """
    s = Scene(p, d, a)
    cx, cy = 540, 920
    _star_ring(s, "stars", cx, cy, 370, count=12, color="#f8fafc")

    # Inner glowing zodiac wheel with 12 dividers
    wheel_parts = [
        f'<circle cx="{cx}" cy="{cy}" r="265" fill="rgba(15,23,42,0.72)" stroke="{HEX_GOLD}" stroke-width="8" {s.glow}/>',
        f'<circle cx="{cx}" cy="{cy}" r="92" fill="rgba(251,191,36,0.12)" stroke="{HEX_GOLD}" stroke-width="4"/>',
    ]
    for i in range(12):
        ang = math.radians(i * 30 - 90)
        x1, y1 = cx + 92 * math.cos(ang), cy + 92 * math.sin(ang)
        x2, y2 = cx + 265 * math.cos(ang), cy + 265 * math.sin(ang)
        col = HEX_GOLD if i == 0 else "rgba(251,191,36,0.45)"
        w = 6 if i == 0 else 3
        wheel_parts.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{w}"/>')
    s.add(f'<g id="{s.id("wheel")}">{"".join(wheel_parts)}</g>')

    # Reference pointer at top (12 o'clock)
    s.add(f'<line id="{s.id("ref")}" x1="{cx}" y1="{cy - 410}" x2="{cx}" y2="{cy - 275}" stroke="#ef4444" stroke-width="6" stroke-dasharray="10 8"/>')
    s.text("deg", cx, 1375, "30° OFF", 68, YEL, 900)
    s.set("deg", {"opacity": 0}, 0)

    s.enter("stars", {"scale": 0.85, "svgOrigin": f"{cx} {cy}"}, at=0.0, dur=0.5)
    s.enter("wheel", {"scale": 0.75, "svgOrigin": f"{cx} {cy}"}, at=0.1, dur=0.5)
    s.enter("ref", {"opacity": 0}, at=0.35, dur=0.3)
    # Rotate zodiac wheel 30 degrees out of alignment
    s.to("wheel", {"rotation": 30, "svgOrigin": f"{cx} {cy}"}, at=0.75, dur=1.2, ease="power2.inOut")
    s.to("deg", {"opacity": 1}, at=1.25, dur=0.35)
    s.loop("stars", {"opacity": 0.65}, cycle=0.9, at=1.0)
    return s.build()


def scene_2(p, d, a, sc):
    """4-9s RELATABLE_CONNECTION
    VO: You check your birthday sign online, picturing those constellations overhead.
    Direction: A phone screen displays a birthday calendar card while a constellation pattern overhead slides out of frame.
    """
    s = Scene(p, d, a)
    # Overhead constellation pattern
    pts = [(260, 560), (390, 500), (540, 570), (690, 490), (820, 555)]
    path_d = "M" + " L".join(f"{x} {y}" for x, y in pts)
    stars_svg = [f'<path d="{path_d}" fill="none" stroke="rgba(129,140,248,0.85)" stroke-width="5" stroke-linecap="round"/>']
    for idx, (x, y) in enumerate(pts):
        r = 12 if idx in (1, 3) else 9
        stars_svg.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#f8fafc" {s.glow}/>')
    s.add(f'<g id="{s.id("constel")}">{"".join(stars_svg)}</g>')

    # Sightline from phone to sky
    s.add(f'<line id="{s.id("beam")}" x1="540" y1="800" x2="540" y2="590" stroke="rgba(255,255,255,0.35)" stroke-width="4" stroke-dasharray="10 10"/>')

    # Phone card below
    s.add(
        f'<g id="{s.id("phone")}">'
        f'<rect x="330" y="790" width="420" height="580" rx="44" fill="{HEX_DARK}" stroke="rgba(255,255,255,0.88)" stroke-width="10"/>'
        f'<rect x="360" y="845" width="360" height="475" rx="24" fill="rgba(30,41,59,0.9)"/>'
        f'<rect x="390" y="880" width="300" height="86" rx="16" fill="rgba(251,191,36,0.18)" stroke="{HEX_GOLD}" stroke-width="4"/>'
        f'<circle cx="540" cy="1125" r="78" fill="rgba(96,165,250,0.16)" stroke="{HEX_BLUE}" stroke-width="6"/>'
        f'</g>'
    )
    s.text("bday", 540, 938, "BIRTHDAY", 44, YEL, 800)
    s.text("sign", 540, 1142, "SIGN", 50, WHITE, 900)
    s.text("miss", 540, 715, "SHIFTED", 42, RED, 800)
    s.set("miss", {"opacity": 0}, 0)

    s.enter("phone", {"y": 100}, at=0.1, dur=0.55)
    s.enter("bday", {"y": 100}, at=0.15, dur=0.55)
    s.enter("sign", {"y": 100}, at=0.2, dur=0.55)
    s.enter("constel", {"opacity": 0, "scale": 0.9, "svgOrigin": "540 530"}, at=0.35, dur=0.5)
    s.enter("beam", {"scaleY": 0, "transformOrigin": "50% 100%"}, at=0.6, dur=0.4)
    # Constellation slides out of frame to the right
    s.to("constel", {"x": 420, "opacity": 0.35}, at=1.5, dur=max(1.8, d * 0.5), ease="power2.inOut")
    s.to("miss", {"opacity": 1}, at=2.2, dur=0.35)
    s.loop("miss", {"opacity": 0.45}, cycle=0.6, at=2.6)
    return s.build()


def scene_3(p, d, a, sc):
    """9-14s CURIOSITY_BUILD_UP
    VO: So why don't the 12 zodiac signs line up with the sky anymore?
    Direction: A `12` sector wheel pulses beside a glowing question mark as stars drift past its divider lines.
    """
    s = Scene(p, d, a)
    cx, cy = 410, 950
    # 12-sector wheel
    w_parts = [f'<circle cx="{cx}" cy="{cy}" r="270" fill="rgba(15,23,42,0.65)" stroke="{HEX_BLUE}" stroke-width="8"/>']
    for i in range(12):
        ang = math.radians(i * 30 - 90)
        x2, y2 = cx + 270 * math.cos(ang), cy + 270 * math.sin(ang)
        w_parts.append(f'<line x1="{cx}" y1="{cy}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="rgba(96,165,250,0.55)" stroke-width="4"/>')
    w_parts.append(f'<circle cx="{cx}" cy="{cy}" r="74" fill="{HEX_DARK}" stroke="{HEX_BLUE}" stroke-width="6"/>')
    s.add(f'<g id="{s.id("wheel")}">{"".join(w_parts)}</g>')
    s.text("twelve", cx, cy + 24, "12", 72, WHITE, 900)

    # Drifting stars passing divider lines
    star_coords = [(230, 740), (350, 810), (500, 760), (260, 1080), (430, 1150), (560, 1040)]
    s.add(f'<g id="{s.id("stars")}">' + "".join(
        f'<circle cx="{x}" cy="{y}" r="9" fill="{HEX_GOLD}" {s.glow}/>' for x, y in star_coords
    ) + "</g>")

    # Glowing question mark
    s.text("qmark", 830, 995, "?", 240, YEL, 900)

    s.enter("wheel", {"scale": 0.6, "svgOrigin": f"{cx} {cy}"}, at=0.1, dur=0.5)
    s.enter("twelve", {"scale": 0.4, "svgOrigin": f"{cx} {cy}"}, at=0.25, dur=0.4)
    s.enter("qmark", {"scale": 0.2, "svgOrigin": "830 920"}, at=0.5, dur=0.5, ease="back.out(2.5)")
    s.from_to("stars", {"x": -90}, {"x": 110}, at=0.4, dur=max(2.5, d - 0.6), ease="none")
    s.loop("wheel", {"scale": 1.05, "svgOrigin": f"{cx} {cy}"}, cycle=0.9, at=0.8)
    s.loop("qmark", {"y": -18}, cycle=0.85, at=1.1)
    return s.build()


def scene_4(p, d, a, sc):
    """14-23s CORE_EXPLANATION
    VO: Ancient Babylonians divided the Sun's 360-degree path into 12 equal 30-degree slices—one for each month.
    Direction: The Sun orbits a `360°` ecliptic circle, slicing it into `12` equal `30°` wedges one by one.
    """
    s = Scene(p, d, a)
    cx, cy, r = 540, 930, 300
    s.text("top360", cx, 505, "360°", 78, YEL, 900)
    s.add(f'<circle id="{s.id("ecliptic")}" cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="rgba(255,255,255,0.25)" stroke-width="8"/>')

    # 12 equal 30-degree wedges and radial lines
    for i in range(12):
        a1 = math.radians(i * 30 - 90)
        a2 = math.radians((i + 1) * 30 - 90)
        x1, y1 = cx + r * math.cos(a1), cy + r * math.sin(a1)
        x2, y2 = cx + r * math.cos(a2), cy + r * math.sin(a2)
        s.add(f'<path id="{s.id(f"w{i}")}" d="M{cx} {cy} L{x1:.1f} {y1:.1f} A{r} {r} 0 0 1 {x2:.1f} {y2:.1f} Z" '
              f'fill="rgba(251,191,36,0.22)" stroke="{HEX_GOLD}" stroke-width="4" opacity="0"/>')

    # Orbiting Sun on an arm centered at (cx, cy)
    s.add(
        f'<g id="{s.id("sun-arm")}">'
        f'<circle cx="{cx}" cy="{cy - r}" r="30" fill="{HEX_GOLD}" {s.glow}/>'
        f'<circle cx="{cx}" cy="{cy - r}" r="42" fill="none" stroke="{HEX_GOLD}" stroke-width="4" opacity="0.6"/>'
        f'</g>'
    )
    s.text("bot30", 390, 1365, "30°", 68, WHITE, 900)
    s.counter("slices", 680, 1365, 12, at=0.8, dur=max(3.5, d * 0.72), suffix=" / 12", size=64, color=YEL, start=1)

    s.enter("top360", {"y": -30}, at=0.1, dur=0.45)
    s.enter("ecliptic", {"scale": 0.7, "svgOrigin": f"{cx} {cy}"}, at=0.15, dur=0.5)
    s.enter("sun-arm", {"opacity": 0}, at=0.4, dur=0.35)
    s.enter("bot30", {"y": 30}, at=0.7, dur=0.45)

    orbit_start = 0.8
    orbit_dur = max(3.6, d * 0.75)
    s.to("sun-arm", {"rotation": 360, "svgOrigin": f"{cx} {cy}"}, at=orbit_start, dur=orbit_dur, ease="none")
    for i in range(12):
        t_i = orbit_start + (i / 12.0) * orbit_dur
        s.to(f"w{i}", {"opacity": 1}, at=t_i, dur=0.25)
    return s.build()


def scene_5(p, d, a, sc):
    """23-29s THE_BIG_REVEAL
    VO: But here's the twist: Earth's axis wobbles over 26,000 years, slowly drifting the stars.
    Direction: A tilted Earth wobbles like a spinning top over a `26,000` year arc, shifting the background constellations.
    """
    s = Scene(p, d, a)
    cx, cy = 540, 1020

    # Background constellations that drift sideways
    bg_pts = [(160, 585), (290, 540), (430, 605), (650, 535), (800, 600), (930, 545)]
    bg_svg = [f'<path d="M{" L".join(f"{x} {y}" for x, y in bg_pts)}" fill="none" stroke="rgba(226,232,240,0.35)" stroke-width="4"/>']
    for x, y in bg_pts:
        bg_svg.append(f'<circle cx="{x}" cy="{y}" r="8" fill="#f8fafc" {s.glow}/>')
    s.add(f'<g id="{s.id("sky")}">{"".join(bg_svg)}</g>')

    # Precession arc above North Pole
    s.add(f'<ellipse id="{s.id("arc")}" cx="{cx}" cy="690" rx="180" ry="48" fill="none" stroke="{HEX_GOLD}" stroke-width="6" stroke-dasharray="14 10"/>')
    s.counter("yrs", cx, 465, 26000, at=0.4, dur=max(1.8, d * 0.5), suffix=" YRS", size=68, color=YEL, start=1000)

    # Tilted Earth + axis rod
    s.add(
        f'<g id="{s.id("earth")}" transform="rotate(23.5 {cx} {cy})">'
        f'<line x1="{cx}" y1="{cy - 340}" x2="{cx}" y2="{cy + 240}" stroke="{HEX_GOLD}" stroke-width="8" stroke-linecap="round"/>'
        f'<circle cx="{cx}" cy="{cy - 340}" r="14" fill="{HEX_GOLD}" {s.glow}/>'
        f'<circle cx="{cx}" cy="{cy}" r="150" fill="{HEX_BLUE}" stroke="#93c5fd" stroke-width="6"/>'
        f'<path d="M{cx - 60} {cy - 55} q45 -30 95 10 q25 45 -25 85 q-55 20 -70 -95 Z" fill="{HEX_GREEN}" opacity="0.85"/>'
        f'<path d="M{cx + 30} {cy + 40} q40 -10 55 35 q-20 40 -60 20 Z" fill="{HEX_GREEN}" opacity="0.85"/>'
        f'</g>'
    )

    s.enter("earth", {"scale": 0.7, "svgOrigin": f"{cx} {cy}"}, at=0.1, dur=0.5)
    s.enter("arc", {"opacity": 0}, at=0.35, dur=0.4)
    # Earth axis wobbles like a spinning top
    s.loop("earth", {"rotation": -47, "svgOrigin": f"{cx} {cy}"}, cycle=1.1, at=0.6)
    s.from_to("sky", {"x": 110}, {"x": -130}, at=0.5, dur=max(2.8, d - 0.7), ease="power1.inOut")
    return s.build()


def scene_6(p, d, a, sc):
    """29-34s REAL_WORLD_APPLICATION
    VO: Today, the Sun crosses 13 constellations, while astrology stays locked to Earth's seasons.
    Direction: A `13`th constellation slice lights up along the Sun's path while a seasonal dial stays fixed.
    """
    s = Scene(p, d, a)
    cx, cy = 540, 940

    # Outer 13-slice constellation ring
    r_out, r_in = 340, 225
    for i in range(13):
        a1 = math.radians(i * (360 / 13) - 90)
        a2 = math.radians((i + 1) * (360 / 13) - 90)
        x1, y1 = cx + r_out * math.cos(a1), cy + r_out * math.sin(a1)
        x2, y2 = cx + r_out * math.cos(a2), cy + r_out * math.sin(a2)
        x3, y3 = cx + r_in * math.cos(a2), cy + r_in * math.sin(a2)
        x4, y4 = cx + r_in * math.cos(a1), cy + r_in * math.sin(a1)
        is_13 = (i == 12)
        fill = "rgba(249,115,22,0.55)" if is_13 else "rgba(129,140,248,0.18)"
        stroke = HEX_ORANGE if is_13 else "rgba(255,255,255,0.35)"
        sw = 6 if is_13 else 3
        s.add(f'<path id="{s.id(f"c{i}")}" d="M{x1:.1f} {y1:.1f} A{r_out} {r_out} 0 0 1 {x2:.1f} {y2:.1f} '
              f'L{x3:.1f} {y3:.1f} A{r_in} {r_in} 0 0 0 {x4:.1f} {y4:.1f} Z" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')

    # Inner fixed 4-season dial
    s_colors = ["#34d399", "#fbbf24", "#f97316", "#60a5fa"]
    s.add(f'<g id="{s.id("seasons")}">' + "".join(
        f'<path d="M{cx} {cy} L{cx + 185 * math.cos(math.radians(k * 90 - 90)):.1f} {cy + 185 * math.sin(math.radians(k * 90 - 90)):.1f} '
        f'A185 185 0 0 1 {cx + 185 * math.cos(math.radians((k + 1) * 90 - 90)):.1f} {cy + 185 * math.sin(math.radians((k + 1) * 90 - 90)):.1f} Z" '
        f'fill="{s_colors[k]}" opacity="0.28" stroke="#fff" stroke-width="4"/>'
        for k in range(4)
    ) + f'<circle cx="{cx}" cy="{cy}" r="76" fill="{HEX_DARK}" stroke="#fff" stroke-width="5"/></g>')

    s.text("thirteen", cx, 505, "13 SIGNS", 68, ORANGE, 900)
    s.text("locked", cx, cy + 10, "SEASONS", 26, WHITE, 800)
    s.set("thirteen", {"opacity": 0}, 0)

    s.enter("seasons", {"scale": 0.7, "svgOrigin": f"{cx} {cy}"}, at=0.1, dur=0.5)
    for i in range(12):
        s.enter(f"c{i}", {"opacity": 0}, at=0.2 + i * 0.06, dur=0.25)
    # 13th slice lights up dramatically
    s.enter("c12", {"scale": 0.8, "svgOrigin": f"{cx} {cy}"}, at=1.2, dur=0.5, ease="back.out(2)")
    s.to("thirteen", {"opacity": 1}, at=1.35, dur=0.35)
    s.loop("c12", {"opacity": 0.35}, cycle=0.65, at=1.8)
    return s.build()


def scene_7(p, d, a, sc):
    """34-38s STRONG_CLOSING
    VO: Your zodiac sign tracks a season on Earth, not the stars.
    Direction: Earth's seasonal orbit and the distant star ring separate cleanly, fading into a next-episode card.
    """
    s = Scene(p, d, a)
    cx, cy = 540, 940
    _star_ring(s, "far-stars", cx, 780, 300, count=12, color="#e2e8f0")

    # Earth's seasonal orbit below
    s.add(
        f'<g id="{s.id("orbit")}">'
        f'<ellipse cx="{cx}" cy="1120" rx="230" ry="85" fill="none" stroke="{HEX_BLUE}" stroke-width="6"/>'
        f'<circle cx="{cx}" cy="1120" r="36" fill="{HEX_GOLD}" {s.glow}/>'
        f'<circle id="{s.id("e-dot")}" cx="{cx + 230}" cy="1120" r="22" fill="{HEX_BLUE}" stroke="#fff" stroke-width="4"/>'
        f'</g>'
    )

    # Next-episode card
    s.add(
        f'<g id="{s.id("next-card")}">'
        f'<rect x="190" y="790" width="700" height="280" rx="34" fill="rgba(15,23,42,0.92)" stroke="{HEX_GOLD}" stroke-width="6" {s.glow}/>'
        f'</g>'
    )
    s.text("next-lbl", cx, 895, "NEXT EPISODE", 40, YEL, 800)
    s.text("next-title", cx, 980, "WHY LEAP YEARS?", 54, WHITE, 900)
    s.set("next-card", {"opacity": 0, "scale": 0.9, "svgOrigin": f"{cx} 930"}, 0)
    s.set("next-lbl", {"opacity": 0}, 0).set("next-title", {"opacity": 0}, 0)

    s.enter("far-stars", {"opacity": 0}, at=0.05, dur=0.45)
    s.enter("orbit", {"opacity": 0}, at=0.1, dur=0.45)
    # Clean separation: stars drift up, orbit drifts down
    s.to("far-stars", {"y": -90, "opacity": 0.45}, at=0.7, dur=1.1, ease="power2.out")
    s.to("orbit", {"y": 90, "opacity": 0.55}, at=0.7, dur=1.1, ease="power2.out")

    # Fade into next-episode card
    card_at = max(1.6, d * 0.48)
    s.to("next-card", {"opacity": 1, "scale": 1, "svgOrigin": f"{cx} 930"}, at=card_at, dur=0.5, ease="back.out(1.6)")
    s.to("next-lbl", {"opacity": 1}, at=card_at + 0.15, dur=0.35)
    s.to("next-title", {"opacity": 1}, at=card_at + 0.25, dur=0.35)
    s.loop("next-card", {"scale": 1.02, "svgOrigin": f"{cx} 930"}, cycle=0.9, at=card_at + 0.6)
    return s.build()
