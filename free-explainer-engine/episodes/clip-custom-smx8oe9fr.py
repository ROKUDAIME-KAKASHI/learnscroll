"""Bespoke animations for clip-custom-smx8oe9fr: How a 1938 Noodle Shop Became Samsung

One function per scene, written from that scene's visual direction. Kit and rules: engine/visuals/kit.py
"""
from engine.visuals.kit import BLUE, GREEN, ORANGE, RED, WHITE, YEL, Scene, math  # noqa: F401

HEX_SAMSUNG = "#38bdf8"
HEX_GOLD = "#fbbf24"
HEX_WOOD = "#b45309"
HEX_WOOD_DARK = "#78350f"
HEX_SLATE = "#1e293b"
HEX_PCB = "#064e3b"


def _star_path(cx: float, cy: float, r_out: float, r_in: float) -> str:
    pts = []
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        r = r_out if i % 2 == 0 else r_in
        pts.append(f"{cx + r * math.cos(ang):.1f},{cy + r * math.sin(ang):.1f}")
    return "M" + " L".join(pts) + " Z"


def scene_1(p, d, a, sc):
    """0-4s HOOK
    VO: In 1938, Samsung didn't sell phones—it sold dried fish and noodles.
    Direction: A modern smartphone morphs backward into a `1938` wooden crate holding dried fish and noodle bundles.
    """
    s = Scene(p, d, a)
    # Year counter rewinding from 2026 to 1938
    s.counter("yr", 540, 545, 1938, at=0.15, dur=d * 0.5, start=2026, size=84, color=YEL)

    # Modern smartphone (starts visible, shrinks & fades out as we rewind)
    s.add(
        f'<g id="{s.id("phone")}">'
        '<rect x="390" y="580" width="300" height="580" rx="44" fill="#0f172a" stroke="#e2e8f0" stroke-width="10"/>'
        f'<rect x="414" y="620" width="252" height="480" rx="24" fill="{HEX_SAMSUNG}" opacity="0.28"/>'
        '<rect x="500" y="596" width="80" height="12" rx="6" fill="#64748b"/>'
        '<circle cx="540" cy="860" r="56" fill="none" stroke="#38bdf8" stroke-width="6" opacity="0.7"/>'
        '</g>'
    )
    # Red "NO" slash across the phone
    s.add(f'<line id="{s.id("slash")}" x1="360" y1="1120" x2="720" y2="620" stroke="#ef4444" stroke-width="18" '
          'stroke-linecap="round" stroke-dasharray="620" stroke-dashoffset="620"/>')
    s.enter("phone", {"scale": 0.9, "svgOrigin": "540 870"}, at=0.0, dur=0.35)
    s.draw("slash", 620, at=0.35, dur=0.4)
    s.to("phone", {"scale": 0.25, "opacity": 0, "svgOrigin": "540 870"}, at=d * 0.45, dur=0.45, ease="power2.in")
    s.to("slash", {"opacity": 0}, at=d * 0.45, dur=0.3)

    # 1938 wooden crate with dried fish & noodle bundles
    s.add(
        f'<g id="{s.id("crate")}">'
        f'<rect x="270" y="880" width="540" height="360" rx="18" fill="{HEX_WOOD}" stroke="#f59e0b" stroke-width="6"/>'
        f'<rect x="295" y="910" width="490" height="70" rx="8" fill="{HEX_WOOD_DARK}"/>'
        f'<rect x="295" y="1005" width="490" height="70" rx="8" fill="{HEX_WOOD_DARK}"/>'
        f'<rect x="295" y="1100" width="490" height="70" rx="8" fill="{HEX_WOOD_DARK}"/>'
        '</g>'
    )
    s.text("c-lbl", 540, 1055, "1938", 64, YEL, 900)
    s.set("crate", {"opacity": 0}, 0).set("c-lbl", {"opacity": 0}, 0)
    s.enter("crate", {"scale": 0.4, "svgOrigin": "540 1060"}, at=d * 0.48, dur=0.5, ease="back.out(2)")
    s.enter("c-lbl", {"scale": 0.5, "svgOrigin": "540 1055"}, at=d * 0.55, dur=0.4)

    # Dried fish (left) & wavy noodle bundle (right) rising out of the crate
    s.add(
        f'<g id="{s.id("fish")}">'
        '<path d="M320 820 C370 740 460 740 500 820 C460 885 370 885 320 820 Z" fill="#94a3b8" stroke="#e2e8f0" stroke-width="5"/>'
        '<path d="M320 820 L270 775 L285 820 L270 865 Z" fill="#64748b" stroke="#e2e8f0" stroke-width="4"/>'
        '<circle cx="465" cy="805" r="7" fill="#0f172a"/>'
        '</g>'
    )
    s.add(
        f'<g id="{s.id("noodles")}">'
        '<path d="M600 870 C590 790 630 740 620 670" fill="none" stroke="#fde047" stroke-width="14" stroke-linecap="round"/>'
        '<path d="M645 870 C660 790 625 740 655 660" fill="none" stroke="#facc15" stroke-width="14" stroke-linecap="round"/>'
        '<path d="M690 870 C675 790 715 740 695 675" fill="none" stroke="#fde047" stroke-width="14" stroke-linecap="round"/>'
        '<path d="M735 870 C745 790 710 745 735 685" fill="none" stroke="#eab308" stroke-width="14" stroke-linecap="round"/>'
        '<rect x="585" y="835" width="170" height="26" rx="10" fill="#dc2626"/>'
        '</g>'
    )
    s.set("fish", {"opacity": 0}, 0).set("noodles", {"opacity": 0}, 0)
    s.enter("fish", {"y": 110}, at=d * 0.58, dur=0.45, ease="back.out(2)")
    s.enter("noodles", {"y": 110}, at=d * 0.64, dur=0.45, ease="back.out(2)")
    s.loop("fish", {"y": -14, "rotation": -4, "svgOrigin": "400 820"}, cycle=0.7, at=d * 0.72)
    s.loop("noodles", {"y": -16, "rotation": 3, "svgOrigin": "665 780"}, cycle=0.65, at=d * 0.75)
    return s.build()


