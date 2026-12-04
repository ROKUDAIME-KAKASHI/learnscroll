"""Bespoke animations for clip-custom-smx8j3kwu: How Continents Are Formed

One function per scene, written from that scene's visual direction. Kit and rules: engine/visuals/kit.py
"""
from engine.visuals.kit import BLUE, GREEN, ORANGE, RED, WHITE, YEL, Scene, math  # noqa: F401

HEX_MANTLE_TOP = "#f97316"
HEX_MANTLE_BOT = "#991b1b"
HEX_GRANITE = "#d6b88d"
HEX_GRANITE_DARK = "#a88b62"
HEX_OCEAN_CRUST = "#334155"
HEX_WATER = "#0284c7"


def scene_1(p, d, a, sc):
    """0-4s HOOK
    VO: Your continents aren't fixed ground—they're giant rafts drifting at 3 centimeters a year.
    Direction: Cross-section of a thick continental raft floating on glowing orange mantle, drifting slowly right as a speed counter ticks to `3 cm/yr`.
    """
    s = Scene(p, d, a)
    s.define(
        f'<linearGradient id="{s.id("mantle-g")}" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0%" stop-color="{HEX_MANTLE_TOP}"/>'
        f'<stop offset="100%" stop-color="{HEX_MANTLE_BOT}"/>'
        "</linearGradient>"
    )
    # Glowing mantle & ocean
    s.add(f'<rect x="80" y="1020" width="920" height="340" rx="28" fill="url(#{s.id("mantle-g")})" opacity="0.92"/>')
    s.add(f'<path id="{s.id("wave")}" d="M80 1030 Q230 1005 380 1030 T680 1030 T980 1030" fill="none" stroke="#fdba74" stroke-width="6" opacity="0.7"/>')
    s.add(f'<rect x="80" y="900" width="920" height="125" rx="12" fill="{HEX_WATER}" opacity="0.48"/>')

    # Thick continental raft with mountain profile & deep root
    raft_svg = (
        f'<path d="M210 910 L260 800 L350 835 L450 740 L560 820 L650 785 L730 910 '
        f'L715 1045 Q540 1095 235 1045 Z" fill="{HEX_GRANITE}" stroke="#fef3c7" stroke-width="6"/>'
        f'<path d="M240 910 L705 910" stroke="{HEX_GRANITE_DARK}" stroke-width="5" stroke-dasharray="14 10"/>'
    )
    s.group("raft", raft_svg)
    s.arrow("dir", 260, 1180, 780, 1180, YEL, width=10)
    s.counter("spd", 540, 560, 3, at=0.25, dur=max(1.0, d * 0.55), suffix=" cm/yr", size=78, color=YEL, decimals=0, start=0)

    s.enter("raft", {"x": -90, "opacity": 0}, at=0.1, dur=0.6)
    s.to("raft", {"x": 85}, at=0.7, dur=max(1.4, d - 0.8), ease="power1.inOut")
    s.loop("raft", {"y": -10}, cycle=0.9, at=0.5)
    s.loop("wave", {"x": 28}, cycle=0.8, at=0.2)
    s.enter("dir", {"scaleX": 0, "transformOrigin": "0% 50%"}, at=0.4, dur=0.7)
    return s.build()


