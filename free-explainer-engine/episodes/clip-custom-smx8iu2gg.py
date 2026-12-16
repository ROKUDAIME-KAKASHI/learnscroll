"""Bespoke animations for clip-custom-smx8iu2gg: How Earth's Continents Formed

One function per scene, written from that scene's visual direction. Kit and rules: engine/visuals/kit.py
"""
from engine.visuals.kit import BLUE, GREEN, ORANGE, RED, WHITE, YEL, Scene, math  # noqa: F401


def scene_1(p, d, a, sc):
    """0-4s HOOK
    VO: 4 billion years ago, Earth had zero continents—just ocean over dark rock.
    Direction: Early Earth globe covered in dark basaltic crust and deep blue global ocean, with `4.0 B YRS AGO` counting and ocean waves rippling.
    """
    s = Scene(p, d, a)
    cx, cy, r = 540, 950, 275
    s.define(
        f'<clipPath id="{s.id("globe-clip")}"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath>'
        f'<radialGradient id="{s.id("ocean-grad")}" cx="40%" cy="35%" r="65%">'
        f'<stop offset="0%" stop-color="#38bdf8"/><stop offset="55%" stop-color="#0284c7"/><stop offset="100%" stop-color="#0f172a"/>'
        f'</radialGradient>'
    )
    # Counter at top
    s.counter("yrs", 540, 560, 4.0, at=0.1, dur=max(1.0, d * 0.45), suffix=" B YRS AGO", decimals=1, size=56, color=YEL, start=0.0)
    # Globe group
    s.group("globe", (
        f'<circle cx="{cx}" cy="{cy}" r="{r + 22}" fill="rgba(56,189,248,0.14)" {s.glow}/>'
        f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#{s.id("ocean-grad")})" stroke="rgba(186,230,253,0.7)" stroke-width="6"/>'
        f'<g clip-path="url(#{s.id("globe-clip")})">'
        f'<path id="{s.id("basalt")}" d="M{cx - r - 20} {cy + 110} Q{cx - 120} {cy + 70} {cx} {cy + 115} T{cx + r + 20} {cy + 105} L{cx + r + 20} {cy + r + 20} L{cx - r - 20} {cy + r + 20} Z" fill="#1e293b"/>'
        f'<path id="{s.id("w1")}" d="M{cx - r - 120} {cy - 40} Q{cx - 150} {cy - 75} {cx - 20} {cy - 40} T{cx + 180} {cy - 40} T{cx + r + 120} {cy - 40}" fill="none" stroke="rgba(224,242,254,0.65)" stroke-width="8" stroke-linecap="round"/>'
        f'<path id="{s.id("w2")}" d="M{cx - r - 120} {cy + 30} Q{cx - 120} {cy} {cx + 10} {cy + 30} T{cx + 210} {cy + 30} T{cx + r + 120} {cy + 30}" fill="none" stroke="rgba(186,230,253,0.45)" stroke-width="7" stroke-linecap="round"/>'
        f'</g>'
    ))
    s.text("zero", 540, 1320, "0% LAND", 56, WHITE, 900)
    s.enter("globe", {"scale": 0.4, "svgOrigin": f"{cx} {cy}"}, at=0.0, dur=0.55, ease="back.out(1.4)")
    s.loop("w1", {"x": 45}, 1.1, at=0.1)
    s.loop("w2", {"x": -45}, 1.3, at=0.1)
    s.enter("zero", {"y": 30}, at=d * 0.42, dur=0.45)
    s.loop("zero", {"scale": 1.08, "svgOrigin": "540 1320"}, 0.7, at=d * 0.6)
    return s.build()


