"""Bespoke animations for clip-custom-smx8l2js4: Why the Sky Is Blue

One function per scene, written from that scene's visual direction. Kit and rules: engine/visuals/kit.py
"""
from engine.visuals.kit import BLUE, GREEN, ORANGE, RED, WHITE, YEL, Scene, math  # noqa: F401

HEX_SKY = "#0284c7"
HEX_SKY_LIGHT = "#38bdf8"
HEX_DEEP = "#0f172a"
HEX_SUN = "#fde047"
HEX_RED = "#ef4444"
HEX_ORANGE = "#f97316"
HEX_GREEN = "#22c55e"


def _sine_path(x0: float, y0: float, length: float, amp: float, cycles: float, steps: int = 80) -> str:
    pts = []
    for i in range(steps + 1):
        t = i / steps
        x = x0 + t * length
        y = y0 + math.sin(t * cycles * 2 * math.pi) * amp
        pts.append(f"{'M' if i == 0 else 'L'}{x:.1f} {y:.1f}")
    return " ".join(pts)


def scene_1(p, d, a, sc):
    """0-4s HOOK
    VO: Sunlight is white, not blue—yet you see a 100% blue sky.
    Direction: A bright white sunbeam enters Earth's atmosphere and splits into a `100%` deep blue sky dome.
    """
    s = Scene(p, d, a)
    s.define(
        f'<radialGradient id="{s.id("domeg")}" cx="50%" cy="85%" r="75%">'
        f'<stop offset="0%" stop-color="#38bdf8" stop-opacity="0.95"/>'
        f'<stop offset="65%" stop-color="#0284c7" stop-opacity="0.85"/>'
        f'<stop offset="100%" stop-color="#0c4a6e" stop-opacity="0.2"/></radialGradient>'
        f'<linearGradient id="{s.id("earthg")}" x1="0%" y1="0%" x2="0%" y2="100%">'
        f'<stop offset="0%" stop-color="#1e3a8a"/><stop offset="100%" stop-color="#0f172a"/></linearGradient>'
    )
    # Sky dome & Earth horizon
    s.add(
        f'<path id="{s.id("dome")}" d="M 90 1260 A 450 620 0 0 1 990 1260 Z" fill="url(#{s.id("domeg")})" {s.glow}/>'
        f'<path d="M 0 1290 Q 540 1190 1080 1290 L 1080 1460 L 0 1460 Z" fill="url(#{s.id("earthg")})" stroke="rgba(148,163,184,0.4)" stroke-width="4"/>'
    )
    # White sun & incoming white beam
    s.add(
        f'<circle id="{s.id("sun")}" cx="190" cy="520" r="76" fill="#ffffff" {s.glow}/>'
        f'<line id="{s.id("beam")}" x1="235" y1="565" x2="540" y2="920" stroke="#ffffff" stroke-width="26" '
        f'stroke-linecap="round" stroke-dasharray="480" stroke-dashoffset="480" {s.glow}/>'
    )
    # Scattered blue rays inside the dome
    rays = [(540, 920, 260, 1080), (540, 920, 380, 740), (540, 920, 710, 730), (540, 920, 840, 1070), (540, 920, 540, 640)]
    for i, (x1, y1, x2, y2) in enumerate(rays):
        length = math.hypot(x2 - x1, y2 - y1)
        s.add(
            f'<line id="{s.id(f"ray{i}")}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{HEX_SKY_LIGHT}" '
            f'stroke-width="10" stroke-linecap="round" stroke-dasharray="{length:.0f}" stroke-dashoffset="{length:.0f}"/>'
        )
    s.counter("pct", 540, 1070, 100, at=0.45, dur=d * 0.5, suffix="%", size=112, color=WHITE)
    s.text("lbl", 540, 1150, "BLUE SKY", 44, WHITE, 800)

    s.enter("sun", {"scale": 0.4, "svgOrigin": "190 520"}, at=0.0, dur=0.4)
    s.draw("beam", 480, at=0.15, dur=0.45)
    s.from_to("dome", {"opacity": 0.08, "scale": 0.7, "transformOrigin": "50% 100%"}, {"opacity": 1, "scale": 1}, at=0.4, dur=0.7)
    s.enter("lbl", {"y": 30}, at=0.6, dur=0.4)
    for i, (x1, y1, x2, y2) in enumerate(rays):
        length = math.hypot(x2 - x1, y2 - y1)
        s.draw(f"ray{i}", length, at=0.55 + i * 0.08, dur=0.45)
        s.loop(f"ray{i}", {"opacity": 0.35}, cycle=0.6, at=1.1 + i * 0.05)
    s.loop("sun", {"scale": 1.08, "svgOrigin": "190 520"}, cycle=0.9, at=0.5)
    return s.build()


