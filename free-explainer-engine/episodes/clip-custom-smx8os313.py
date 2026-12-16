"""Bespoke animations for clip-custom-smx8os313: Why 500-Ton Clouds Float

One function per scene, written from that scene's visual direction. Kit and rules: engine/visuals/kit.py
"""
from engine.visuals.kit import BLUE, GREEN, ORANGE, RED, WHITE, YEL, Scene, math  # noqa: F401

HEX_SKY = "#38bdf8"
HEX_CLOUD = "#f8fafc"
HEX_WATER = "#0ea5e9"
HEX_DEEP = "#0284c7"
HEX_WARM = "#fb923c"
HEX_GOLD = "#facc15"
HEX_SLATE = "#475569"


def _cloud_svg(cx: float, cy: float, scale: float = 1.0, fill: str = HEX_CLOUD) -> str:
    """Crisp multi-lobed cumulus cloud centered near (cx, cy)."""
    return (
        f'<g transform="translate({cx:.1f},{cy:.1f}) scale({scale:.2f})">'
        f'<path d="M-150 40 C-190 40 -215 5 -200 -30 C-185 -65 -140 -75 -110 -55 '
        f'C-95 -115 -25 -140 30 -110 C65 -135 125 -115 140 -65 '
        f'C185 -65 215 -25 200 15 C190 40 160 40 140 40 Z" '
        f'fill="{fill}" stroke="rgba(255,255,255,0.9)" stroke-width="6" stroke-linejoin="round"/>'
        f'</g>'
    )


def _droplet_svg(cx: float, cy: float, r: float, fill: str = HEX_WATER) -> str:
    """Glossy spherical water droplet centered at (cx, cy)."""
    return (
        f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{fill}" '
        f'stroke="#bae6fd" stroke-width="4" opacity="0.92"/>'
        f'<circle cx="{cx - r * 0.32:.1f}" cy="{cy - r * 0.32:.1f}" r="{r * 0.22:.1f}" '
        f'fill="rgba(255,255,255,0.75)"/>'
    )


def scene_1(p, d, a, sc):
    """0-4s HOOK
    VO: A single fluffy cumulus cloud actually weighs about 500 tons—yet it floats right above you.
    Direction: Fluffy white cumulus cloud balancing on a scale against `500 TONS` while floating smoothly in the sky.
    """
    s = Scene(p, d, a)
    # Fulcrum triangle
    s.add('<polygon points="540,980 490,1110 590,1110" fill="rgba(255,255,255,0.85)"/>')
    s.add('<rect x="340" y="1110" width="400" height="18" rx="9" fill="rgba(255,255,255,0.4)"/>')
    # Balance beam + pans
    s.add(
        f'<g id="{s.id("beam")}">'
        '<rect x="210" y="962" width="660" height="16" rx="8" fill="#facc15"/>'
        '<line x1="260" y1="978" x2="260" y2="1030" stroke="#e2e8f0" stroke-width="5"/>'
        '<rect x="170" y="1030" width="180" height="14" rx="7" fill="#e2e8f0"/>'
        '<line x1="820" y1="978" x2="820" y2="1030" stroke="#e2e8f0" stroke-width="5"/>'
        '<rect x="730" y="1030" width="180" height="14" rx="7" fill="#e2e8f0"/>'
        '</g>'
    )
    # Heavy 500-ton weight on right pan
    s.add(
        f'<g id="{s.id("weight")}">'
        '<rect x="750" y="880" width="140" height="148" rx="16" fill="#334155" stroke="#94a3b8" stroke-width="6"/>'
        '<path d="M790 880 C790 845 850 845 850 880" fill="none" stroke="#94a3b8" stroke-width="8"/>'
        '</g>'
    )
    s.counter("tons", 820, 825, 500, at=0.25, dur=max(1.0, d * 0.4), suffix=" TONS", size=48, color=YEL)
    # Fluffy cumulus cloud on left pan, then floating upward
    s.add(f'<g id="{s.id("cloud")}" {s.glow}>{_cloud_svg(280, 910, 0.85)}</g>')
    # Subtle breeze lines
    s.add(
        f'<g id="{s.id("breeze")}" opacity="0.6">'
        '<path d="M160 660 Q280 635 400 660" fill="none" stroke="#bae6fd" stroke-width="6" stroke-linecap="round"/>'
        '<path d="M220 710 Q340 685 460 710" fill="none" stroke="#bae6fd" stroke-width="5" stroke-linecap="round"/>'
        '</g>'
    )
    s.enter("beam", {"scaleX": 0.2, "svgOrigin": "540 970"}, at=0.05, dur=0.4)
    s.enter("weight", {"y": -80}, at=0.15, dur=0.45, ease="bounce.out")
    s.enter("cloud", {"scale": 0.3, "svgOrigin": "280 910"}, at=0.2, dur=0.5, ease="back.out(2)")
    # Tilt toward weight, then cloud lifts off and floats high
    s.to("beam", {"rotation": 10, "svgOrigin": "540 970"}, at=0.45, dur=0.5)
    s.to("weight", {"y": 54}, at=0.45, dur=0.5)
    s.to("cloud", {"y": -260, "x": 110, "scale": 1.15, "svgOrigin": "280 910"}, at=max(1.1, d * 0.48), dur=0.9, ease="power2.out")
    s.to("beam", {"rotation": 14, "svgOrigin": "540 970"}, at=max(1.1, d * 0.48), dur=0.7)
    s.enter("breeze", {"x": -120}, at=max(1.2, d * 0.5), dur=0.6)
    s.loop("cloud", {"y": -290}, cycle=1.1, at=max(2.0, d * 0.72))
    s.loop("breeze", {"x": 45, "opacity": 0.25}, cycle=0.9, at=max(1.8, d * 0.65))
    return s.build()


