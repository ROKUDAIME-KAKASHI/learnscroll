"""Bespoke animations for clip-custom-smx8j0bwe: How Earth's Continents Formed

One function per scene, written from that scene's visual direction. Kit and rules: engine/visuals/kit.py
"""
from engine.visuals.kit import BLUE, GREEN, ORANGE, RED, WHITE, YEL, Scene, math  # noqa: F401


def scene_1(p, d, a, sc):
    """0-4s HOOK
    VO: Four billion years ago, you could not stand anywhere—Earth had zero continents.
    Direction: Early Earth globe covered in deep blue ocean and dark volcanic crust, with `4.0B YRS` counter and rippling ocean waves.
    """
    s = Scene(p, d, a)
    cx, cy, r = 540, 960, 270
    s.define(
        f'<clipPath id="{s.id("ec")}"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath>'
        f'<radialGradient id="{s.id("og")}" cx="38%" cy="35%" r="65%">'
        f'<stop offset="0%" stop-color="#38bdf8"/><stop offset="55%" stop-color="#1d4ed8"/><stop offset="100%" stop-color="#0f172a"/></radialGradient>'
    )
    # atmosphere + ocean globe
    s.add(f'<circle id="{s.id("atmo")}" cx="{cx}" cy="{cy}" r="{r + 28}" fill="none" stroke="rgba(56,189,248,0.35)" stroke-width="18" {s.glow}/>')
    s.add(f'<g id="{s.id("globe")}">'
          f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#{s.id("og")})" stroke="rgba(255,255,255,0.65)" stroke-width="6"/>'
          f'<g clip-path="url(#{s.id("ec")})">'
          f'<path id="{s.id("crust")}" d="M260 1050 Q380 990 480 1040 T720 1020 L820 1240 L260 1240 Z" fill="#1e293b" opacity="0.85"/>'
          f'<path id="{s.id("lava")}" d="M320 1090 Q430 1050 530 1100 T750 1080" fill="none" stroke="#f97316" stroke-width="8" stroke-linecap="round" {s.glow}/>'
          f'<path id="{s.id("w1")}" d="M220 840 Q320 810 420 840 T620 840 T820 840 T1020 840" fill="none" stroke="rgba(186,230,253,0.75)" stroke-width="8" stroke-linecap="round"/>'
          f'<path id="{s.id("w2")}" d="M200 940 Q300 910 400 940 T600 940 T800 940 T1000 940" fill="none" stroke="rgba(147,197,253,0.65)" stroke-width="8" stroke-linecap="round"/>'
          f'</g></g>')
    s.counter("yrs", 540, 560, 4.0, at=0.1, dur=min(1.6, d * 0.55), suffix="B YRS", size=84, color=YEL, decimals=1, start=0.0)
    s.text("zero", 540, 1340, "0 CONTINENTS", 52, WHITE, 900)
    s.enter("globe", {"scale": 0.4, "svgOrigin": f"{cx} {cy}"}, at=0.05, dur=0.55, ease="back.out(1.6)")
    s.enter("atmo", {"scale": 0.6, "svgOrigin": f"{cx} {cy}"}, at=0.1, dur=0.6)
    s.enter("zero", {"y": 30}, at=0.5, dur=0.45)
    s.loop("w1", {"x": -75}, 1.0, at=0.2)
    s.loop("w2", {"x": 75}, 1.1, at=0.2)
    s.loop("lava", {"opacity": 0.35}, 0.7, at=0.3)
    s.loop("atmo", {"scale": 1.05, "svgOrigin": f"{cx} {cy}"}, 1.2, at=0.5)
    return s.build()