def scene_2(p, d, a, sc):
    """4-9s RELATABLE_CONNECTION
    VO: Every city you walk through sits on a giant slab drifting across Earth.
    Direction: City skyline silhouettes resting on a thick rocky tectonic slab slowly gliding right over glowing mantle beneath.
    """
    s = Scene(p, d, a)
    s.define(
        f'<linearGradient id="{s.id("mantle")}" x1="0%" y1="0%" x2="0%" y2="100%">'
        f'<stop offset="0%" stop-color="#f97316"/><stop offset="100%" stop-color="#991b1b"/>'
        f'</linearGradient>'
    )
    s.text("lbl", 540, 520, "FLOATING SLAB", 54, YEL, 900)
    # Glowing mantle base
    s.add(
        f'<rect x="80" y="1080" width="920" height="260" rx="28" fill="url(#{s.id("mantle")})" opacity="0.9"/>'
        f'<path id="{s.id("mwave")}" d="M100 1130 Q320 1095 540 1130 T980 1130" fill="none" stroke="rgba(254,240,138,0.65)" stroke-width="8" stroke-linecap="round"/>'
    )
    # City + thick rocky slab
    buildings = (
        '<rect x="260" y="750" width="70" height="190" rx="6" fill="#334155" stroke="#94a3b8" stroke-width="4"/>'
        '<rect x="350" y="670" width="95" height="270" rx="6" fill="#1e293b" stroke="#cbd5e1" stroke-width="4"/>'
        '<rect x="465" y="720" width="80" height="220" rx="6" fill="#334155" stroke="#94a3b8" stroke-width="4"/>'
        '<rect x="565" y="640" width="105" height="300" rx="6" fill="#0f172a" stroke="#e2e8f0" stroke-width="4"/>'
        '<rect x="690" y="770" width="75" height="170" rx="6" fill="#334155" stroke="#94a3b8" stroke-width="4"/>'
        # Lit windows
        '<rect x="372" y="700" width="18" height="22" fill="#fde047"/><rect x="406" y="700" width="18" height="22" fill="#fde047"/>'
        '<rect x="372" y="745" width="18" height="22" fill="#fde047"/><rect x="590" y="680" width="20" height="24" fill="#fde047"/>'
        '<rect x="625" y="680" width="20" height="24" fill="#fde047"/><rect x="590" y="730" width="20" height="24" fill="#fde047"/>'
        '<rect x="485" y="755" width="18" height="20" fill="#fde047"/><rect x="280" y="785" width="16" height="20" fill="#fde047"/>'
    )
    slab = (
        '<path d="M180 940 L860 940 L820 1075 L220 1075 Z" fill="#94a3b8" stroke="#e2e8f0" stroke-width="6" stroke-linejoin="round"/>'
        '<line x1="250" y1="990" x2="780" y2="990" stroke="#64748b" stroke-width="5" stroke-dasharray="28 16"/>'
        '<line x1="280" y1="1035" x2="740" y2="1035" stroke="#475569" stroke-width="5" stroke-dasharray="18 14"/>'
    )
    s.group("raft", slab + buildings)
    s.arrow("arr", 380, 1240, 700, 1240, YEL, 10)
    s.enter("lbl", {"y": -25}, at=0.2, dur=0.45)
    s.from_to("raft", {"x": -90}, {"x": 80}, at=0.0, dur=d, ease="none")
    s.loop("raft", {"y": -10}, 1.2, at=0.1)
    s.loop("mwave", {"x": 35}, 1.0, at=0.0)
    s.loop("arr", {"x": 28}, 0.9, at=0.2)
    return s.build()


