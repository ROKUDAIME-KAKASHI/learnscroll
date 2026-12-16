"""Bespoke animations for clip-custom-smxa05u92: How a Clockmaker Built Toshiba

One function per scene, written from that scene's visual direction. Kit and rules: engine/visuals/kit.py
"""
from engine.visuals.kit import BLUE, GREEN, ORANGE, RED, WHITE, YEL, Scene, math  # noqa: F401

HEX_BRASS = "#f59e0b"
HEX_BRASS_DARK = "#b45309"
HEX_CYAN = "#38bdf8"
HEX_GREEN = "#34d399"
HEX_RED = "#ef4444"
HEX_SLATE = "#1e293b"


def _gear_path(cx: float, cy: float, r_outer: float, r_inner: float, teeth: int) -> str:
    """Deterministic SVG path for a clockwork gear centered at (cx, cy)."""
    pts = []
    step = 2 * math.pi / teeth
    for i in range(teeth):
        a0 = i * step
        a1 = a0 + step * 0.22
        a2 = a0 + step * 0.45
        a3 = a0 + step * 0.67
        pts.append((cx + r_inner * math.cos(a0), cy + r_inner * math.sin(a0)))
        pts.append((cx + r_outer * math.cos(a1), cy + r_outer * math.sin(a1)))
        pts.append((cx + r_outer * math.cos(a2), cy + r_outer * math.sin(a2)))
        pts.append((cx + r_inner * math.cos(a3), cy + r_inner * math.sin(a3)))
    d_str = f"M{pts[0][0]:.1f} {pts[0][1]:.1f} " + " ".join(f"L{x:.1f} {y:.1f}" for x, y in pts[1:]) + " Z"
    return d_str


def _gear_svg(s: Scene, key: str, cx: float, cy: float, r_outer: float, teeth: int, fill: str, stroke: str = "#fde68a"):
    r_inner = r_outer * 0.80
    r_hub = r_outer * 0.34
    d_str = _gear_path(cx, cy, r_outer, r_inner, teeth)
    s.add(
        f'<g id="{s.id(key)}">'
        f'<path d="{d_str}" fill="{fill}" stroke="{stroke}" stroke-width="5" stroke-linejoin="round"/>'
        f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r_hub:.1f}" fill="#0f172a" stroke="{stroke}" stroke-width="5"/>'
        f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r_hub * 0.38:.1f}" fill="{stroke}"/>'
        f'</g>'
    )


def _chip_svg(s: Scene, key: str, cx: float, cy: float, size: float, core_color: str = HEX_CYAN):
    """Detailed microchip with pins and glowing core."""
    half = size / 2
    x0, y0 = cx - half, cy - half
    pins = []
    n_pins = 5
    for i in range(n_pins):
        offset = -half * 0.64 + i * (size * 0.64 / (n_pins - 1))
        # top & bottom pins
        pins.append(f'<rect x="{cx + offset - 7:.1f}" y="{y0 - 26:.1f}" width="14" height="28" rx="4" fill="#cbd5e1"/>')
        pins.append(f'<rect x="{cx + offset - 7:.1f}" y="{y0 + size - 2:.1f}" width="14" height="28" rx="4" fill="#cbd5e1"/>')
        # left & right pins
        pins.append(f'<rect x="{x0 - 26:.1f}" y="{cy + offset - 7:.1f}" width="28" height="14" rx="4" fill="#cbd5e1"/>')
        pins.append(f'<rect x="{x0 + size - 2:.1f}" y="{cy + offset - 7:.1f}" width="28" height="14" rx="4" fill="#cbd5e1"/>')
    inner = size * 0.54
    s.add(
        f'<g id="{s.id(key)}">'
        + "".join(pins)
        + f'<rect x="{x0:.1f}" y="{y0:.1f}" width="{size:.1f}" height="{size:.1f}" rx="22" '
          f'fill="{HEX_SLATE}" stroke="#e2e8f0" stroke-width="7"/>'
          f'<rect id="{s.id(key + "-core")}" x="{cx - inner / 2:.1f}" y="{cy - inner / 2:.1f}" '
          f'width="{inner:.1f}" height="{inner:.1f}" rx="12" fill="{core_color}" {s.glow}/>'
          f'</g>'
    )


