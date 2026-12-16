"""Bespoke animations for clip-custom-smx9ca6c0: How Volcanoes Form

One function per scene, written from that scene's visual direction. Kit and rules: engine/visuals/kit.py
"""
from engine.visuals.kit import BLUE, GREEN, ORANGE, RED, WHITE, YEL, Scene, math  # noqa: F401

HEX_CRUST = "#475569"
HEX_CRUST_DARK = "#334155"
HEX_MANTLE = "#7c2d12"
HEX_MANTLE_DARK = "#451a03"
HEX_CRYSTAL_1 = "#92400e"
HEX_CRYSTAL_2 = "#b45309"
HEX_MAGMA = "#f97316"
HEX_LAVA = "#ef4444"
HEX_WATER = "#38bdf8"


def scene_1(p, d, a, sc):
    """0-4s HOOK
    VO: Over 1,350 active volcanoes dot Earth—yet the mantle beneath them is solid rock.
    Direction: Cross-section of Earth's crust and solid mantle with `1,350` glowing volcanic vents pulsing along the surface.
    """
    s = Scene(p, d, a)
    s.define(
        f'<linearGradient id="{s.id("mantle-g")}" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0%" stop-color="{HEX_MANTLE}"/>'
        f'<stop offset="100%" stop-color="{HEX_MANTLE_DARK}"/>'
        f'</linearGradient>'
    )
    # Counter for 1,350 active volcanoes
    s.counter("cnt", 540, 515, 1350, at=0.15, dur=1.1, size=88, color=ORANGE, start=0)
    s.text("lbl", 540, 585, "ACTIVE VOLCANOES", 34, WHITE, 700)
    s.enter("lbl", {"y": 20}, at=0.2, dur=0.4)

    # Solid mantle cross-section
    s.add(f'<g id="{s.id("earth")}">')
    s.add(f'<rect x="80" y="760" width="920" height="580" rx="28" fill="url(#{s.id("mantle-g")})" stroke="rgba(255,255,255,0.22)" stroke-width="4"/>')
    # Crystalline facets inside mantle to emphasize solid rock
    for i in range(12):
        cx = 150 + (i % 4) * 230 + (40 if (i // 4) % 2 else 0)
        cy = 850 + (i // 4) * 160
        pts = f"{cx},{cy-42} {cx+48},{cy-14} {cx+32},{cy+40} {cx-32},{cy+40} {cx-48},{cy-14}"
        s.add(f'<polygon points="{pts}" fill="rgba(255,255,255,0.06)" stroke="rgba(251,146,60,0.22)" stroke-width="3"/>')
    s.text("mantle-t", 540, 1280, "SOLID MANTLE ROCK", 36, (254, 215, 170), 800)

    # Crust layer on top
    s.add(f'<rect x="80" y="685" width="920" height="82" rx="14" fill="{HEX_CRUST}" stroke="rgba(255,255,255,0.3)" stroke-width="4"/>')
    s.text("crust-t", 540, 738, "CRUST", 28, WHITE, 800)

    # 5 volcanic cones with glowing vents along the surface
    vent_xs = [180, 355, 540, 725, 900]
    for i, vx in enumerate(vent_xs):
        h = 56 if i % 2 == 0 else 44
        s.add(
            f'<polygon points="{vx-52},688 {vx-14},{688-h} {vx+14},{688-h} {vx+52},688" fill="{HEX_CRUST_DARK}" stroke="rgba(255,255,255,0.35)" stroke-width="3"/>'
            f'<circle id="{s.id(f"v{i}")}" cx="{vx}" cy="{688-h}" r="14" fill="{HEX_MAGMA}" {s.glow}/>'
            f'<circle id="{s.id(f"sp{i}")}" cx="{vx}" cy="{688-h-18}" r="7" fill="{s.rgb(YEL)}" opacity="0"/>'
        )
    s.add('</g>')

    s.enter("earth", {"y": 50}, at=0.1, dur=0.55)
    for i in range(5):
        t0 = 0.45 + i * 0.14
        s.enter(f"v{i}", {"scale": 0.2, "svgOrigin": f"{vent_xs[i]} {688 - (56 if i % 2 == 0 else 44)}"}, at=t0, dur=0.35, ease="back.out(2)")
        s.loop(f"v{i}", {"scale": 1.35, "opacity": 0.7, "svgOrigin": f"{vent_xs[i]} {688 - (56 if i % 2 == 0 else 44)}"}, cycle=0.55, at=t0 + 0.35)
        s.from_to(f"sp{i}", {"y": 0, "opacity": 0.95}, {"y": -55, "opacity": 0, "repeat": max(1, int(d / 0.9)), "repeatDelay": 0.15}, at=t0 + 0.3, dur=0.7, ease="power1.out")
    return s.build()


def scene_2(p, d, a, sc):
    """4-9s RELATABLE_CONNECTION
    VO: Picture a shaken soda bottle. Pressure traps the gas until a crack lets it burst.
    Direction: A sealed soda bottle shakes, building rising bubbles until the cap pops and foam jets upward.
    """
    s = Scene(p, d, a)
    # Soda bottle group
    s.add(f'<g id="{s.id("bottle")}">')
    # Bottle body & neck outline
    bottle_path = (
        "M 475 630 L 605 630 L 605 700 C 605 745 680 770 680 845 "
        "L 680 1290 C 680 1335 645 1365 600 1365 L 480 1365 "
        "C 435 1365 400 1335 400 1290 L 400 845 C 400 770 475 745 475 700 Z"
    )
    s.add(f'<path d="{bottle_path}" fill="rgba(255,255,255,0.08)" stroke="rgba(255,255,255,0.85)" stroke-width="8"/>')
    # Soda liquid inside
    s.add(f'<path id="{s.id("liq")}" d="M 412 870 L 668 870 L 668 1285 C 668 1325 638 1352 598 1352 L 482 1352 C 442 1352 412 1325 412 1285 Z" fill="#9a3412" opacity="0.9"/>')
    # Trapped bubbles inside liquid
    for i in range(10):
        bx = 440 + (i * 47) % 200
        by = 1280 - (i // 3) * 85
        r = 8 + (i % 3) * 4
        s.add(f'<circle id="{s.id(f"bub{i}")}" cx="{bx}" cy="{by}" r="{r}" fill="rgba(254,243,199,0.75)"/>')
    # Bottle cap
    s.add(f'<rect id="{s.id("cap")}" x="462" y="582" width="156" height="52" rx="12" fill="{HEX_LAVA}" stroke="#fff" stroke-width="5"/>')
    s.add('</g>')

    # Pressure rings around the neck
    s.add(f'<circle id="{s.id("pr1")}" cx="540" cy="605" r="95" fill="none" stroke="{s.rgb(YEL)}" stroke-width="6" stroke-dasharray="18 14" opacity="0"/>')

    # Foam jet that bursts out when cap pops
    s.add(f'<g id="{s.id("jet")}" opacity="0">')
    s.add(f'<path d="M 505 635 Q 450 510 380 430 L 460 430 Q 515 520 540 620 Q 565 520 620 430 L 700 430 Q 630 510 575 635 Z" fill="#fef3c7" {s.glow}/>')
    for i in range(8):
        fx = 410 + i * 36
        fy = 440 + (i % 3) * 35
        s.add(f'<circle id="{s.id(f"fm{i}")}" cx="{fx}" cy="{fy}" r="{12 + (i % 3) * 5}" fill="#fde68a"/>')
    s.add('</g>')

    s.enter("bottle", {"y": 60}, at=0.05, dur=0.45)

    # Shaking phase
    shake_end = max(1.6, d * 0.56)
    s.from_to("bottle", {"rotation": -5, "svgOrigin": "540 1000"}, {"rotation": 5, "svgOrigin": "540 1000", "repeat": 11, "yoyo": True}, at=0.45, dur=0.12, ease="none")
    s.to("pr1", {"opacity": 0.85, "scale": 1.25, "svgOrigin": "540 605"}, at=0.5, dur=shake_end - 0.5, ease="power1.in")
    for i in range(10):
        s.from_to(f"bub{i}", {"y": 0}, {"y": -260, "opacity": 0.95, "repeat": 2, "repeatDelay": 0.08 * (i % 3)}, at=0.4 + i * 0.08, dur=0.65, ease="power1.in")

    # Pop & burst phase
    pop_t = shake_end
    s.to("pr1", {"opacity": 0}, at=pop_t, dur=0.15)
    s.to("cap", {"y": -240, "x": 90, "rotation": 42, "opacity": 0}, at=pop_t, dur=0.45, ease="power2.out")
    s.from_to("jet", {"scaleY": 0.1, "opacity": 0, "transformOrigin": "50% 100%"}, {"scaleY": 1, "opacity": 1, "transformOrigin": "50% 100%"}, at=pop_t + 0.05, dur=0.35, ease="back.out(1.6)")
    s.loop("jet", {"scaleY": 1.08, "scaleX": 1.05, "transformOrigin": "50% 100%"}, cycle=0.25, at=pop_t + 0.4)
    for i in range(8):
        s.from_to(f"fm{i}", {"y": 60, "opacity": 0.9}, {"y": -80 - (i % 3) * 30, "opacity": 0, "repeat": 3}, at=pop_t + 0.1 + i * 0.05, dur=0.45, ease="power1.out")
    return s.build()


def scene_3(p, d, a, sc):
    """9-14s CURIOSITY_BUILD_UP
    VO: If Earth's mantle is solid, how does rock ever melt into magma?
    Direction: Camera zooms into tightly packed solid mantle rock crystals vibrating under crushing downward arrows.
    """
    s = Scene(p, d, a)
    # Crushing downward arrows at the top
    for i, ax in enumerate([320, 540, 760]):
        s.arrow(f"arr{i}", ax, 450, ax, 640, color=RED, width=14)
        s.enter(f"arr{i}", {"y": -60}, at=0.2 + i * 0.1, dur=0.4)
        s.loop(f"arr{i}", {"y": 26}, cycle=0.45, at=0.7 + i * 0.08)

    s.text("press", 540, 435, "CRUSHING PRESSURE", 32, RED, 800)
    s.enter("press", {"opacity": 0}, at=0.25, dur=0.4)

    # Zoomed-in mantle rock crystal cluster
    s.add(f'<g id="{s.id("cluster")}">')
    s.add(f'<circle cx="540" cy="990" r="320" fill="rgba(124,45,18,0.35)" stroke="rgba(251,146,60,0.45)" stroke-width="8"/>')
    colors = [HEX_MANTLE, HEX_CRYSTAL_1, HEX_CRYSTAL_2, "#78350f"]
    # Tightly packed hexagonal crystal grid
    idx = 0
    for row in range(-2, 3):
        for col in range(-2, 3):
            cx = 540 + col * 112 + (56 if row % 2 else 0)
            cy = 990 + row * 98
            if math.hypot(cx - 540, cy - 990) > 255:
                continue
            r = 58
            pts = " ".join(
                f"{cx + r * math.cos(math.radians(60 * k + 30)):.1f},{cy + r * math.sin(math.radians(60 * k + 30)):.1f}"
                for k in range(6)
            )
            c = colors[idx % len(colors)]
            s.add(f'<polygon id="{s.id(f"cr{idx}")}" points="{pts}" fill="{c}" stroke="#fdba74" stroke-width="4"/>')
            idx += 1
    s.add('</g>')

    # Zoom in effect on the cluster
    s.enter("cluster", {"scale": 0.45, "svgOrigin": "540 990"}, at=0.05, dur=0.85, ease="power3.out")
    # Crystals vibrate tightly in place under pressure
    for k in range(idx):
        dx = 5 if k % 2 == 0 else -5
        dy = -4 if k % 3 == 0 else 4
        s.loop(f"cr{k}", {"x": dx, "y": dy}, cycle=0.14 + (k % 3) * 0.03, at=0.85, ease="none")

    s.text("locked", 540, 1385, "LOCKED SOLID", 42, ORANGE, 900)
    s.enter("locked", {"y": 20}, at=0.9, dur=0.4)
    return s.build()


def scene_4(p, d, a, sc):
    """14-23s CORE_EXPLANATION
    VO: Earth's crust is split into moving plates. Where plates collide, one dives down and carries water into the hot mantle.
    Direction: Two tectonic plates collide, driving an oceanic plate downward while blue water droplets sink into the mantle.
    """
    s = Scene(p, d, a)
    s.define(
        f'<linearGradient id="{s.id("hot-m")}" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0%" stop-color="#9a3412"/>'
        f'<stop offset="100%" stop-color="#451a03"/>'
        f'</linearGradient>'
    )
    # Hot mantle background
    s.add(f'<rect x="60" y="840" width="960" height="560" rx="24" fill="url(#{s.id("hot-m")})" opacity="0.85"/>')
    s.text("m-lbl", 800, 1320, "HOT MANTLE", 34, (254, 215, 170), 800)

    # Continental plate (right)
    s.add(f'<g id="{s.id("cont")}">')
    s.add(f'<path d="M 520 680 L 660 640 L 790 675 L 980 650 L 980 840 L 490 840 Z" fill="{HEX_CRUST}" stroke="rgba(255,255,255,0.4)" stroke-width="5"/>')
    s.text("c-lbl", 780, 770, "CONTINENTAL PLATE", 26, WHITE, 800)
    s.add('</g>')

    # Oceanic plate (left) + subducting slab
    s.add(f'<g id="{s.id("ocean")}">')
    # Ocean water on top
    s.add(f'<rect x="70" y="695" width="440" height="42" rx="8" fill="{HEX_WATER}" opacity="0.8"/>')
    # Oceanic crust
    s.add(f'<rect x="70" y="737" width="440" height="72" rx="10" fill="{HEX_CRUST_DARK}" stroke="rgba(255,255,255,0.4)" stroke-width="5"/>')
    s.text("o-lbl", 260, 785, "OCEANIC PLATE", 26, WHITE, 800)
    s.add('</g>')

    # Subducting slab diving down into mantle
    s.add(f'<path id="{s.id("slab")}" d="M 460 740 L 690 1210 L 620 1255 L 400 805 Z" fill="{HEX_CRUST_DARK}" stroke="rgba(255,255,255,0.35)" stroke-width="4" opacity="0"/>')

    # Water droplets carried down along the slab into the mantle
    drops = []
    for i in range(8):
        dx = 455 + i * 24
        dy = 780 + i * 50
        drops.append((dx, dy))
        s.add(
            f'<g id="{s.id(f"w{i}")}" opacity="0">'
            f'<path d="M {dx} {dy-18} Q {dx+16} {dy+4} {dx} {dy+18} Q {dx-16} {dy+4} {dx} {dy-18} Z" fill="{HEX_WATER}" {s.glow}/>'
            f'</g>'
        )

    s.enter("cont", {"x": 80}, at=0.1, dur=0.5)
    s.enter("ocean", {"x": -80}, at=0.1, dur=0.5)

    # Plates collide
    collide_t = max(1.2, d * 0.25)
    s.to("ocean", {"x": 35}, at=0.6, dur=collide_t - 0.5, ease="power2.inOut")
    s.to("cont", {"x": -20}, at=0.6, dur=collide_t - 0.5, ease="power2.inOut")

    # Slab dives down into the hot mantle
    dive_dur = max(1.5, d * 0.35)
    s.from_to("slab", {"scaleY": 0.1, "opacity": 0.9, "transformOrigin": "0% 0%"}, {"scaleY": 1, "opacity": 1, "transformOrigin": "0% 0%"}, at=collide_t, dur=dive_dur, ease="power2.out")

    # Water droplets sink along the diving plate
    water_start = collide_t + dive_dur * 0.35
    for i in range(8):
        t0 = water_start + i * (d - water_start - 0.6) / 8
        s.from_to(f"w{i}", {"y": -40, "x": -25, "opacity": 0}, {"y": 45, "x": 25, "opacity": 1}, at=max(0.5, t0), dur=0.65, ease="power1.inOut")
        s.loop(f"w{i}", {"y": 58, "opacity": 0.75}, cycle=0.6, at=max(0.5, t0) + 0.65)
    return s.build()


def scene_5(p, d, a, sc):
    """23-29s THE_BIG_REVEAL
    VO: Here's the twist: that water lowers the melting point, turning solid stone into liquid magma.
    Direction: Water droplets touch the hot rock, sparking a bright orange melt zone as solid crystals dissolve into rising magma.
    """
    s = Scene(p, d, a)
    # Melting point indicator at top
    s.text("mp-lbl", 540, 465, "MELTING POINT DROPS", 36, BLUE, 800)
    s.arrow("mp-arr", 540, 490, 540, 610, color=BLUE, width=12)
    s.enter("mp-lbl", {"y": -20}, at=0.1, dur=0.4)
    s.enter("mp-arr", {"y": -30}, at=0.2, dur=0.4)

    # Glowing melt zone behind crystals
    s.add(f'<circle id="{s.id("melt")}" cx="540" cy="1050" r="270" fill="{HEX_MAGMA}" opacity="0" {s.glow}/>')

    # Solid rock crystals in the middle-bottom
    crystals = [
        (360, 960), (540, 940), (720, 960),
        (430, 1110), (650, 1110), (540, 1230),
    ]
    for i, (cx, cy) in enumerate(crystals):
        r = 72
        pts = " ".join(
            f"{cx + r * math.cos(math.radians(60 * k + 15)):.1f},{cy + r * math.sin(math.radians(60 * k + 15)):.1f}"
            for k in range(6)
        )
        s.add(f'<polygon id="{s.id(f"sol{i}")}" points="{pts}" fill="{HEX_CRYSTAL_1}" stroke="#fdba74" stroke-width="4"/>')
        s.enter(f"sol{i}", {"scale": 0.4, "svgOrigin": f"{cx} {cy}"}, at=0.1 + i * 0.05, dur=0.35)

    # Water droplets falling onto the hot rock
    drop_xs = [400, 540, 680]
    for i, dx in enumerate(drop_xs):
        s.add(f'<path id="{s.id(f"dr{i}")}" d="M {dx} 630 Q {dx+22} 662 {dx} 682 Q {dx-22} 662 {dx} 630 Z" fill="{HEX_WATER}" {s.glow}/>')
        s.enter(f"dr{i}", {"y": -40}, at=0.25 + i * 0.1, dur=0.3)
        s.to(f"dr{i}", {"y": 290, "opacity": 0}, at=0.6 + i * 0.12, dur=0.65, ease="power2.in")

    # Spark melt zone when water hits
    hit_t = 1.25
    s.from_to("melt", {"scale": 0.2, "opacity": 0, "svgOrigin": "540 1050"}, {"scale": 1.05, "opacity": 0.42, "svgOrigin": "540 1050"}, at=hit_t, dur=0.9, ease="power2.out")
    s.loop("melt", {"scale": 1.15, "opacity": 0.55, "svgOrigin": "540 1050"}, cycle=0.7, at=hit_t + 0.9)

    # Solid crystals dissolve
    for i, (cx, cy) in enumerate(crystals):
        s.to(f"sol{i}", {"scale": 0.25, "opacity": 0, "fill": HEX_MAGMA, "svgOrigin": f"{cx} {cy}"}, at=hit_t + 0.15 + i * 0.1, dur=0.65, ease="power2.in")

    # Liquid magma blobs rise upward
    for i in range(9):
        mx = 350 + (i * 48) % 380
        my = 1140 + (i % 3) * 55
        mr = 22 + (i % 3) * 8
        s.add(f'<circle id="{s.id(f"mag{i}")}" cx="{mx}" cy="{my}" r="{mr}" fill="{s.rgb(YEL if i % 2 == 0 else ORANGE)}" opacity="0" {s.glow}/>')
        t_rise = hit_t + 0.4 + i * 0.12
        s.from_to(f"mag{i}", {"y": 0, "opacity": 0, "scale": 0.4, "svgOrigin": f"{mx} {my}"}, {"y": -320 - (i % 3) * 40, "opacity": 0.95, "scale": 1, "svgOrigin": f"{mx} {my}"}, at=t_rise, dur=1.2, ease="power1.out")
        s.loop(f"mag{i}", {"y": -370 - (i % 3) * 40}, cycle=0.5, at=t_rise + 1.2)

    s.text("magma-lbl", 540, 1380, "LIQUID MAGMA", 44, YEL, 900)
    s.enter("magma-lbl", {"scale": 0.6, "svgOrigin": "540 1380"}, at=hit_t + 0.5, dur=0.4, ease="back.out(2)")
    return s.build()


def scene_6(p, d, a, sc):
    """29-34s REAL_WORLD_APPLICATION
    VO: Lighter than solid rock, magma rises at 1,200 degrees Celsius and erupts as lava.
    Direction: A buoyant magma plume climbs through a jagged crust fissure at `1,200 °C`, erupting out the cone as glowing lava.
    """
    s = Scene(p, d, a)
    # Temperature counter
    s.counter("temp", 540, 500, 1200, at=0.2, dur=max(1.2, d * 0.45), suffix=" °C", size=78, color=ORANGE, start=700)

    # Volcano cone & crust cross-section
    s.add(f'<g id="{s.id("volc")}">')
    # Left & right crust/cone slopes leaving a jagged central fissure
    s.add(f'<polygon points="120,1320 120,1040 480,680 510,680 495,860 520,1020 490,1180 500,1320" fill="{HEX_CRUST}" stroke="rgba(255,255,255,0.35)" stroke-width="4"/>')
    s.add(f'<polygon points="960,1320 960,1040 600,680 570,680 585,860 560,1020 590,1180 580,1320" fill="{HEX_CRUST}" stroke="rgba(255,255,255,0.35)" stroke-width="4"/>')
    # Magma chamber at bottom
    s.add(f'<ellipse cx="540" cy="1330" rx="220" ry="65" fill="{HEX_MAGMA}" {s.glow}/>')
    s.add('</g>')
    s.enter("volc", {"y": 50}, at=0.05, dur=0.45)

    # Magma plume climbing up the jagged fissure
    fissure_d = "M 540 1320 L 528 1180 L 552 1020 L 532 860 L 540 675"
    s.add(f'<path id="{s.id("plume")}" d="{fissure_d}" fill="none" stroke="{HEX_MAGMA}" stroke-width="42" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="680" stroke-dashoffset="680" {s.glow}/>')
    climb_dur = max(1.0, d * 0.45)
    s.draw("plume", 680, at=0.35, dur=climb_dur, ease="power2.in")

    # Erupting lava arcs & droplets out of the crater
    erupt_t = 0.35 + climb_dur * 0.85
    arcs = [
        ("M 540 680 Q 430 500 320 660", 310),
        ("M 540 680 Q 650 500 760 660", 310),
        ("M 540 680 Q 480 450 410 560", 250),
        ("M 540 680 Q 600 450 670 560", 250),
    ]
    for i, (ad, alen) in enumerate(arcs):
        s.add(f'<path id="{s.id(f"arc{i}")}" d="{ad}" fill="none" stroke="{HEX_LAVA if i % 2 == 0 else HEX_MAGMA}" stroke-width="14" stroke-linecap="round" stroke-dasharray="{alen}" stroke-dashoffset="{alen}" {s.glow}/>')
        s.draw(f"arc{i}", alen, at=erupt_t + i * 0.06, dur=0.5, ease="power2.out")

    for i in range(6):
        lx = 460 + i * 32
        s.add(f'<circle id="{s.id(f"lav{i}")}" cx="{lx}" cy="670" r="{10 + (i % 3) * 4}" fill="{s.rgb(YEL if i % 2 == 0 else RED)}" opacity="0" {s.glow}/>')
        s.from_to(f"lav{i}", {"y": 0, "opacity": 1}, {"y": -170 - (i % 2) * 50, "x": (i - 2.5) * 35, "opacity": 0, "repeat": 2}, at=erupt_t + i * 0.08, dur=0.65, ease="power1.out")
    return s.build()


def scene_7(p, d, a, sc):
    """34-38s STRONG_CLOSING
    VO: One deep crack turns solid rock into a volcano. Next: how earthquakes form.
    Direction: Next-episode card.
    """
    s = Scene(p, d, a)
    # Volcano silhouette with glowing crack
    s.add(f'<g id="{s.id("hero")}">')
    s.add(f'<polygon points="330,860 490,620 590,620 750,860" fill="{HEX_CRUST}" stroke="rgba(255,255,255,0.4)" stroke-width="5"/>')
    s.add(f'<path id="{s.id("crack")}" d="M 540 860 L 520 780 L 555 710 L 540 620" fill="none" stroke="{HEX_MAGMA}" stroke-width="12" stroke-linecap="round" stroke-dasharray="260" stroke-dashoffset="260" {s.glow}/>')
    s.add('</g>')
    s.enter("hero", {"scale": 0.8, "svgOrigin": "540 740"}, at=0.05, dur=0.4)
    s.draw("crack", 260, at=0.25, dur=0.6)

    # Next-episode card
    s.add(f'<rect id="{s.id("card")}" x="170" y="940" width="740" height="290" rx="32" fill="rgba(255,255,255,0.08)" stroke="rgba(255,255,255,0.28)" stroke-width="4"/>')
    s.text("nxt", 540, 1020, "NEXT EPISODE", 30, ORANGE, 800)
    s.text("ttl", 540, 1105, "HOW EARTHQUAKES FORM", 50, WHITE, 900)
    # Seismic wave line
    s.add(f'<path id="{s.id("wave")}" d="M 250 1175 L 400 1175 L 435 1135 L 470 1215 L 510 1115 L 555 1225 L 595 1145 L 625 1175 L 830 1175" fill="none" stroke="{s.rgb(YEL)}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="780" stroke-dashoffset="780"/>')

    t_card = max(0.8, d * 0.35)
    s.enter("card", {"y": 40}, at=t_card, dur=0.45)
    s.enter("nxt", {"opacity": 0}, at=t_card + 0.15, dur=0.3)
    s.enter("ttl", {"scale": 0.85, "svgOrigin": "540 1105"}, at=t_card + 0.25, dur=0.4, ease="back.out(1.6)")
    s.draw("wave", 780, at=t_card + 0.45, dur=0.75)
    s.loop("wave", {"opacity": 0.55}, cycle=0.45, at=t_card + 1.2)
    return s.build()