def scene_3(p, d, a, sc):
    """9-14s CURIOSITY_BUILD_UP
    VO: So how did dry land rise out of a global ocean?
    Direction: Cross-section of a flat ocean floor with a glowing question mark pulsing above as magma bubbles stir below.
    """
    s = Scene(p, d, a)
    # Ocean water
    s.add(
        '<rect x="90" y="770" width="900" height="290" rx="18" fill="rgba(14,165,233,0.38)" stroke="rgba(125,211,252,0.5)" stroke-width="4"/>'
        f'<path id="{s.id("surf")}" d="M90 770 Q240 745 390 770 T690 770 T990 770" fill="none" stroke="#38bdf8" stroke-width="10" stroke-linecap="round"/>'
    )
    # Flat dark basaltic ocean floor
    s.add(f'<rect id="{s.id("floor")}" x="90" y="1055" width="900" height="105" rx="12" fill="#1e293b" stroke="#475569" stroke-width="5"/>')
    # Hot mantle + stirring magma bubbles
    s.add('<rect x="90" y="1165" width="900" height="200" rx="20" fill="rgba(234,88,12,0.35)"/>')
    for idx, (bx, by, br) in enumerate([(240, 1290, 26), (420, 1260, 34), (560, 1300, 28), (720, 1255, 32), (860, 1295, 24)]):
        s.add(f'<circle id="{s.id(f"b{idx}")}" cx="{bx}" cy="{by}" r="{br}" fill="#fb923c" {s.glow}/>')
        s.loop(f"b{idx}", {"y": -48, "scale": 1.15, "svgOrigin": f"{bx} {by}"}, 0.9 + idx * 0.15, at=0.1 * idx)
    # Upward nudge arrows
    s.arrow("up1", 390, 1230, 390, 1115, ORANGE, 8)
    s.arrow("up2", 690, 1230, 690, 1115, ORANGE, 8)
    s.enter("up1", {"y": 30}, at=d * 0.4, dur=0.5)
    s.enter("up2", {"y": 30}, at=d * 0.45, dur=0.5)
    s.loop("up1", {"y": -12}, 0.8, at=d * 0.55)
    s.loop("up2", {"y": -12}, 0.8, at=d * 0.55)
    # Pulsing question mark
    s.text("q", 540, 610, "?", 190, YEL, 900)
    s.enter("q", {"scale": 0.2, "svgOrigin": "540 560"}, at=0.2, dur=0.5, ease="back.out(2.4)")
    s.loop("q", {"scale": 1.14, "svgOrigin": "540 560"}, 0.75, at=0.7)
    s.loop("surf", {"x": 30}, 1.1, at=0.0)
    return s.build()


def scene_4(p, d, a, sc):
    """14-23s CORE_EXPLANATION
    VO: Heavy ocean plates sink into hot mantle rock. Water triggers melting, sending lighter granite magma upward.
    Direction: Dense dark ocean plate subducting downward into orange-red mantle, releasing blue water droplets that spark rising golden granite magma plumes.
    """
    s = Scene(p, d, a)
    # Mantle background
    s.add('<rect x="80" y="960" width="920" height="400" rx="26" fill="rgba(220,38,38,0.28)" stroke="rgba(249,115,22,0.45)" stroke-width="4"/>')
    # Water surface on left
    s.add('<rect x="80" y="760" width="460" height="120" fill="rgba(14,165,233,0.35)"/>')
    # Subducting dark ocean plate (bends downward to right)
    s.add(f'<path id="{s.id("plate")}" d="M80 860 L440 860 L670 1190 L570 1245 L390 940 L80 940 Z" fill="#334155" stroke="#94a3b8" stroke-width="6" stroke-linejoin="round"/>')
    s.text("t1", 250, 710, "OCEAN PLATE", 40, WHITE, 800)
    s.enter("plate", {"x": -80, "y": -50}, at=0.1, dur=1.2, ease="power2.out")
    # Blue water droplets released from sinking slab
    drops = [(520, 1040), (575, 1085), (615, 1130)]
    for i, (dx, dy) in enumerate(drops):
        s.add(f'<circle id="{s.id(f"w{i}")}" cx="{dx}" cy="{dy}" r="16" fill="#38bdf8" {s.glow}/>')
        s.enter(f"w{i}", {"scale": 0.2, "svgOrigin": f"{dx} {dy}"}, at=d * 0.28 + i * 0.15, dur=0.4)
        s.to(f"w{i}", {"y": -75, "opacity": 0.2}, at=d * 0.42 + i * 0.1, dur=0.8)
    s.text("t2", 770, 1310, "WATER MELTS ROCK", 36, BLUE, 800)
    s.enter("t2", {"y": 20}, at=d * 0.34, dur=0.5)
    # Rising golden granite magma plume + forming proto-continent island
    s.add(f'<path id="{s.id("plume")}" d="M640 1100 C610 980 650 860 720 750 C780 860 820 980 790 1100 Z" fill="#fbbf24" {s.glow}/>')
    s.add(f'<path id="{s.id("island")}" d="M590 790 Q720 630 860 790 Z" fill="#eab308" stroke="#fef08a" stroke-width="6"/>')
    s.enter("plume", {"scaleY": 0.05, "transformOrigin": "50% 100%"}, at=d * 0.48, dur=1.2, ease="power2.out")
    s.enter("island", {"scale": 0.1, "svgOrigin": "725 790"}, at=d * 0.66, dur=0.9, ease="back.out(1.6)")
    s.text("t3", 730, 560, "GRANITE RISES", 42, YEL, 900)
    s.enter("t3", {"y": 25}, at=d * 0.64, dur=0.45)
    s.loop("plume", {"scaleX": 1.06, "svgOrigin": "715 950"}, 0.9, at=d * 0.65)
    return s.build()


