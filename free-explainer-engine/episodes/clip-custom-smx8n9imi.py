"""Bespoke animations for clip-custom-smx8n9imi: How Opel Went From Sewing Machines to Cars

One function per scene, written from that scene's visual direction. Kit and rules: engine/visuals/kit.py
"""
from engine.visuals.kit import BLUE, GREEN, ORANGE, RED, WHITE, YEL, Scene, math  # noqa: F401

HEX_YEL = "#facc15"
HEX_BLUE = "#38bdf8"
HEX_GREEN = "#34d399"
HEX_ORANGE = "#fb923c"


def _pos_group(s: Scene, key: str, inner: str, cx: float, cy: float, scale: float = 1.0) -> str:
    """Position via outer <g> so GSAP x/y/scale animations on inner id stay centered at (cx, cy)."""
    return (
        f'<g transform="translate({cx:.1f},{cy:.1f}) scale({scale:.2f})">'
        f'<g id="{s.id(key)}">{inner}</g>'
        f'</g>'
    )


def _blitz_svg(cx: float, cy: float, r: float, color: str = HEX_YEL, stroke_w: float = 14) -> str:
    """Opel Blitz emblem: ring crossed by a horizontal lightning bolt."""
    bolt = (
        f"M{cx - r * 1.25:.1f} {cy + r * 0.08:.1f} "
        f"L{cx + r * 0.15:.1f} {cy - r * 0.34:.1f} "
        f"L{cx - r * 0.02:.1f} {cy - r * 0.04:.1f} "
        f"L{cx + r * 1.25:.1f} {cy - r * 0.08:.1f} "
        f"L{cx - r * 0.15:.1f} {cy + r * 0.34:.1f} "
        f"L{cx + r * 0.02:.1f} {cy + r * 0.04:.1f} Z"
    )
    return (
        f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="none" stroke="{color}" stroke-width="{stroke_w:.1f}"/>'
        f'<path d="{bolt}" fill="{color}"/>'
    )


def _sewing_machine_svg(s: Scene, prefix: str, cx: float, cy: float, scale: float = 1.0) -> str:
    """Vintage sewing machine centered near (cx, cy) with animated needle + handwheel."""
    body = (
        f'<rect x="-190" y="70" width="380" height="44" rx="14" fill="rgba(255,255,255,0.16)" stroke="#e2e8f0" stroke-width="8"/>'
        f'<path d="M110 70 L110 -80 Q110 -150 30 -150 L-120 -150 Q-160 -150 -160 -105 L-160 -45 L-100 -45 L-100 -88 L40 -88 L40 70 Z" '
        f'fill="rgba(56,189,248,0.18)" stroke="#f8fafc" stroke-width="8" stroke-linejoin="round"/>'
        f'<circle cx="132" cy="-75" r="44" fill="none" stroke="{HEX_YEL}" stroke-width="10"/>'
        f'<line id="{s.id(prefix + "-spoke")}" x1="132" y1="-115" x2="132" y2="-35" stroke="{HEX_YEL}" stroke-width="8" stroke-linecap="round"/>'
        f'<g id="{s.id(prefix + "-needle")}">'
        f'<rect x="-136" y="-45" width="12" height="62" rx="4" fill="#e2e8f0"/>'
        f'<line x1="-130" y1="17" x2="-130" y2="62" stroke="{HEX_YEL}" stroke-width="6" stroke-linecap="round"/>'
        f'</g>'
        f'<rect x="-152" y="-178" width="44" height="28" rx="6" fill="{HEX_ORANGE}"/>'
    )
    return _pos_group(s, prefix, body, cx, cy, scale)


