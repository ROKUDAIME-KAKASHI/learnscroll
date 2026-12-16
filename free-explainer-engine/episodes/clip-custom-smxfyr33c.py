"""Bespoke animations for clip-custom-smxfyr33c: How Vaccines Help the Body

One function per scene, written from that scene's visual direction. Kit and rules: engine/visuals/kit.py
"""
from engine.visuals.kit import BLUE, GREEN, ORANGE, RED, WHITE, YEL, Scene, math  # noqa: F401

CYAN = "#38bdf8"
HEX_GREEN = "#34d399"
HEX_RED = "#ef4444"
HEX_YEL = "#facc15"


def _virus_svg(cx: float, cy: float, r: float, color: str = HEX_RED, spikes: int = 8) -> str:
    """Return raw SVG for a spiky virus sphere centered at (cx, cy)."""
    parts = []
    for i in range(spikes):
        ang = 2 * math.pi * i / spikes
        x1 = cx + math.cos(ang) * (r * 0.85)
        y1 = cy + math.sin(ang) * (r * 0.85)
        x2 = cx + math.cos(ang) * (r * 1.35)
        y2 = cy + math.sin(ang) * (r * 1.35)
        parts.append(
            f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
            f'stroke="{color}" stroke-width="{max(3, r * 0.16):.1f}" stroke-linecap="round"/>'
            f'<circle cx="{x2:.1f}" cy="{y2:.1f}" r="{max(3, r * 0.18):.1f}" fill="{color}"/>'
        )
    parts.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{color}" opacity="0.9"/>')
    parts.append(f'<circle cx="{cx - r * 0.25:.1f}" cy="{cy - r * 0.25:.1f}" r="{r * 0.28:.1f}" fill="rgba(255,255,255,0.28)"/>')
    return "".join(parts)


def _antibody_svg(cx: float, cy: float, scale: float = 1.0, color: str = HEX_GREEN, rot: float = 0.0) -> str:
    """Return a Y-shaped antibody centered near (cx, cy)."""
    return (
        f'<g transform="translate({cx:.1f},{cy:.1f}) rotate({rot:.1f}) scale({scale:.2f})">'
        f'<path d="M0 36 L0 -2 M0 -2 L-24 -28 M0 -2 L24 -28" '
        f'fill="none" stroke="{color}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>'
        f'<circle cx="-24" cy="-28" r="6" fill="{color}"/>'
        f'<circle cx="24" cy="-28" r="6" fill="{color}"/>'
        f'</g>'
    )


