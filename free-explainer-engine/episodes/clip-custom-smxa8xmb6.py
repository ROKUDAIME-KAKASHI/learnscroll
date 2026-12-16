"""Bespoke animations for clip-custom-smxa8xmb6: What Research Actually Is

One function per scene, written from that scene's visual direction. Kit and rules: engine/visuals/kit.py
"""
from engine.visuals.kit import BLUE, GREEN, ORANGE, RED, WHITE, YEL, Scene, math  # noqa: F401

HEX_BG = "#0f172a"
HEX_CARD = "rgba(30,41,59,0.92)"
HEX_CYAN = "#38bdf8"
HEX_GREEN = "#34d399"
HEX_YEL = "#facc15"
HEX_RED = "#ef4444"
HEX_ORANGE = "#f97316"


def scene_1(p, d, a, sc):
    """0-4s HOOK
    VO: You're not researching when you Google—research starts where answers end.
    Direction: A glowing search bar fills with stacked answer cards that hit a solid wall, then a single magnifying glass breaks past the wall into open dark space.
    """
    s = Scene(p, d, a)
    # Glowing search bar at top
    s.add(
        f'<g id="{s.id("bar")}">'
        f'<rect x="140" y="480" width="800" height="92" rx="46" '
        f'fill="rgba(255,255,255,0.08)" stroke="{HEX_CYAN}" stroke-width="5" {s.glow}/>'
        f'<line id="{s.id("cur")}" x1="250" y1="504" x2="250" y2="548" stroke="{HEX_YEL}" stroke-width="5" stroke-linecap="round"/>'
        f'</g>'
    )
    s.icon("search", "sico", 198, 526, 48, BLUE)
    s.enter("bar", {"y": -30}, at=0.05, dur=0.35)
    s.enter("sico", {"scale": 0.4, "svgOrigin": "198 526"}, at=0.1, dur=0.3)
    s.loop("cur", {"opacity": 0.1}, 0.25, at=0.15, until=d * 0.5, ease="none")

    # Stacked answer cards sliding down toward the wall
    for i in range(3):
        cy = 610 + i * 112
        w = 680 - i * 36
        cx = 540 - w / 2
        s.add(
            f'<g id="{s.id(f"card{i}")}">'
            f'<rect x="{cx:.0f}" y="{cy}" width="{w}" height="92" rx="18" fill="{HEX_CARD}" '
            f'stroke="rgba(148,163,184,0.45)" stroke-width="3"/>'
            f'<rect x="{cx + 28:.0f}" y="{cy + 24}" width="{w * 0.48:.0f}" height="16" rx="8" fill="{HEX_CYAN}" opacity="0.7"/>'
            f'<rect x="{cx + 28:.0f}" y="{cy + 52}" width="{w * 0.72:.0f}" height="12" rx="6" fill="rgba(255,255,255,0.28)"/>'
            f'</g>'
        )
        s.enter(f"card{i}", {"y": -50, "scale": 0.92, "svgOrigin": f"540 {cy + 46}"}, at=0.25 + i * 0.16, dur=0.32)

    # Solid wall at y=975 split into left and right halves so it can break apart
    s.add(
        f'<g id="{s.id("wallL")}">'
        f'<rect x="110" y="975" width="430" height="44" rx="8" fill="#475569" stroke="#cbd5e1" stroke-width="4"/>'
        f'<line x1="250" y1="975" x2="250" y2="1019" stroke="#1e293b" stroke-width="4"/>'
        f'<line x1="395" y1="975" x2="395" y2="1019" stroke="#1e293b" stroke-width="4"/>'
        f'</g>'
        f'<g id="{s.id("wallR")}">'
        f'<rect x="540" y="975" width="430" height="44" rx="8" fill="#475569" stroke="#cbd5e1" stroke-width="4"/>'
        f'<line x1="685" y1="975" x2="685" y2="1019" stroke="#1e293b" stroke-width="4"/>'
        f'<line x1="830" y1="975" x2="830" y2="1019" stroke="#1e293b" stroke-width="4"/>'
        f'</g>'
    )
    s.enter("wallL", {"x": -180}, at=0.45, dur=0.35, ease="power3.out")
    s.enter("wallR", {"x": 180}, at=0.45, dur=0.35, ease="power3.out")

    # Open dark space stars below the wall
    stars = [(260, 1180, 7), (790, 1210, 9), (350, 1340, 6), (720, 1360, 8), (540, 1400, 6)]
    for idx, (sx, sy, sr) in enumerate(stars):
        s.add(f'<circle id="{s.id(f"st{idx}")}" cx="{sx}" cy="{sy}" r="{sr}" fill="{HEX_YEL}" opacity="0"/>')

    # Single glowing magnifying glass that breaks past the wall into open space
    s.add(
        f'<g id="{s.id("mag")}" {s.glow}>'
        f'<circle cx="540" cy="830" r="78" fill="rgba(56,189,248,0.16)" stroke="{HEX_YEL}" stroke-width="14"/>'
        f'<path d="M510 795 A45 45 0 0 1 560 790" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" opacity="0.7"/>'
        f'<line x1="596" y1="886" x2="664" y2="954" stroke="{HEX_YEL}" stroke-width="18" stroke-linecap="round"/>'
        f'</g>'
    )
    s.enter("mag", {"scale": 0.2, "svgOrigin": "540 830"}, at=d * 0.36, dur=0.38, ease="back.out(2)")
    # Impact & breakthrough
    brk = d * 0.56
    s.to("mag", {"y": 360, "scale": 1.15, "svgOrigin": "540 830"}, at=brk, dur=0.55, ease="power3.inOut")
    s.to("wallL", {"x": -220, "rotation": -14, "opacity": 0.35, "svgOrigin": "325 997"}, at=brk + 0.12, dur=0.45, ease="power2.out")
    s.to("wallR", {"x": 220, "rotation": 14, "opacity": 0.35, "svgOrigin": "755 997"}, at=brk + 0.12, dur=0.45, ease="power2.out")
    for idx in range(len(stars)):
        s.to(f"st{idx}", {"opacity": 0.85}, at=brk + 0.25 + idx * 0.06, dur=0.3)
        s.loop(f"st{idx}", {"scale": 1.4, "opacity": 0.35, "svgOrigin": f"{stars[idx][0]} {stars[idx][1]}"}, 0.7, at=brk + 0.5)
    s.loop("mag", {"y": 340}, 0.8, at=brk + 0.6)
    return s.build()