def scene_1(p, d, a, sc):
    """0-4s HOOK
    VO: Toshiba never started with laptops. It began in 1875 with clockwork.
    Direction: A sleek laptop silhouette morphs backward into spinning brass clockwork gears stamped `1875`.
    """
    s = Scene(p, d, a)
    # Brass clockwork gears (hidden initially, revealed as laptop morphs backward)
    _gear_svg(s, "g1", 440, 930, 185, 14, HEX_BRASS)
    _gear_svg(s, "g2", 695, 760, 125, 10, HEX_BRASS_DARK)
    _gear_svg(s, "g3", 710, 1070, 95, 8, HEX_BRASS)
    for gk in ("g1", "g2", "g3"):
        s.set(gk, {"opacity": 0, "scale": 0.3}, 0)

    # Sleek laptop silhouette centered at (540, 880)
    s.add(
        f'<g id="{s.id("laptop")}">'
        f'<rect x="290" y="670" width="500" height="320" rx="22" fill="#0f172a" stroke="#e2e8f0" stroke-width="10"/>'
        f'<rect x="320" y="700" width="440" height="260" rx="10" fill="{s.rgba(BLUE, 0.25)}"/>'
        f'<path d="M220 1000 L860 1000 L900 1055 Q905 1070 885 1070 L195 1070 Q175 1070 180 1055 Z" '
        f'fill="#cbd5e1"/>'
        f'<rect x="470" y="1014" width="140" height="12" rx="6" fill="#64748b"/>'
        f'</g>'
    )
    # 1875 stamp
    s.text("yr", 540, 535, "1875", 104, YEL, 900)
    s.set("yr", {"opacity": 0}, 0)

    # Laptop enters, then shrinks/morphs backward into the gears
    s.enter("laptop", {"scale": 0.85, "svgOrigin": "540 880"}, at=0.05, dur=0.35)
    morph_t = d * 0.34
    s.to("laptop", {"scale": 0.2, "opacity": 0, "rotation": -25, "svgOrigin": "540 880"}, at=morph_t, dur=0.45, ease="power2.in")

    # Gears pop in and spin continuously in interlocking directions
    s.from_to("g1", {"scale": 0.2, "opacity": 0, "svgOrigin": "440 930"},
              {"scale": 1, "opacity": 1, "svgOrigin": "440 930"}, at=morph_t + 0.15, dur=0.45, ease="back.out(2)")
    s.from_to("g2", {"scale": 0.2, "opacity": 0, "svgOrigin": "695 760"},
              {"scale": 1, "opacity": 1, "svgOrigin": "695 760"}, at=morph_t + 0.25, dur=0.45, ease="back.out(2)")
    s.from_to("g3", {"scale": 0.2, "opacity": 0, "svgOrigin": "710 1070"},
              {"scale": 1, "opacity": 1, "svgOrigin": "710 1070"}, at=morph_t + 0.35, dur=0.45, ease="back.out(2)")

    rem = max(1.0, d - morph_t - 0.15)
    s.to("g1", {"rotation": 160, "svgOrigin": "440 930"}, at=morph_t + 0.15, dur=rem, ease="none")
    s.to("g2", {"rotation": -224, "svgOrigin": "695 760"}, at=morph_t + 0.25, dur=rem, ease="none")
    s.to("g3", {"rotation": -280, "svgOrigin": "710 1070"}, at=morph_t + 0.35, dur=rem, ease="none")

    s.from_to("yr", {"scale": 1.6, "opacity": 0, "svgOrigin": "540 535"},
              {"scale": 1, "opacity": 1, "svgOrigin": "540 535"}, at=d * 0.48, dur=0.4, ease="back.out(2.5)")
    return s.build()