def scene_2(p, d, a, sc):
    """4-9s RELATABLE_CONNECTION
    VO: Look up on a sunny afternoon, and those white puffs seem lighter than cotton.
    Direction: Sunny blue sky with a person looking up at drifting cotton-like clouds and warm sunbeams.
    """
    s = Scene(p, d, a)
    # Sun + rays top-right
    s.add(f'<circle id="{s.id("sun")}" cx="850" cy="520" r="88" fill="#fde047" {s.glow}/>')
    rays = []
    for i in range(8):
        ang = i * math.pi / 4
        x1, y1 = 850 + 115 * math.cos(ang), 520 + 115 * math.sin(ang)
        x2, y2 = 850 + 155 * math.cos(ang), 520 + 155 * math.sin(ang)
        rays.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#fde047" stroke-width="8" stroke-linecap="round"/>')
    s.add(f'<g id="{s.id("rays")}">{"".join(rays)}</g>')
    # Drifting cotton-like clouds
    s.add(f'<g id="{s.id("c1")}">{_cloud_svg(320, 620, 0.95)}</g>')
    s.add(f'<g id="{s.id("c2")}">{_cloud_svg(690, 770, 0.75, "#e0f2fe")}</g>')
    s.add(f'<g id="{s.id("c3")}">{_cloud_svg(240, 860, 0.6, "#f1f5f9")}</g>')
    # Green hill & viewer looking up
    s.add('<path d="M0 1370 Q540 1290 1080 1370 L1080 1460 L0 1460 Z" fill="rgba(52,211,153,0.28)"/>')
    s.icon("person", "viewer", 300, 1270, 175, WHITE)
    # Dotted sightline upward
    s.add(
        f'<path id="{s.id("gaze")}" d="M345 1175 Q410 950 470 720" fill="none" '
        'stroke="rgba(255,255,255,0.45)" stroke-width="5" stroke-dasharray="12 14" stroke-linecap="round"/>'
    )
    s.text("lbl", 360, 455, "LIGHTER THAN COTTON", 34, WHITE, 800)
    s.enter("sun", {"scale": 0.4, "svgOrigin": "850 520"}, at=0.1, dur=0.6, ease="back.out(2)")
    s.enter("rays", {"scale": 0.2, "svgOrigin": "850 520"}, at=0.2, dur=0.6)
    s.loop("rays", {"rotation": 25, "svgOrigin": "850 520"}, cycle=2.2, at=0.8)
    s.enter("viewer", {"y": 50}, at=0.15, dur=0.5)
    s.draw("gaze", 520, at=0.4, dur=0.9)
    s.enter("c1", {"x": -180}, at=0.1, dur=0.8)
    s.enter("c2", {"x": 180}, at=0.25, dur=0.8)
    s.enter("c3", {"x": -140}, at=0.4, dur=0.8)
    s.enter("lbl", {"y": -30}, at=0.5, dur=0.6)
    s.loop("c1", {"x": 95}, cycle=2.2, at=0.9)
    s.loop("c2", {"x": -80}, cycle=2.4, at=1.0)
    s.loop("c3", {"x": 70}, cycle=2.0, at=1.1)
    return s.build()


