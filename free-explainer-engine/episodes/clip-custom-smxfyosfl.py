"""Bespoke animations for clip-custom-smxfyosfl: How Volcanoes Erupt

One function per scene, written from that scene's visual direction. Kit and rules: engine/visuals/kit.py
"""
from engine.visuals.kit import BLUE, GREEN, ORANGE, RED, WHITE, YEL, Scene, math  # noqa: F401

HEX_RED, HEX_ORANGE, HEX_YEL, HEX_CYAN = "#ef4444", "#f97316", "#facc15", "#38bdf8"


def _volcano_bg(s: Scene, gid: str = "volc"):
    """Helper to draw a dark volcano cross-section with a deep magma chamber and conduit."""
    s.define(
        f'<radialGradient id="{s.id("mag-grad")}" cx="50%" cy="55%" r="55%">'
        f'<stop offset="0%" stop-color="#fde047"/>'
        f'<stop offset="45%" stop-color="#f97316"/>'
        f'<stop offset="100%" stop-color="#9a3412"/>'
        f'</radialGradient>'
        f'<linearGradient id="{s.id("rock-grad")}" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0%" stop-color="#334155"/>'
        f'<stop offset="100%" stop-color="#0f172a"/>'
        f'</linearGradient>'
    )
    # Mountain silhouette + underground crust
    body = (
        f'<rect x="60" y="1020" width="960" height="400" rx="28" fill="#1e293b" stroke="#475569" stroke-width="5"/>'
        f'<path d="M120 1020 L435 560 L485 575 L540 555 L595 575 L645 560 L960 1020 Z" '
        f'fill="url(#{s.id("rock-grad")})" stroke="#64748b" stroke-width="6" stroke-linejoin="round"/>'
        # Conduit (dark by default, can be overlaid)
        f'<path d="M495 1170 L512 570 L568 570 L585 1170 Z" fill="#0f172a" stroke="#475569" stroke-width="4"/>'
        # Deep magma chamber
        f'<ellipse id="{s.id("chamber")}" cx="540" cy="1260" rx="240" ry="105" '
        f'fill="url(#{s.id("mag-grad")})" {s.glow}/>'
    )
    s.group(gid, body)


def scene_1(p, d, a, sc):
    """0-4s HOOK
    VO: A volcano can hold `1,000°C` magma for centuries, yet heat alone never makes it erupt.
    Direction: A cross-section of a dark volcano glows orange at `1,000°C` deep underground while the summit stays completely still.
    """
    s = Scene(p, d, a)
    _volcano_bg(s, "volc")
    # Calm flat summit indicator
    s.add(f'<line id="{s.id("calm")}" x1="420" y1="510" x2="660" y2="510" stroke="rgba(148,163,184,0.7)" stroke-width="6" stroke-linecap="round"/>')
    s.text("still", 540, 475, "STILL SUMMIT", 34, (148, 163, 184), 700)

    #Glowing heat rings inside chamber
    s.add(f'<ellipse id="{s.id("glow1")}" cx="540" cy="1260" rx="270" ry="125" fill="none" stroke="{HEX_ORANGE}" stroke-width="6" opacity="0.45"/>')
    s.counter("temp", 540, 1285, 1000, at=0.25, dur=1.4, suffix="°C", size=78, color=WHITE, start=650)

    s.enter("volc", {"y": 30}, at=0.0, dur=0.5)
    s.enter("calm", {"scaleX": 0, "svgOrigin": "540 510"}, at=0.3, dur=0.4)
    s.enter("still", {"opacity": 0}, at=0.4, dur=0.4)
    s.loop("chamber", {"scale": 1.05, "svgOrigin": "540 1260"}, cycle=0.9, at=0.3)
    s.loop("glow1", {"scale": 1.09, "opacity": 0.15, "svgOrigin": "540 1260"}, cycle=0.9, at=0.3)
    return s.build()