def scene_1(p, d, a, sc):
    """0-4s HOOK
    VO: One shot doesn't fight germs—it trains your body to win.
    Direction: A syringe releases glowing training particles into a bloodstream while a white blood cell raises a protective shield.
    """
    s = Scene(p, d, a)
    # Bloodstream channel
    s.add(
        '<rect x="60" y="840" width="960" height="390" rx="195" fill="rgba(239,68,68,0.12)" '
        'stroke="rgba(248,113,113,0.45)" stroke-width="6"/>'
    )
    for i, (rx, ry) in enumerate(((180, 960), (420, 1130), (620, 920), (860, 1110))):
        s.add(f'<ellipse id="{s.id(f"rbc{i}")}" cx="{rx}" cy="{ry}" rx="34" ry="20" fill="rgba(239,68,68,0.45)"/>')
        s.loop(f"rbc{i}", {"x": 55}, cycle=1.6 + i * 0.2, at=0.0)

    # Syringe (tilted, top-left) - outer <g> for GSAP, inner <g> for static position/rotation
    s.add(
        f'<g id="{s.id("syr")}">'
        f'<g transform="translate(275,625) rotate(38)">'
        f'<rect x="-28" y="-155" width="56" height="175" rx="12" fill="rgba(56,189,248,0.22)" stroke="#fff" stroke-width="6"/>'
        f'<rect id="{s.id("plunger")}" x="-15" y="-225" width="30" height="90" rx="6" fill="{CYAN}"/>'
        f'<rect x="-36" y="-237" width="72" height="14" rx="7" fill="#fff"/>'
        f'<line x1="0" y1="20" x2="0" y2="115" stroke="#e2e8f0" stroke-width="7" stroke-linecap="round"/>'
        f'</g></g>'
    )
    s.enter("syr", {"x": -40, "y": -40}, at=0.05, dur=0.45)
    s.to("plunger", {"y": 65}, at=0.35, dur=0.75, ease="power2.inOut")

    # Training particles released into bloodstream
    targets = [(470, 950), (520, 1040), (570, 920), (600, 1080), (640, 990), (500, 1120)]
    for i, (tx, ty) in enumerate(targets):
        s.add(f'<circle id="{s.id(f"tp{i}")}" cx="330" cy="740" r="14" fill="{HEX_YEL}" {s.glow} opacity="0"/>')
        t0 = 0.45 + i * 0.11
        s.from_to(f"tp{i}", {"opacity": 0, "scale": 0.3}, {"opacity": 1, "scale": 1, "x": tx - 330, "y": ty - 740},
                  at=t0, dur=0.75, ease="power2.out")
        s.loop(f"tp{i}", {"y": ty - 740 + (12 if i % 2 == 0 else -12)}, cycle=0.7, at=t0 + 0.75)

    # White blood cell + protective shield
    s.add(
        f'<g id="{s.id("wbc")}">'
        f'<circle cx="780" cy="1035" r="115" fill="rgba(224,242,254,0.22)" stroke="{CYAN}" stroke-width="8" {s.glow}/>'
        f'<circle cx="760" cy="1020" r="42" fill="rgba(56,189,248,0.45)"/>'
        f'</g>'
    )
    s.icon("shield", "shd", 685, 1035, 155, GREEN)
    s.set("shd", {"opacity": 0, "scale": 0.2, "svgOrigin": "685 1035"}, 0)
    s.enter("wbc", {"scale": 0.6, "svgOrigin": "780 1035"}, at=0.2, dur=0.5)
    s.to("shd", {"opacity": 1, "scale": 1, "svgOrigin": "685 1035"}, at=min(1.2, d * 0.35), dur=0.55, ease="back.out(2.2)")
    s.loop("shd", {"scale": 1.07, "svgOrigin": "685 1035"}, cycle=0.75, at=min(1.8, d * 0.5))
    return s.build()


def scene_2(p, d, a, sc):
    """4-9s RELATABLE_CONNECTION
    VO: Every day, you touch surfaces covered in millions of invisible viruses.
    Direction: A hand touches a doorknob as `1,000,000`+ microscopic viral spheres drift upward into the air.
    """
    s = Scene(p, d, a)
    # Door plate & doorknob on the right
    s.add(
        '<rect x="650" y="760" width="240" height="580" rx="28" fill="rgba(255,255,255,0.08)" '
        'stroke="rgba(255,255,255,0.35)" stroke-width="6"/>'
        f'<g id="{s.id("knob")}">'
        '<circle cx="730" cy="1050" r="90" fill="rgba(250,204,21,0.25)" stroke="#facc15" stroke-width="8"/>'
        '<circle cx="730" cy="1050" r="52" fill="rgba(250,204,21,0.55)"/>'
        '</g>'
    )
    # Stylized hand reaching from left to touch the doorknob
    s.add(
        f'<g id="{s.id("hand")}">'
        '<rect x="130" y="1020" width="240" height="120" rx="52" fill="rgba(255,255,255,0.88)"/>'
        '<rect x="330" y="1010" width="160" height="34" rx="17" fill="rgba(255,255,255,0.92)"/>'
        '<rect x="340" y="1052" width="175" height="32" rx="16" fill="rgba(255,255,255,0.92)"/>'
        '<rect x="335" y="1094" width="155" height="30" rx="15" fill="rgba(255,255,255,0.88)"/>'
        '<rect x="260" y="965" width="110" height="34" rx="17" transform="rotate(-25 260 965)" fill="rgba(255,255,255,0.88)"/>'
        '</g>'
    )
    s.enter("hand", {"x": -180}, at=0.1, dur=0.55)
    touch_at = 0.7
    s.to("hand", {"x": 165}, at=touch_at, dur=0.55, ease="power2.inOut")

    # Contact ripple
    s.add(f'<circle id="{s.id("rip")}" cx="700" cy="1050" r="55" fill="none" stroke="{HEX_RED}" stroke-width="8" opacity="0"/>')
    s.from_to("rip", {"scale": 0.4, "opacity": 0.9, "svgOrigin": "700 1050"},
              {"scale": 2.4, "opacity": 0, "svgOrigin": "700 1050"}, at=touch_at + 0.45, dur=0.7, ease="power2.out")

    # 1,000,000+ counter
    s.text("cnt", 540, 480, "0+", 74, RED, 900)
    s.raw_js(
        f'(function(){{var el=document.querySelector("#{s.id("cnt")}"),o={{v:0}};'
        f'tl.to(o,{{v:1000000,duration:{max(1.4, d * 0.5):.2f},ease:"power2.out",'
        f'onUpdate:function(){{el.textContent=Math.round(o.v).toLocaleString("en-US")+"+";}}}},{touch_at + 0.3:.2f});}})();'
    )

    # Microscopic viral spheres drifting upward into the air (below the counter)
    for i in range(12):
        sx = 600 + ((i * 53) % 240)
        sy = 990 + ((i * 29) % 100)
        dy = -140 - (i % 4) * 55
        dx = -140 + (i % 5) * 65
        rad = 14 + (i % 3) * 6
        s.add(f'<g id="{s.id(f"v{i}")}" opacity="0">{_virus_svg(sx, sy, rad, HEX_RED if i % 2 == 0 else "#fb923c", 6)}</g>')
        t0 = touch_at + 0.45 + i * 0.14
        s.from_to(f"v{i}", {"opacity": 0, "scale": 0.2, "svgOrigin": f"{sx} {sy}"},
                  {"opacity": 0.95, "scale": 1, "x": dx, "y": dy, "svgOrigin": f"{sx} {sy}"},
                  at=t0, dur=1.2, ease="power1.out")
        s.loop(f"v{i}", {"y": dy - 22}, cycle=0.9 + (i % 3) * 0.2, at=t0 + 1.2)
    return s.build()