def scene_2(p, d, a, sc):
    """4-9s RELATABLE_CONNECTION
    VO: Every landmass you walk on creeps across Earth about as fast as your fingernails grow.
    Direction: Split comparison showing a continental landmass creeping `3 cm` beside a growing fingernail ruler marking `3 cm/yr`.
    """
    s = Scene(p, d, a)
    s.add('<line x1="540" y1="470" x2="540" y2="1380" stroke="rgba(255,255,255,0.22)" stroke-width="4" stroke-dasharray="14 12"/>')
    s.text("lbl-l", 290, 530, "CONTINENT", 44, BLUE, 900)
    s.text("lbl-r", 790, 530, "FINGERNAIL", 44, YEL, 900)

    # Left: landmass creeping along a 0-3 cm ruler
    s.add('<rect x="110" y="1090" width="360" height="16" rx="8" fill="rgba(255,255,255,0.25)"/>')
    for idx, tx in enumerate((130, 240, 350, 460)):
        s.add(f'<line x1="{tx}" y1="1070" x2="{tx}" y2="1125" stroke="#fff" stroke-width="5"/>')
    s.text("cm-l", 290, 1210, "3 cm/yr", 52, WHITE, 900)

    cont_svg = (
        '<path d="M130 890 Q170 760 270 780 Q340 740 370 840 Q395 920 330 980 '
        'Q230 1010 150 960 Z" fill="#60a5fa" stroke="#e0f2fe" stroke-width="6"/>'
    )
    s.group("cont", cont_svg)
    s.enter("cont", {"scale": 0.6, "svgOrigin": "260 880"}, at=0.15, dur=0.5)
    s.to("cont", {"x": 95}, at=0.65, dur=max(1.5, d - 0.8), ease="power1.inOut")
    s.loop("cont", {"y": -6}, cycle=0.8, at=0.8)

    # Right: finger + growing fingernail along matching ruler
    s.add('<rect x="610" y="1090" width="360" height="16" rx="8" fill="rgba(255,255,255,0.25)"/>')
    for tx in (630, 740, 850, 960):
        s.add(f'<line x1="{tx}" y1="1070" x2="{tx}" y2="1125" stroke="#fff" stroke-width="5"/>')
    s.text("cm-r", 790, 1210, "3 cm/yr", 52, YEL, 900)

    s.add('<rect x="590" y="790" width="230" height="170" rx="85" fill="#e2a888" stroke="#fde68a" stroke-width="5"/>')
    s.add(f'<rect id="{s.id("nail")}" x="740" y="818" width="210" height="114" rx="50" fill="#fef3c7" stroke="#f59e0b" stroke-width="5"/>')
    s.set("nail", {"scaleX": 0.25, "transformOrigin": "0% 50%"}, 0)
    s.to("nail", {"scaleX": 1.0}, at=0.5, dur=max(1.6, d - 0.7), ease="power1.inOut")
    s.enter("cm-l", {"y": 20}, at=0.3, dur=0.4)
    s.enter("cm-r", {"y": 20}, at=0.4, dur=0.4)
    return s.build()


def scene_3(p, d, a, sc):
    """9-14s CURIOSITY_BUILD_UP
    VO: So if Earth began as molten rock, how did solid continents ever form?
    Direction: Early molten orange Earth cools into dark crust as continental shapes emerge around a glowing question mark.
    """
    s = Scene(p, d, a)
    s.define(
        f'<radialGradient id="{s.id("molten")}" cx="45%" cy="40%" r="60%">'
        '<stop offset="0%" stop-color="#fde047"/>'
        '<stop offset="55%" stop-color="#f97316"/>'
        '<stop offset="100%" stop-color="#991b1b"/>'
        "</radialGradient>"
    )
    # Molten Earth sphere
    s.add(f'<circle id="{s.id("earth")}" cx="540" cy="920" r="300" fill="url(#{s.id("molten")})" {s.glow}/>')
    # Cooling dark crust shell
    s.add(f'<circle id="{s.id("crust")}" cx="540" cy="920" r="300" fill="#1e293b" stroke="#64748b" stroke-width="8" opacity="0"/>')
    # Emerging continental shapes
    s.add(f'<path id="{s.id("c1")}" d="M350 810 Q420 730 490 790 Q460 880 380 870 Z" fill="{HEX_GRANITE}"/>')
    s.add(f'<path id="{s.id("c2")}" d="M600 760 Q710 770 730 870 Q640 910 590 830 Z" fill="{HEX_GRANITE}"/>')
    s.add(f'<path id="{s.id("c3")}" d="M400 990 Q520 960 610 1040 Q520 1130 390 1070 Z" fill="{HEX_GRANITE}"/>')
    s.text("qmark", 540, 965, "?", 190, YEL, 900)

    s.enter("earth", {"scale": 0.4, "svgOrigin": "540 920"}, at=0.1, dur=0.6)
    s.to("crust", {"opacity": 0.88}, at=0.8, dur=1.1, ease="power2.inOut")
    for idx, key in enumerate(("c1", "c2", "c3")):
        s.enter(key, {"scale": 0.1, "svgOrigin": "540 920"}, at=1.2 + idx * 0.25, dur=0.6, ease="back.out(1.7)")
    s.enter("qmark", {"scale": 0.2, "svgOrigin": "540 920"}, at=max(1.8, d * 0.48), dur=0.5, ease="back.out(2.8)")
    s.loop("qmark", {"scale": 1.08, "svgOrigin": "540 920"}, cycle=0.7, at=max(2.3, d * 0.58))
    return s.build()