def scene_2(p, d, a, sc):
    """4-9s RELATABLE_CONNECTION
    VO: Today, its screens, memory chips, or Galaxy phones sit right inside your pocket.
    Direction: A pocket outline opens to reveal a glowing phone, an OLED screen layer, and a silicon memory chip.
    """
    s = Scene(p, d, a)
    # Pocket base + stitch outline
    s.add(
        f'<g id="{s.id("pocket")}">'
        '<path d="M290 920 L790 920 L790 1240 Q790 1350 540 1380 Q290 1350 290 1240 Z" '
        'fill="rgba(30,58,138,0.45)" stroke="#60a5fa" stroke-width="8"/>'
        '<path d="M316 950 L764 950 L764 1230 Q764 1320 540 1348 Q316 1320 316 1230 Z" '
        'fill="none" stroke="#93c5fd" stroke-width="4" stroke-dasharray="14 12"/>'
        '</g>'
    )
    s.enter("pocket", {"y": 100}, at=0.1, dur=0.55)

    # 1. OLED screen layer (left)
    s.add(
        f'<g id="{s.id("oled")}">'
        '<rect x="170" y="560" width="230" height="310" rx="22" fill="#0f172a" stroke="#38bdf8" stroke-width="7"/>'
        '<rect x="192" y="584" width="186" height="262" rx="14" fill="rgba(56,189,248,0.3)"/>'
        '<circle cx="240" cy="660" r="18" fill="#ef4444"/><circle cx="285" cy="660" r="18" fill="#22c55e"/><circle cx="330" cy="660" r="18" fill="#3b82f6"/>'
        '<text x="285" y="790" text-anchor="middle" fill="#ffffff" font-family="Inter" font-weight="900" font-size="36">OLED</text>'
        '</g>'
    )

    # 2. Silicon memory chip (right)
    pins = "".join(
        f'<rect x="{685 + i * 28}" y="555" width="14" height="22" rx="3" fill="#fbbf24"/>'
        f'<rect x="{685 + i * 28}" y="813" width="14" height="22" rx="3" fill="#fbbf24"/>'
        for i in range(6)
    )
    s.add(
        f'<g id="{s.id("chip")}">'
        f'{pins}'
        '<rect x="665" y="575" width="210" height="240" rx="20" fill="#1e293b" stroke="#fbbf24" stroke-width="7"/>'
        '<rect x="700" y="610" width="140" height="170" rx="10" fill="#0f172a" stroke="#38bdf8" stroke-width="4"/>'
        '<text x="770" y="706" text-anchor="middle" fill="#fbbf24" font-family="Inter" font-weight="900" font-size="30">MEMORY</text>'
        '</g>'
    )

    # 3. Galaxy phone (center)
    s.add(
        f'<g id="{s.id("galaxy")}">'
        f'<rect x="430" y="480" width="220" height="430" rx="36" fill="#0f172a" stroke="#fff" stroke-width="8" {s.glow}/>'
        '<rect x="450" y="510" width="180" height="370" rx="20" fill="rgba(56,189,248,0.35)"/>'
        '<circle cx="540" cy="496" r="6" fill="#94a3b8"/>'
        '<text x="540" y="706" text-anchor="middle" fill="#ffffff" font-family="Inter" font-weight="900" font-size="38">GALAXY</text>'
        '</g>'
    )

    for k in ("oled", "chip", "galaxy"):
        s.set(k, {"opacity": 0}, 0)

    s.enter("oled", {"y": 240, "scale": 0.5, "svgOrigin": "285 715"}, at=d * 0.12, dur=0.5, ease="back.out(1.8)")
    s.enter("chip", {"y": 240, "scale": 0.5, "svgOrigin": "770 695"}, at=d * 0.28, dur=0.5, ease="back.out(1.8)")
    s.enter("galaxy", {"y": 260, "scale": 0.5, "svgOrigin": "540 695"}, at=d * 0.44, dur=0.55, ease="back.out(1.8)")

    s.loop("oled", {"y": -14}, cycle=0.9, at=d * 0.55)
    s.loop("chip", {"y": -14}, cycle=1.0, at=d * 0.6)
    s.loop("galaxy", {"y": -16}, cycle=0.85, at=d * 0.65)
    return s.build()