def scene_3(p, d, a, sc):
    """9-14s CURIOSITY_BUILD_UP
    VO: So how can a harmless vaccine prepare you for a real attack?
    Direction: A harmless vaccine particle floats toward a patrolling white blood cell, pulsing with a scanning ring.
    """
    s = Scene(p, d, a)
    # Harmless vaccine particle on the left
    vx, vy = 250, 960
    s.add(
        f'<g id="{s.id("vac")}">'
        f'<circle cx="{vx}" cy="{vy}" r="62" fill="rgba(56,189,248,0.28)" stroke="{CYAN}" stroke-width="8" {s.glow}/>'
        + "".join(
            f'<circle cx="{vx + 72 * math.cos(k * math.pi / 3):.1f}" '
            f'cy="{vy + 72 * math.sin(k * math.pi / 3):.1f}" r="14" fill="{HEX_YEL}"/>'
            for k in range(6)
        )
        + "</g>"
    )
    s.text("vlbl", 250, 1110, "HARMLESS", 36, BLUE, 800)

    # Patrolling white blood cell on the right
    wx, wy = 780, 960
    s.add(
        f'<g id="{s.id("wbc")}">'
        f'<circle cx="{wx}" cy="{wy}" r="125" fill="rgba(255,255,255,0.16)" stroke="#e0f2fe" stroke-width="8" {s.glow}/>'
        f'<circle cx="{wx + 20}" cy="{wy - 15}" r="45" fill="rgba(56,189,248,0.4)"/>'
        f'</g>'
    )
    # Scanning rings around white blood cell
    for idx, rad in enumerate((165, 225)):
        s.add(
            f'<circle id="{s.id(f"ring{idx}")}" cx="{wx}" cy="{wy}" r="{rad}" fill="none" '
            f'stroke="{HEX_GREEN}" stroke-width="5" stroke-dasharray="18 14" opacity="0.7"/>'
        )
        s.loop(f"ring{idx}", {"scale": 1.14, "opacity": 0.25, "svgOrigin": f"{wx} {wy}"}, cycle=0.9 + idx * 0.25, at=0.3)

    # Float toward each other
    s.enter("vac", {"x": -120}, at=0.1, dur=0.5)
    s.enter("vlbl", {"opacity": 0}, at=0.2, dur=0.4)
    s.to("vac", {"x": 190}, at=0.6, dur=d * 0.55, ease="power1.inOut")
    s.to("vlbl", {"x": 190}, at=0.6, dur=d * 0.55, ease="power1.inOut")
    s.to("wbc", {"x": -75}, at=0.5, dur=d * 0.55, ease="sine.inOut")
    s.loop("vac", {"y": -16}, cycle=0.85, at=0.6 + d * 0.55)
    s.loop("wbc", {"y": 14}, cycle=1.0, at=0.5 + d * 0.55)

    # Curiosity question mark badge
    s.text("q", 540, 560, "?", 120, YEL, 900)
    s.enter("q", {"scale": 0.2, "svgOrigin": "540 520"}, at=d * 0.45, dur=0.45, ease="back.out(2.5)")
    s.loop("q", {"scale": 1.1, "svgOrigin": "540 520"}, cycle=0.75, at=d * 0.55)
    return s.build()