def scene_5(p, d, a, sc):
    """23-29s THE_BIG_REVEAL
    VO: Here's the secret: granite is less dense than ocean crust, so it floats.
    Direction: Side-by-side density balance comparing heavy `3.0 g/cm³` basalt sinking below lighter `2.7 g/cm³` granite floating high.
    """
    s = Scene(p, d, a)
    # Mantle tank
    s.add('<rect x="90" y="920" width="900" height="430" rx="28" fill="rgba(234,88,12,0.3)" stroke="rgba(251,146,60,0.55)" stroke-width="5"/>')
    s.add('<line x1="90" y1="920" x2="990" y2="920" stroke="#fb923c" stroke-width="6" stroke-dasharray="16 12"/>')
    s.add('<line x1="540" y1="540" x2="540" y2="1350" stroke="rgba(255,255,255,0.18)" stroke-width="4" stroke-dasharray="12 12"/>')
    # Left: Heavy Basalt (3.0 g/cm³) -> sinks down
    s.group("basalt", (
        '<rect x="175" y="840" width="250" height="160" rx="20" fill="#334155" stroke="#94a3b8" stroke-width="6"/>'
        '<text x="300" y="910" text-anchor="middle" font-size="38" font-weight="900" fill="#ffffff" font-family="system-ui,sans-serif">BASALT</text>'
        '<text x="300" y="965" text-anchor="middle" font-size="34" font-weight="800" fill="#f87171" font-family="system-ui,sans-serif">3.0 g/cm³</text>'
    ))
    s.text("sink", 300, 620, "SINKS DEEP", 42, RED, 900)
    # Right: Light Granite (2.7 g/cm³) -> floats high
    s.group("granite", (
        '<rect x="655" y="820" width="250" height="160" rx="20" fill="#eab308" stroke="#fef08a" stroke-width="6"/>'
        '<text x="780" y="890" text-anchor="middle" font-size="38" font-weight="900" fill="#0f172a" font-family="system-ui,sans-serif">GRANITE</text>'
        '<text x="780" y="945" text-anchor="middle" font-size="34" font-weight="800" fill="#1e293b" font-family="system-ui,sans-serif">2.7 g/cm³</text>'
    ))
    s.text("flt", 780, 620, "FLOATS HIGH", 42, GREEN, 900)
    s.enter("basalt", {"y": -40}, at=0.1, dur=0.45)
    s.enter("granite", {"y": -40}, at=0.1, dur=0.45)
    s.to("basalt", {"y": 240}, at=0.75, dur=1.4, ease="power2.inOut")
    s.to("granite", {"y": -55}, at=0.75, dur=1.2, ease="power2.out")
    s.enter("sink", {"scale": 0.4, "svgOrigin": "300 620"}, at=d * 0.4, dur=0.4)
    s.enter("flt", {"scale": 0.4, "svgOrigin": "780 620"}, at=d * 0.45, dur=0.4, ease="back.out(2)")
    s.loop("granite", {"y": -72}, 1.0, at=2.0)
    return s.build()