def _car_silhouette_svg(s: Scene, key: str, cx: float, cy: float, scale: float = 1.0, accent: str = HEX_BLUE) -> str:
    """Sleek modern car profile centered at (cx, cy)."""
    body = (
        f'<path d="M-210 35 L-195 -10 Q-180 -35 -120 -42 L-55 -92 Q-20 -112 55 -112 L120 -72 L195 -45 '
        f'Q220 -35 220 10 L220 35 Z" fill="rgba(56,189,248,0.18)" stroke="#f8fafc" stroke-width="8" stroke-linejoin="round"/>'
        f'<path d="M-92 -42 L-45 -82 L50 -82 L95 -42 Z" fill="rgba(255,255,255,0.14)" stroke="{accent}" stroke-width="5"/>'
        f'<circle cx="-122" cy="40" r="38" fill="#0f172a" stroke="#f8fafc" stroke-width="9"/>'
        f'<circle cx="-122" cy="40" r="14" fill="{HEX_YEL}"/>'
        f'<circle cx="122" cy="40" r="38" fill="#0f172a" stroke="#f8fafc" stroke-width="9"/>'
        f'<circle cx="122" cy="40" r="14" fill="{HEX_YEL}"/>'
    )
    return _pos_group(s, key, body, cx, cy, scale)


def scene_1(p, d, a, sc):
    """0-4s HOOK
    VO: Opel didn't start with cars—in 1862, it built sewing machines.
    Direction: A sleek car silhouette morphs backward into a vintage `1862` sewing machine with a rhythmic stitching needle.
    """
    s = Scene(p, d, a)
    s.add(_car_silhouette_svg(s, "car", 540, 860, 1.15, HEX_BLUE))
    s.add(f'<line id="{s.id("slash")}" x1="270" y1="1010" x2="810" y2="710" stroke="#ef4444" stroke-width="14" '
          f'stroke-linecap="round" stroke-dasharray="620" stroke-dashoffset="620"/>')
    s.add(_sewing_machine_svg(s, "sew", 540, 900, 1.25))
    s.set("sew", {"opacity": 0, "scale": 0.65, "svgOrigin": "0 0"}, 0)

    s.add(f'<line id="{s.id("stitch")}" x1="240" y1="1120" x2="840" y2="1120" stroke="{HEX_YEL}" stroke-width="7" '
          f'stroke-dasharray="22 18" stroke-dashoffset="600"/>')
    s.counter("yr", 540, 560, 1862, at=d * 0.42, dur=max(0.9, d * 0.35), size=110, color=YEL, start=2026)

    s.enter("car", {"x": -90}, at=0.05, dur=0.45)
    s.draw("slash", 620, at=0.55, dur=0.35)
    s.to("car", {"opacity": 0, "scale": 0.5, "svgOrigin": "0 0"}, at=d * 0.38, dur=0.35)
    s.to("slash", {"opacity": 0}, at=d * 0.38, dur=0.25)
    s.to("sew", {"opacity": 1, "scale": 1.0, "svgOrigin": "0 0"}, at=d * 0.44, dur=0.5, ease="back.out(1.7)")
    s.draw("stitch", 600, at=d * 0.55, dur=d * 0.4)
    s.loop("sew-needle", {"y": 24}, cycle=0.22, at=d * 0.5)
    s.loop("sew-spoke", {"rotation": 180, "svgOrigin": "132 -75"}, cycle=0.35, at=d * 0.5)
    return s.build()