def scene_2(p, d, a, sc):
    """4-9s RELATABLE_CONNECTION
    VO: You compare phone reviews, or test why your Wi-Fi drops in one room.
    Direction: A smartphone icon splits into two signal bars while a Wi-Fi wave ripples from a router icon and drops from `4` bars to `1` bar behind a wall.
    """
    s = Scene(p, d, a)
    # Top half: smartphone comparing two review bars
    s.icon("phone", "ph", 230, 620, 180, WHITE)
    s.enter("ph", {"x": -80, "scale": 0.7, "svgOrigin": "230 620"}, at=0.1, dur=0.45)

    for idx, (yy, frac, col, lbl) in enumerate(((545, 0.84, HEX_GREEN, "A"), (675, 0.54, HEX_ORANGE, "B"))):
        s.add(
            f'<g id="{s.id(f"rev{idx}")}">'
            f'<rect x="380" y="{yy}" width="520" height="72" rx="18" fill="{HEX_CARD}" stroke="rgba(255,255,255,0.22)" stroke-width="3"/>'
            f'<rect id="{s.id(f"rf{idx}")}" x="456" y="{yy + 20}" width="{int(410 * frac)}" height="32" rx="10" fill="{col}"/>'
            f'</g>'
        )
        s.text(f"rl{idx}", 418, yy + 48, lbl, 34, WHITE, 800)
        s.enter(f"rev{idx}", {"x": -120, "scale": 0.85, "svgOrigin": f"380 {yy + 36}"}, at=0.25 + idx * 0.16, dur=0.4)
        s.enter(f"rl{idx}", {"opacity": 0}, at=0.35 + idx * 0.16, dur=0.3)
        s.from_to(f"rf{idx}", {"scaleX": 0, "transformOrigin": "0% 50%"}, {"scaleX": 1, "transformOrigin": "0% 50%"}, at=0.45 + idx * 0.16, dur=0.55)

    # Divider
    s.add('<line x1="120" y1="840" x2="960" y2="840" stroke="rgba(255,255,255,0.16)" stroke-width="3" stroke-dasharray="12 10"/>')

    # Bottom half: Router on left, wall in middle, 4-bar -> 1-bar signal on right
    s.add(
        f'<g id="{s.id("rtr")}">'
        f'<rect x="130" y="1210" width="160" height="72" rx="14" fill="#334155" stroke="#e2e8f0" stroke-width="5"/>'
        f'<line x1="168" y1="1210" x2="152" y2="1120" stroke="#e2e8f0" stroke-width="8" stroke-linecap="round"/>'
        f'<line x1="252" y1="1210" x2="268" y2="1120" stroke="#e2e8f0" stroke-width="8" stroke-linecap="round"/>'
        f'<circle cx="170" cy="1246" r="8" fill="{HEX_GREEN}"/>'
        f'<circle cx="210" cy="1246" r="8" fill="{HEX_CYAN}"/>'
        f'</g>'
    )
    s.enter("rtr", {"y": 60}, at=d * 0.3, dur=0.4)

    # Concentric Wi-Fi wave arcs rippling from router (210, 1130)
    for k, rad in enumerate((95, 165, 235)):
        x1, y1 = 210 + rad * 0.65, 1130 - rad * 0.72
        x2, y2 = 210 + rad * 0.65, 1130 + rad * 0.72
        s.add(
            f'<path id="{s.id(f"wv{k}")}" d="M{x1:.1f} {y1:.1f} A{rad} {rad} 0 0 1 {x2:.1f} {y2:.1f}" '
            f'fill="none" stroke="{HEX_CYAN}" stroke-width="10" stroke-linecap="round" opacity="0"/>'
        )
        s.from_to(f"wv{k}", {"opacity": 0, "scale": 0.75, "svgOrigin": "210 1130"},
                  {"opacity": 0.9, "scale": 1, "svgOrigin": "210 1130"}, at=d * 0.38 + k * 0.18, dur=0.35)
        s.loop(f"wv{k}", {"opacity": 0.2}, 0.55, at=d * 0.55 + k * 0.14, ease="none")

    # Wall between router and signal meter
    s.add(
        f'<rect id="{s.id("wall")}" x="520" y="920" width="38" height="400" rx="8" '
        f'fill="#475569" stroke="#cbd5e1" stroke-width="4"/>'
    )
    s.enter("wall", {"scaleY": 0, "transformOrigin": "50% 100%"}, at=d * 0.42, dur=0.4)

    # 4-bar signal meter behind the wall
    bar_x0 = 640
    for b in range(4):
        bh = 60 + b * 48
        bx = bar_x0 + b * 62
        by = 1280 - bh
        s.add(
            f'<rect id="{s.id(f"sb{b}")}" x="{bx}" y="{by}" width="42" height="{bh}" rx="10" '
            f'fill="{HEX_GREEN}" {s.glow}/>'
        )
        s.enter(f"sb{b}", {"scaleY": 0, "transformOrigin": "50% 100%"}, at=d * 0.35 + b * 0.06, dur=0.3)

    # Signal drops from 4 bars to 1 bar behind the wall
    drop_t = d * 0.62
    s.counter("bnum", 760, 995, 1, at=drop_t, dur=0.45, size=84, color=GREEN, start=4)
    s.enter("bnum", {"scale": 0.4, "svgOrigin": "760 970"}, at=d * 0.35, dur=0.3)
    for b in (3, 2, 1):
        s.to(f"sb{b}", {"fill": "rgba(148,163,184,0.22)", "opacity": 0.4}, at=drop_t + (3 - b) * 0.1, dur=0.25)
    s.to("sb0", {"fill": HEX_RED}, at=drop_t + 0.2, dur=0.25)
    s.loop("sb0", {"opacity": 0.3}, 0.4, at=drop_t + 0.45, ease="none")
    s.to("bnum", {"fill": HEX_RED}, at=drop_t + 0.15, dur=0.25)
    return s.build()


