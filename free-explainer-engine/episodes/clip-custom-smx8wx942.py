"""Bespoke animations for clip-custom-smx8wx942: Why Continents Collide

One function per scene, written from that scene's visual direction. Kit and rules: engine/visuals/kit.py
"""
from engine.visuals.kit import BLUE, GREEN, ORANGE, RED, WHITE, YEL, Scene, math  # noqa: F401

HEX_ROCK_L = "#d97706"
HEX_ROCK_R = "#b45309"
HEX_OCEAN = "#2563eb"
HEX_MANTLE = "#dc2626"
HEX_PEAK = "#94a3b8"
HEX_SNOW = "#f8fafc"


def scene_1(p, d, a, sc):
    """0-4s HOOK
    VO: Your ground moves 5 centimeters a year—yet it builds giant mountains.
    Direction: Two continental slabs drifting together at `5 cm/yr` as jagged mountain peaks surge upward between them.
    """
    s = Scene(p, d, a)
    # Speed readout at top
    s.counter("spd", 540, 520, 5, at=0.1, dur=max(1.2, d * 0.45), suffix=" cm/yr", size=74, color=YEL)
    # Jagged mountain peaks behind the slabs (surge up from baseline y=1040)
    s.add(
        f'<g id="{s.id("mtn")}">'
        f'<polygon points="360,1040 480,680 600,1040" fill="#64748b"/>'
        f'<polygon points="480,680 436,812 480,790 524,812" fill="{HEX_SNOW}"/>'
        f'<polygon points="470,1040 600,620 730,1040" fill="#475569"/>'
        f'<polygon points="600,620 552,775 600,748 648,775" fill="{HEX_SNOW}"/>'
        f'<polygon points="420,1040 540,560 660,1040" fill="{HEX_PEAK}"/>'
        f'<polygon points="540,560 492,752 540,722 588,752" fill="{HEX_SNOW}"/>'
        f'</g>'
    )
    s.set("mtn", {"scaleY": 0.05, "opacity": 0, "transformOrigin": "50% 100%"}, 0)

    # Two continental slabs
    s.add(
        f'<g id="{s.id("slabL")}">'
        f'<rect x="60" y="1020" width="380" height="140" rx="18" fill="{HEX_ROCK_L}"/>'
        f'<rect x="60" y="1020" width="380" height="32" rx="10" fill="#34d399" opacity="0.85"/>'
        f'</g>'
    )
    s.add(
        f'<g id="{s.id("slabR")}">'
        f'<rect x="640" y="1020" width="380" height="140" rx="18" fill="{HEX_ROCK_R}"/>'
        f'<rect x="640" y="1020" width="380" height="32" rx="10" fill="#34d399" opacity="0.85"/>'
        f'</g>'
    )
    s.arrow("arrL", 140, 1230, 340, 1230, YEL, 12)
    s.arrow("arrR", 940, 1230, 740, 1230, YEL, 12)

    s.enter("slabL", {"x": -120}, at=0.05, dur=0.4)
    s.enter("slabR", {"x": 120}, at=0.05, dur=0.4)
    s.enter("arrL", {"x": -40}, at=0.2, dur=0.35)
    s.enter("arrR", {"x": 40}, at=0.2, dur=0.35)

    # Drift inward and collide
    hit = max(1.2, d * 0.45)
    s.to("slabL", {"x": 95}, at=0.4, dur=hit, ease="power2.in")
    s.to("slabR", {"x": -95}, at=0.4, dur=hit, ease="power2.in")
    s.to("mtn", {"scaleY": 1.0, "opacity": 1, "transformOrigin": "50% 100%"}, at=0.4 + hit * 0.45, dur=max(1.1, d * 0.42), ease="back.out(1.4)")

    # Impact ring
    s.add(f'<circle id="{s.id("ring")}" cx="540" cy="1030" r="45" fill="none" stroke="{s.rgb(YEL)}" stroke-width="8" opacity="0"/>')
    s.from_to("ring", {"scale": 0.4, "opacity": 1, "svgOrigin": "540 1030"}, {"scale": 3.2, "opacity": 0, "svgOrigin": "540 1030"}, at=0.4 + hit * 0.8, dur=0.7, ease="power2.out")
    s.loop("arrL", {"x": 18}, 0.5, at=0.6)
    s.loop("arrR", {"x": -18}, 0.5, at=0.6)
    return s.build()