def scene_2(p, d, a, sc):
    """4-9s RELATABLE_CONNECTION
    VO: You've probably seen that lightning-bolt badge on city streets and highways.
    Direction: The circular Opel lightning-bolt Blitz badge gleams in the center as a car cruises past glowing city street markers.
    """
    s = Scene(p, d, a)
    s.add('<rect x="80" y="1140" width="920" height="190" rx="22" fill="rgba(255,255,255,0.06)" stroke="rgba(255,255,255,0.22)" stroke-width="4"/>')
    for i, x in enumerate((150, 350, 550, 750)):
        s.add(f'<rect id="{s.id(f"dash{i}")}" x="{x}" y="1230" width="110" height="14" rx="7" fill="{HEX_YEL}" opacity="0.8"/>')
        s.loop(f"dash{i}", {"x": -90}, cycle=0.65, at=0.1, ease="none")

    for i, x in enumerate((220, 540, 860)):
        s.add(f'<g id="{s.id(f"post{i}")}">'
              f'<rect x="{x - 5}" y="970" width="10" height="170" fill="rgba(255,255,255,0.35)"/>'
              f'<circle cx="{x}" cy="962" r="16" fill="{HEX_BLUE}" {s.glow}/>'
              f'</g>')
        s.loop(f"post{i}", {"x": -110}, cycle=1.1, at=0.15, ease="none")

    s.add(_car_silhouette_svg(s, "cruiser", 540, 1145, 0.85, HEX_YEL))
    s.enter("cruiser", {"x": -160}, at=0.2, dur=0.7)
    s.loop("cruiser", {"y": -6}, cycle=0.35, at=0.9)

    s.add(_pos_group(s, "blitz", _blitz_svg(0, 0, 145, HEX_YEL, 16), 540, 680))
    s.text("lbl", 540, 895, "OPEL BLITZ", 44, WHITE, 800)
    s.enter("blitz", {"scale": 0.4, "svgOrigin": "0 0"}, at=0.1, dur=0.6, ease="back.out(2)")
    s.enter("lbl", {"y": 24}, at=0.45, dur=0.45)
    s.loop("blitz", {"scale": 1.07, "svgOrigin": "0 0"}, cycle=0.9, at=0.8)
    return s.build()


def scene_3(p, d, a, sc):
    """9-14s CURIOSITY_BUILD_UP
    VO: How did a German sewing-machine workshop become a global car brand?
    Direction: A sewing needle and thread spool face a car steering wheel across a timeline with a glowing question mark pulsing between them.
    """
    s = Scene(p, d, a)
    s.add(_pos_group(s, "spool", (
        '<rect x="-70" y="-85" width="140" height="24" rx="8" fill="#e2e8f0"/>'
        '<rect x="-70" y="61" width="140" height="24" rx="8" fill="#e2e8f0"/>'
        f'<rect x="-52" y="-61" width="104" height="122" fill="{HEX_ORANGE}"/>'
        '<line x1="-52" y1="-25" x2="52" y2="-25" stroke="rgba(255,255,255,0.45)" stroke-width="5"/>'
        '<line x1="-52" y1="15" x2="52" y2="15" stroke="rgba(255,255,255,0.45)" stroke-width="5"/>'
        f'<line x1="88" y1="-80" x2="88" y2="85" stroke="#f8fafc" stroke-width="8" stroke-linecap="round"/>'
        f'<circle cx="88" cy="-65" r="8" fill="#0f172a" stroke="#f8fafc" stroke-width="4"/>'
    ), 240, 820))
    s.text("ltxt", 240, 985, "1862 WORKSHOP", 34, ORANGE, 800)

    s.add(_pos_group(s, "wheel", (
        '<circle cx="0" cy="0" r="105" fill="none" stroke="#f8fafc" stroke-width="18"/>'
        f'<circle cx="0" cy="0" r="28" fill="{HEX_BLUE}"/>'
        '<line x1="-98" y1="0" x2="-28" y2="0" stroke="#f8fafc" stroke-width="14"/>'
        '<line x1="28" y1="0" x2="98" y2="0" stroke="#f8fafc" stroke-width="14"/>'
        '<line x1="0" y1="28" x2="0" y2="98" stroke="#f8fafc" stroke-width="14"/>'
    ), 840, 820))
    s.text("rtxt", 840, 985, "GLOBAL BRAND", 34, BLUE, 800)

    s.add(f'<line id="{s.id("bridge")}" x1="360" y1="820" x2="710" y2="820" stroke="{HEX_YEL}" stroke-width="6" '
          f'stroke-dasharray="14 12" stroke-dashoffset="360"/>')
    s.text("q", 540, 740, "?", 150, YEL, 900)

    s.enter("spool", {"x": -80}, at=0.1, dur=0.55)
    s.enter("ltxt", {"y": 20}, at=0.3, dur=0.4)
    s.enter("wheel", {"x": 80}, at=0.25, dur=0.55)
    s.enter("rtxt", {"y": 20}, at=0.45, dur=0.4)
    s.draw("bridge", 360, at=0.55, dur=0.7)
    s.enter("q", {"scale": 0.3, "svgOrigin": "540 700"}, at=0.75, dur=0.5, ease="back.out(2.5)")
    s.loop("q", {"scale": 1.18, "svgOrigin": "540 700"}, cycle=0.7, at=1.3)
    s.loop("wheel", {"rotation": 22, "svgOrigin": "0 0"}, cycle=1.2, at=0.9)
    return s.build()