def scene_2(p, d, a, sc):
    """4-9s RELATABLE_CONNECTION
    VO: Right now, the ground under your shoes is a giant rock raft.
    Direction: Cross-section of a thick rocky continental raft carrying tiny buildings, slowly gliding right over glowing orange mantle.
    """
    s = Scene(p, d, a)
    s.define(
        f'<linearGradient id="{s.id("mg")}" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0%" stop-color="#f97316"/><stop offset="100%" stop-color="#7c2d12"/></linearGradient>'
    )
    # glowing mantle underneath
    s.add(f'<rect x="70" y="1090" width="940" height="310" rx="28" fill="url(#{s.id("mg")})" opacity="0.9"/>')
    s.add(f'<ellipse id="{s.id("sw1")}" cx="320" cy="1260" rx="130" ry="44" fill="rgba(250,204,21,0.28)" {s.glow}/>')
    s.add(f'<ellipse id="{s.id("sw2")}" cx="740" cy="1240" rx="150" ry="50" fill="rgba(250,204,21,0.24)" {s.glow}/>')
    s.text("mantle", 540, 1340, "HOT MANTLE", 42, YEL, 800)

    # continental rock raft + city skyline riding on top
    s.add(
        f'<g id="{s.id("raft")}">'
        f'<path d="M190 870 L890 870 L850 1135 Q540 1175 230 1135 Z" fill="#64748b" stroke="#cbd5e1" stroke-width="6"/>'
        f'<path d="M210 960 L870 960" stroke="#475569" stroke-width="8" stroke-dasharray="28 18"/>'
        f'<rect x="190" y="852" width="700" height="26" rx="10" fill="#22c55e"/>'
        # tiny buildings
        f'<rect x="290" y="730" width="76" height="122" rx="6" fill="#e2e8f0"/>'
        f'<rect x="386" y="675" width="92" height="177" rx="6" fill="#cbd5e1"/>'
        f'<rect x="500" y="755" width="72" height="97" rx="6" fill="#e2e8f0"/>'
        f'<rect x="594" y="705" width="84" height="147" rx="6" fill="#94a3b8"/>'
        f'<rect x="408" y="705" width="18" height="22" fill="#facc15"/><rect x="440" y="705" width="18" height="22" fill="#facc15"/>'
        f'<rect x="408" y="750" width="18" height="22" fill="#facc15"/><rect x="616" y="735" width="18" height="22" fill="#facc15"/>'
        f'</g>'
    )
    s.text("lbl", 540, 540, "ROCK RAFT", 58, WHITE, 900)
    s.arrow("dir", 380, 610, 700, 610, YEL, 9)

    s.enter("lbl", {"y": -30}, at=0.1, dur=0.4)
    s.enter("dir", {"scaleX": 0, "transformOrigin": "0% 50%"}, at=0.35, dur=0.5)
    s.from_to("raft", {"x": -110, "opacity": 0}, {"x": 80, "opacity": 1}, at=0.15, dur=d * 0.85, ease="power1.inOut")
    s.loop("raft", {"y": -10}, 1.3, at=0.4)
    s.loop("sw1", {"x": 40, "scaleX": 1.15}, 1.4, at=0.2)
    s.loop("sw2", {"x": -40, "scaleX": 1.15}, 1.5, at=0.2)
    return s.build()


def scene_3(p, d, a, sc):
    """9-14s CURIOSITY_BUILD_UP
    VO: So how did dry land ever rise from a worldwide ocean?
    Direction: Flat dark seafloor beneath blue water with a glowing question mark pulsing above as heat plumes stir underneath.
    """
    s = Scene(p, d, a)
    # mantle below
    s.add('<rect x="80" y="1130" width="920" height="280" rx="22" fill="#7c2d12"/>')
    for idx, cx in enumerate((300, 540, 780)):
        s.add(f'<path id="{s.id("pl" + str(idx))}" d="M{cx - 45} 1380 Q{cx} 1180 {cx + 45} 1380 Z" fill="#f97316" opacity="0.85" {s.glow}/>')
        s.loop("pl" + str(idx), {"y": -26, "scaleY": 1.2, "transformOrigin": "50% 100%"}, 0.9 + idx * 0.15, at=0.2)

    # flat dark seafloor
    s.add(f'<rect id="{s.id("floor")}" x="80" y="1040" width="920" height="92" rx="10" fill="#1e293b" stroke="#475569" stroke-width="5"/>')

    # worldwide ocean above seafloor
    s.add('<rect x="80" y="760" width="920" height="280" fill="rgba(37,99,235,0.45)"/>')
    s.add(f'<path id="{s.id("surf")}" d="M80 760 Q195 732 310 760 T540 760 T770 760 T1000 760" fill="none" stroke="#60a5fa" stroke-width="10" stroke-linecap="round"/>')

    # glowing question mark above water
    s.text("qm", 540, 620, "?", 190, YEL, 900)
    s.arrow("up", 540, 1020, 540, 790, YEL, 8)
    s.enter("floor", {"scaleX": 0, "transformOrigin": "50% 50%"}, at=0.1, dur=0.5)
    s.enter("qm", {"scale": 0.2, "svgOrigin": "540 560"}, at=0.35, dur=0.5, ease="back.out(2.5)")
    s.enter("up", {"y": 60}, at=0.7, dur=0.6)
    s.loop("qm", {"scale": 1.12, "svgOrigin": "540 560"}, 0.85, at=0.85)
    s.loop("surf", {"y": 10}, 1.1, at=0.2)
    return s.build()