def scene_2(p, d, a, sc):
    """4-9s RELATABLE_CONNECTION
    VO: Your feet rest on a tectonic plate creeping as slowly as your fingernails grow.
    Direction: A person standing on a cracked tectonic slab beside a growing fingernail ruler ticking up to `5 cm`.
    """
    s = Scene(p, d, a)
    # Left side: person standing on a cracked tectonic slab creeping rightward
    s.add(
        f'<g id="{s.id("plate")}">'
        f'<rect x="70" y="960" width="440" height="160" rx="22" fill="#475569" stroke="rgba(255,255,255,0.45)" stroke-width="5"/>'
        f'<path d="M230 960 L260 1025 L225 1075 L255 1120" fill="none" stroke="#0f172a" stroke-width="7" stroke-linecap="round"/>'
        f'<rect x="70" y="960" width="440" height="24" rx="8" fill="#34d399" opacity="0.8"/>'
        f'</g>'
    )
    s.icon("person", "walker", 290, 825, 190, WHITE)
    s.enter("plate", {"y": 60}, at=0.1, dur=0.5)
    s.enter("walker", {"y": -40}, at=0.2, dur=0.5)
    s.to("plate", {"x": 75}, at=0.6, dur=max(2.0, d - 0.8), ease="none")
    s.to("walker", {"x": 75}, at=0.6, dur=max(2.0, d - 0.8), ease="none")
    s.loop("walker", {"y": -10}, 0.55, at=0.7)

    # Divider
    s.add('<line x1="600" y1="500" x2="600" y2="1320" stroke="rgba(255,255,255,0.18)" stroke-width="4" stroke-dasharray="12 12"/>')

    # Right side: finger + growing fingernail + 5 cm ruler
    s.add(
        f'<g id="{s.id("finger")}">'
        f'<rect x="680" y="880" width="160" height="360" rx="75" fill="#eab38f"/>'
        f'<rect x="706" y="895" width="108" height="115" rx="44" fill="#fca5a5" opacity="0.85"/>'
        f'</g>'
    )
    # Growing white nail tip
    s.add(f'<rect id="{s.id("nail")}" x="706" y="750" width="108" height="165" rx="36" fill="{HEX_SNOW}"/>')
    s.set("nail", {"scaleY": 0.15, "transformOrigin": "50% 100%"}, 0)

    # Ruler beside fingernail
    s.add('<line x1="885" y1="740" x2="885" y2="915" stroke="#fff" stroke-width="6" stroke-linecap="round"/>')
    for idx in range(6):
        yy = 915 - idx * 35
        w = 28 if idx in (0, 5) else 16
        s.add(f'<line x1="885" y1="{yy}" x2="{885 + w}" y2="{yy}" stroke="#fff" stroke-width="5"/>')

    s.counter("cm", 820, 650, 5.0, at=0.5, dur=max(2.0, d * 0.7), suffix=" cm", size=64, color=YEL, decimals=1)
    s.enter("finger", {"y": 70}, at=0.2, dur=0.5)
    s.to("nail", {"scaleY": 1.0, "transformOrigin": "50% 100%"}, at=0.5, dur=max(2.0, d * 0.7), ease="power1.inOut")
    return s.build()