def scene_3(p, d, a, sc):
    """9-14s CURIOSITY_BUILD_UP
    VO: If a cloud holds tons of water, why doesn't it crash down on your head?
    Direction: Heavy blue water tank labeled `500 TONS` wobbling above a person's head with a question mark pulsing.
    """
    s = Scene(p, d, a)
    # Heavy water tank above
    s.add(
        f'<g id="{s.id("tank")}">'
        '<rect x="310" y="510" width="460" height="290" rx="34" fill="rgba(14,165,233,0.25)" stroke="#7dd3fc" stroke-width="10"/>'
        f'<rect id="{s.id("water")}" x="326" y="575" width="428" height="210" rx="22" fill="{HEX_WATER}" opacity="0.82"/>'
        '</g>'
    )
    s.text("wt", 540, 685, "500 TONS", 62, WHITE, 900)
    # Pulsing question mark in the gap
    s.text("qmark", 540, 995, "?", 170, YEL, 900)
    # Person below
    s.icon("person", "p3", 540, 1265, 175, WHITE)
    s.add('<line x1="360" y1="1385" x2="720" y2="1385" stroke="rgba(255,255,255,0.3)" stroke-width="6" stroke-linecap="round"/>')

    s.enter("tank", {"y": -120}, at=0.1, dur=0.6, ease="power3.out")
    s.enter("wt", {"scale": 0.5, "svgOrigin": "540 685"}, at=0.3, dur=0.45)
    s.enter("p3", {"y": 50}, at=0.2, dur=0.5)
    s.enter("qmark", {"scale": 0.2, "svgOrigin": "540 995"}, at=0.55, dur=0.5, ease="back.out(3)")
    # Tank wobbles and dips menacingly, water sloshes, question mark pulses
    s.loop("tank", {"rotation": 4.5, "y": 28, "svgOrigin": "540 655"}, cycle=0.8, at=0.8)
    s.loop("wt", {"rotation": 4.5, "y": 28, "svgOrigin": "540 655"}, cycle=0.8, at=0.8)
    s.loop("water", {"scaleY": 0.92, "transformOrigin": "50% 100%"}, cycle=0.55, at=0.9)
    s.loop("qmark", {"scale": 1.22, "svgOrigin": "540 995"}, cycle=0.6, at=1.05)
    return s.build()