def scene_2(p, d, a, sc):
    """4-9s RELATABLE_CONNECTION
    VO: Step outside at noon and the entire dome above you glows deep blue.
    Direction: A viewer stands on a green hill at noon under a glowing blue sky dome as the sun shines overhead.
    """
    s = Scene(p, d, a)
    s.define(
        f'<linearGradient id="{s.id("noon")}" x1="0%" y1="0%" x2="0%" y2="100%">'
        f'<stop offset="0%" stop-color="#1d4ed8"/><stop offset="60%" stop-color="#0ea5e9"/><stop offset="100%" stop-color="#38bdf8" stop-opacity="0.3"/></linearGradient>'
    )
    # Sky dome
    s.add(f'<path id="{s.id("sky")}" d="M 80 1280 A 460 680 0 0 1 1000 1280 Z" fill="url(#{s.id("noon")})" {s.glow}/>')
    # Concentric sky glow arcs
    for i, r in enumerate((380, 300, 220)):
        s.add(f'<path id="{s.id(f"arc{i}")}" d="M {540 - r} 1250 A {r} {r * 1.15:.0f} 0 0 1 {540 + r} 1250" fill="none" stroke="rgba(255,255,255,0.18)" stroke-width="5"/>')
    # Overhead noon sun
    s.add(f'<circle id="{s.id("sun")}" cx="540" cy="520" r="68" fill="{HEX_SUN}" {s.glow}/>')
    for k in range(8):
        ang = k * math.pi / 4
        x1, y1 = 540 + 88 * math.cos(ang), 520 + 88 * math.sin(ang)
        x2, y2 = 540 + 122 * math.cos(ang), 520 + 122 * math.sin(ang)
        s.add(f'<line id="{s.id(f"sr{k}")}" x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{HEX_SUN}" stroke-width="8" stroke-linecap="round"/>')
    # Green hill & viewer
    s.add(f'<path id="{s.id("hill")}" d="M 0 1320 Q 540 1160 1080 1320 L 1080 1460 L 0 1460 Z" fill="#16a34a"/>')
    s.icon("person", "viewer", 540, 1140, 140, WHITE)
    s.text("noon", 540, 740, "NOON", 54, WHITE, 900)

    s.enter("sky", {"scale": 0.75, "transformOrigin": "50% 100%"}, at=0.0, dur=0.7)
    s.enter("hill", {"y": 100}, at=0.1, dur=0.5)
    s.enter("viewer", {"scale": 0.4, "svgOrigin": "540 1140"}, at=0.35, dur=0.5, ease="back.out(2)")
    s.enter("sun", {"y": -60}, at=0.2, dur=0.6)
    s.enter("noon", {"opacity": 0}, at=0.55, dur=0.4)
    for k in range(8):
        s.enter(f"sr{k}", {"opacity": 0}, at=0.35 + k * 0.04, dur=0.3)
        s.loop(f"sr{k}", {"opacity": 0.35}, cycle=0.7, at=0.8 + k * 0.05)
    for i in range(3):
        s.enter(f"arc{i}", {"opacity": 0}, at=0.5 + i * 0.12, dur=0.5)
        s.loop(f"arc{i}", {"opacity": 0.45}, cycle=1.1, at=1.1 + i * 0.15)
    s.loop("sun", {"scale": 1.07, "svgOrigin": "540 520"}, cycle=1.0, at=0.9)
    return s.build()