def scene_3(p, d, a, sc):
    """9-14s CURIOSITY_BUILD_UP
    VO: So why does something that slow smash entire continents together?
    Direction: Two massive continent silhouettes on a dark globe pulling closer around a pulsing question mark.
    """
    s = Scene(p, d, a)
    # Dark globe
    s.add(
        f'<g id="{s.id("globe")}">'
        f'<circle cx="540" cy="920" r="340" fill="#0f172a" stroke="rgba(96,165,250,0.65)" stroke-width="10"/>'
        f'<ellipse cx="540" cy="920" rx="340" ry="115" fill="none" stroke="rgba(96,165,250,0.22)" stroke-width="4"/>'
        f'<ellipse cx="540" cy="920" rx="140" ry="340" fill="none" stroke="rgba(96,165,250,0.22)" stroke-width="4"/>'
        f'</g>'
    )
    # Two continent silhouettes
    s.add(
        f'<path id="{s.id("contL")}" d="M255 830 L345 770 L410 835 L385 955 L300 1015 L235 940 Z" '
        f'fill="#34d399" opacity="0.9" {s.glow}/>'
    )
    s.add(
        f'<path id="{s.id("contR")}" d="M680 785 L795 815 L845 925 L775 1020 L675 970 L650 865 Z" '
        f'fill="#fb923c" opacity="0.9" {s.glow}/>'
    )
    s.arrow("pullL", 310, 1100, 455, 1100, YEL, 12)
    s.arrow("pullR", 770, 1100, 625, 1100, YEL, 12)
    s.text("q", 540, 965, "?", 150, YEL, 900)

    s.enter("globe", {"scale": 0.6, "svgOrigin": "540 920"}, at=0.1, dur=0.55)
    s.enter("contL", {"x": -60}, at=0.25, dur=0.5)
    s.enter("contR", {"x": 60}, at=0.25, dur=0.5)
    s.enter("q", {"scale": 0.2, "svgOrigin": "540 920"}, at=0.45, dur=0.45, ease="back.out(2.5)")

    # Continents pull closer around the pulsing question mark
    s.to("contL", {"x": 85}, at=0.7, dur=max(1.8, d - 1.0), ease="power1.inOut")
    s.to("contR", {"x": -85}, at=0.7, dur=max(1.8, d - 1.0), ease="power1.inOut")
    s.loop("q", {"scale": 1.18, "svgOrigin": "540 920"}, 0.55, at=0.9)
    s.loop("pullL", {"x": 16}, 0.5, at=0.8)
    s.loop("pullR", {"x": -16}, 0.5, at=0.8)
    return s.build()


def scene_4(p, d, a, sc):
    """14-23s CORE_EXPLANATION
    VO: Deep mantle heat stirs rock below, while dense ocean plates sink and pull continents behind them across the globe.
    Direction: Cross-section of glowing red mantle convection loops churning beneath a dense ocean plate sinking and dragging a continent.
    """
    s = Scene(p, d, a)
    # Mantle zone background
    s.add('<rect x="80" y="920" width="920" height="440" rx="34" fill="rgba(220,38,38,0.16)" stroke="rgba(248,113,113,0.45)" stroke-width="5"/>')

    # Two glowing red/orange convection loops
    for key, cx, cy in (("loopL", 310, 1140), ("loopR", 770, 1140)):
        s.add(
            f'<g id="{s.id(key)}">'
            f'<circle cx="{cx}" cy="{cy}" r="115" fill="none" stroke="{HEX_MANTLE}" stroke-width="14" stroke-dasharray="140 50" {s.glow}/>'
            f'<circle cx="{cx}" cy="{cy}" r="58" fill="none" stroke="#fb923c" stroke-width="10" stroke-dasharray="70 40"/>'
            f'</g>'
        )
    s.enter("loopL", {"scale": 0.4, "svgOrigin": "310 1140"}, at=0.15, dur=0.5)
    s.enter("loopR", {"scale": 0.4, "svgOrigin": "770 1140"}, at=0.25, dur=0.5)
    s.to("loopL", {"rotation": 360, "svgOrigin": "310 1140"}, at=0.3, dur=max(2.0, d - 0.5), ease="none")
    s.to("loopR", {"rotation": -360, "svgOrigin": "770 1140"}, at=0.3, dur=max(2.0, d - 0.5), ease="none")

    # Sinking dense ocean plate (curved slab plunging into mantle)
    s.add(
        f'<path id="{s.id("ocean")}" d="M360 855 L560 855 Q650 855 685 1020 L735 1270" '
        f'fill="none" stroke="{HEX_OCEAN}" stroke-width="44" stroke-linecap="round" stroke-dasharray="620" stroke-dashoffset="620"/>'
    )
    # Continental slab attached on the left being dragged rightward
    s.add(
        f'<g id="{s.id("cont")}">'
        f'<rect x="100" y="780" width="290" height="105" rx="18" fill="{HEX_ROCK_L}"/>'
        f'<rect x="100" y="780" width="290" height="26" rx="8" fill="#34d399"/>'
        f'</g>'
    )
    s.text("lbl", 540, 560, "SLAB PULL", 58, YEL, 900)
    s.arrow("drag", 170, 720, 410, 720, YEL, 12)
    s.arrow("sink", 780, 960, 825, 1180, BLUE, 12)

    s.enter("cont", {"x": -80}, at=0.2, dur=0.5)
    s.draw("ocean", 620, at=0.5, dur=max(1.8, d * 0.45), ease="power1.inOut")
    s.enter("lbl", {"y": -25}, at=0.8, dur=0.4)
    s.enter("drag", {"x": -40}, at=1.0, dur=0.4)
    s.enter("sink", {"y": -40}, at=1.2, dur=0.4)

    # Continent gets dragged across toward the trench
    s.to("cont", {"x": 165}, at=1.3, dur=max(2.0, d * 0.65), ease="power1.inOut")
    s.loop("drag", {"x": 28}, 0.6, at=1.4)
    s.loop("sink", {"y": 24}, 0.6, at=1.5)
    return s.build()