def scene_4(p, d, a, sc):
    """14-23s CORE_EXPLANATION
    VO: Dense ocean plates dive underground and drag water into the hot mantle. That melts lighter rock, which rises into volcanic island chains.
    Direction: A dense oceanic plate subducts downward into the mantle, releasing water bubbles that trigger rising magma plumes and volcanic island arcs.
    """
    s = Scene(p, d, a)
    s.define(
        f'<linearGradient id="{s.id("m4")}" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0%" stop-color="{HEX_MANTLE_TOP}"/>'
        f'<stop offset="100%" stop-color="{HEX_MANTLE_BOT}"/>'
        "</linearGradient>"
    )
    # Hot mantle + ocean surface
    s.add(f'<rect x="60" y="980" width="960" height="400" rx="24" fill="url(#{s.id("m4")})" opacity="0.9"/>')
    s.add(f'<rect x="60" y="760" width="960" height="220" fill="{HEX_WATER}" opacity="0.42"/>')

    # Overriding plate (right)
    s.add(f'<path d="M460 880 L980 880 L980 990 L520 990 Z" fill="#475569" stroke="#94a3b8" stroke-width="5"/>')

    # Subducting dense oceanic plate diving downward
    s.add(
        f'<path id="{s.id("slab")}" d="M60 840 L430 840 L630 1160 L540 1210 L370 930 L60 930 Z" '
        f'fill="{HEX_OCEAN_CRUST}" stroke="#94a3b8" stroke-width="5"/>'
    )
    s.arrow("sub-arr", 140, 800, 340, 800, BLUE, width=8)

    # Water bubbles released into hot mantle
    for i, (bx, by) in enumerate(((470, 1080), (510, 1130), (550, 1170), (500, 1030))):
        s.add(f'<circle id="{s.id(f"wb{i}")}" cx="{bx}" cy="{by}" r="14" fill="#38bdf8" opacity="0"/>')
        s.to(f"wb{i}", {"opacity": 1, "y": -90}, at=0.25 * d + i * 0.25, dur=1.1, ease="power1.out")
        s.to(f"wb{i}", {"opacity": 0}, at=0.48 * d + i * 0.25, dur=0.35)

    # Rising magma plumes & volcanic island cones
    for i, vx in enumerate((650, 820)):
        s.add(f'<path id="{s.id(f"plume{i}")}" d="M{vx - 26} 1120 Q{vx} 980 {vx} 880" fill="none" stroke="#fde047" stroke-width="24" stroke-linecap="round" stroke-dasharray="260" stroke-dashoffset="260" {s.glow}/>')
        s.add(f'<path id="{s.id(f"volc{i}")}" d="M{vx - 75} 880 L{vx - 18} 720 L{vx + 18} 720 L{vx + 75} 880 Z" fill="{HEX_GRANITE_DARK}" stroke="#fef3c7" stroke-width="5"/>')
        s.add(f'<circle id="{s.id(f"lava{i}")}" cx="{vx}" cy="700" r="24" fill="#fb923c" opacity="0" {s.glow}/>')
        t_plume = 0.45 * d + i * 0.55
        s.draw(f"plume{i}", 260, at=t_plume, dur=0.9)
        s.enter(f"volc{i}", {"scaleY": 0, "transformOrigin": "50% 100%"}, at=t_plume + 0.45, dur=0.7, ease="back.out(1.4)")
        s.to(f"lava{i}", {"opacity": 1, "y": -24}, at=t_plume + 0.9, dur=0.4)
        s.loop(f"lava{i}", {"scale": 1.35, "svgOrigin": f"{vx} 680"}, cycle=0.5, at=t_plume + 1.2)

    s.enter("slab", {"x": -80, "y": -40}, at=0.15, dur=0.7)
    s.to("slab", {"x": 55, "y": 40}, at=0.85, dur=max(1.5, d * 0.45), ease="power1.inOut")
    s.enter("sub-arr", {"x": -30}, at=0.3, dur=0.4)
    return s.build()