def scene_2(p, d, a, sc):
    """4-9s RELATABLE_CONNECTION
    VO: You hold that same physics every time you shake a sealed soda bottle.
    Direction: A sealed soda bottle shakes side to side as tiny white bubbles fizz and press against the cap.
    """
    s = Scene(p, d, a)
    s.define(
        f'<linearGradient id="{s.id("soda")}" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0%" stop-color="#f97316"/>'
        f'<stop offset="100%" stop-color="#7c2d12"/>'
        f'</linearGradient>'
    )
    # Bottle group centered at (540, 940)
    bottle_svg = (
        # Bottle outer contour
        f'<path d="M485 560 L595 560 L595 620 C595 660 660 700 660 770 L660 1280 '
        f'C660 1330 625 1355 585 1355 L495 1355 C455 1355 420 1330 420 1280 L420 770 '
        f'C420 700 485 660 485 620 Z" fill="rgba(56,189,248,0.10)" stroke="rgba(255,255,255,0.85)" stroke-width="10"/>'
        # Soda liquid inside
        f'<path d="M436 790 L644 790 L644 1275 C644 1315 615 1338 580 1338 L500 1338 '
        f'C465 1338 436 1315 436 1275 Z" fill="url(#{s.id("soda")})" opacity="0.9"/>'
        # Sealed red cap
        f'<rect id="{s.id("cap")}" x="472" y="510" width="136" height="58" rx="14" fill="{HEX_RED}" stroke="#fff" stroke-width="6"/>'
        # Pressure arcs pressing under cap
        f'<path id="{s.id("p1")}" d="M495 635 Q540 600 585 635" fill="none" stroke="{HEX_YEL}" stroke-width="7" stroke-linecap="round" opacity="0"/>'
        f'<path id="{s.id("p2")}" d="M475 670 Q540 625 605 670" fill="none" stroke="{HEX_YEL}" stroke-width="7" stroke-linecap="round" opacity="0"/>'
    )
    # Tiny white fizz bubbles rising inside
    bubbles = [
        (470, 1240, 8), (520, 1190, 10), (585, 1260, 7), (610, 1140, 9),
        (495, 1070, 8), (555, 1090, 11), (535, 980, 9), (465, 940, 7),
        (600, 960, 10), (510, 880, 8), (565, 860, 9), (540, 820, 7),
    ]
    for i, (bx, by, br) in enumerate(bubbles):
        bottle_svg += f'<circle id="{s.id(f"b{i}")}" cx="{bx}" cy="{by}" r="{br}" fill="#ffffff" opacity="0.85"/>'

    s.group("bottle", bottle_svg)
    s.text("sealed", 540, 465, "SEALED CAP", 38, RED, 900)

    s.enter("bottle", {"scale": 0.8, "svgOrigin": "540 940"}, at=0.0, dur=0.45)
    s.enter("sealed", {"y": -20}, at=0.2, dur=0.4)
    # Side-to-side shake
    s.loop("bottle", {"rotation": 8, "x": 18, "svgOrigin": "540 940"}, cycle=0.14, at=0.45, ease="sine.inOut")
    # Fizz bubbles rise toward the headspace
    for i, (bx, by, br) in enumerate(bubbles):
        delay = 0.35 + (i % 5) * 0.18
        s.from_to(f"b{i}", {"y": 40, "opacity": 0.3}, {"y": -170, "opacity": 0.95}, at=delay, dur=0.9, ease="power1.out")
        s.loop(f"b{i}", {"y": -190}, cycle=0.45, at=delay + 0.9)
    # Pressure pulses against the cap
    s.loop("p1", {"opacity": 0.95, "y": -10}, cycle=0.35, at=0.8)
    s.loop("p2", {"opacity": 0.85, "y": -12}, cycle=0.35, at=0.95)
    return s.build()


def scene_3(p, d, a, sc):
    """9-14s CURIOSITY_BUILD_UP
    VO: So what turns a quiet chamber of molten rock into a sky-high blast?
    Direction: The volcano cross-section zooms in on the underground chamber as upward arrows push toward the crater.
    """
    s = Scene(p, d, a)
    s.define(
        f'<radialGradient id="{s.id("mag3")}" cx="50%" cy="55%" r="55%">'
        f'<stop offset="0%" stop-color="#fef08a"/>'
        f'<stop offset="50%" stop-color="#f97316"/>'
        f'<stop offset="100%" stop-color="#9a3412"/>'
        f'</radialGradient>'
    )
    cam_inner = (
        f'<rect x="60" y="1020" width="960" height="400" rx="28" fill="#1e293b" stroke="#475569" stroke-width="5"/>'
        f'<path d="M120 1020 L435 560 L485 575 L540 555 L595 575 L645 560 L960 1020 Z" '
        f'fill="#334155" stroke="#64748b" stroke-width="6" stroke-linejoin="round"/>'
        f'<path d="M495 1170 L512 570 L568 570 L585 1170 Z" fill="#1e293b" stroke="#f97316" stroke-width="4"/>'
        f'<ellipse id="{s.id("ch3")}" cx="540" cy="1260" rx="250" ry="110" fill="url(#{s.id("mag3")})" {s.glow}/>'
    )
    s.group("cam", cam_inner)

    # Upward arrows pushing toward the crater
    for i, yy in enumerate((1140, 960, 780)):
        s.arrow(f"up{i}", 540, yy + 60, 540, yy - 60, YEL, width=11)
        s.enter(f"up{i}", {"y": 60, "opacity": 0}, at=0.4 + i * 0.35, dur=0.45, ease="power2.out")
        s.loop(f"up{i}", {"y": -30}, cycle=0.6, at=0.9 + i * 0.35)

    # Camera zooms in on the underground chamber & conduit
    s.from_to("cam", {"scale": 1.0, "svgOrigin": "540 1080"}, {"scale": 1.28, "svgOrigin": "540 1080"}, at=0.2, dur=max(2.0, d * 0.75), ease="power2.inOut")
    s.text("qmark", 540, 480, "?", 110, YEL, 900)
    s.enter("qmark", {"scale": 0.3, "svgOrigin": "540 480"}, at=0.6, dur=0.45, ease="back.out(2.5)")
    s.loop("qmark", {"y": -14}, cycle=0.7, at=1.1)
    return s.build()