def scene_3(p, d, a, sc):
    """9-14s CURIOSITY_BUILD_UP
    VO: So what turns everyday curiosity into a discovery that changes the world?
    Direction: A small glowing question mark orbits a closed notebook, then expands into a branching constellation of connected nodes.
    """
    s = Scene(p, d, a)
    cx, cy = 540, 920

    # Closed notebook in center
    s.add(
        f'<g id="{s.id("nb")}">'
        f'<rect x="430" y="775" width="220" height="290" rx="20" fill="#1e293b" stroke="#e2e8f0" stroke-width="7"/>'
        f'<rect x="430" y="775" width="38" height="290" rx="10" fill="{HEX_CYAN}" opacity="0.85"/>'
        f'<line x1="500" y1="860" x2="615" y2="860" stroke="rgba(255,255,255,0.45)" stroke-width="8" stroke-linecap="round"/>'
        f'<line x1="500" y1="905" x2="590" y2="905" stroke="rgba(255,255,255,0.3)" stroke-width="8" stroke-linecap="round"/>'
        f'<path d="M590 1065 V1110 L610 1094 L630 1110 V1065 Z" fill="{HEX_YEL}"/>'
        f'</g>'
    )
    s.enter("nb", {"scale": 0.6, "svgOrigin": f"{cx} {cy}"}, at=0.1, dur=0.45)

    # Glowing question mark orbiting the closed notebook
    s.add(
        f'<g id="{s.id("orbit")}">'
        f'<g id="{s.id("qbadge")}" {s.glow}>'
        f'<circle cx="{cx}" cy="{cy - 250}" r="52" fill="{HEX_YEL}"/>'
        f'</g></g>'
    )
    s.text("qtxt", cx, cy - 230, "?", 66, HEX_BG, 900)
    # Put qtxt inside orbit? Better: animate orbit rotation on a combined group
    s.add(
        f'<g id="{s.id("qorb")}">'
        f'<circle cx="{cx}" cy="{cy - 245}" r="50" fill="{HEX_YEL}" {s.glow}/>'
        f'<text x="{cx}" y="{cy - 224}" text-anchor="middle" font-family="Inter,system-ui,sans-serif" '
        f'font-size="64" font-weight="900" fill="{HEX_BG}">?</text>'
        f'</g>'
    )
    # Hide the unused separate ones so only qorb is visible
    s.set("orbit", {"opacity": 0}, 0).set("qtxt", {"opacity": 0}, 0)

    s.enter("qorb", {"scale": 0.2, "svgOrigin": f"{cx} {cy - 245}"}, at=0.08, dur=0.3, ease="back.out(2)")
    s.from_to("qorb", {"rotation": 0, "svgOrigin": f"{cx} {cy}"},
              {"rotation": 360, "svgOrigin": f"{cx} {cy}"}, at=0.35, dur=d * 0.42, ease="power1.inOut")

    # Constellation nodes & edges expanding from center
    nodes = [
        (540, 520, 32, HEX_CYAN),
        (800, 620, 28, HEX_GREEN),
        (880, 900, 34, HEX_YEL),
        (780, 1210, 28, HEX_CYAN),
        (540, 1340, 32, HEX_GREEN),
        (280, 1210, 28, HEX_YEL),
        (190, 900, 34, HEX_CYAN),
        (290, 610, 26, HEX_GREEN),
    ]
    exp_t = d * 0.48
    s.to("nb", {"scale": 0.35, "opacity": 0.18, "svgOrigin": f"{cx} {cy}"}, at=exp_t, dur=0.45)
    s.to("qorb", {"opacity": 0, "scale": 1.6, "svgOrigin": f"{cx} {cy - 245}"}, at=exp_t, dur=0.35)

    # Central hub
    s.add(f'<circle id="{s.id("hub")}" cx="{cx}" cy="{cy}" r="44" fill="{HEX_YEL}" {s.glow} opacity="0"/>')
    s.from_to("hub", {"scale": 0.2, "opacity": 0, "svgOrigin": f"{cx} {cy}"},
              {"scale": 1, "opacity": 1, "svgOrigin": f"{cx} {cy}"}, at=exp_t + 0.05, dur=0.4, ease="back.out(2)")

    for idx, (nx, ny, nr, ncol) in enumerate(nodes):
        dist = math.hypot(nx - cx, ny - cy)
        s.add(
            f'<line id="{s.id(f"ed{idx}")}" x1="{cx}" y1="{cy}" x2="{nx}" y2="{ny}" '
            f'stroke="rgba(255,255,255,0.45)" stroke-width="5" stroke-dasharray="{dist:.1f}" stroke-dashoffset="{dist:.1f}"/>'
            f'<circle id="{s.id(f"nd{idx}")}" cx="{nx}" cy="{ny}" r="{nr}" fill="{ncol}" {s.glow} opacity="0"/>'
        )
        t_edge = exp_t + 0.1 + idx * 0.07
        s.draw(f"ed{idx}", dist, at=t_edge, dur=0.45)
        s.from_to(f"nd{idx}", {"scale": 0.2, "opacity": 0, "svgOrigin": f"{nx} {ny}"},
                  {"scale": 1, "opacity": 1, "svgOrigin": f"{nx} {ny}"}, at=t_edge + 0.22, dur=0.35, ease="back.out(2)")
        s.loop(f"nd{idx}", {"scale": 1.18, "svgOrigin": f"{nx} {ny}"}, 0.7, at=t_edge + 0.6)

    # Cross-links between outer nodes for constellation look
    for idx, (a_i, b_i) in enumerate(((0, 1), (1, 2), (3, 4), (5, 6), (6, 7), (7, 0))):
        x1, y1 = nodes[a_i][0], nodes[a_i][1]
        x2, y2 = nodes[b_i][0], nodes[b_i][1]
        dist = math.hypot(x2 - x1, y2 - y1)
        s.add(
            f'<line id="{s.id(f"cx{idx}")}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" '
            f'stroke="{HEX_CYAN}" stroke-width="3" opacity="0.45" stroke-dasharray="{dist:.1f}" stroke-dashoffset="{dist:.1f}"/>'
        )
        s.draw(f"cx{idx}", dist, at=exp_t + 0.45 + idx * 0.06, dur=0.4)

    s.loop("hub", {"scale": 1.15, "svgOrigin": f"{cx} {cy}"}, 0.65, at=exp_t + 0.5)
    return s.build()