def scene_3(p, d, a, sc):
    """9-14s CURIOSITY_BUILD_UP
    VO: How did a tiny Korean grocery store become one of the world's largest tech giants?
    Direction: A small 1938 storefront scales up against a towering skyline of modern glass tech towers with a rising timeline.
    """
    s = Scene(p, d, a)
    # Ground baseline
    s.add('<line x1="80" y1="1320" x2="1000" y2="1320" stroke="rgba(255,255,255,0.28)" stroke-width="6"/>')

    # Small 1938 storefront (left)
    s.add(
        f'<g id="{s.id("shop")}">'
        '<polygon points="100,1150 220,1060 340,1150" fill="#b45309" stroke="#fbbf24" stroke-width="5"/>'
        '<rect x="120" y="1150" width="200" height="170" fill="#78350f" stroke="#fbbf24" stroke-width="5"/>'
        '<rect x="150" y="1210" width="60" height="110" fill="#451a03" stroke="#fcd34d" stroke-width="3"/>'
        '<rect x="235" y="1200" width="60" height="55" fill="#fde68a" opacity="0.7"/>'
        '</g>'
    )
    s.text("t-shop", 220, 1380, "1938 STORE", 34, YEL, 800)

    # Modern glass tech towers (center-right)
    towers = [
        ("tw1", 400, 880, 110, 440, "#0284c7"),
        ("tw2", 540, 700, 125, 620, "#0ea5e9"),
        ("tw3", 695, 530, 140, 790, "#38bdf8"),
        ("tw4", 865, 640, 115, 680, "#0284c7"),
    ]
    for tid, tx, ty, tw, th, col in towers:
        s.add(f'<rect id="{s.id(tid)}" x="{tx}" y="{ty}" width="{tw}" height="{th}" rx="10" '
              f'fill="rgba(14,165,233,0.28)" stroke="{col}" stroke-width="6"/>')
        s.set(tid, {"scaleY": 0, "transformOrigin": "50% 100%"}, 0)

    # Rising growth arrow from shop to tallest tower
    s.add(f'<path id="{s.id("rise")}" d="M220 1030 Q450 860 755 495" fill="none" stroke="#fbbf24" '
          'stroke-width="10" stroke-linecap="round" stroke-dasharray="780" stroke-dashoffset="780"/>')
    # Question mark badge at peak
    s.add(f'<g id="{s.id("qbadge")}"><circle cx="765" cy="485" r="56" fill="#0f172a" stroke="#fbbf24" stroke-width="7" {s.glow}/></g>')
    s.text("qmark", 765, 506, "?", 68, YEL, 900)
    s.text("t-giant", 700, 1380, "TECH GIANT", 34, BLUE, 800)

    s.enter("shop", {"y": 40}, at=0.1, dur=0.45)
    s.enter("t-shop", {"opacity": 0}, at=0.2, dur=0.35)
    for idx, (tid, *_rest) in enumerate(towers):
        s.to(tid, {"scaleY": 1, "transformOrigin": "50% 100%"}, at=d * 0.25 + idx * 0.22, dur=0.6, ease="power3.out")
    s.enter("t-giant", {"opacity": 0}, at=d * 0.45, dur=0.4)
    s.draw("rise", 780, at=d * 0.48, dur=0.85)
    s.set("qbadge", {"opacity": 0}, 0).set("qmark", {"opacity": 0}, 0)
    s.enter("qbadge", {"scale": 0.2, "svgOrigin": "765 485"}, at=d * 0.7, dur=0.4, ease="back.out(2.5)")
    s.enter("qmark", {"scale": 0.2, "svgOrigin": "765 485"}, at=d * 0.72, dur=0.4, ease="back.out(2.5)")
    s.loop("qbadge", {"scale": 1.1, "svgOrigin": "765 485"}, cycle=0.55, at=d * 0.82)
    s.loop("qmark", {"scale": 1.1, "svgOrigin": "765 485"}, cycle=0.55, at=d * 0.82)
    return s.build()