def scene_3(p, d, a, sc):
    """9-14s CURIOSITY_BUILD_UP
    VO: If sunlight carries every rainbow color, why doesn't the sky look white?
    Direction: A white sunbeam passes through a prism into a rainbow spectrum beside a glowing question mark over a white-vs-blue sky.
    """
    s = Scene(p, d, a)
    # White beam into prism
    s.add(
        f'<line id="{s.id("in")}" x1="100" y1="840" x2="365" y2="790" stroke="#ffffff" stroke-width="20" '
        f'stroke-linecap="round" stroke-dasharray="280" stroke-dashoffset="280" {s.glow}/>'
    )
    # Glass prism
    s.add(
        f'<polygon id="{s.id("prism")}" points="460,600 310,910 610,910" fill="rgba(186,230,253,0.16)" '
        f'stroke="rgba(255,255,255,0.88)" stroke-width="8" stroke-linejoin="round"/>'
    )
    # Rainbow bands fanning out
    colors = ["#ef4444", "#f97316", "#eab308", "#22c55e", "#38bdf8", "#8b5cf6"]
    for i, col in enumerate(colors):
        y2 = 660 + i * 58
        x2 = 950
        x1, y1 = 535, 765 + i * 10
        length = math.hypot(x2 - x1, y2 - y1)
        s.add(
            f'<line id="{s.id(f"rb{i}")}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" '
            f'stroke-width="18" stroke-linecap="round" stroke-dasharray="{length:.0f}" stroke-dashoffset="{length:.0f}"/>'
        )
    # White vs Blue sky boxes + big question mark
    s.add(f'<rect id="{s.id("wbox")}" x="160" y="1070" width="250" height="190" rx="28" fill="rgba(255,255,255,0.88)"/>')
    s.text("wlbl", 285, 1180, "WHITE?", 46, (15, 23, 42), 900)
    s.add(f'<rect id="{s.id("bbox")}" x="670" y="1070" width="250" height="190" rx="28" fill="{HEX_SKY}" {s.glow}/>')
    s.text("blbl", 795, 1180, "BLUE!", 46, WHITE, 900)
    s.text("qm", 540, 1200, "?", 150, YEL, 900)

    s.enter("prism", {"scale": 0.5, "svgOrigin": "460 780"}, at=0.1, dur=0.5)
    s.draw("in", 280, at=0.35, dur=0.45)
    for i, col in enumerate(colors):
        x1, y1 = 535, 765 + i * 10
        x2, y2 = 950, 660 + i * 58
        s.draw(f"rb{i}", math.hypot(x2 - x1, y2 - y1), at=0.75 + i * 0.06, dur=0.55)
    s.enter("wbox", {"x": -60}, at=1.1, dur=0.4)
    s.enter("wlbl", {"opacity": 0}, at=1.25, dur=0.3)
    s.enter("bbox", {"x": 60}, at=1.2, dur=0.4)
    s.enter("blbl", {"opacity": 0}, at=1.35, dur=0.3)
    s.enter("qm", {"scale": 0.2, "svgOrigin": "540 1160"}, at=1.5, dur=0.5, ease="back.out(2.5)")
    s.loop("qm", {"y": -16}, cycle=0.75, at=2.1)
    return s.build()