def scene_4(p, d, a, sc):
    """14-23s CORE_EXPLANATION
    VO: Research is a strict loop: spot a mystery, make a testable guess, and run controlled tests. In 1928, Alexander Fleming found mold ruining a bacteria dish.
    Direction: Three arrows form a rotating loop—eye, flask, and checklist—before zooming into a round Petri dish labeled `1928` where green mold spreads over dotted bacteria.
    """
    s = Scene(p, d, a)
    cx, cy = 540, 880

    # Part 1: Rotating 3-step loop (eye -> flask -> checklist)
    loop_inner = (
        # Curved arrows connecting the 3 stations
        f'<path id="{s.id("a1")}" d="M655 645 A250 250 0 0 1 790 885" fill="none" stroke="{HEX_CYAN}" stroke-width="10" stroke-linecap="round" stroke-dasharray="300" stroke-dashoffset="300"/>'
        f'<path id="{s.id("a2")}" d="M650 1075 A250 250 0 0 1 430 1075" fill="none" stroke="{HEX_YEL}" stroke-width="10" stroke-linecap="round" stroke-dasharray="260" stroke-dashoffset="260"/>'
        f'<path id="{s.id("a3")}" d="M290 885 A250 250 0 0 1 425 645" fill="none" stroke="{HEX_GREEN}" stroke-width="10" stroke-linecap="round" stroke-dasharray="300" stroke-dashoffset="300"/>'
        # Station 2: Flask (bottom right)
        f'<g id="{s.id("flask")}">'
        f'<circle cx="775" cy="1005" r="82" fill="{HEX_CARD}" stroke="{HEX_YEL}" stroke-width="5"/>'
        f'<path d="M760 955 H790 M766 955 V982 L735 1035 H815 L784 982 V955" fill="none" stroke="#fff" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/>'
        f'<path d="M744 1020 H806 L815 1035 H735 Z" fill="{HEX_YEL}" opacity="0.8"/>'
        f'</g>'
        # Station 3: Checklist (bottom left)
        f'<g id="{s.id("chk")}">'
        f'<circle cx="305" cy="1005" r="82" fill="{HEX_CARD}" stroke="{HEX_GREEN}" stroke-width="5"/>'
        f'<rect x="272" y="958" width="66" height="92" rx="10" fill="none" stroke="#fff" stroke-width="6"/>'
        f'<path d="M286 990 L297 1001 L318 980 M286 1020 L297 1031 L318 1010" fill="none" stroke="{HEX_GREEN}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
        f'</g>'
    )
    s.add(f'<g id="{s.id("loopGrp")}">{loop_inner}</g>')
    # Station 1: Eye (top)
    s.icon("eye", "eye", 540, 620, 140, BLUE)

    s.enter("eye", {"scale": 0.3, "svgOrigin": "540 620"}, at=0.1, dur=0.4)
    s.draw("a1", 300, at=0.45, dur=0.55)
    s.enter("flask", {"scale": 0.3, "svgOrigin": "775 1005"}, at=0.85, dur=0.4, ease="back.out(2)")
    s.draw("a2", 260, at=1.25, dur=0.55)
    s.enter("chk", {"scale": 0.3, "svgOrigin": "305 1005"}, at=1.65, dur=0.4, ease="back.out(2)")
    s.draw("a3", 300, at=2.05, dur=0.55)

    # Rotate the loop group smoothly before transitioning to Petri dish
    s.to("loopGrp", {"rotation": 45, "svgOrigin": f"{cx} {cy}"}, at=2.4, dur=max(1.2, d * 0.24), ease="power1.inOut")

    zoom_t = d * 0.50
    s.to("loopGrp", {"scale": 0.3, "opacity": 0, "svgOrigin": f"{cx} {cy}"}, at=zoom_t, dur=0.45)
    s.to("eye", {"scale": 0.3, "opacity": 0, "svgOrigin": "540 620"}, at=zoom_t, dur=0.4)

    # Part 2: 1928 Petri dish with dotted bacteria and spreading green mold
    s.text("yr1928", 540, 530, "1928", 68, YEL, 900)
    s.set("yr1928", {"opacity": 0}, 0)
    s.from_to("yr1928", {"opacity": 0, "y": -30}, {"opacity": 1, "y": 0}, at=zoom_t + 0.2, dur=0.4)

    dots = [
        (420, 760), (500, 720), (610, 730), (700, 790), (740, 890),
        (710, 1000), (630, 1080), (520, 1110), (410, 1070), (340, 980),
        (340, 860), (480, 880), (600, 860), (560, 970), (460, 990),
    ]
    dots_svg = "".join(
        f'<circle id="{s.id(f"bac{i}")}" cx="{bx}" cy="{by}" r="14" fill="#fde68a" opacity="0.88"/>'
        for i, (bx, by) in enumerate(dots)
    )
    s.add(
        f'<g id="{s.id("dishGrp")}" opacity="0">'
        f'<circle cx="540" cy="920" r="300" fill="rgba(15,23,42,0.85)" stroke="#cbd5e1" stroke-width="14"/>'
        f'<circle cx="540" cy="920" r="272" fill="rgba(56,189,248,0.08)" stroke="rgba(255,255,255,0.22)" stroke-width="4"/>'
        f'{dots_svg}'
        f'<g id="{s.id("mold")}">'
        f'<circle cx="435" cy="830" r="108" fill="rgba(52,211,153,0.32)" stroke="{HEX_GREEN}" stroke-width="6"/>'
        f'<circle cx="410" cy="810" r="62" fill="{HEX_GREEN}" opacity="0.72"/>'
        f'<circle cx="470" cy="855" r="46" fill="#10b981" opacity="0.8"/>'
        f'</g>'
        f'</g>'
    )
    s.from_to("dishGrp", {"scale": 0.25, "opacity": 0, "svgOrigin": "540 920"},
              {"scale": 1, "opacity": 1, "svgOrigin": "540 920"}, at=zoom_t + 0.15, dur=0.55, ease="back.out(1.5)")
    s.from_to("mold", {"scale": 0.12, "svgOrigin": "435 830"},
              {"scale": 1.0, "svgOrigin": "435 830"}, at=zoom_t + 0.75, dur=max(1.2, d * 0.32), ease="power2.out")
    s.loop("mold", {"scale": 1.07, "svgOrigin": "435 830"}, 0.75, at=zoom_t + 0.75 + max(1.2, d * 0.32))
    return s.build()