def scene_5(p, d, a, sc):
    """23-29s THE_BIG_REVEAL
    VO: But here's the twist: lighter granite can't sink, so colliding plates weld islands into continents.
    Direction: Three lighter granite island arcs collide horizontally and weld together into a thick `40 km` continental block that resists sinking.
    """
    s = Scene(p, d, a)
    s.add(f'<rect x="80" y="1090" width="920" height="280" rx="24" fill="{HEX_MANTLE_TOP}" opacity="0.88"/>')
    s.counter("km", 540, 550, 40, at=0.35, dur=max(1.2, d * 0.5), suffix=" km", size=80, color=YEL, start=12)
    s.text("granite", 540, 625, "LIGHTER GRANITE", 38, WHITE, 800)

    # Three granite island blocks that collide horizontally
    s.add(f'<path id="{s.id("i1")}" d="M120 900 L180 780 L290 810 L320 960 L140 990 Z" fill="{HEX_GRANITE}" stroke="#fef3c7" stroke-width="5"/>')
    s.add(f'<path id="{s.id("i2")}" d="M440 820 L540 750 L640 820 L620 980 L460 980 Z" fill="{HEX_GRANITE}" stroke="#fef3c7" stroke-width="5"/>')
    s.add(f'<path id="{s.id("i3")}" d="M760 810 L890 770 L950 900 L910 990 L740 960 Z" fill="{HEX_GRANITE}" stroke="#fef3c7" stroke-width="5"/>')

    # Welded thick continental block (fades in as islands meet)
    s.add(
        f'<path id="{s.id("weld")}" d="M250 860 L330 740 L450 780 L540 720 L650 775 L760 745 L830 880 '
        f'L800 1075 Q540 1125 280 1075 Z" fill="{HEX_GRANITE}" stroke="#fde047" stroke-width="8" opacity="0" {s.glow}/>'
    )

    s.enter("i1", {"x": -60}, at=0.1, dur=0.45)
    s.enter("i2", {"y": -40}, at=0.2, dur=0.45)
    s.enter("i3", {"x": 60}, at=0.15, dur=0.45)

    t_hit = max(0.8, d * 0.28)
    s.to("i1", {"x": 150}, at=t_hit, dur=0.9, ease="power2.in")
    s.to("i3", {"x": -150}, at=t_hit, dur=0.9, ease="power2.in")
    s.to("weld", {"opacity": 1}, at=t_hit + 0.85, dur=0.35)
    s.to("i1", {"opacity": 0}, at=t_hit + 0.9, dur=0.2)
    s.to("i2", {"opacity": 0}, at=t_hit + 0.9, dur=0.2)
    s.to("i3", {"opacity": 0}, at=t_hit + 0.9, dur=0.2)
    # Resists sinking: floats slightly up and bobs
    s.to("weld", {"y": -22}, at=t_hit + 1.2, dur=0.5, ease="back.out(2)")
    s.loop("weld", {"y": -10}, cycle=0.85, at=t_hit + 1.7)
    return s.build()