def scene_4(p, d, a, sc):
    """14-23s CORE_EXPLANATION
    VO: Founder Lee Byung-chul named it Samsung—meaning three stars—for strength. After the 1950s, it expanded from food into textiles, insurance, and TVs.
    Direction: Three bright stars ignite above a timeline from `1938` to `1969`, branching into spools of thread, a shield, and a retro TV.
    """
    s = Scene(p, d, a)
    # Three bright stars
    star_xs = (340, 540, 740)
    for i, sx in enumerate(star_xs):
        sk = f"star{i}"
        s.add(f'<path id="{s.id(sk)}" d="{_star_path(sx, 530, 68, 28)}" fill="#fbbf24" stroke="#fef08a" stroke-width="5" {s.glow}/>')
        s.set(sk, {"opacity": 0, "scale": 0.2, "svgOrigin": f"{sx} 530"}, 0)
        s.to(sk, {"opacity": 1, "scale": 1, "svgOrigin": f"{sx} 530"}, at=0.25 + i * 0.35, dur=0.45, ease="back.out(2.5)")
        s.loop(sk, {"scale": 1.12, "svgOrigin": f"{sx} 530"}, cycle=0.8, at=1.5 + i * 0.15)

    s.text("t-stars", 540, 655, "THREE STARS", 46, YEL, 900)
    s.set("t-stars", {"opacity": 0}, 0)
    s.enter("t-stars", {"y": 20}, at=1.1, dur=0.45)

    # Timeline 1938 -> 1969
    s.add(f'<line id="{s.id("tline")}" x1="180" y1="770" x2="900" y2="770" stroke="#38bdf8" '
          'stroke-width="10" stroke-linecap="round" stroke-dasharray="720" stroke-dashoffset="720"/>')
    s.text("yr1", 180, 730, "1938", 38, WHITE, 800)
    s.text("yr2", 900, 730, "1969", 38, WHITE, 800)
    s.set("yr1", {"opacity": 0}, 0).set("yr2", {"opacity": 0}, 0)
    s.enter("yr1", {"scale": 0.5, "svgOrigin": "180 730"}, at=d * 0.25, dur=0.35)
    s.draw("tline", 720, at=d * 0.28, dur=0.9)
    s.enter("yr2", {"scale": 0.5, "svgOrigin": "900 730"}, at=d * 0.36, dur=0.35)

    # Three downward branches: Textiles (x=230), Insurance (x=540), Retro TV (x=850)
    for i, bx in enumerate((230, 540, 850)):
        s.add(f'<line id="{s.id(f"br{i}")}" x1="{bx}" y1="770" x2="{bx}" y2="920" stroke="#94a3b8" '
              'stroke-width="6" stroke-dasharray="150" stroke-dashoffset="150"/>')
        s.draw(f"br{i}", 150, at=d * (0.45 + i * 0.13), dur=0.4)

    # 1. Spool of thread (Textiles)
    s.add(
        f'<g id="{s.id("spool")}">'
        '<rect x="165" y="945" width="130" height="24" rx="8" fill="#cbd5e1"/>'
        '<rect x="165" y="1105" width="130" height="24" rx="8" fill="#cbd5e1"/>'
        '<rect x="180" y="969" width="100" height="136" fill="#f97316"/>'
        '<line x1="180" y1="1005" x2="280" y2="1005" stroke="#fed7aa" stroke-width="5"/>'
        '<line x1="180" y1="1037" x2="280" y2="1037" stroke="#fed7aa" stroke-width="5"/>'
        '<line x1="180" y1="1069" x2="280" y2="1069" stroke="#fed7aa" stroke-width="5"/>'
        '</g>'
    )
    s.text("l-tex", 230, 1200, "TEXTILES", 32, ORANGE, 800)

    # 2. Shield (Insurance)
    s.add(
        f'<g id="{s.id("shield")}">'
        '<path d="M540 940 L625 975 L615 1065 Q605 1125 540 1155 Q475 1125 465 1065 L455 975 Z" '
        'fill="rgba(52,211,153,0.25)" stroke="#34d399" stroke-width="8"/>'
        '<path d="M505 1045 L532 1072 L580 1015" fill="none" stroke="#34d399" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>'
        '</g>'
    )
    s.text("l-ins", 540, 1200, "INSURANCE", 32, GREEN, 800)

    # 3. Retro TV (1969 TV)
    s.add(
        f'<g id="{s.id("tv")}">'
        '<line x1="825" y1="955" x2="795" y2="905" stroke="#cbd5e1" stroke-width="6" stroke-linecap="round"/>'
        '<line x1="875" y1="955" x2="905" y2="905" stroke="#cbd5e1" stroke-width="6" stroke-linecap="round"/>'
        '<rect x="755" y="955" width="190" height="150" rx="20" fill="#334155" stroke="#e2e8f0" stroke-width="7"/>'
        '<rect x="775" y="975" width="115" height="110" rx="12" fill="#94a3b8"/>'
        '<circle cx="916" cy="1005" r="12" fill="#fbbf24"/><circle cx="916" cy="1045" r="12" fill="#cbd5e1"/>'
        '</g>'
    )
    s.text("l-tv", 850, 1200, "1969 TV", 32, BLUE, 800)

    for idx, (obj, lbl, cx) in enumerate((("spool", "l-tex", 230), ("shield", "l-ins", 540), ("tv", "l-tv", 850))):
        s.set(obj, {"opacity": 0}, 0).set(lbl, {"opacity": 0}, 0)
        t_obj = d * (0.5 + idx * 0.13)
        s.enter(obj, {"scale": 0.4, "svgOrigin": f"{cx} 1040"}, at=t_obj, dur=0.45, ease="back.out(2)")
        s.enter(lbl, {"y": 20}, at=t_obj + 0.1, dur=0.35)
        s.loop(obj, {"y": -10}, cycle=0.9, at=t_obj + 0.5)
    return s.build()