def scene_2(p, d, a, sc):
    """4-9s RELATABLE_CONNECTION
    VO: Yet the phone in your pocket uses memory technology Toshiba engineers invented.
    Direction: A glowing smartphone slides in and opens to reveal a pulsing flash memory chip.
    """
    s = Scene(p, d, a)
    # Phone chassis & internal circuit traces
    s.add(
        f'<g id="{s.id("phone")}">'
        f'<rect x="355" y="540" width="370" height="680" rx="46" fill="#0f172a" stroke="#e2e8f0" stroke-width="10"/>'
        f'<rect x="382" y="585" width="316" height="590" rx="28" fill="#020617"/>'
        f'<path id="{s.id("tr1")}" d="M540 770 L540 640 L440 640" fill="none" stroke="{HEX_CYAN}" stroke-width="6" stroke-dasharray="260" stroke-dashoffset="260"/>'
        f'<path id="{s.id("tr2")}" d="M540 990 L540 1120 L640 1120" fill="none" stroke="{HEX_CYAN}" stroke-width="6" stroke-dasharray="260" stroke-dashoffset="260"/>'
        f'<path id="{s.id("tr3")}" d="M430 880 L395 880 L395 720" fill="none" stroke="{HEX_GREEN}" stroke-width="6" stroke-dasharray="220" stroke-dashoffset="220"/>'
        f'<path id="{s.id("tr4")}" d="M650 880 L685 880 L685 1040" fill="none" stroke="{HEX_GREEN}" stroke-width="6" stroke-dasharray="220" stroke-dashoffset="220"/>'
        f'</g>'
    )
    _chip_svg(s, "chip", 540, 880, 180, HEX_CYAN)
    s.set("chip", {"opacity": 0, "scale": 0.4, "svgOrigin": "540 880"}, 0)

    # Front glass cover that slides open to the left
    s.add(
        f'<g id="{s.id("cover")}">'
        f'<rect x="382" y="585" width="316" height="590" rx="28" fill="{s.rgba(BLUE, 0.28)}" stroke="#94a3b8" stroke-width="4"/>'
        f'<rect x="490" y="605" width="100" height="14" rx="7" fill="#cbd5e1"/>'
        f'</g>'
    )
    s.text("lbl", 540, 1320, "FLASH MEMORY", 48, BLUE, 800)
    s.set("lbl", {"opacity": 0}, 0)

    s.enter("phone", {"y": 140}, at=0.1, dur=0.55)
    s.enter("cover", {"y": 140}, at=0.1, dur=0.55)

    # Cover slides open to reveal chip
    open_t = d * 0.30
    s.to("cover", {"x": -250, "opacity": 0.18, "scaleX": 0.55, "transformOrigin": "0% 50%"}, at=open_t, dur=0.65, ease="power2.inOut")
    s.from_to("chip", {"scale": 0.4, "opacity": 0, "svgOrigin": "540 880"},
              {"scale": 1, "opacity": 1, "svgOrigin": "540 880"}, at=open_t + 0.15, dur=0.5, ease="back.out(2)")

    s.draw("tr1", 260, at=open_t + 0.35, dur=0.6)
    s.draw("tr2", 260, at=open_t + 0.42, dur=0.6)
    s.draw("tr3", 220, at=open_t + 0.50, dur=0.6)
    s.draw("tr4", 220, at=open_t + 0.56, dur=0.6)

    s.enter("lbl", {"y": 30}, at=d * 0.55, dur=0.45)
    s.loop("chip-core", {"scale": 1.16, "opacity": 0.65, "svgOrigin": "540 880"}, cycle=0.45, at=open_t + 0.5)
    return s.build()