def scene_5(p, d, a, sc):
    """23-29s THE_BIG_REVEAL
    VO: But here's the twist: that mold killed the bacteria—giving us penicillin. Great researchers test how they're wrong.
    Direction: Around the green mold ring, nearby bacteria dots fade and clear into a clean halo, while a balance scale tips from a checkmark toward a cross-check test tube.
    """
    s = Scene(p, d, a)
    cx, cy = 540, 700

    # Top: Close-up Petri dish with mold + clearing halo
    s.add(
        f'<circle cx="{cx}" cy="{cy}" r="235" fill="rgba(15,23,42,0.85)" stroke="#cbd5e1" stroke-width="10"/>'
        f'<circle id="{s.id("halo")}" cx="{cx}" cy="{cy}" r="142" fill="rgba(52,211,153,0.12)" '
        f'stroke="{HEX_CYAN}" stroke-width="5" stroke-dasharray="12 8" {s.glow}/>'
        f'<circle id="{s.id("mcore")}" cx="{cx}" cy="{cy}" r="62" fill="{HEX_GREEN}" opacity="0.88" {s.glow}/>'
    )
    s.enter("mcore", {"scale": 0.5, "svgOrigin": f"{cx} {cy}"}, at=0.1, dur=0.4)
    s.from_to("halo", {"scale": 0.4, "opacity": 0.2, "svgOrigin": f"{cx} {cy}"},
              {"scale": 1, "opacity": 1, "svgOrigin": f"{cx} {cy}"}, at=0.25, dur=d * 0.35, ease="power2.out")

    # Inner ring bacteria dots (fade & clear into the halo)
    for i in range(8):
        ang = i * (2 * math.pi / 8)
        bx, by = cx + 106 * math.cos(ang), cy + 106 * math.sin(ang)
        s.add(f'<circle id="{s.id(f"inb{i}")}" cx="{bx:.1f}" cy="{by:.1f}" r="13" fill="#fde68a"/>')
        s.to(f"inb{i}", {"opacity": 0, "scale": 0.1, "svgOrigin": f"{bx:.1f} {by:.1f}"}, at=0.4 + i * 0.06, dur=0.45)

    # Outer ring bacteria dots (remain outside the halo)
    for i in range(10):
        ang = i * (2 * math.pi / 10) + 0.2
        bx, by = cx + 188 * math.cos(ang), cy + 188 * math.sin(ang)
        s.add(f'<circle id="{s.id(f"outb{i}")}" cx="{bx:.1f}" cy="{by:.1f}" r="12" fill="#fde68a" opacity="0.85"/>')

    # Bottom: Balance scale tipping from checkmark (left) toward cross-check test tube (right)
    # Fulcrum & post
    s.add(
        f'<polygon points="500,1360 580,1360 540,1295" fill="#94a3b8"/>'
        f'<rect x="532" y="1140" width="16" height="165" rx="6" fill="#cbd5e1"/>'
    )
    # Beam + pans in one rotating group around pivot (540, 1148)
    s.add(
        f'<g id="{s.id("beam")}">'
        f'<rect x="270" y="1140" width="540" height="16" rx="8" fill="#e2e8f0"/>'
        # Left: Checkmark badge
        f'<line x1="310" y1="1156" x2="310" y2="1220" stroke="#94a3b8" stroke-width="5"/>'
        f'<circle cx="310" cy="1265" r="56" fill="{HEX_CARD}" stroke="{HEX_GREEN}" stroke-width="6"/>'
        f'<path d="M284 1265 L302 1283 L338 1246" fill="none" stroke="{HEX_GREEN}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>'
        # Right: Cross-check test tube
        f'<line x1="770" y1="1156" x2="770" y2="1220" stroke="#94a3b8" stroke-width="5"/>'
        f'<circle cx="770" cy="1265" r="56" fill="{HEX_CARD}" stroke="{HEX_YEL}" stroke-width="6"/>'
        f'<rect x="756" y="1228" width="28" height="66" rx="14" fill="none" stroke="#fff" stroke-width="5"/>'
        f'<rect x="760" y="1262" width="20" height="28" rx="9" fill="{HEX_CYAN}"/>'
        f'<path d="M792 1236 L810 1254 M810 1236 L792 1254" stroke="{HEX_RED}" stroke-width="6" stroke-linecap="round"/>'
        f'</g>'
    )
    # Start tipped left (-11 deg), then tip right (+12 deg) when reveal hits
    s.from_to("beam", {"opacity": 0, "rotation": -11, "svgOrigin": "540 1148"},
              {"opacity": 1, "rotation": -11, "svgOrigin": "540 1148"}, at=0.2, dur=0.4)
    tip_t = d * 0.52
    s.to("beam", {"rotation": 12, "svgOrigin": "540 1148"}, at=tip_t, dur=0.7, ease="back.out(1.6)")
    s.loop("beam", {"rotation": 9, "svgOrigin": "540 1148"}, 0.7, at=tip_t + 0.75)
    s.loop("halo", {"scale": 1.06, "svgOrigin": f"{cx} {cy}"}, 0.8, at=0.8)
    return s.build()