def scene_6(p, d, a, sc):
    """29-34s REAL_WORLD_APPLICATION
    VO: Floating islands collided into continents—still drifting 3 centimeters every year.
    Direction: Multiple small granite island arcs drifting together and welding into a single landmass, with a `3 cm/yr` drift arrow.
    """
    s = Scene(p, d, a)
    # Ocean backdrop
    s.add('<rect x="90" y="540" width="900" height="630" rx="34" fill="rgba(2,132,199,0.28)" stroke="rgba(56,189,248,0.45)" stroke-width="5"/>')
    # Three island arcs that converge at center (540, 855)
    s.add(
        f'<path id="{s.id("i1")}" d="M410 810 L515 765 L540 855 L465 920 L385 880 Z" fill="#eab308" stroke="#fef08a" stroke-width="6"/>'
        f'<path id="{s.id("i2")}" d="M515 765 L635 785 L660 865 L540 855 Z" fill="#f59e0b" stroke="#fef08a" stroke-width="6"/>'
        f'<path id="{s.id("i3")}" d="M465 920 L540 855 L660 865 L615 955 L505 965 Z" fill="#fbbf24" stroke="#fef08a" stroke-width="6"/>'
        f'<circle id="{s.id("ring")}" cx="540" cy="855" r="70" fill="none" stroke="#fef08a" stroke-width="8" opacity="0"/>'
    )
    # Start separated, converge & weld at d * 0.45, then drift right together
    hit = d * 0.46
    s.from_to("i1", {"x": -180, "y": -60}, {"x": 0, "y": 0}, at=0.1, dur=hit - 0.1, ease="power2.in")
    s.from_to("i2", {"x": 160, "y": -90}, {"x": 0, "y": 0}, at=0.1, dur=hit - 0.1, ease="power2.in")
    s.from_to("i3", {"x": 60, "y": 140}, {"x": 0, "y": 0}, at=0.1, dur=hit - 0.1, ease="power2.in")
    s.from_to("ring", {"scale": 0.3, "opacity": 0.95, "svgOrigin": "540 855"}, {"scale": 2.6, "opacity": 0, "svgOrigin": "540 855"}, at=hit, dur=0.6, ease="power2.out")
    for k in ("i1", "i2", "i3"):
        s.to(k, {"x": 55}, at=hit + 0.15, dur=d - hit - 0.2, ease="none")
    # Drift arrow + 3 cm/yr counter
    s.arrow("arr", 320, 1230, 760, 1230, YEL, 10)
    s.enter("arr", {"scaleX": 0.2, "transformOrigin": "0% 50%"}, at=0.3, dur=0.5)
    s.counter("cm", 540, 1330, 3, at=0.4, dur=1.2, suffix=" cm / yr", size=64, color=YEL)
    return s.build()


def scene_7(p, d, a, sc):
    """34-38s STRONG_CLOSING
    VO: Every continent is a survivor—lighter rock that refused to sink.
    Direction: Next-episode card.
    """
    s = Scene(p, d, a)
    s.text("top", 540, 520, "SURVIVOR ROCK", 58, YEL, 900)
    # Sunlit halo
    s.add(f'<circle id="{s.id("halo")}" cx="540" cy="860" r="230" fill="rgba(250,204,21,0.16)" {s.glow}/>')
    # Ocean + mantle + proud continent rising above
    s.add(
        '<rect x="120" y="980" width="840" height="140" rx="18" fill="rgba(14,165,233,0.45)"/>'
        '<rect x="120" y="1120" width="840" height="110" rx="18" fill="rgba(234,88,12,0.45)"/>'
        f'<path id="{s.id("cont")}" d="M250 1040 L340 820 L480 760 L640 790 L790 880 L830 1040 Z" fill="#eab308" stroke="#fef08a" stroke-width="8" stroke-linejoin="round"/>'
    )
    # Next-episode card pill
    s.group("next", (
        '<rect x="210" y="1290" width="660" height="96" rx="48" fill="rgba(15,23,42,0.85)" stroke="rgba(255,255,255,0.35)" stroke-width="4"/>'
        '<text x="540" y="1352" text-anchor="middle" font-size="38" font-weight="800" fill="#ffffff" font-family="system-ui,sans-serif">NEXT: CONTINENTAL DRIFT</text>'
    ))
    s.enter("top", {"y": -25}, at=0.1, dur=0.45)
    s.enter("cont", {"y": 70}, at=0.15, dur=0.65, ease="back.out(1.4)")
    s.loop("halo", {"scale": 1.12, "svgOrigin": "540 860"}, 0.9, at=0.3)
    s.enter("next", {"y": 40}, at=d * 0.5, dur=0.45)
    return s.build()