def scene_3(p, d, a, sc):
    """9-14s CURIOSITY_BUILD_UP
    VO: How did an 1875 Tokyo workshop become a global electronics giant?
    Direction: A timeline ribbon unrolls from `1875` Tokyo to a glowing globe of circuit lines.
    """
    s = Scene(p, d, a)
    # 1875 Tokyo origin (bottom-left)
    s.add(f'<circle id="{s.id("dot1")}" cx="240" cy="1180" r="26" fill="{HEX_BRASS}" {s.glow}/>')
    s.text("yr1", 240, 1280, "1875", 64, YEL, 900)
    s.text("city", 240, 1345, "TOKYO", 36, WHITE, 700)

    # Timeline ribbon curving from (240, 1180) up-right to (760, 720)
    rib_len = 860
    s.add(
        f'<path id="{s.id("rib")}" d="M240 1180 C340 940 540 980 760 720" fill="none" '
        f'stroke="{HEX_CYAN}" stroke-width="18" stroke-linecap="round" '
        f'stroke-dasharray="{rib_len}" stroke-dashoffset="{rib_len}" {s.glow}/>'
    )

    # Glowing globe of circuit lines (top-right at 760, 720)
    gx, gy, gr = 760, 720, 210
    s.add(
        f'<g id="{s.id("globe")}">'
        f'<circle cx="{gx}" cy="{gy}" r="{gr}" fill="{s.rgba(BLUE, 0.14)}" stroke="{HEX_CYAN}" stroke-width="8" {s.glow}/>'
        f'<ellipse cx="{gx}" cy="{gy}" rx="{gr * 0.48:.0f}" ry="{gr}" fill="none" stroke="{HEX_CYAN}" stroke-width="5" opacity="0.75"/>'
        f'<ellipse cx="{gx}" cy="{gy}" rx="{gr}" ry="{gr * 0.42:.0f}" fill="none" stroke="{HEX_CYAN}" stroke-width="5" opacity="0.75"/>'
        f'<line x1="{gx - gr}" y1="{gy}" x2="{gx + gr}" y2="{gy}" stroke="{HEX_GREEN}" stroke-width="4" opacity="0.7"/>'
        f'<circle id="{s.id("n1")}" cx="{gx - 70}" cy="{gy - 70}" r="14" fill="{s.rgb(YEL)}"/>'
        f'<circle id="{s.id("n2")}" cx="{gx + 95}" cy="{gy - 30}" r="14" fill="{HEX_GREEN}"/>'
        f'<circle id="{s.id("n3")}" cx="{gx - 20}" cy="{gy + 95}" r="14" fill="{HEX_CYAN}"/>'
        f'</g>'
    )
    s.set("globe", {"opacity": 0, "scale": 0.3, "svgOrigin": f"{gx} {gy}"}, 0)

    s.enter("dot1", {"scale": 0.1, "svgOrigin": "240 1180"}, at=0.1, dur=0.4, ease="back.out(2.5)")
    s.enter("yr1", {"y": 30}, at=0.15, dur=0.4)
    s.enter("city", {"y": 30}, at=0.22, dur=0.4)
    s.draw("rib", rib_len, at=0.35, dur=d * 0.5, ease="power2.inOut")

    globe_t = d * 0.48
    s.from_to("globe", {"scale": 0.3, "opacity": 0, "svgOrigin": f"{gx} {gy}"},
              {"scale": 1, "opacity": 1, "svgOrigin": f"{gx} {gy}"}, at=globe_t, dur=0.6, ease="back.out(1.8)")
    s.loop("n1", {"scale": 1.6, "opacity": 0.5, "svgOrigin": f"{gx - 70} {gy - 70}"}, cycle=0.5, at=globe_t + 0.4)
    s.loop("n2", {"scale": 1.6, "opacity": 0.5, "svgOrigin": f"{gx + 95} {gy - 30}"}, cycle=0.65, at=globe_t + 0.55)
    s.loop("n3", {"scale": 1.6, "opacity": 0.5, "svgOrigin": f"{gx - 20} {gy + 95}"}, cycle=0.55, at=globe_t + 0.7)
    return s.build()