def scene_4(p, d, a, sc):
    """14-23s CORE_EXPLANATION
    VO: White sunlight mixes short 450-nanometer blue waves with long 700-nanometer red waves. Tiny nitrogen and oxygen molecules in our air scatter short blue waves.
    Direction: Short `450 nm` blue waves bounce off tiny nitrogen and oxygen molecules in every direction while long `700 nm` red waves pass straight through.
    """
    s = Scene(p, d, a)
    # Lane divider
    s.add('<line x1="100" y1="950" x2="980" y2="950" stroke="rgba(255,255,255,0.16)" stroke-width="4" stroke-dasharray="14 12"/>')

    # Top lane: 450 nm short blue wave hitting air molecules and scattering
    blue_in = _sine_path(100, 720, 410, 34, 6.0)
    s.add(f'<path id="{s.id("bw")}" d="{blue_in}" fill="none" stroke="{HEX_SKY_LIGHT}" stroke-width="11" stroke-linecap="round" stroke-dasharray="650" stroke-dashoffset="650" {s.glow}/>')
    s.text("blbl", 230, 560, "450 nm", 50, BLUE, 900)

    # Air molecules cluster in center
    mols = [(540, 700), (595, 745), (555, 780), (540, 1140), (600, 1190)]
    for i, (mx, my) in enumerate(mols):
        s.add(f'<circle id="{s.id(f"mol{i}")}" cx="{mx}" cy="{my}" r="18" fill="rgba(226,232,240,0.9)" stroke="#94a3b8" stroke-width="4"/>')
    s.text("air", 570, 620, "N2 / O2", 38, WHITE, 800)

    # Scattered blue wavelets radiating in all directions from (560, 730)
    scatter_targets = [(780, 510), (920, 620), (880, 860), (420, 500), (380, 870)]
    for i, (tx, ty) in enumerate(scatter_targets):
        length = math.hypot(tx - 560, ty - 730)
        s.add(
            f'<line id="{s.id(f"sc{i}")}" x1="560" y1="730" x2="{tx}" y2="{ty}" stroke="{HEX_SKY_LIGHT}" '
            f'stroke-width="9" stroke-linecap="round" stroke-dasharray="{length:.0f}" stroke-dashoffset="{length:.0f}" {s.glow}/>'
        )

    # Bottom lane: 700 nm long red wave passing straight through
    red_wave = _sine_path(100, 1170, 860, 42, 3.2)
    s.add(f'<path id="{s.id("rw")}" d="{red_wave}" fill="none" stroke="{HEX_RED}" stroke-width="12" stroke-linecap="round" stroke-dasharray="1050" stroke-dashoffset="1050"/>')
    s.text("rlbl", 230, 1040, "700 nm", 50, RED, 900)
    s.arrow("rarrow", 910, 1170, 990, 1170, RED, 9)

    # Timing across d
    s.enter("blbl", {"y": -20}, at=0.1, dur=0.4)
    s.enter("rlbl", {"y": -20}, at=0.25, dur=0.4)
    for i in range(len(mols)):
        s.enter(f"mol{i}", {"scale": 0.2, "svgOrigin": f"{mols[i][0]} {mols[i][1]}"}, at=0.2 + i * 0.08, dur=0.4)
        s.loop(f"mol{i}", {"y": 10 if i % 2 == 0 else -10, "x": 6 if i % 2 else -6}, cycle=0.45, at=0.8)
    s.enter("air", {"opacity": 0}, at=0.6, dur=0.4)
    s.draw("bw", 650, at=0.4, dur=d * 0.22)
    for i, (tx, ty) in enumerate(scatter_targets):
        s.draw(f"sc{i}", math.hypot(tx - 560, ty - 730), at=d * 0.3 + i * 0.18, dur=0.55)
        s.loop(f"sc{i}", {"opacity": 0.3}, cycle=0.55, at=d * 0.45 + i * 0.1)
    s.draw("rw", 1050, at=d * 0.35, dur=d * 0.45, ease="power1.inOut")
    s.enter("rarrow", {"x": -25}, at=d * 0.78, dur=0.35)
    return s.build()