def scene_6(p, d, a, sc):
    """29-34s REAL_WORLD_APPLICATION
    VO: That mindset builds vaccines, safer bridges, and the screen you are watching right now.
    Direction: A vial icon, a suspension bridge silhouette, and a glowing phone frame rise sequentially from a single blueprint grid line.
    """
    s = Scene(p, d, a)
    # Subtle blueprint grid lines
    grid = "".join(
        f'<line x1="80" y1="{y}" x2="1000" y2="{y}" stroke="rgba(56,189,248,0.12)" stroke-width="2"/>'
        for y in range(520, 1220, 110)
    )
    s.add(grid)

    # Main blueprint baseline
    s.add(
        f'<line id="{s.id("base")}" x1="90" y1="1190" x2="990" y2="1190" '
        f'stroke="{HEX_CYAN}" stroke-width="8" stroke-linecap="round" stroke-dasharray="900" stroke-dashoffset="900" {s.glow}/>'
    )
    s.draw("base", 900, at=0.05, dur=0.45)

    # 1. Vaccine vial (left: x=220)
    s.add(
        f'<g id="{s.id("vial")}">'
        f'<rect x="175" y="885" width="90" height="295" rx="22" fill="{HEX_CARD}" stroke="#e2e8f0" stroke-width="7"/>'
        f'<rect x="190" y="845" width="60" height="40" rx="8" fill="#94a3b8"/>'
        f'<rect x="187" y="1020" width="66" height="145" rx="14" fill="{HEX_GREEN}" opacity="0.85"/>'
        f'<path d="M220 935 V975 M200 955 H240" stroke="{HEX_CYAN}" stroke-width="9" stroke-linecap="round"/>'
        f'</g>'
    )
    s.enter("vial", {"y": 180, "scaleY": 0.2, "transformOrigin": "50% 100%"}, at=0.32, dur=0.55, ease="back.out(1.4)")

    # 2. Suspension bridge silhouette (center: x=540)
    s.add(
        f'<g id="{s.id("bridge")}">'
        f'<rect x="370" y="1145" width="340" height="18" rx="6" fill="#e2e8f0"/>'
        f'<rect x="435" y="890" width="22" height="290" rx="6" fill="#cbd5e1"/>'
        f'<rect x="623" y="890" width="22" height="290" rx="6" fill="#cbd5e1"/>'
        f'<path d="M370 1145 Q410 1000 446 900 Q540 1080 634 900 Q670 1000 710 1145" '
        f'fill="none" stroke="{HEX_YEL}" stroke-width="7" stroke-linecap="round"/>'
        f'<line x1="490" y1="965" x2="490" y2="1145" stroke="{HEX_CYAN}" stroke-width="4"/>'
        f'<line x1="540" y1="990" x2="540" y2="1145" stroke="{HEX_CYAN}" stroke-width="4"/>'
        f'<line x1="590" y1="965" x2="590" y2="1145" stroke="{HEX_CYAN}" stroke-width="4"/>'
        f'</g>'
    )
    s.enter("bridge", {"y": 180, "scaleY": 0.2, "transformOrigin": "50% 100%"}, at=d * 0.34, dur=0.55, ease="back.out(1.4)")

    # 3. Glowing phone frame (right: x=855)
    s.add(
        f'<g id="{s.id("screen")}" {s.glow}>'
        f'<rect x="765" y="790" width="180" height="390" rx="30" fill="{HEX_CARD}" stroke="{HEX_CYAN}" stroke-width="8"/>'
        f'<rect x="787" y="830" width="136" height="305" rx="16" fill="rgba(56,189,248,0.18)"/>'
        f'<polygon points="838,950 838,1010 886,980" fill="{HEX_YEL}"/>'
        f'</g>'
    )
    s.enter("screen", {"y": 180, "scaleY": 0.2, "transformOrigin": "50% 100%"}, at=d * 0.58, dur=0.55, ease="back.out(1.4)")

    # Gentle float at the end
    s.loop("vial", {"y": -10}, 0.85, at=d * 0.65)
    s.loop("bridge", {"y": -8}, 0.95, at=d * 0.7)
    s.loop("screen", {"y": -12}, 0.8, at=d * 0.78)
    return s.build()