def scene_4(p, d, a, sc):
    """14-23s CORE_EXPLANATION
    VO: Inventor Tanaka Hisashige opened a telegraph workshop in 1875. In 1939, it merged with Japan's first lightbulb maker, forming Tokyo Shibaura—shortened to Toshiba.
    Direction: A telegraph key and an incandescent bulb slide together from opposite sides, merging in `1939` into the Toshiba emblem.
    """
    s = Scene(p, d, a)
    # Left: Telegraph key centered around (260, 880)
    s.add(
        f'<g id="{s.id("tele")}">'
        f'<rect x="130" y="950" width="260" height="44" rx="10" fill="#64748b"/>'
        f'<rect x="230" y="910" width="60" height="40" rx="6" fill="{HEX_BRASS_DARK}"/>'
        f'<g id="{s.id("lever")}">'
        f'<rect x="150" y="882" width="210" height="18" rx="8" fill="{HEX_BRASS}"/>'
        f'<circle cx="165" cy="868" r="24" fill="#0f172a" stroke="{HEX_BRASS}" stroke-width="6"/>'
        f'</g>'
        f'<circle cx="340" cy="942" r="12" fill="{HEX_CYAN}"/>'
        f'</g>'
    )
    # Right: Incandescent lightbulb centered around (820, 880)
    s.add(
        f'<g id="{s.id("bulb")}">'
        f'<circle id="{s.id("glowb")}" cx="820" cy="830" r="105" fill="{s.rgba(YEL, 0.22)}"/>'
        f'<path d="M750 830 A70 70 0 1 1 890 830 C890 885 855 905 855 935 L785 935 C785 905 750 885 750 830 Z" '
        f'fill="{s.rgba(YEL, 0.35)}" stroke="#fde68a" stroke-width="8"/>'
        f'<path d="M800 915 L805 840 L820 860 L835 840 L840 915" fill="none" stroke="{s.rgb(YEL)}" stroke-width="6" stroke-linecap="round"/>'
        f'<rect x="785" y="938" width="70" height="48" rx="10" fill="#94a3b8"/>'
        f'</g>'
    )

    # Center merger elements: 1939 + ring + TOSHIBA emblem
    s.text("yr", 540, 560, "1939", 96, YEL, 900)
    s.add(f'<circle id="{s.id("ring")}" cx="540" cy="880" r="180" fill="none" stroke="{HEX_RED}" stroke-width="12" opacity="0"/>')
    s.add(
        f'<g id="{s.id("emblem")}">'
        f'<rect x="290" y="795" width="500" height="170" rx="32" fill="{HEX_RED}" {s.glow}/>'
        f'<text x="540" y="908" text-anchor="middle" fill="#ffffff" font-family="system-ui,sans-serif" '
        f'font-size="88" font-weight="900" letter-spacing="8">TOSHIBA</text>'
        f'</g>'
    )
    s.set("yr", {"opacity": 0}, 0)
    s.set("emblem", {"opacity": 0, "scale": 0.4, "svgOrigin": "540 880"}, 0)

    # 1. Telegraph enters from left and taps
    s.enter("tele", {"x": -220}, at=0.1, dur=0.55)
    s.from_to("lever", {"rotation": 0, "svgOrigin": "260 890"}, {"rotation": -8, "svgOrigin": "260 890", "repeat": 3, "yoyo": True},
              at=0.8, dur=0.22, ease="none")

    # 2. Lightbulb enters from right
    s.enter("bulb", {"x": 220}, at=d * 0.30, dur=0.55)

    # 3. Both slide inward to merge at 1939
    merge_t = d * 0.56
    s.to("tele", {"x": 280, "opacity": 0, "scale": 0.6, "svgOrigin": "260 880"}, at=merge_t, dur=0.6, ease="power2.in")
    s.to("bulb", {"x": -280, "opacity": 0, "scale": 0.6, "svgOrigin": "820 880"}, at=merge_t, dur=0.6, ease="power2.in")

    s.set("ring", {"scale": 0.3, "opacity": 1, "svgOrigin": "540 880"}, merge_t + 0.45)
    s.to("ring", {"scale": 1.6, "opacity": 0, "svgOrigin": "540 880"}, at=merge_t + 0.45, dur=0.6, ease="power2.out")
    s.from_to("yr", {"scale": 1.4, "opacity": 0, "svgOrigin": "540 560"},
              {"scale": 1, "opacity": 1, "svgOrigin": "540 560"}, at=merge_t + 0.4, dur=0.45, ease="back.out(2)")
    s.from_to("emblem", {"scale": 0.4, "opacity": 0, "svgOrigin": "540 880"},
              {"scale": 1, "opacity": 1, "svgOrigin": "540 880"}, at=merge_t + 0.55, dur=0.55, ease="back.out(2)")
    s.loop("emblem", {"scale": 1.04, "svgOrigin": "540 880"}, cycle=0.7, at=merge_t + 1.1)
    return s.build()