def scene_4(p, d, a, sc):
    """14-23s CORE_EXPLANATION
    VO: Warm air carries invisible water vapor upward, where it cools. It condenses onto microscopic dust into liquid droplets just 20 micrometers wide.
    Direction: Invisible vapor arrows rising from warm ground, cooling at altitude, and condensing onto tiny dust specks into `20 µm` droplets.
    """
    s = Scene(p, d, a)
    # Warm ground at bottom
    s.add('<rect x="120" y="1330" width="840" height="75" rx="22" fill="rgba(251,146,60,0.32)" stroke="#fb923c" stroke-width="4"/>')
    s.text("warm", 540, 1382, "WARM AIR RISES", 36, ORANGE, 800)

    # Three rising vapor trails
    xs = [300, 540, 780]
    for i, x in enumerate(xs):
        s.add(
            f'<path id="{s.id(f"vap{i}")}" d="M{x} 1315 Q{x - 36} 1130 {x} 960 T{x} 760" '
            'fill="none" stroke="#fdba74" stroke-width="8" stroke-dasharray="16 14" stroke-linecap="round"/>'
        )
        s.draw(f"vap{i}", 640, at=0.2 + i * 0.2, dur=max(1.2, d * 0.25))
        s.to(f"vap{i}", {"stroke": "#7dd3fc"}, at=d * 0.38, dur=0.7)

    # Cooling altitude band & dust specks + condensing droplets
    s.add('<rect x="150" y="540" width="780" height="270" rx="36" fill="rgba(56,189,248,0.10)" stroke="rgba(125,211,252,0.28)" stroke-width="3"/>')
    s.text("cool", 540, 595, "COOLS + CONDENSES", 36, BLUE, 800)

    dust_pts = [(300, 710), (540, 685), (780, 715), (420, 745), (660, 745)]
    for i, (dx, dy) in enumerate(dust_pts):
        s.add(f'<circle id="{s.id(f"dust{i}")}" cx="{dx}" cy="{dy}" r="7" fill="#d97706"/>')
        s.add(f'<g id="{s.id(f"drop{i}")}">{_droplet_svg(dx, dy, 34)}</g>')
        s.enter(f"dust{i}", {"scale": 0.1, "svgOrigin": f"{dx} {dy}"}, at=d * 0.36 + i * 0.08, dur=0.35)
        s.enter(f"drop{i}", {"scale": 0.08, "svgOrigin": f"{dx} {dy}"}, at=d * 0.54 + i * 0.12, dur=0.55, ease="back.out(2)")
        s.loop(f"drop{i}", {"y": -10}, cycle=1.1 + i * 0.1, at=d * 0.72)

    s.counter("um", 540, 485, 20, at=d * 0.58, dur=max(1.0, d * 0.22), suffix=" µm DROPLETS", size=54, color=BLUE)
    s.enter("warm", {"opacity": 0}, at=0.1, dur=0.4)
    s.enter("cool", {"opacity": 0}, at=d * 0.32, dur=0.5)
    return s.build()


def scene_5(p, d, a, sc):
    """23-29s THE_BIG_REVEAL
    VO: Here's the secret: those droplets are so tiny that rising warm air easily pushes them up.
    Direction: Magnified `20 µm` water droplets buoyed upward by glowing orange-yellow warm updraft arrows.
    """
    s = Scene(p, d, a)
    s.text("badge", 540, 495, "20 µm DROPLETS", 52, BLUE, 900)
    s.enter("badge", {"y": -20}, at=0.15, dur=0.45)

    # Three glowing updraft arrows rising from below
    arrow_xs = [280, 540, 800]
    for i, ax in enumerate(arrow_xs):
        s.arrow(f"up{i}", ax, 1280, ax, 930, color=ORANGE, width=14)
        s.enter(f"up{i}", {"y": 120}, at=0.15 + i * 0.12, dur=0.5)
        s.loop(f"up{i}", {"y": -75}, cycle=0.85, at=0.7 + i * 0.12)

    # Five magnified droplets buoyed upward
    drops = [(250, 730, 48), (410, 620, 54), (540, 750, 58), (690, 630, 50), (830, 740, 46)]
    for i, (dx, dy, r) in enumerate(drops):
        s.add(f'<g id="{s.id(f"d{i}")}" {s.glow}>{_droplet_svg(dx, dy, r)}</g>')
        s.enter(f"d{i}", {"scale": 0.2, "y": 90, "svgOrigin": f"{dx} {dy}"}, at=0.25 + i * 0.1, dur=0.55, ease="back.out(2)")
        s.loop(f"d{i}", {"y": -38}, cycle=0.9 + (i % 3) * 0.15, at=0.85 + i * 0.08)

    s.text("push", 540, 1410, "WARM UPDRAFT", 40, YEL, 800)
    s.enter("push", {"y": 30}, at=0.4, dur=0.5)
    return s.build()