def scene_6(p, d, a, sc):
    """29-34s REAL_WORLD_APPLICATION
    VO: That crash still pushes the Himalayas higher today, while East Africa slowly splits apart.
    Direction: India's plate drives into Asia to buckle the Himalayas upward while a glowing rift valley splits East Africa apart.
    """
    s = Scene(p, d, a)
    # Top half: Himalayas collision
    s.text("him-lbl", 540, 490, "HIMALAYAS", 44, WHITE, 900)
    s.add(f'<rect id="{s.id("asia")}" x="520" y="700" width="400" height="120" rx="16" fill="#64748b" stroke="#cbd5e1" stroke-width="5"/>')
    s.add(f'<rect id="{s.id("india")}" x="130" y="720" width="320" height="100" rx="16" fill="{HEX_GRANITE}" stroke="#fef3c7" stroke-width="5"/>')
    s.add(f'<path id="{s.id("peaks")}" d="M400 720 L465 565 L525 650 L585 535 L655 720 Z" fill="#e2e8f0" stroke="#fff" stroke-width="5"/>')
    s.set("peaks", {"scaleY": 0.15, "transformOrigin": "50% 100%"}, 0)

    s.to("india", {"x": 85}, at=0.2, dur=max(1.2, d * 0.45), ease="power2.inOut")
    s.to("peaks", {"scaleY": 1.0}, at=0.45, dur=max(1.2, d * 0.45), ease="back.out(1.4)")
    s.loop("peaks", {"y": -8}, cycle=0.7, at=max(1.7, d * 0.55))

    # Horizontal divider
    s.add('<line x1="120" y1="910" x2="960" y2="910" stroke="rgba(255,255,255,0.22)" stroke-width="4" stroke-dasharray="14 12"/>')

    # Bottom half: East Africa Rift splitting apart
    s.text("rift-lbl", 540, 980, "EAST AFRICA RIFT", 44, ORANGE, 900)
    s.add(f'<rect id="{s.id("rift-glow")}" x="470" y="1090" width="140" height="180" rx="12" fill="{HEX_MANTLE_TOP}" {s.glow}/>')
    s.set("rift-glow", {"scaleX": 0.1, "transformOrigin": "50% 50%"}, 0)
    s.add(f'<path id="{s.id("af-l")}" d="M180 1070 L530 1070 L500 1280 L210 1280 Z" fill="{HEX_GRANITE}" stroke="#fef3c7" stroke-width="5"/>')
    s.add(f'<path id="{s.id("af-r")}" d="M550 1070 L900 1070 L870 1280 L580 1280 Z" fill="{HEX_GRANITE}" stroke="#fef3c7" stroke-width="5"/>')

    s.to("af-l", {"x": -65}, at=0.5, dur=max(1.4, d * 0.5), ease="power2.out")
    s.to("af-r", {"x": 65}, at=0.5, dur=max(1.4, d * 0.5), ease="power2.out")
    s.to("rift-glow", {"scaleX": 1.0}, at=0.5, dur=max(1.4, d * 0.5), ease="power2.out")
    s.loop("rift-glow", {"opacity": 0.65}, cycle=0.6, at=1.2)
    return s.build()


def scene_7(p, d, a, sc):
    """34-38s STRONG_CLOSING
    VO: Continents aren't permanent—they're Earth's lightest rock rafts, endlessly colliding and breaking apart.
    Direction: Supercontinent Pangaea breaks apart into modern drifting continents, fading into a next-episode card.
    """
    s = Scene(p, d, a)
    s.add(f'<circle cx="540" cy="870" r="300" fill="{HEX_WATER}" opacity="0.35" stroke="rgba(255,255,255,0.45)" stroke-width="6"/>')

    # Pangaea pieces clustered in center, then drifting to modern positions
    pieces = [
        ("na", "M420 770 L510 750 L500 840 L410 830 Z", -120, -60),
        ("sa", "M440 850 L520 860 L500 970 L450 950 Z", -100, 95),
        ("af", "M520 830 L610 820 L615 940 L535 950 Z", 20, 45),
        ("eu", "M515 735 L650 740 L640 815 L520 810 Z", 105, -65),
        ("au", "M610 920 L685 910 L690 980 L615 985 Z", 145, 110),
    ]
    for key, path_d, dx, dy in pieces:
        s.add(f'<path id="{s.id(key)}" d="{path_d}" fill="{HEX_GRANITE}" stroke="#fef3c7" stroke-width="4"/>')
        s.to(key, {"x": dx, "y": dy}, at=0.35, dur=max(1.2, d * 0.5), ease="power2.inOut")
        s.loop(key, {"x": dx * 1.06, "y": dy * 1.06}, cycle=0.9, at=max(1.5, d * 0.55))

    s.text("next", 540, 1270, "NEXT: PANGAEA", 48, YEL, 900)
    s.enter("next", {"y": 30, "opacity": 0}, at=max(1.6, d * 0.62), dur=0.5)
    return s.build()