def scene_5(p, d, a, sc):
    """23-29s THE_BIG_REVEAL
    VO: Here's the secret: in 1987, Toshiba invented NAND flash memory, replacing clunky magnetic disks.
    Direction: A bulky spinning hard disk shrinks into a compact `1987` NAND flash grid lighting up cell by cell.
    """
    s = Scene(p, d, a)
    # Bulky magnetic hard disk at (540, 880)
    s.add(
        f'<g id="{s.id("hdd")}">'
        f'<rect x="270" y="610" width="540" height="540" rx="44" fill="#334155" stroke="#94a3b8" stroke-width="10"/>'
        f'<g id="{s.id("platter")}">'
        f'<circle cx="540" cy="880" r="205" fill="#cbd5e1" stroke="#475569" stroke-width="10"/>'
        f'<circle cx="540" cy="880" r="65" fill="#1e293b"/>'
        f'<line x1="540" y1="675" x2="540" y2="815" stroke="#64748b" stroke-width="8"/>'
        f'</g>'
        f'<path d="M740 1080 L590 910" stroke="#e2e8f0" stroke-width="18" stroke-linecap="round"/>'
        f'<circle cx="740" cy="1080" r="28" fill="#0f172a" stroke="#e2e8f0" stroke-width="6"/>'
        f'</g>'
    )

    # 1987 NAND flash 4x4 grid (hidden initially)
    cells_svg = []
    gx0, gy0, step, cw = 370, 710, 90, 74
    for r in range(4):
        for c in range(4):
            idx = r * 4 + c
            cx = gx0 + c * step
            cy = gy0 + r * step
            cells_svg.append(
                f'<rect id="{s.id(f"c{idx}")}" x="{cx}" y="{cy}" width="{cw}" height="{cw}" rx="12" '
                f'fill="#1e293b" stroke="{HEX_CYAN}" stroke-width="4"/>'
            )
    s.add(
        f'<g id="{s.id("grid")}">'
        f'<rect x="335" y="675" width="410" height="410" rx="28" fill="#0f172a" stroke="#e2e8f0" stroke-width="8"/>'
        + "".join(cells_svg)
        + f'</g>'
    )
    s.set("grid", {"opacity": 0, "scale": 0.4, "svgOrigin": "540 880"}, 0)

    s.text("yr", 540, 540, "1987", 92, YEL, 900)
    s.text("nand", 540, 1210, "NAND FLASH", 56, GREEN, 900)
    s.set("yr", {"opacity": 0}, 0)
    s.set("nand", {"opacity": 0}, 0)

    # Spin bulky disk, then shrink away
    s.enter("hdd", {"scale": 0.85, "svgOrigin": "540 880"}, at=0.08, dur=0.4)
    s.to("platter", {"rotation": 220, "svgOrigin": "540 880"}, at=0.1, dur=d * 0.35, ease="none")
    shrink_t = d * 0.34
    s.to("hdd", {"scale": 0.2, "opacity": 0, "svgOrigin": "540 880"}, at=shrink_t, dur=0.45, ease="power2.in")

    # Reveal compact 1987 NAND grid and light up cell by cell
    s.from_to("grid", {"scale": 0.4, "opacity": 0, "svgOrigin": "540 880"},
              {"scale": 1, "opacity": 1, "svgOrigin": "540 880"}, at=shrink_t + 0.15, dur=0.45, ease="back.out(2)")
    s.from_to("yr", {"y": 25, "opacity": 0}, {"y": 0, "opacity": 1}, at=shrink_t + 0.2, dur=0.35)
    s.from_to("nand", {"y": 25, "opacity": 0}, {"y": 0, "opacity": 1}, at=shrink_t + 0.35, dur=0.4)

    cell_start = shrink_t + 0.45
    cell_span = max(0.8, d - cell_start - 0.5)
    for idx in range(16):
        col = HEX_GREEN if idx % 3 == 0 else (HEX_CYAN if idx % 2 == 0 else "#facc15")
        s.to(f"c{idx}", {"fill": col}, at=cell_start + idx * (cell_span / 16), dur=0.15, ease="none")
    s.loop("grid", {"scale": 1.03, "svgOrigin": "540 880"}, cycle=0.6, at=cell_start + cell_span * 0.7)
    return s.build()