def scene_5(p, d, a, sc):
    """23-29s THE_BIG_REVEAL
    VO: Here's the twist: continental rock is too light to sink, so crashing continents crumple straight up.
    Direction: Two thick buoyant continental plates colliding head-on, unable to sink, buckling upward into folded rock layers.
    """
    s = Scene(p, d, a)
    # Buoyancy / "LIGHT ROCK" cue
    s.text("tag", 540, 510, "LIGHT ROCK", 54, YEL, 900)
    s.enter("tag", {"scale": 0.4, "svgOrigin": "540 510"}, at=0.1, dur=0.4, ease="back.out(2)")

    # Two thick buoyant continental plates
    s.add(
        f'<g id="{s.id("leftP")}">'
        f'<rect x="70" y="920" width="380" height="170" rx="20" fill="{HEX_ROCK_L}"/>'
        f'<rect x="70" y="920" width="380" height="32" rx="10" fill="#34d399"/>'
        f'</g>'
    )
    s.add(
        f'<g id="{s.id("rightP")}">'
        f'<rect x="630" y="920" width="380" height="170" rx="20" fill="{HEX_ROCK_R}"/>'
        f'<rect x="630" y="920" width="380" height="32" rx="10" fill="#34d399"/>'
        f'</g>'
    )
    # Folded rock layers in the center that buckle upward on collision
    s.add(
        f'<g id="{s.id("folds")}">'
        f'<path d="M370 1070 Q540 700 710 1070 Z" fill="#78350f"/>'
        f'<path d="M400 1060 Q540 760 680 1060" fill="none" stroke="#f59e0b" stroke-width="16" stroke-linecap="round"/>'
        f'<path d="M430 1050 Q540 830 650 1050" fill="none" stroke="#fde68a" stroke-width="14" stroke-linecap="round"/>'
        f'<path d="M465 1045 Q540 905 615 1045" fill="none" stroke="#34d399" stroke-width="14" stroke-linecap="round"/>'
        f'</g>'
    )
    s.set("folds", {"scaleY": 0.08, "opacity": 0, "transformOrigin": "50% 100%"}, 0)

    # Blocked downward arrow ("X") showing it cannot sink
    s.arrow("noSink", 540, 1140, 540, 1300, RED, 10)
    s.text("xMark", 540, 1255, "X", 80, RED, 900)
    s.set("noSink", {"opacity": 0}, 0).set("xMark", {"opacity": 0}, 0)

    hit = max(1.0, d * 0.32)
    s.enter("leftP", {"x": -80}, at=0.1, dur=0.35)
    s.enter("rightP", {"x": 80}, at=0.1, dur=0.35)
    s.to("leftP", {"x": 95}, at=0.45, dur=hit, ease="power2.in")
    s.to("rightP", {"x": -95}, at=0.45, dur=hit, ease="power2.in")

    crash = 0.45 + hit
    s.to("noSink", {"opacity": 0.55}, at=crash, dur=0.25)
    s.to("xMark", {"opacity": 1}, at=crash + 0.1, dur=0.25)
    s.to("folds", {"scaleY": 1.0, "opacity": 1, "transformOrigin": "50% 100%"}, at=crash, dur=max(1.2, d * 0.45), ease="back.out(1.6)")
    s.loop("folds", {"scaleY": 1.05, "transformOrigin": "50% 100%"}, 0.7, at=crash + 1.2)
    return s.build()