def scene_5(p, d, a, sc):
    """23-29s THE_BIG_REVEAL
    VO: It turns out blue light scatters nearly six times more than red, filling the sky.
    Direction: Side-by-side scattering meter shows blue light scattering `6×` more than red light as blue rays flood the sky.
    """
    s = Scene(p, d, a)
    base_y = 1240
    # Baseline
    s.add(f'<line x1="160" y1="{base_y}" x2="920" y2="{base_y}" stroke="rgba(255,255,255,0.45)" stroke-width="6" stroke-linecap="round"/>')

    # Red bar: 1x (110 px tall)
    s.add(f'<rect id="{s.id("rbar")}" x="240" y="{base_y - 110}" width="180" height="110" rx="22" fill="{HEX_RED}"/>')
    s.text("rlbl", 330, base_y + 70, "RED", 46, RED, 800)
    s.text("r1x", 330, base_y - 145, "1×", 64, RED, 900)

    # Blue bar: 6x (660 px tall)
    s.add(f'<rect id="{s.id("bbar")}" x="660" y="{base_y - 660}" width="180" height="660" rx="24" fill="{HEX_SKY_LIGHT}" {s.glow}/>')
    s.text("blbl", 750, base_y + 70, "BLUE", 46, BLUE, 800)
    s.counter("b6x", 750, base_y - 700, 6, at=0.45, dur=d * 0.45, suffix="×", size=88, color=BLUE, start=1)

    # Blue burst particles flooding the upper sky
    bursts = [(750, 560, 560, 440), (750, 560, 660, 420), (750, 560, 880, 430), (750, 560, 960, 520), (750, 560, 420, 490)]
    for i, (x1, y1, x2, y2) in enumerate(bursts):
        s.add(f'<circle id="{s.id(f"pt{i}")}" cx="{x1}" cy="{y1}" r="14" fill="{HEX_SKY_LIGHT}" {s.glow}/>')
        s.set(f"pt{i}", {"opacity": 0}, 0)

    s.enter("rbar", {"scaleY": 0, "transformOrigin": "50% 100%"}, at=0.15, dur=0.5)
    s.enter("rlbl", {"opacity": 0}, at=0.2, dur=0.3)
    s.enter("r1x", {"scale": 0.4, "svgOrigin": f"330 {base_y - 145}"}, at=0.45, dur=0.35)
    s.enter("bbar", {"scaleY": 0.15, "transformOrigin": "50% 100%"}, at=0.4, dur=d * 0.45, ease="power3.out")
    s.enter("blbl", {"opacity": 0}, at=0.4, dur=0.3)
    for i, (x1, y1, x2, y2) in enumerate(bursts):
        dx, dy = x2 - x1, y2 - y1
        t0 = d * 0.48 + i * 0.08
        s.from_to(f"pt{i}", {"x": 0, "y": 0, "opacity": 0}, {"x": dx, "y": dy, "opacity": 1}, at=t0, dur=0.55, ease="power2.out")
        s.loop(f"pt{i}", {"scale": 1.35, "opacity": 0.4, "svgOrigin": f"{x1} {y1}"}, cycle=0.65, at=t0 + 0.55)
    return s.build()