def scene_6(p, d, a, sc):
    """29-34s REAL_WORLD_APPLICATION
    VO: That chip still powers your SSDs and phones—even after Toshiba went private in 2023.
    Direction: Glowing memory blocks flow into an SSD and phone while a `2023` stock ticker folds into a private vault icon.
    """
    s = Scene(p, d, a)
    # Top half: glowing memory blocks flowing into SSD and Phone
    _chip_svg(s, "src", 220, 680, 110, HEX_CYAN)
    # SSD (top-right)
    s.add(
        f'<g id="{s.id("ssd")}">'
        f'<rect x="660" y="520" width="230" height="105" rx="16" fill="#1e293b" stroke="#e2e8f0" stroke-width="6"/>'
        f'<rect x="685" y="545" width="48" height="55" rx="6" fill="{HEX_CYAN}"/>'
        f'<rect x="748" y="545" width="48" height="55" rx="6" fill="{HEX_CYAN}"/>'
        f'</g>'
    )
    s.text("ssdl", 775, 665, "SSD", 34, WHITE, 800)
    # Phone (mid-right)
    s.icon("phone", "ph", 775, 815, 130, BLUE)

    # Flowing memory blocks
    s.add(f'<rect id="{s.id("blk1")}" x="290" y="655" width="38" height="38" rx="8" fill="{HEX_GREEN}" {s.glow}/>')
    s.add(f'<rect id="{s.id("blk2")}" x="290" y="655" width="38" height="38" rx="8" fill="{HEX_CYAN}" {s.glow}/>')
    s.set("blk1", {"opacity": 0}, 0).set("blk2", {"opacity": 0}, 0)

    s.enter("src", {"scale": 0.4, "svgOrigin": "220 680"}, at=0.1, dur=0.4)
    s.enter("ssd", {"x": 80}, at=0.15, dur=0.45)
    s.enter("ssdl", {"x": 80}, at=0.2, dur=0.45)
    s.enter("ph", {"x": 80}, at=0.25, dur=0.45)

    s.set("blk1", {"x": 0, "y": 0, "opacity": 1}, 0.45)
    s.to("blk1", {"x": 380, "y": -95, "opacity": 0}, at=0.45, dur=0.9, ease="power2.inOut")
    s.set("blk2", {"x": 0, "y": 0, "opacity": 1}, 0.65)
    s.to("blk2", {"x": 380, "y": 140, "opacity": 0}, at=0.65, dur=0.9, ease="power2.inOut")

    # Divider
    s.add('<line x1="160" y1="940" x2="920" y2="940" stroke="rgba(255,255,255,0.16)" stroke-width="4" stroke-dasharray="12 10"/>')

    # Bottom half: 2023 stock ticker folds into a private vault icon
    s.text("yr23", 310, 1080, "2023", 68, YEL, 900)
    s.add(
        f'<path id="{s.id("tick")}" d="M180 1240 L260 1190 L330 1225 L420 1135 L500 1170" '
        f'fill="none" stroke="{HEX_RED}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round" '
        f'stroke-dasharray="420" stroke-dashoffset="420"/>'
    )
    # Vault / Lock icon on right-center (680, 1180)
    s.add(
        f'<g id="{s.id("vault")}">'
        f'<rect x="580" y="1065" width="210" height="210" rx="34" fill="#1e293b" stroke="{HEX_GREEN}" stroke-width="10" {s.glow}/>'
        f'<circle id="{s.id("dial")}" cx="685" cy="1170" r="52" fill="#0f172a" stroke="#e2e8f0" stroke-width="8"/>'
        f'<line x1="685" y1="1125" x2="685" y2="1152" stroke="{s.rgb(YEL)}" stroke-width="8" stroke-linecap="round"/>'
        f'</g>'
    )
    s.text("priv", 685, 1345, "PRIVATE", 42, GREEN, 800)
    s.set("vault", {"opacity": 0, "scale": 0.3, "svgOrigin": "685 1170"}, 0)
    s.set("priv", {"opacity": 0}, 0)

    t_tick = d * 0.36
    s.enter("yr23", {"y": 25}, at=t_tick, dur=0.35)
    s.draw("tick", 420, at=t_tick + 0.1, dur=0.6)
    fold_t = d * 0.56
    s.to("tick", {"scaleX": 0.15, "x": 220, "opacity": 0, "transformOrigin": "100% 50%"}, at=fold_t, dur=0.4, ease="power2.in")
    s.from_to("vault", {"scale": 0.3, "opacity": 0, "svgOrigin": "685 1170"},
              {"scale": 1, "opacity": 1, "svgOrigin": "685 1170"}, at=fold_t + 0.2, dur=0.5, ease="back.out(2)")
    s.enter("priv", {"y": 20}, at=fold_t + 0.35, dur=0.4)
    s.loop("dial", {"rotation": 90, "svgOrigin": "685 1170"}, cycle=0.75, at=fold_t + 0.6)
    return s.build()