def scene_4(p, d, a, sc):
    """14-23s CORE_EXPLANATION
    VO: A vaccine shows your immune system a harmless piece of a germ. Your white blood cells study it and build matching antibodies.
    Direction: The white blood cell scans the harmless antigen fragment and launches Y-shaped antibodies that lock onto matching spikes.
    """
    s = Scene(p, d, a)
    # Left: white blood cell scanning harmless antigen fragment
    s.add(
        f'<g id="{s.id("wbc")}">'
        f'<circle cx="260" cy="700" r="110" fill="rgba(255,255,255,0.16)" stroke="{CYAN}" stroke-width="8" {s.glow}/>'
        f'<circle cx="245" cy="685" r="38" fill="rgba(56,189,248,0.45)"/>'
        f'</g>'
    )
    # Radar scan beam
    s.add(
        f'<polygon id="{s.id("beam")}" points="260,790 170,1040 350,1040" '
        f'fill="rgba(52,211,153,0.22)" opacity="0"/>'
    )
    # Harmless antigen fragment
    s.add(
        f'<g id="{s.id("frag")}">'
        f'<path d="M200 1090 Q260 1020 320 1090 Q290 1150 230 1150 Z" fill="rgba(250,204,21,0.3)" stroke="{HEX_YEL}" stroke-width="7"/>'
        f'<circle cx="235" cy="1055" r="12" fill="{HEX_YEL}"/>'
        f'<circle cx="285" cy="1055" r="12" fill="{HEX_YEL}"/>'
        f'</g>'
    )
    s.enter("wbc", {"scale": 0.4, "svgOrigin": "260 700"}, at=0.1, dur=0.5)
    s.enter("frag", {"y": 40}, at=0.2, dur=0.5)
    s.to("beam", {"opacity": 1}, at=0.6, dur=0.3)
    s.loop("beam", {"opacity": 0.3}, cycle=0.45, at=0.9, until=d * 0.45)

    # Right: target germ with matching spikes
    gx, gy = 780, 920
    s.add(f'<g id="{s.id("germ")}">{_virus_svg(gx, gy, 110, HEX_RED, 6)}</g>')
    s.enter("germ", {"x": 180}, at=d * 0.25, dur=0.6)

    # Y-shaped antibodies launched from WBC and locking onto spikes
    lock_pts = [
        (670, 790, 135),
        (635, 920, 90),
        (670, 1050, 45),
        (780, 755, 180),
        (780, 1085, 0),
    ]
    for i, (tx, ty, rot) in enumerate(lock_pts):
        s.add(f'<g id="{s.id(f"ab{i}")}" opacity="0">{_antibody_svg(320, 720, 1.0, HEX_GREEN, rot)}</g>')
        t0 = d * 0.35 + i * (d * 0.09)
        s.from_to(
            f"ab{i}",
            {"opacity": 0, "scale": 0.4},
            {"opacity": 1, "scale": 1, "x": tx - 320, "y": ty - 720},
            at=t0,
            dur=0.65,
            ease="back.out(1.4)",
        )
        # Lock-on flash ring
        s.add(f'<circle id="{s.id(f"lk{i}")}" cx="{tx}" cy="{ty}" r="28" fill="none" stroke="{HEX_YEL}" stroke-width="6" opacity="0"/>')
        s.from_to(
            f"lk{i}",
            {"scale": 0.4, "opacity": 1, "svgOrigin": f"{tx} {ty}"},
            {"scale": 1.8, "opacity": 0, "svgOrigin": f"{tx} {ty}", "immediateRender": False},
            at=t0 + 0.6,
            dur=0.4,
        )
    s.loop("germ", {"scale": 0.96, "svgOrigin": f"{gx} {gy}"}, cycle=0.7, at=d * 0.85)
    return s.build()