def scene_6(p, d, a, sc):
    """29-34s REAL_WORLD_APPLICATION
    VO: Only when millions of droplets collide and grow heavy enough do they finally fall as rain.
    Direction: Tiny droplets colliding and merging into heavy `2 mm` raindrops that break through the updraft and fall.
    """
    s = Scene(p, d, a)
    s.text("mm", 540, 500, "2 mm RAINDROPS", 54, BLUE, 900)
    s.enter("mm", {"scale": 0.6, "svgOrigin": "540 500"}, at=d * 0.42, dur=0.45, ease="back.out(2)")

    # Weakened updraft arrows at bottom
    for i, ax in enumerate([320, 540, 760]):
        s.arrow(f"wup{i}", ax, 1340, ax, 1140, color=ORANGE, width=10)
        s.to(f"wup{i}", {"opacity": 0.2, "y": 40}, at=d * 0.45, dur=0.6)

    # Small droplets colliding inward toward 3 merge centers
    merges = [
        (320, 730, (210, 660), (410, 680)),
        (540, 690, (460, 600), (630, 610)),
        (760, 740, (670, 660), (860, 680)),
    ]
    for i, (mx, my, p1, p2) in enumerate(merges):
        s.add(f'<g id="{s.id(f"sm{i}a")}">{_droplet_svg(p1[0], p1[1], 24)}</g>')
        s.add(f'<g id="{s.id(f"sm{i}b")}">{_droplet_svg(p2[0], p2[1], 24)}</g>')
        s.to(f"sm{i}a", {"x": mx - p1[0], "y": my - p1[1], "opacity": 0}, at=0.2, dur=d * 0.32, ease="power2.in")
        s.to(f"sm{i}b", {"x": mx - p2[0], "y": my - p2[1], "opacity": 0}, at=0.2, dur=d * 0.32, ease="power2.in")

        # Heavy teardrop raindrop that breaks through and falls
        s.add(
            f'<g id="{s.id(f"rain{i}")}" {s.glow}>'
            f'<path d="M{mx} {my - 48} C{mx + 34} {my - 4} {mx + 38} {my + 36} {mx} {my + 44} '
            f'C{mx - 38} {my + 36} {mx - 34} {my - 4} {mx} {my - 48} Z" fill="{HEX_DEEP}" stroke="#bae6fd" stroke-width="5"/>'
            '</g>'
        )
        s.set(f"rain{i}", {"opacity": 0, "scale": 0.3, "svgOrigin": f"{mx} {my}"}, 0)
        s.to(f"rain{i}", {"opacity": 1, "scale": 1.1, "svgOrigin": f"{mx} {my}"}, at=d * 0.42 + i * 0.06, dur=0.3, ease="back.out(2)")
        s.to(f"rain{i}", {"y": 640}, at=d * 0.56 + i * 0.08, dur=max(0.8, d * 0.35), ease="power2.in")
    return s.build()


def scene_7(p, d, a, sc):
    """34-38s STRONG_CLOSING
    VO: A cloud isn't gas—it's a floating ocean, held up by rising air.
    Direction: Next-episode card.
    """
    s = Scene(p, d, a)
    # Floating cloud + stylized ocean wave beneath + rising air ribbons
    s.add(f'<g id="{s.id("fcloud")}" {s.glow}>{_cloud_svg(540, 680, 1.25)}</g>')
    s.add(
        f'<path id="{s.id("wave")}" d="M220 790 Q380 755 540 790 T860 790" '
        'fill="none" stroke="#38bdf8" stroke-width="10" stroke-linecap="round"/>'
    )
    s.arrow("air1", 340, 1020, 340, 845, color=YEL, width=10)
    s.arrow("air2", 740, 1020, 740, 845, color=YEL, width=10)

    # Next-episode card
    s.add('<rect x="190" y="1100" width="700" height="210" rx="30" fill="rgba(255,255,255,0.08)" stroke="rgba(255,255,255,0.28)" stroke-width="4"/>')
    s.text("next", 540, 1170, "NEXT EPISODE", 34, YEL, 800)
    s.text("ntitle", 540, 1245, "RAINDROP SHAPE", 46, WHITE, 900)

    s.enter("fcloud", {"scale": 0.6, "svgOrigin": "540 680"}, at=0.1, dur=0.6, ease="back.out(1.7)")
    s.draw("wave", 720, at=0.3, dur=0.7)
    s.enter("air1", {"y": 60}, at=0.25, dur=0.5)
    s.enter("air2", {"y": 60}, at=0.35, dur=0.5)
    s.loop("fcloud", {"y": -18}, cycle=1.2, at=0.7)
    s.loop("air1", {"y": -25}, cycle=0.9, at=0.8)
    s.loop("air2", {"y": -25}, cycle=0.9, at=0.9)
    s.enter("next", {"y": 20}, at=0.5, dur=0.4)
    s.enter("ntitle", {"y": 20}, at=0.6, dur=0.45)
    return s.build()