def scene_7(p, d, a, sc):
    """34-38s STRONG_CLOSING
    VO: A century of clockwork precision still runs inside your pocket today.
    Direction: Next-episode card.
    """
    s = Scene(p, d, a)
    # Next-episode card frame
    s.add(
        f'<rect id="{s.id("card")}" x="140" y="540" width="800" height="720" rx="44" '
        f'fill="rgba(15,23,42,0.85)" stroke="{s.rgba(a, 0.7)}" stroke-width="8"/>'
    )
    s.text("ne", 540, 635, "NEXT EPISODE", 40, YEL, 800)
    _gear_svg(s, "gear", 455, 860, 125, 12, HEX_BRASS)
    _chip_svg(s, "chip", 635, 860, 130, HEX_CYAN)
    s.text("nt", 540, 1125, "NAND FLASH MEMORY", 42, WHITE, 900)

    s.enter("card", {"scale": 0.9, "svgOrigin": "540 900"}, at=0.05, dur=0.45)
    s.enter("ne", {"y": 20}, at=0.15, dur=0.35)
    s.enter("gear", {"scale": 0.4, "svgOrigin": "455 860"}, at=0.2, dur=0.45, ease="back.out(2)")
    s.enter("chip", {"scale": 0.4, "svgOrigin": "635 860"}, at=0.3, dur=0.45, ease="back.out(2)")
    s.enter("nt", {"y": 25}, at=0.4, dur=0.45)

    s.to("gear", {"rotation": 140, "svgOrigin": "455 860"}, at=0.2, dur=max(1.0, d - 0.2), ease="none")
    s.loop("chip-core", {"scale": 1.18, "opacity": 0.65, "svgOrigin": "635 860"}, cycle=0.45, at=0.5)
    return s.build()