def scene_4(p, d, a, sc):
    """14-23s CORE_EXPLANATION
    VO: Adam Opel founded the company in 1862 and added bicycles in 1886. After he passed, his family built Opel's first car in 1899.
    Direction: Three-stage evolution timeline: `1862` sewing machine rolls into an `1886` bicycle, then transforms into an `1899` early motorcar.
    """
    s = Scene(p, d, a)
    s.add(f'<line id="{s.id("spine")}" x1="230" y1="530" x2="230" y2="1270" stroke="rgba(255,255,255,0.35)" '
          f'stroke-width="8" stroke-dasharray="760" stroke-dashoffset="760"/>')

    # Stage 1: 1862 Sewing Machine
    s.add(f'<circle id="{s.id("dot1")}" cx="230" cy="570" r="24" fill="{HEX_ORANGE}"/>')
    s.text("y1", 340, 585, "1862", 56, ORANGE, 900)
    s.add(_sewing_machine_svg(s, "m1", 720, 585, 0.65))

    # Stage 2: 1886 Bicycle
    s.add(f'<circle id="{s.id("dot2")}" cx="230" cy="910" r="24" fill="{HEX_BLUE}"/>')
    s.text("y2", 340, 925, "1886", 56, BLUE, 900)
    s.add(_pos_group(s, "bike", (
        f'<circle cx="-75" cy="35" r="46" fill="none" stroke="{HEX_BLUE}" stroke-width="9"/>'
        f'<circle cx="75" cy="35" r="46" fill="none" stroke="{HEX_BLUE}" stroke-width="9"/>'
        '<path d="M-75 35 L-15 -30 L55 -30 L75 35 M-15 -30 L10 35 L-75 35 M55 -30 L65 -55 L85 -55" '
        'fill="none" stroke="#f8fafc" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'
    ), 720, 910))

    # Stage 3: 1899 First Motorcar
    s.add(f'<circle id="{s.id("dot3")}" cx="230" cy="1250" r="24" fill="{HEX_YEL}"/>')
    s.text("y3", 340, 1265, "1899", 56, YEL, 900)
    s.add(_pos_group(s, "motorcar", (
        '<rect x="-110" y="-20" width="210" height="52" rx="12" fill="rgba(250,204,21,0.2)" stroke="#f8fafc" stroke-width="8"/>'
        '<path d="M-70 -20 L-70 -75 L15 -75 L15 -20" fill="none" stroke="#f8fafc" stroke-width="8"/>'
        f'<circle cx="-72" cy="45" r="36" fill="#0f172a" stroke="{HEX_YEL}" stroke-width="9"/>'
        f'<circle cx="68" cy="45" r="36" fill="#0f172a" stroke="{HEX_YEL}" stroke-width="9"/>'
    ), 720, 1240))

    s.draw("spine", 760, at=0.1, dur=d * 0.75)
    for dot, yr, obj, t_frac in (
        ("dot1", "y1", "m1", 0.05),
        ("dot2", "y2", "bike", 0.34),
        ("dot3", "y3", "motorcar", 0.64),
    ):
        t = d * t_frac
        s.enter(dot, {"scale": 0.1, "svgOrigin": f"230 {570 if dot == 'dot1' else (910 if dot == 'dot2' else 1250)}"}, at=t, dur=0.35, ease="back.out(2)")
        s.enter(yr, {"x": -30}, at=t + 0.08, dur=0.4)
        s.enter(obj, {"x": 80}, at=t + 0.15, dur=0.55)

    s.loop("m1-needle", {"y": 20}, cycle=0.25, at=d * 0.15)
    s.loop("bike", {"y": -8}, cycle=0.6, at=d * 0.45)
    s.loop("motorcar", {"x": 16}, cycle=0.55, at=d * 0.75)
    return s.build()