def scene_6(p, d, a, sc):
    """29-34s REAL_WORLD_APPLICATION
    VO: India hit Asia 50 million years ago—and Mount Everest still rises today.
    Direction: India's plate sliding northward into Eurasia over `50M yrs` as Mount Everest climbs to `8,849 m`.
    """
    s = Scene(p, d, a)
    s.counter("yrs", 300, 520, 50, at=0.2, dur=max(1.4, d * 0.5), suffix="M yrs", size=62, color=YEL)
    s.counter("elev", 790, 520, 8849, at=0.6, dur=max(1.6, d * 0.65), suffix=" m", size=62, color=GREEN)

    # Left: Eurasia landmass + India plate sliding northward
    s.add(
        f'<path id="{s.id("asia")}" d="M100 680 L490 660 L510 850 L360 885 L120 845 Z" '
        f'fill="#475569" stroke="rgba(255,255,255,0.5)" stroke-width="6"/>'
    )
    s.add(
        f'<path id="{s.id("india")}" d="M220 960 L380 960 L300 1210 Z" '
        f'fill="{HEX_ROCK_L}" stroke="{s.rgb(YEL)}" stroke-width="6"/>'
    )
    s.arrow("north", 300, 1295, 300, 1175, YEL, 11)

    # Right: Mount Everest rising
    s.add(
        f'<g id="{s.id("everest")}">'
        f'<polygon points="560,1180 790,640 1020,1180" fill="#64748b"/>'
        f'<polygon points="790,640 715,815 790,775 865,815" fill="{HEX_SNOW}"/>'
        f'</g>'
    )
    s.set("everest", {"scaleY": 0.25, "transformOrigin": "50% 100%"}, 0)
    s.arrow("rise", 790, 1260, 790, 1130, GREEN, 11)

    s.enter("asia", {"opacity": 0}, at=0.1, dur=0.4)
    s.enter("india", {"y": 180}, at=0.15, dur=0.4)
    s.to("india", {"y": -90}, at=0.55, dur=max(1.5, d * 0.55), ease="power2.out")
    s.to("everest", {"scaleY": 1.0, "transformOrigin": "50% 100%"}, at=0.6, dur=max(1.8, d * 0.65), ease="power2.out")
    s.loop("rise", {"y": -18}, 0.55, at=1.2)
    s.loop("north", {"y": -14}, 0.55, at=1.2)
    return s.build()


def scene_7(p, d, a, sc):
    """34-38s STRONG_CLOSING
    VO: Slow rock never stops—it folds continents and lifts mountains skyward.
    Direction: Next-episode card.
    """
    s = Scene(p, d, a)
    # Next-episode card
    s.add(
        f'<rect id="{s.id("card")}" x="140" y="580" width="800" height="660" rx="44" '
        f'fill="rgba(15,23,42,0.88)" stroke="{s.rgb(YEL)}" stroke-width="6" {s.glow}/>'
    )
    s.text("next", 540, 690, "NEXT EPISODE", 40, YEL, 900)
    # Stylized mountain & fault icon
    s.add(
        f'<g id="{s.id("icon")}">'
        f'<polygon points="340,980 480,760 620,980" fill="#475569"/>'
        f'<polygon points="460,980 610,730 760,980" fill="{HEX_PEAK}"/>'
        f'<path d="M310 1015 L470 1015 L520 975 L575 1045 L625 1015 L770 1015" '
        f'fill="none" stroke="{s.rgb(ORANGE)}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>'
        f'</g>'
    )
    s.text("title", 540, 1135, "Why Earthquakes Happen", 50, WHITE, 900)

    s.enter("card", {"scale": 0.85, "svgOrigin": "540 910"}, at=0.05, dur=0.45, ease="back.out(1.6)")
    s.enter("next", {"y": -20}, at=0.2, dur=0.35)
    s.enter("icon", {"scale": 0.6, "svgOrigin": "540 880"}, at=0.3, dur=0.45, ease="back.out(1.8)")
    s.enter("title", {"y": 25}, at=0.45, dur=0.4)
    s.loop("icon", {"y": -10}, 0.8, at=0.8)
    return s.build()