def scene_5(p, d, a, sc):
    """23-29s THE_BIG_REVEAL
    VO: But here's the twist: Samsung makes its biggest impact inside other brands' devices, building memory chips.
    Direction: A phone chassis opens up to show a glowing Samsung memory wafer snapping into the motherboard of another brand's device.
    """
    s = Scene(p, d, a)
    # Motherboard inside phone chassis
    s.add(
        f'<g id="{s.id("board")}">'
        '<rect x="340" y="520" width="400" height="740" rx="46" fill="#0f172a" stroke="#94a3b8" stroke-width="8"/>'
        f'<rect x="370" y="560" width="340" height="660" rx="28" fill="{HEX_PCB}" stroke="#10b981" stroke-width="5"/>'
        '<path d="M410 640 L480 640 L480 760 M670 640 L600 640 L600 760 M410 1120 L480 1120 L480 980 M670 1120 L600 1120 L600 980" '
        'fill="none" stroke="#34d399" stroke-width="5" opacity="0.55"/>'
        '<rect x="445" y="765" width="190" height="190" rx="16" fill="#022c22" stroke="#fbbf24" stroke-width="4" stroke-dasharray="12 8"/>'
        '</g>'
    )
    # Front screen cover that slides left to open the device
    s.add(
        f'<g id="{s.id("cover")}">'
        '<rect x="340" y="520" width="400" height="740" rx="46" fill="#1e293b" stroke="#e2e8f0" stroke-width="8"/>'
        '<rect x="366" y="556" width="348" height="668" rx="28" fill="rgba(148,163,184,0.22)"/>'
        '</g>'
    )
    s.enter("board", {"scale": 0.9, "svgOrigin": "540 890"}, at=0.05, dur=0.35)
    s.enter("cover", {"scale": 0.9, "svgOrigin": "540 890"}, at=0.05, dur=0.35)
    s.to("cover", {"x": -280, "opacity": 0.25}, at=d * 0.2, dur=0.65, ease="power3.inOut")

    # Glowing Samsung memory chip snapping into socket
    pins = "".join(
        f'<rect x="{468 + i * 26}" y="750" width="12" height="18" rx="2" fill="#fbbf24"/>'
        f'<rect x="{468 + i * 26}" y="952" width="12" height="18" rx="2" fill="#fbbf24"/>'
        for i in range(6)
    )
    s.add(
        f'<g id="{s.id("mem")}">'
        f'{pins}'
        f'<rect x="450" y="768" width="180" height="184" rx="14" fill="#0f172a" stroke="#38bdf8" stroke-width="7" {s.glow}/>'
        '<rect x="472" y="790" width="136" height="140" rx="8" fill="rgba(56,189,248,0.25)"/>'
        '</g>'
    )
    s.text("mem-lbl", 540, 872, "SAMSUNG", 30, YEL, 900)
    s.add(f'<circle id="{s.id("ring")}" cx="540" cy="860" r="110" fill="none" stroke="#38bdf8" stroke-width="8"/>')
    s.text("cap", 540, 1340, "OTHER BRANDS", 40, WHITE, 800)

    s.set("mem", {"opacity": 0, "x": 320}, 0).set("mem-lbl", {"opacity": 0, "x": 320}, 0)
    s.set("ring", {"opacity": 0, "scale": 0.5, "svgOrigin": "540 860"}, 0).set("cap", {"opacity": 0}, 0)

    s.to("mem", {"opacity": 1, "x": 0}, at=d * 0.36, dur=0.55, ease="back.out(1.6)")
    s.to("mem-lbl", {"opacity": 1, "x": 0}, at=d * 0.36, dur=0.55, ease="back.out(1.6)")
    s.from_to("ring", {"opacity": 0.9, "scale": 0.6, "svgOrigin": "540 860"}, {"opacity": 0, "scale": 1.6, "svgOrigin": "540 860"}, at=d * 0.5, dur=0.65)
    s.enter("cap", {"y": 20}, at=d * 0.52, dur=0.4)
    s.loop("mem", {"scale": 1.04, "svgOrigin": "540 860"}, cycle=0.7, at=d * 0.6)
    s.loop("mem-lbl", {"scale": 1.04, "svgOrigin": "540 860"}, cycle=0.7, at=d * 0.6)
    return s.build()