def scene_5(p, d, a, sc):
    """23-29s THE_BIG_REVEAL
    VO: Here's the twist: General Motors bought Opel in 1929, bringing mass-production lines to Germany.
    Direction: A `1929` factory assembly line conveyor moves car chassis frames forward at rapid speed as GM-era mass production scales up.
    """
    s = Scene(p, d, a)
    s.text("yr", 540, 540, "1929", 104, YEL, 900)
    s.add(f'<rect id="{s.id("gmbadge")}" x="360" y="590" width="360" height="72" rx="18" fill="rgba(56,189,248,0.2)" stroke="{HEX_BLUE}" stroke-width="6"/>')
    s.text("gmtxt", 540, 640, "GENERAL MOTORS", 36, BLUE, 900)

    s.add('<rect x="80" y="1080" width="920" height="44" rx="22" fill="rgba(255,255,255,0.12)" stroke="#e2e8f0" stroke-width="6"/>')
    for i in range(6):
        cx = 160 + i * 150
        s.add(f'<circle id="{s.id(f"rol{i}")}" cx="{cx}" cy="1102" r="12" fill="{HEX_YEL}"/>')
        s.loop(f"rol{i}", {"scale": 1.35, "svgOrigin": f"{cx} 1102"}, cycle=0.35, at=0.2 + i * 0.05)

    for i, start_x in enumerate((220, 540, 860)):
        s.add(_car_silhouette_svg(s, f"ch{i}", start_x, 1005, 0.56, HEX_GREEN))
        s.enter(f"ch{i}", {"x": -120}, at=0.25 + i * 0.2, dur=0.55)
        s.loop(f"ch{i}", {"x": 85}, cycle=0.85, at=0.85 + i * 0.1, ease="none")

    s.text("scale_lbl", 540, 1255, "MASS PRODUCTION", 38, WHITE, 800)
    s.counter("cnt", 540, 1345, 100, at=d * 0.35, dur=d * 0.55, suffix="x", size=86, color=GREEN, start=1)

    s.enter("yr", {"scale": 0.4, "svgOrigin": "540 500"}, at=0.1, dur=0.5, ease="back.out(2)")
    s.enter("gmbadge", {"scaleX": 0, "transformOrigin": "50% 50%"}, at=0.3, dur=0.45)
    s.enter("gmtxt", {"opacity": 0}, at=0.45, dur=0.35)
    s.enter("scale_lbl", {"y": 20}, at=d * 0.3, dur=0.4)
    return s.build()