def scene_4(p, d, a, sc):
    """14-23s CORE_EXPLANATION
    VO: Deep underground, melted rock called magma is lighter than solid stone, so it rises. Inside that magma, dissolved gases stay crushed under immense pressure.
    Direction: Less-dense orange magma rises through cracked gray crust rock while trapped gas dots stay compressed inside.
    """
    s = Scene(p, d, a)
    # Cracked gray crust rock walls on left and right
    s.add(
        '<path d="M120 480 L430 480 L455 690 L410 890 L460 1120 L420 1380 L120 1380 Z" '
        'fill="#334155" stroke="#64748b" stroke-width="6"/>'
        '<path d="M960 480 L650 480 L625 680 L670 900 L620 1130 L660 1380 L960 1380 Z" '
        'fill="#334155" stroke="#64748b" stroke-width="6"/>'
        # Crack lines
        '<path d="M210 640 L340 700 L430 690 M180 1020 L320 980 L440 1040" fill="none" stroke="#1e293b" stroke-width="6"/>'
        '<path d="M870 660 L740 720 L640 700 M890 1060 L750 1010 L640 1060" fill="none" stroke="#1e293b" stroke-width="6"/>'
    )
    s.text("stone", 265, 860, "SOLID ROCK", 34, (203, 213, 225), 800)
    s.text("dense", 815, 860, "HEAVIER", 34, (203, 213, 225), 800)

    # Rising less-dense orange magma plume with tiny compressed gas dots inside
    gas_offsets = [(-45, -70), (35, -50), (-20, 0), (50, 20), (-55, 55), (15, 80), (-10, -110), (40, -100)]
    plume_svg = (
        f'<path d="M540 50 C635 50 665 180 650 320 C635 430 445 430 430 320 C415 180 445 50 540 50 Z" '
        f'transform="translate(-540,-230)" fill="{HEX_ORANGE}" stroke="#fde047" stroke-width="6" {s.glow}/>'
    )
    for idx, (gx, gy) in enumerate(gas_offsets):
        plume_svg += f'<circle id="{s.id(f"g{idx}")}" cx="{gx}" cy="{gy}" r="7" fill="{HEX_CYAN}" stroke="#fff" stroke-width="2"/>'

    s.group("plume", plume_svg, x=540, y=1210)
    s.text("lighter", 540, 455, "LIGHTER MAGMA", 38, YEL, 900)
    s.text("press", 540, 1425, "CRUSHED GASES", 38, BLUE, 900)

    s.enter("stone", {"opacity": 0}, at=0.2, dur=0.4)
    s.enter("dense", {"opacity": 0}, at=0.35, dur=0.4)
    s.enter("lighter", {"y": 20}, at=0.5, dur=0.4)

    # Plume rises upward through the cracked rock
    rise_dur = max(2.8, d * 0.52)
    s.from_to("plume", {"y": 1220}, {"y": 760}, at=0.4, dur=rise_dur, ease="power1.inOut")
    s.loop("plume", {"scaleX": 1.05, "scaleY": 0.96, "svgOrigin": "0 0"}, cycle=0.8, at=0.6)

    # Second half: highlight trapped gas dots staying compressed
    t_gas = max(2.5, d * 0.5)
    s.enter("press", {"scale": 0.7, "svgOrigin": "540 1425"}, at=t_gas, dur=0.4)
    for idx in range(len(gas_offsets)):
        s.loop(f"g{idx}", {"scale": 0.65, "svgOrigin": f"{gas_offsets[idx][0]} {gas_offsets[idx][1]}"}, cycle=0.45, at=t_gas)
    return s.build()