def scene_4(p, d, a, sc):
    """14-23s CORE_EXPLANATION
    VO: Heavy ocean floor sinks into hot mantle rock. Trapped water sparks melting, sending lighter granite magma rising upward to build islands.
    Direction: Dense dark ocean plate subducting down into orange-red mantle, releasing blue water droplets that spark rising golden granite magma plumes forming a volcanic island.
    """
    s = Scene(p, d, a)
    # ocean + mantle backdrop
    s.add('<rect x="70" y="740" width="940" height="170" fill="rgba(37,99,235,0.38)"/>')
    s.add('<rect x="70" y="960" width="940" height="450" rx="22" fill="rgba(194,65,12,0.85)"/>')

    # overriding plate on right
    s.add('<rect x="520" y="885" width="490" height="80" rx="12" fill="#334155" stroke="#64748b" stroke-width="4"/>')

    # subducting heavy ocean plate plunging left -> down-right
    s.add(f'<path id="{s.id("sub")}" d="M70 885 L360 885 Q450 885 510 980 L640 1260 L570 1300 L440 1015 Q400 955 340 955 L70 955 Z" '
          f'fill="#1e293b" stroke="#475569" stroke-width="5"/>')

    # trapped water droplets released into mantle
    for idx, (wx, wy) in enumerate(((520, 1080), (560, 1130), (600, 1180))):
        s.add(f'<circle id="{s.id("h2o" + str(idx))}" cx="{wx}" cy="{wy}" r="16" fill="#38bdf8" {s.glow}/>')
        s.set("h2o" + str(idx), {"opacity": 0, "scale": 0.3, "svgOrigin": f"{wx} {wy}"}, 0)
        s.to("h2o" + str(idx), {"opacity": 1, "scale": 1.1, "y": -55, "duration": 0.9, "ease": "power2.out"}, at=d * (0.28 + idx * 0.06))
        s.to("h2o" + str(idx), {"opacity": 0, "duration": 0.4}, at=d * (0.45 + idx * 0.06))

    # rising golden granite magma plume
    s.add(f'<path id="{s.id("plume")}" d="M680 1210 Q740 1060 725 890 L775 890 Q790 1060 740 1210 Z" fill="#facc15" {s.glow}/>')
    s.set("plume", {"scaleY": 0, "transformOrigin": "50% 100%", "opacity": 0}, 0)

    # volcanic island rising out of ocean
    s.add(f'<g id="{s.id("isl")}">'
          f'<path d="M610 890 L750 675 L890 890 Z" fill="#78716c" stroke="#d6d3d1" stroke-width="5"/>'
          f'<path d="M715 730 L750 675 L785 730 Z" fill="#facc15" {s.glow}/>'
          f'</g>')
    s.set("isl", {"scaleY": 0, "transformOrigin": "50% 100%", "opacity": 0}, 0)

    s.text("t1", 230, 680, "OCEAN PLATE", 40, BLUE, 800)
    s.text("t2", 750, 580, "GRANITE ISLAND", 44, YEL, 900)
    s.set("t2", {"opacity": 0}, 0)

    s.from_to("sub", {"x": -80, "y": -30}, {"x": 20, "y": 25}, at=0.15, dur=d * 0.45, ease="power2.inOut")
    s.to("plume", {"scaleY": 1, "opacity": 1}, at=d * 0.42, dur=d * 0.28, ease="power2.out")
    s.to("isl", {"scaleY": 1, "opacity": 1}, at=d * 0.62, dur=d * 0.28, ease="back.out(1.4)")
    s.to("t2", {"opacity": 1}, at=d * 0.68, dur=0.4)
    s.loop("plume", {"opacity": 0.65}, 0.7, at=d * 0.72)
    return s.build()