def scene_5(p, d, a, sc):
    """23-29s THE_BIG_REVEAL
    VO: Here's the secret: memory cells remember that shape. If the real germ arrives, they stop it fast.
    Direction: A glowing memory cell stays behind in the bloodstream, then multiplies rapidly to swarm a real incoming virus.
    """
    s = Scene(p, d, a)
    # Bloodstream subtle bands
    s.add('<line x1="80" y1="620" x2="1000" y2="620" stroke="rgba(255,255,255,0.12)" stroke-width="4"/>'
          '<line x1="80" y1="1240" x2="1000" y2="1240" stroke="rgba(255,255,255,0.12)" stroke-width="4"/>')

    # Glowing memory cell
    mx, my = 290, 930
    s.add(
        f'<g id="{s.id("mem")}">'
        f'<circle cx="{mx}" cy="{my}" r="88" fill="rgba(250,204,21,0.2)" stroke="{HEX_YEL}" stroke-width="8" {s.glow}/>'
        f'<circle cx="{mx}" cy="{my}" r="36" fill="{CYAN}" opacity="0.75"/>'
        f'</g>'
    )
    s.enter("mem", {"scale": 0.4, "svgOrigin": f"{mx} {my}"}, at=0.1, dur=0.5)
    s.loop("mem", {"scale": 1.08, "svgOrigin": f"{mx} {my}"}, cycle=0.6, at=0.6, until=d * 0.4)

    # Real incoming virus from the right
    vx, vy = 790, 930
    s.add(f'<g id="{s.id("realv")}" opacity="0">{_virus_svg(vx, vy, 95, HEX_RED, 8)}</g>')
    arr_t = d * 0.28
    s.from_to("realv", {"x": 280, "opacity": 0}, {"x": 0, "opacity": 1}, at=arr_t, dur=0.5, ease="power2.out")

    # Rapid multiplication: 6 defender cells swarm the incoming virus
    swarm_offsets = [
        (-95, -110), (0, -135), (95, -110),
        (-95, 110), (0, 135), (95, 110),
    ]
    swarm_t = d * 0.44
    for i, (ox, oy) in enumerate(swarm_offsets):
        s.add(
            f'<g id="{s.id(f"sw{i}")}" opacity="0">'
            f'<circle cx="{mx}" cy="{my}" r="42" fill="rgba(52,211,153,0.35)" stroke="{HEX_GREEN}" stroke-width="6" {s.glow}/>'
            f'<circle cx="{mx}" cy="{my}" r="16" fill="{HEX_YEL}"/>'
            f'</g>'
        )
        t0 = swarm_t + i * 0.06
        s.from_to(
            f"sw{i}",
            {"opacity": 0, "scale": 0.2, "svgOrigin": f"{mx} {my}"},
            {"opacity": 1, "scale": 1, "x": (vx + ox) - mx, "y": (vy + oy) - my, "svgOrigin": f"{mx} {my}"},
            at=t0,
            dur=0.55,
            ease="back.out(1.6)",
        )
        s.loop(f"sw{i}", {"scale": 1.12, "svgOrigin": f"{mx} {my}"}, cycle=0.45, at=t0 + 0.6)

    # Virus neutralized
    s.to("realv", {"scale": 0.25, "opacity": 0.2, "svgOrigin": f"{vx} {vy}"}, at=d * 0.72, dur=0.45, ease="power2.in")
    s.icon("check", "chk", vx, vy, 120, GREEN)
    s.set("chk", {"opacity": 0, "scale": 0.2, "svgOrigin": f"{vx} {vy}"}, 0)
    s.to("chk", {"opacity": 1, "scale": 1, "svgOrigin": f"{vx} {vy}"}, at=d * 0.76, dur=0.4, ease="back.out(2.5)")
    return s.build()