def scene_5(p, d, a, sc):
    """23-29s THE_BIG_REVEAL
    VO: But here's the twist: as magma rises, pressure drops and those gases explode into bubbles.
    Direction: As the magma climbs and pressure drops, tiny gas dots rapidly expand into large rising bubbles that push upward.
    """
    s = Scene(p, d, a)
    # Left pressure gauge bar (drops from HIGH to LOW)
    s.add('<rect x="145" y="540" width="46" height="800" rx="23" fill="rgba(255,255,255,0.12)"/>')
    s.add(f'<rect id="{s.id("pbar")}" x="145" y="540" width="46" height="800" rx="23" fill="{HEX_CYAN}"/>')
    s.text("p_lbl", 168, 490, "PRESSURE", 34, BLUE, 900)
    s.text("p_low", 168, 1405, "DROPS", 34, YEL, 900)

    # Magma conduit on center-right
    s.add('<rect x="330" y="520" width="540" height="860" rx="44" fill="rgba(249,115,22,0.14)" stroke="#475569" stroke-width="6"/>')
    s.add(f'<rect id="{s.id("magcol")}" x="346" y="760" width="508" height="604" rx="34" fill="{HEX_ORANGE}" opacity="0.88"/>')

    # Gas dots starting tiny at bottom and expanding into huge bubbles as they climb
    dots = [
        (440, 1280, 10, 4.2), (560, 1300, 11, 4.8), (690, 1260, 9, 4.0),
        (480, 1150, 10, 4.6), (630, 1170, 11, 5.0), (750, 1120, 9, 4.2),
        (520, 1030, 10, 5.2), (660, 1010, 10, 4.8),
    ]
    for i, (bx, by, br, sc_to) in enumerate(dots):
        s.add(f'<circle id="{s.id(f"bub{i}")}" cx="{bx}" cy="{by}" r="{br}" fill="#fef9c3" stroke="#fff" stroke-width="2" {s.glow}/>')
        delay = 0.25 + (i % 4) * 0.25
        dur_rise = max(1.6, d * 0.48)
        s.from_to(
            f"bub{i}",
            {"y": 0, "scale": 1.0, "svgOrigin": f"{bx} {by}"},
            {"y": -440, "scale": sc_to, "svgOrigin": f"{bx} {by}"},
            at=delay, dur=dur_rise, ease="power2.out"
        )
        s.loop(f"bub{i}", {"y": -470}, cycle=0.45, at=delay + dur_rise)

    # Pressure bar drops and magma column swells upward
    s.from_to("pbar", {"scaleY": 1.0, "transformOrigin": "50% 100%"}, {"scaleY": 0.18, "fill": HEX_YEL, "transformOrigin": "50% 100%"}, at=0.2, dur=max(2.0, d * 0.65), ease="power2.out")
    s.from_to("magcol", {"scaleY": 0.6, "transformOrigin": "50% 100%"}, {"scaleY": 1.32, "transformOrigin": "50% 100%"}, at=0.4, dur=max(2.0, d * 0.65), ease="power2.out")
    s.arrow("push", 600, 740, 600, 550, YEL, width=12)
    s.enter("push", {"y": 80, "opacity": 0}, at=max(1.0, d * 0.4), dur=0.5)
    s.loop("push", {"y": -25}, cycle=0.5, at=max(1.5, d * 0.55))
    return s.build()