def scene_5(p, d, a, sc):
    """23-29s THE_BIG_REVEAL
    VO: It turns out granite is lighter than basalt—so unlike ocean crust, it never sinks back down.
    Direction: Buoyancy comparison showing heavy `3.0 g/cm³` basalt sinking into the mantle while lighter `2.7 g/cm³` granite floats high.
    """
    s = Scene(p, d, a)
    # mantle pool
    s.add('<rect x="80" y="960" width="920" height="440" rx="26" fill="rgba(234,88,12,0.85)"/>')
    s.add('<line x1="80" y1="960" x2="1000" y2="960" stroke="#fdba74" stroke-width="6" stroke-dasharray="18 14"/>')
    s.add('<line x1="540" y1="480" x2="540" y2="1380" stroke="rgba(255,255,255,0.22)" stroke-width="4" stroke-dasharray="12 12"/>')

    # left: heavy basalt sinking
    s.text("blbl", 300, 540, "BASALT", 50, RED, 900)
    s.counter("bdens", 300, 620, 3.0, at=0.2, dur=1.0, suffix=" g/cm³", size=48, color=WHITE, decimals=1, start=0.0)
    s.add(f'<rect id="{s.id("basalt")}" x="190" y="800" width="220" height="140" rx="20" fill="#1e293b" stroke="#94a3b8" stroke-width="6"/>')
    s.arrow("down", 300, 720, 300, 840, RED, 9)

    # right: light granite floating high
    s.text("glbl", 780, 540, "GRANITE", 50, GREEN, 900)
    s.counter("gdens", 780, 620, 2.7, at=0.35, dur=1.0, suffix=" g/cm³", size=48, color=YEL, decimals=1, start=0.0)
    s.add(f'<rect id="{s.id("granite")}" x="670" y="800" width="220" height="160" rx="20" fill="#e2e8f0" stroke="#facc15" stroke-width="6" {s.glow}/>')
    s.arrow("up", 780, 1080, 780, 960, GREEN, 9)

    s.to("basalt", {"y": 320}, at=0.6, dur=d * 0.45, ease="power2.in")
    s.to("down", {"y": 300}, at=0.6, dur=d * 0.45, ease="power2.in")
    s.to("granite", {"y": -45}, at=0.8, dur=d * 0.4, ease="back.out(1.6)")
    s.loop("granite", {"y": -60}, 1.0, at=d * 0.55)
    return s.build()