def scene_6(p, d, a, sc):
    """29-34s REAL_WORLD_APPLICATION
    VO: From OLED screens to flash memory, Samsung parts power phones, laptops, and servers worldwide.
    Direction: Energy pulses travel from a central silicon die outward to a smartphone, a laptop, and a glowing server rack.
    """
    s = Scene(p, d, a)
    # Bus lines from central die (540, 900) to Smartphone (240, 580), Laptop (840, 580), Server (540, 1260)
    lines = [
        ("l1", 540, 900, 240, 620, 420),
        ("l2", 540, 900, 840, 620, 420),
        ("l3", 540, 900, 540, 1180, 280),
    ]
    for lid, x1, y1, x2, y2, length in lines:
        s.add(f'<line id="{s.id(lid)}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#38bdf8" '
              f'stroke-width="8" stroke-dasharray="{length}" stroke-dashoffset="{length}"/>')
        s.draw(lid, length, at=0.25, dur=0.55)

    # Central silicon die
    s.add(
        f'<g id="{s.id("die")}">'
        f'<rect x="440" y="800" width="200" height="200" rx="24" fill="#0f172a" stroke="#fbbf24" stroke-width="8" {s.glow}/>'
        '<rect x="470" y="830" width="140" height="140" rx="12" fill="rgba(56,189,248,0.28)" stroke="#38bdf8" stroke-width="4"/>'
        '</g>'
    )
    s.text("die-t", 540, 912, "SILICON", 30, YEL, 900)
    s.enter("die", {"scale": 0.4, "svgOrigin": "540 900"}, at=0.05, dur=0.45, ease="back.out(2)")
    s.enter("die-t", {"scale": 0.4, "svgOrigin": "540 900"}, at=0.08, dur=0.45)

    # 1. Smartphone (top-left)
    s.add(
        f'<g id="{s.id("dev1")}">'
        '<rect x="175" y="450" width="130" height="210" rx="22" fill="#0f172a" stroke="#38bdf8" stroke-width="6"/>'
        '<rect x="190" y="472" width="100" height="166" rx="10" fill="rgba(56,189,248,0.3)"/>'
        '</g>'
    )
    s.text("dl1", 240, 705, "PHONES", 30, WHITE, 800)

    # 2. Laptop (top-right)
    s.add(
        f'<g id="{s.id("dev2")}">'
        '<rect x="740" y="470" width="200" height="135" rx="14" fill="#0f172a" stroke="#38bdf8" stroke-width="6"/>'
        '<rect x="756" y="486" width="168" height="103" rx="6" fill="rgba(56,189,248,0.3)"/>'
        '<rect x="715" y="610" width="250" height="20" rx="8" fill="#cbd5e1"/>'
        '</g>'
    )
    s.text("dl2", 840, 680, "LAPTOPS", 30, WHITE, 800)

    # 3. Server rack (bottom-center)
    s.add(
        f'<g id="{s.id("dev3")}">'
        '<rect x="420" y="1175" width="240" height="185" rx="16" fill="#0f172a" stroke="#34d399" stroke-width="6"/>'
        '<rect x="444" y="1198" width="192" height="36" rx="6" fill="#1e293b"/>'
        '<rect x="444" y="1248" width="192" height="36" rx="6" fill="#1e293b"/>'
        '<rect x="444" y="1298" width="192" height="36" rx="6" fill="#1e293b"/>'
        '<circle cx="468" cy="1216" r="7" fill="#34d399"/><circle cx="468" cy="1266" r="7" fill="#38bdf8"/><circle cx="468" cy="1316" r="7" fill="#fbbf24"/>'
        '</g>'
    )
    s.text("dl3", 540, 1405, "SERVERS", 30, GREEN, 800)

    for idx, (dk, lk) in enumerate((("dev1", "dl1"), ("dev2", "dl2"), ("dev3", "dl3"))):
        t_in = d * (0.28 + idx * 0.14)
        s.set(dk, {"opacity": 0}, 0).set(lk, {"opacity": 0}, 0)
        s.enter(dk, {"scale": 0.5, "svgOrigin": "540 900"}, at=t_in, dur=0.45, ease="back.out(1.8)")
        s.enter(lk, {"opacity": 0}, at=t_in + 0.1, dur=0.35)

    # Energy pulses traveling from central die edges outward
    for pk, sx, sy, dx, dy in (
        ("p1", 450, 820, -210, -200),
        ("p2", 630, 820, 210, -200),
        ("p3", 540, 1000, 0, 180),
    ):
        s.add(f'<circle id="{s.id(pk)}" cx="{sx}" cy="{sy}" r="14" fill="#fbbf24" {s.glow}/>')
        s.set(pk, {"opacity": 0}, 0)
        s.to(pk, {"opacity": 1}, at=d * 0.45, dur=0.1)
        s.loop(pk, {"x": dx, "y": dy}, cycle=0.75, at=d * 0.48, ease="power1.inOut")
    return s.build()