def scene_6(p, d, a, sc):
    """29-34s REAL_WORLD_APPLICATION
    VO: In 2017, Opel joined France's PSA Group, and in 2021 it became part of Stellantis.
    Direction: Two corporate ownership nodes—`2017` PSA Group and `2021` Stellantis—connect cleanly to the glowing Blitz emblem.
    """
    s = Scene(p, d, a)
    s.add(_pos_group(s, "opel", _blitz_svg(0, 0, 115, HEX_YEL, 14), 540, 1180))
    s.text("opellbl", 540, 1350, "OPEL", 44, YEL, 900)

    s.add(f'<line id="{s.id("l1")}" x1="280" y1="740" x2="465" y2="1080" stroke="{HEX_BLUE}" stroke-width="8" '
          f'stroke-dasharray="400" stroke-dashoffset="400"/>')
    s.add(_pos_group(s, "n1", (
        f'<rect x="-155" y="-95" width="310" height="175" rx="28" fill="rgba(56,189,248,0.16)" stroke="{HEX_BLUE}" stroke-width="7"/>'
    ), 270, 640))
    s.text("n1y", 270, 620, "2017", 54, BLUE, 900)
    s.text("n1t", 270, 685, "PSA GROUP", 34, WHITE, 800)

    s.add(f'<line id="{s.id("l2")}" x1="800" y1="740" x2="615" y2="1080" stroke="{HEX_GREEN}" stroke-width="8" '
          f'stroke-dasharray="400" stroke-dashoffset="400"/>')
    s.add(_pos_group(s, "n2", (
        f'<rect x="-155" y="-95" width="310" height="175" rx="28" fill="rgba(52,211,153,0.16)" stroke="{HEX_GREEN}" stroke-width="7"/>'
    ), 810, 640))
    s.text("n2y", 810, 620, "2021", 54, GREEN, 900)
    s.text("n2t", 810, 685, "STELLANTIS", 34, WHITE, 800)

    s.enter("opel", {"scale": 0.4, "svgOrigin": "0 0"}, at=0.1, dur=0.5, ease="back.out(2)")
    s.enter("opellbl", {"y": 20}, at=0.25, dur=0.4)
    for k, t_frac in ((1, 0.18), (2, 0.52)):
        t = d * t_frac
        s.enter(f"n{k}", {"scale": 0.6, "svgOrigin": "0 0"}, at=t, dur=0.45, ease="back.out(1.8)")
        s.enter(f"n{k}y", {"y": 14}, at=t + 0.08, dur=0.35)
        s.enter(f"n{k}t", {"y": 14}, at=t + 0.14, dur=0.35)
        s.draw(f"l{k}", 400, at=t + 0.15, dur=0.55)

    s.loop("opel", {"scale": 1.08, "svgOrigin": "0 0"}, cycle=0.85, at=0.7)
    return s.build()


def scene_7(p, d, a, sc):
    """34-38s STRONG_CLOSING
    VO: From sewing needles to electric cars—Opel proves reinvention never stops.
    Direction: A sewing needle sparks into a bright lightning bolt powering a modern car, transitioning into a next-episode card.
    """
    s = Scene(p, d, a)
    s.add(_pos_group(s, "needle", (
        '<line x1="0" y1="-110" x2="0" y2="110" stroke="#f8fafc" stroke-width="12" stroke-linecap="round"/>'
        '<ellipse cx="0" cy="-78" rx="8" ry="18" fill="#0f172a" stroke="#f8fafc" stroke-width="5"/>'
    ), 210, 790))

    s.add(_pos_group(s, "bolt", _blitz_svg(0, 0, 110, HEX_YEL, 14), 540, 790))
    s.add(_car_silhouette_svg(s, "ev", 830, 795, 0.62, HEX_GREEN))

    s.add(f'<line id="{s.id("beam")}" x1="250" y1="790" x2="680" y2="790" stroke="{HEX_YEL}" stroke-width="8" '
          f'stroke-dasharray="440" stroke-dashoffset="440"/>')
    s.text("take", 540, 1040, "160+ YEARS", 64, YEL, 900)
    s.text("sub", 540, 1110, "NONSTOP REINVENTION", 36, WHITE, 800)

    s.enter("needle", {"x": -60}, at=0.1, dur=0.4)
    s.draw("beam", 440, at=0.3, dur=0.6)
    s.enter("bolt", {"scale": 0.2, "svgOrigin": "0 0"}, at=0.45, dur=0.45, ease="back.out(2.5)")
    s.enter("ev", {"x": 80}, at=0.6, dur=0.55)
    s.enter("take", {"y": 24}, at=d * 0.45, dur=0.45)
    s.enter("sub", {"y": 20}, at=d * 0.58, dur=0.4)
    s.loop("bolt", {"scale": 1.1, "svgOrigin": "0 0"}, cycle=0.65, at=0.9)
    s.loop("ev", {"y": -6}, cycle=0.5, at=1.0)
    return s.build()