def scene_6(p, d, a, sc):
    """29-34s REAL_WORLD_APPLICATION
    VO: Runny magma lets gas slip out gently, while thick magma traps it and explodes.
    Direction: Split view: thin magma releases bubbles smoothly as flowing lava, while thick magma swells and blasts ash upward.
    """
    s = Scene(p, d, a)
    # Center divider
    s.add('<line x1="540" y1="450" x2="540" y2="1400" stroke="rgba(255,255,255,0.25)" stroke-width="4" stroke-dasharray="14 12"/>')

    # LEFT: Runny magma (gentle shield cone + smooth flowing lava + escaping bubbles)
    s.text("runny", 270, 445, "RUNNY MAGMA", 38, ORANGE, 900)
    s.add(
        '<path d="M60 1280 L210 1050 L330 1050 L480 1280 Z" fill="#334155" stroke="#64748b" stroke-width="5"/>'
        f'<path id="{s.id("lava_l")}" d="M235 1050 Q160 1120 95 1275 L135 1275 Q190 1140 250 1050 Z" fill="{HEX_ORANGE}"/>'
        f'<path id="{s.id("lava_r")}" d="M305 1050 Q380 1120 445 1275 L405 1275 Q350 1140 290 1050 Z" fill="{HEX_ORANGE}"/>'
    )
    for i, (bx, by) in enumerate([(245, 1020), (275, 990), (260, 950)]):
        s.add(f'<circle id="{s.id(f"gb{i}")}" cx="{bx}" cy="{by}" r="12" fill="#fef9c3" opacity="0.85"/>')
        s.from_to(f"gb{i}", {"y": 30, "opacity": 0.9}, {"y": -130, "opacity": 0}, at=0.3 + i * 0.4, dur=1.1, ease="power1.out")
        s.loop(f"gb{i}", {"y": -150}, cycle=0.9, at=1.4 + i * 0.4)

    s.enter("lava_l", {"scaleY": 0.2, "transformOrigin": "50% 0%"}, at=0.2, dur=1.0)
    s.enter("lava_r", {"scaleY": 0.2, "transformOrigin": "50% 0%"}, at=0.25, dur=1.0)

    # RIGHT: Thick magma (steep cone + swelling dome + explosive ash blast)
    s.text("thick", 810, 445, "THICK MAGMA", 38, RED, 900)
    s.add('<path d="M600 1280 L760 950 L860 950 L1020 1280 Z" fill="#334155" stroke="#64748b" stroke-width="5"/>')
    s.add(f'<ellipse id="{s.id("dome")}" cx="810" cy="950" rx="58" ry="38" fill="{HEX_RED}" {s.glow}/>')
    # Ash cloud & blast plume (hidden until explosion)
    ash_svg = (
        f'<path d="M810 930 L745 695 L875 695 Z" fill="{HEX_ORANGE}" opacity="0.85"/>'
        f'<circle cx="810" cy="675" r="80" fill="#94a3b8"/>'
        f'<circle cx="748" cy="720" r="60" fill="#64748b"/>'
        f'<circle cx="872" cy="720" r="60" fill="#64748b"/>'
        f'<circle cx="810" cy="615" r="66" fill="#cbd5e1"/>'
    )
    s.group("blast", ash_svg)
    s.set("blast", {"scale": 0.1, "opacity": 0, "svgOrigin": "810 930"}, 0)

    blast_at = max(1.4, d * 0.45)
    s.from_to("dome", {"scale": 0.8, "svgOrigin": "810 950"}, {"scale": 1.35, "svgOrigin": "810 950"}, at=0.4, dur=blast_at - 0.4, ease="power2.in")
    s.from_to("blast", {"scale": 0.15, "opacity": 0, "svgOrigin": "810 930"}, {"scale": 1.05, "opacity": 1, "svgOrigin": "810 930"}, at=blast_at, dur=0.55, ease="back.out(1.6)")
    s.loop("blast", {"y": -18}, cycle=0.5, at=blast_at + 0.6)
    return s.build()


def scene_7(p, d, a, sc):
    """34-38s STRONG_CLOSING
    VO: Heat melts the rock, but trapped gas is what makes volcanoes erupt.
    Direction: Next-episode card.
    """
    s = Scene(p, d, a)
    # Glowing next-episode card with volcano badge
    s.add(f'<rect id="{s.id("card")}" x="140" y="610" width="800" height="580" rx="44" fill="rgba(15,23,42,0.85)" stroke="{HEX_ORANGE}" stroke-width="6" {s.glow}/>')
    s.text("badge", 540, 725, "NEXT EPISODE", 40, YEL, 900)
    s.text("t1", 540, 865, "WHY SOME LAVA", 56, WHITE, 900)
    s.text("t2", 540, 945, "FLOWS OR BLASTS", 56, ORANGE, 900)
    s.arrow("next_arr", 480, 1075, 600, 1075, YEL, width=12)

    s.enter("card", {"scale": 0.85, "svgOrigin": "540 900"}, at=0.0, dur=0.5, ease="back.out(1.5)")
    s.enter("badge", {"y": -20}, at=0.2, dur=0.4)
    s.enter("t1", {"y": 20}, at=0.35, dur=0.45)
    s.enter("t2", {"y": 20}, at=0.5, dur=0.45)
    s.enter("next_arr", {"x": -30}, at=0.65, dur=0.4)
    s.loop("next_arr", {"x": 20}, cycle=0.55, at=1.1)
    return s.build()