def scene_7(p, d, a, sc):
    """34-38s STRONG_CLOSING
    VO: A 1938 noodle shop grew into three stars powering our digital world.
    Direction: Next-episode card.
    """
    s = Scene(p, d, a)
    # Three glowing stars arc at top
    for i, (sx, sy) in enumerate(((360, 590), (540, 520), (720, 590))):
        sk = f"endstar{i}"
        s.add(f'<path id="{s.id(sk)}" d="{_star_path(sx, sy, 58, 24)}" fill="#fbbf24" stroke="#fef08a" stroke-width="5" {s.glow}/>')
        s.set(sk, {"opacity": 0}, 0)
        s.enter(sk, {"scale": 0.2, "svgOrigin": f"{sx} {sy}"}, at=0.1 + i * 0.18, dur=0.45, ease="back.out(2.2)")
        s.loop(sk, {"y": -12, "scale": 1.08, "svgOrigin": f"{sx} {sy}"}, cycle=0.75, at=0.7 + i * 0.1)

    # Glass next-episode card
    s.add(
        f'<g id="{s.id("card")}">'
        '<rect x="140" y="730" width="800" height="440" rx="36" fill="rgba(15,23,42,0.85)" stroke="#38bdf8" stroke-width="6"/>'
        '</g>'
    )
    s.text("c1", 540, 845, "THREE STARS", 64, YEL, 900)
    s.text("c2", 540, 945, "1938  ->  TODAY", 42, WHITE, 700)
    s.text("c3", 540, 1075, "NEXT: SILICON WAFERS", 38, BLUE, 800)

    for k in ("card", "c1", "c2", "c3"):
        s.set(k, {"opacity": 0}, 0)
    s.enter("card", {"y": 40, "scale": 0.92, "svgOrigin": "540 950"}, at=0.25, dur=0.5)
    s.enter("c1", {"y": 20}, at=0.4, dur=0.4)
    s.enter("c2", {"y": 20}, at=0.55, dur=0.4)
    s.enter("c3", {"y": 20}, at=0.7, dur=0.4)
    s.loop("c3", {"scale": 1.05, "svgOrigin": "540 1075"}, cycle=0.7, at=1.1)
    return s.build()