def scene_7(p, d, a, sc):
    """34-38s STRONG_CLOSING
    VO: Don't stop at old answers—test the unknown, and build what comes next.
    Direction: Next-episode card.
    """
    s = Scene(p, d, a)
    cx, cy = 540, 880
    # Outer glowing card
    s.add(
        f'<rect id="{s.id("card")}" x="140" y="610" width="800" height="540" rx="40" '
        f'fill="{HEX_CARD}" stroke="{HEX_CYAN}" stroke-width="6" {s.glow}/>'
    )
    s.enter("card", {"scale": 0.82, "svgOrigin": f"{cx} {cy}"}, at=0.1, dur=0.45, ease="back.out(1.4)")

    s.text("next", 540, 730, "NEXT EPISODE", 38, BLUE, 800)
    s.text("title1", 540, 850, "Double-Blind Tests", 58, WHITE, 900)
    s.text("title2", 540, 930, "vs. Gut Instinct", 54, YEL, 900)
    s.enter("next", {"y": -20}, at=0.25, dur=0.35)
    s.enter("title1", {"y": 24}, at=0.4, dur=0.4)
    s.enter("title2", {"y": 24}, at=0.55, dur=0.4)

    s.arrow("go", 450, 1045, 630, 1045, GREEN, 12)
    s.enter("go", {"x": -40}, at=0.7, dur=0.4)
    s.loop("go", {"x": 22}, 0.55, at=1.1)
    return s.build()