def scene_6(p, d, a, sc):
    """29-34s REAL_WORLD_APPLICATION
    VO: That is how vaccines protect millions from diseases like measles and polio.
    Direction: A protective shield dome expands over a group of silhouettes as incoming red virus particles bounce off.
    """
    s = Scene(p, d, a)
    # Group of 5 silhouettes
    people = [(300, 1140, 0.85), (420, 1125, 0.95), (540, 1110, 1.05), (660, 1125, 0.95), (780, 1140, 0.85)]
    for i, (px, py, sc_p) in enumerate(people):
        s.icon("person", f"p{i}", px, py, int(145 * sc_p), WHITE)
        s.enter(f"p{i}", {"y": 40}, at=0.08 + i * 0.06, dur=0.45)

    # Protective shield dome expanding over the group
    s.add(
        f'<path id="{s.id("dome")}" d="M160 1230 A380 380 0 0 1 920 1230 Z" '
        f'fill="rgba(52,211,153,0.16)" stroke="{HEX_GREEN}" stroke-width="10" {s.glow} opacity="0"/>'
    )
    s.from_to("dome", {"scale": 0.3, "opacity": 0, "svgOrigin": "540 1230"},
              {"scale": 1, "opacity": 1, "svgOrigin": "540 1230"}, at=0.35, dur=0.75, ease="back.out(1.4)")
    s.loop("dome", {"opacity": 0.75}, cycle=0.8, at=1.1)

    # Incoming red virus particles bouncing off the dome
    hits = [
        (170, 560, 290, 910, 110, 720),
        (540, 470, 540, 815, 480, 520),
        (910, 560, 790, 910, 970, 720),
        (330, 510, 390, 845, 220, 620),
        (750, 510, 690, 845, 860, 620),
    ]
    for i, (sx, sy, hx, hy, bx, by) in enumerate(hits):
        s.add(f'<g id="{s.id(f"rv{i}")}" opacity="0">{_virus_svg(sx, sy, 28, HEX_RED, 6)}</g>')
        t0 = 0.85 + i * 0.25
        s.from_to(f"rv{i}", {"opacity": 0}, {"opacity": 1, "x": hx - sx, "y": hy - sy}, at=t0, dur=0.45, ease="power2.in")
        s.to(f"rv{i}", {"x": bx - sx, "y": by - sy, "opacity": 0.65}, at=t0 + 0.45, dur=0.55, ease="power2.out")
    return s.build()


def scene_7(p, d, a, sc):
    """34-38s STRONG_CLOSING
    VO: Vaccines don't fight the battle—they train your body to win.
    Direction: Next-episode card.
    """
    s = Scene(p, d, a)
    s.add(
        f'<rect id="{s.id("card")}" x="140" y="560" width="800" height="720" rx="44" '
        f'fill="rgba(15,23,42,0.72)" stroke="{CYAN}" stroke-width="6" {s.glow}/>'
    )
    s.enter("card", {"scale": 0.88, "svgOrigin": "540 920"}, at=0.1, dur=0.5)
    s.text("hdr", 540, 670, "NEXT EPISODE", 44, BLUE, 800)
    s.enter("hdr", {"y": 20}, at=0.25, dur=0.4)

    # Visual teaser: shield + arrow + germ
    s.icon("shield", "ns", 340, 910, 150, GREEN)
    s.arrow("arr", 455, 910, 610, 910, YEL, 10)
    s.add(f'<g id="{s.id("ng")}">{_virus_svg(740, 910, 56, HEX_RED, 8)}</g>')
    s.enter("ns", {"scale": 0.4, "svgOrigin": "340 910"}, at=0.35, dur=0.45)
    s.enter("arr", {"x": -30}, at=0.5, dur=0.4)
    s.enter("ng", {"scale": 0.4, "svgOrigin": "740 910"}, at=0.6, dur=0.45)
    s.loop("arr", {"x": 16}, cycle=0.65, at=0.9)

    s.text("sub", 540, 1170, "IMMUNE SYSTEM", 52, WHITE, 900)
    s.enter("sub", {"y": 20}, at=0.55, dur=0.4)
    return s.build()