def scene_6(p, d, a, sc):
    """29-34s REAL_WORLD_APPLICATION
    VO: Those floating rafts collided into continents—still drifting as fast as your fingernails grow.
    Direction: Scattered granite islands drifting inward, colliding and welding into one continent with a `3 cm/yr` drift arrow.
    """
    s = Scene(p, d, a)
    # ocean grid backdrop
    s.add('<rect x="80" y="590" width="920" height="780" rx="28" fill="rgba(30,58,138,0.55)" stroke="rgba(147,197,253,0.35)" stroke-width="4"/>')
    for gx in (310, 540, 770):
        s.add(f'<line x1="{gx}" y1="590" x2="{gx}" y2="1370" stroke="rgba(255,255,255,0.08)" stroke-width="3"/>')
    for gy in (790, 980, 1170):
        s.add(f'<line x1="80" y1="{gy}" x2="1000" y2="{gy}" stroke="rgba(255,255,255,0.08)" stroke-width="3"/>')

    # 4 granite island rafts that drift inward and weld together
    s.add(
        f'<g id="{s.id("merged")}">'
        f'<path id="{s.id("i1")}" d="M360 880 L490 840 L520 960 L380 990 Z" fill="#22c55e" stroke="#facc15" stroke-width="5"/>'
        f'<path id="{s.id("i2")}" d="M510 830 L670 860 L650 970 L520 960 Z" fill="#4ade80" stroke="#facc15" stroke-width="5"/>'
        f'<path id="{s.id("i3")}" d="M380 990 L520 960 L540 1090 L410 1080 Z" fill="#16a34a" stroke="#facc15" stroke-width="5"/>'
        f'<path id="{s.id("i4")}" d="M520 960 L660 970 L680 1080 L540 1090 Z" fill="#84cc16" stroke="#facc15" stroke-width="5"/>'
        f'</g>'
    )
    s.counter("rate", 540, 520, 3, at=0.2, dur=1.0, suffix=" cm/yr", size=68, color=YEL, decimals=0, start=0)
    s.arrow("drift", 700, 975, 920, 975, YEL, 10)
    s.set("drift", {"opacity": 0}, 0)

    s.from_to("i1", {"x": -180, "y": -130}, {"x": 0, "y": 0}, at=0.2, dur=d * 0.45, ease="power2.out")
    s.from_to("i2", {"x": 190, "y": -110}, {"x": 0, "y": 0}, at=0.2, dur=d * 0.45, ease="power2.out")
    s.from_to("i3", {"x": -170, "y": 140}, {"x": 0, "y": 0}, at=0.2, dur=d * 0.45, ease="power2.out")
    s.from_to("i4", {"x": 180, "y": 130}, {"x": 0, "y": 0}, at=0.2, dur=d * 0.45, ease="power2.out")
    s.to("drift", {"opacity": 1}, at=d * 0.55, dur=0.3)
    s.to("merged", {"x": 55}, at=d * 0.58, dur=d * 0.4, ease="sine.inOut")
    s.loop("drift", {"x": 22}, 0.7, at=d * 0.6)
    return s.build()


def scene_7(p, d, a, sc):
    """34-38s STRONG_CLOSING
    VO: Every continent is ancient rock too light to sink.
    Direction: Next-episode card.
    """
    s = Scene(p, d, a)
    # Earth horizon + floating continent silhouette
    s.add(f'<path id="{s.id("hor")}" d="M80 1240 Q540 1080 1000 1240 L1000 1420 L80 1420 Z" fill="#1d4ed8" stroke="#60a5fa" stroke-width="6"/>')
    s.add(f'<path id="{s.id("cont")}" d="M310 1160 Q450 1050 610 1080 T780 1160 Q540 1210 310 1160 Z" fill="#22c55e" stroke="#facc15" stroke-width="6" {s.glow}/>')
    s.add(f'<rect id="{s.id("card")}" x="190" y="540" width="700" height="270" rx="34" fill="rgba(15,23,42,0.88)" stroke="rgba(250,204,21,0.75)" stroke-width="5"/>')
    s.text("nxt", 540, 635, "NEXT EPISODE", 40, YEL, 800)
    s.text("sub", 540, 725, "WHY CONTINENTS COLLIDE", 46, WHITE, 900)

    s.enter("hor", {"y": 80}, at=0.05, dur=0.5)
    s.enter("cont", {"y": 40, "scale": 0.7, "svgOrigin": "540 1140"}, at=0.25, dur=0.55, ease="back.out(1.6)")
    s.enter("card", {"scale": 0.85, "svgOrigin": "540 675"}, at=0.35, dur=0.5, ease="back.out(1.5)")
    s.enter("nxt", {"opacity": 0}, at=0.5, dur=0.35)
    s.enter("sub", {"opacity": 0}, at=0.65, dur=0.4)
    s.loop("cont", {"y": -10}, 1.1, at=0.8)
    return s.build()