def scene_6(p, d, a, sc):
    """29-34s REAL_WORLD_APPLICATION
    VO: At sunset, light crosses much more air—scattering blue away and leaving glowing red.
    Direction: The sun drops to the horizon so sunlight travels through a much thicker air path, scattering blue sideways while red rays reach the viewer.
    """
    s = Scene(p, d, a)
    s.define(
        f'<linearGradient id="{s.id("sunset")}" x1="0%" y1="0%" x2="100%" y2="0%">'
        f'<stop offset="0%" stop-color="#ef4444" stop-opacity="0.75"/><stop offset="100%" stop-color="#f97316" stop-opacity="0.15"/></linearGradient>'
    )
    # Atmospheric layer band
    s.add(f'<path id="{s.id("atm")}" d="M 60 1180 Q 540 940 1020 1180 L 1020 1280 Q 540 1040 60 1280 Z" fill="rgba(56,189,248,0.22)" stroke="rgba(56,189,248,0.45)" stroke-width="4"/>')
    # Earth surface
    s.add(f'<path d="M 0 1270 Q 540 1140 1080 1270 L 1080 1460 L 0 1460 Z" fill="#1e293b"/>')
    # Sunset glow near horizon
    s.add(f'<ellipse id="{s.id("glow")}" cx="220" cy="1120" rx="220" ry="130" fill="url(#{s.id("sunset")})" {s.glow}/>')
    # Sun that drops from high sky to horizon
    s.add(f'<circle id="{s.id("sun")}" cx="320" cy="560" r="68" fill="{HEX_SUN}" {s.glow}/>')
    # Viewer at right
    s.icon("person", "viewer", 890, 1140, 130, WHITE)
    # Long red sunset beam along horizon
    s.add(f'<line id="{s.id("rbeam")}" x1="210" y1="1080" x2="835" y2="1120" stroke="{HEX_RED}" stroke-width="14" stroke-linecap="round" stroke-dasharray="640" stroke-dashoffset="640" {s.glow}/>')
    # Blue rays scattering upward/away mid-path
    s.add(f'<line id="{s.id("b1")}" x1="410" y1="1095" x2="360" y2="870" stroke="{HEX_SKY_LIGHT}" stroke-width="8" stroke-linecap="round" stroke-dasharray="240" stroke-dashoffset="240"/>')
    s.add(f'<line id="{s.id("b2")}" x1="580" y1="1105" x2="560" y2="850" stroke="{HEX_SKY_LIGHT}" stroke-width="8" stroke-linecap="round" stroke-dasharray="260" stroke-dashoffset="260"/>')
    s.text("lbl", 540, 740, "LONGER AIR PATH", 44, ORANGE, 800)

    s.enter("viewer", {"opacity": 0}, at=0.1, dur=0.4)
    s.to("sun", {"x": -160, "y": 510, "fill": HEX_RED}, at=0.2, dur=d * 0.42, ease="power2.inOut")
    s.from_to("glow", {"opacity": 0}, {"opacity": 1}, at=d * 0.35, dur=0.6)
    s.draw("rbeam", 640, at=d * 0.38, dur=d * 0.35)
    s.draw("b1", 240, at=d * 0.44, dur=0.4)
    s.draw("b2", 260, at=d * 0.54, dur=0.4)
    s.enter("lbl", {"y": 20}, at=d * 0.5, dur=0.4)
    s.loop("glow", {"opacity": 0.55}, cycle=0.75, at=d * 0.6)
    return s.build()


def scene_7(p, d, a, sc):
    """34-38s STRONG_CLOSING
    VO: Our blue sky is scattered white sunlight. Next: why clouds stay white.
    Direction: Blue sky fades into a warm red sunset and a drifting white cloud, transitioning to a next-episode card.
    """
    s = Scene(p, d, a)
    s.define(
        f'<linearGradient id="{s.id("bg")}" x1="0%" y1="0%" x2="0%" y2="100%">'
        f'<stop offset="0%" stop-color="#0284c7"/><stop offset="65%" stop-color="#f97316" stop-opacity="0.7"/><stop offset="100%" stop-color="#ef4444" stop-opacity="0.4"/></linearGradient>'
    )
    s.add(f'<rect id="{s.id("sky")}" x="90" y="450" width="900" height="540" rx="44" fill="url(#{s.id("bg")})"/>')
    # Fluffy white cloud
    s.add(
        f'<g id="{s.id("cloud")}">'
        f'<circle cx="450" cy="730" r="70" fill="#ffffff"/>'
        f'<circle cx="540" cy="690" r="90" fill="#ffffff"/>'
        f'<circle cx="640" cy="730" r="68" fill="#ffffff"/>'
        f'<rect x="440" y="730" width="210" height="70" rx="35" fill="#ffffff"/>'
        f'</g>'
    )
    # Next-episode card
    s.add(
        f'<rect id="{s.id("card")}" x="150" y="1060" width="780" height="220" rx="32" '
        f'fill="rgba(15,23,42,0.85)" stroke="rgba(255,255,255,0.28)" stroke-width="4"/>'
    )
    s.text("next", 540, 1135, "NEXT EPISODE", 34, BLUE, 800)
    s.text("title", 540, 1215, "CLOUDS STAY WHITE", 42, WHITE, 900)

    s.enter("sky", {"opacity": 0}, at=0.0, dur=0.5)
    s.enter("cloud", {"x": -120, "opacity": 0}, at=0.2, dur=0.7)
    s.loop("cloud", {"x": 50}, cycle=1.6, at=0.9)
    s.enter("card", {"y": 50}, at=0.55, dur=0.5)
    s.enter("next", {"opacity": 0}, at=0.75, dur=0.35)
    s.enter("title", {"opacity": 0}, at=0.9, dur=0.4)
    return s.build()
