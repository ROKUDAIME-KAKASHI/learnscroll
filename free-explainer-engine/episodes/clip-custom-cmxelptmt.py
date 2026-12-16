"""Bespoke animations for clip-custom-cmxelptmt: Symbolism vs. Connectionism in AI

One function per scene, written from that scene's visual direction. Kit and rules: engine/visuals/kit.py
"""
from engine.visuals.kit import BLUE, GREEN, ORANGE, RED, WHITE, YEL, Scene, math  # noqa: F401

HEX_ICE = "#38bdf8"
HEX_FROST = "#bae6fd"
HEX_SLATE = "#1e293b"
HEX_BLUE = "#60a5fa"
HEX_GREEN = "#34d399"
HEX_YEL = "#facc15"
HEX_ORANGE = "#f97316"
HEX_RED = "#ef4444"


def scene_1(p, d, a, sc):
    """0-4s HOOK
    VO: One 1969 book actually froze neural networks for over a decade.
    Direction: A glowing neural network web freezes and cracks into ice shards as a `1969` book slams shut over it.
    """
    s = Scene(p, d, a)
    # Glowing neural network web in background
    layers = [
        [(230, 740), (230, 920), (230, 1100)],
        [(540, 680), (540, 920), (540, 1160)],
        [(850, 780), (850, 1060)],
    ]
    edges = []
    for li in range(len(layers) - 1):
        for idx_a, (x1, y1) in enumerate(layers[li]):
            for idx_b, (x2, y2) in enumerate(layers[li + 1]):
                eid = f"e{li}_{idx_a}_{idx_b}"
                edges.append(eid)
                s.add(f'<line id="{s.id(eid)}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" '
                      f'stroke="{HEX_YEL}" stroke-width="5" opacity="0.75" {s.glow}/>')
                s.enter(eid, {"opacity": 0}, at=0.05, dur=0.3)

    nodes = []
    for li, col in enumerate(layers):
        for ni, (nx, ny) in enumerate(col):
            nid = f"n{li}_{ni}"
            nodes.append((nid, nx, ny))
            s.add(f'<circle id="{s.id(nid)}" cx="{nx}" cy="{ny}" r="24" fill="{HEX_ORANGE}" stroke="#fff" stroke-width="4" {s.glow}/>')
            s.enter(nid, {"scale": 0.2, "svgOrigin": f"{nx} {ny}"}, at=0.05 + li * 0.08, dur=0.3)

    # Frost freeze sweep
    freeze_at = d * 0.28
    for eid in edges:
        s.to(eid, {"stroke": HEX_ICE, "opacity": 0.45}, at=freeze_at, dur=0.35)
    for nid, _, _ in nodes:
        s.to(nid, {"fill": HEX_FROST, "stroke": HEX_ICE}, at=freeze_at, dur=0.35)

    # 1969 book slams shut over the frozen web
    slam_at = d * 0.48
    s.add(
        f'<g id="{s.id("book")}" opacity="0">'
        f'<rect x="330" y="670" width="420" height="520" rx="22" fill="{HEX_SLATE}" stroke="{HEX_FROST}" stroke-width="10"/>'
        f'<rect x="330" y="670" width="54" height="520" rx="12" fill="#0f172a" stroke="{HEX_ICE}" stroke-width="4"/>'
        f'<rect x="420" y="750" width="280" height="8" rx="4" fill="rgba(186,230,253,0.4)"/>'
        f'<rect x="420" y="1090" width="280" height="8" rx="4" fill="rgba(186,230,253,0.4)"/>'
        f'</g>'
    )
    s.text("yr", 565, 945, "1969", 96, WHITE, 900)
    s.set("yr", {"opacity": 0}, 0)
    s.from_to("book", {"y": -280, "scale": 1.25, "opacity": 0, "svgOrigin": "540 930"},
              {"y": 0, "scale": 1, "opacity": 1, "svgOrigin": "540 930"}, at=slam_at, dur=0.35, ease="power4.in")
    s.from_to("yr", {"y": -280, "scale": 1.25, "opacity": 0, "svgOrigin": "540 930"},
              {"y": 0, "scale": 1, "opacity": 1, "svgOrigin": "540 930"}, at=slam_at, dur=0.35, ease="power4.in")

    # Ice shards crack outward on impact
    shards = [
        (310, 660, -90, -90, "240,660 280,610 315,675"),
        (780, 670, 95, -85, "770,670 835,620 805,695"),
        (290, 1170, -100, 80, "275,1160 225,1215 305,1200"),
        (790, 1180, 95, 85, "785,1170 855,1220 770,1210"),
        (540, 620, 0, -105, "520,635 540,560 565,635"),
        (540, 1240, 0, 105, "515,1225 540,1295 565,1225"),
    ]
    for i, (sx, sy, dx, dy, pts) in enumerate(shards):
        sid = f"sh{i}"
        s.add(f'<polygon id="{s.id(sid)}" points="{pts}" fill="{HEX_FROST}" stroke="{HEX_ICE}" stroke-width="3" opacity="0" {s.glow}/>')
        s.from_to(sid, {"x": 0, "y": 0, "scale": 0.4, "opacity": 0, "svgOrigin": f"{sx} {sy}"},
                  {"x": dx, "y": dy, "scale": 1.15, "opacity": 0.95, "svgOrigin": f"{sx} {sy}"},
                  at=slam_at + 0.28, dur=0.45, ease="power2.out")
        s.loop(sid, {"y": dy + (12 if i % 2 == 0 else -12), "opacity": 0.65}, 0.7, at=slam_at + 0.75)

    return s.build()


def scene_2(p, d, a, sc):
    """4-9s RELATABLE_CONNECTION
    VO: Today, your phone recognizes faces and answers questions without anyone coding every rule.
    Direction: A smartphone screen scans a moving face outline and streams chat bubbles across the frame.
    """
    s = Scene(p, d, a)
    # Smartphone body (left-center)
    s.add(
        f'<g id="{s.id("phone")}">'
        f'<rect x="140" y="500" width="440" height="840" rx="48" fill="#0f172a" stroke="rgba(255,255,255,0.88)" stroke-width="10"/>'
        f'<rect x="166" y="546" width="388" height="748" rx="30" fill="#1e293b"/>'
        f'<rect x="300" y="562" width="120" height="16" rx="8" fill="rgba(255,255,255,0.22)"/>'
        f'</g>'
    )
    s.enter("phone", {"y": 60}, at=0.05, dur=0.5)

    # Moving face outline inside screen
    s.add(
        f'<g id="{s.id("face")}">'
        f'<ellipse cx="360" cy="790" rx="88" ry="112" fill="none" stroke="{HEX_BLUE}" stroke-width="7"/>'
        f'<circle cx="326" cy="768" r="10" fill="{HEX_BLUE}"/>'
        f'<circle cx="394" cy="768" r="10" fill="{HEX_BLUE}"/>'
        f'<path d="M326 832 Q360 864 394 832" fill="none" stroke="{HEX_BLUE}" stroke-width="7" stroke-linecap="round"/>'
        f'</g>'
    )
    # Corner scan brackets
    s.add(
        f'<g id="{s.id("brk")}" stroke="{HEX_GREEN}" stroke-width="7" fill="none" stroke-linecap="round">'
        f'<path d="M238 690 V652 H276"/><path d="M444 652 H482 V690"/>'
        f'<path d="M238 890 V928 H276"/><path d="M444 928 H482 V890"/>'
        f'</g>'
    )
    # Scanning laser line
    s.add(f'<line id="{s.id("scan")}" x1="230" y1="670" x2="490" y2="670" stroke="{HEX_GREEN}" stroke-width="6" {s.glow}/>')
    s.enter("face", {"scale": 0.4, "svgOrigin": "360 790"}, at=0.2, dur=0.45)
    s.enter("brk", {"scale": 1.2, "svgOrigin": "360 790"}, at=0.3, dur=0.4)
    s.loop("face", {"x": 14, "rotation": 4, "svgOrigin": "360 790"}, 1.1, at=0.6)
    s.loop("scan", {"y": 240}, 0.85, at=0.4)

    # Face verified badge
    s.icon("check", "fok", 360, 1005, 84, GREEN)
    s.enter("fok", {"scale": 0.2, "svgOrigin": "360 1005"}, at=d * 0.42, dur=0.35, ease="back.out(2.5)")

    # Streaming chat bubbles across the right side
    bubbles = [
        ("b1", 610, 620, 320, 96, HEX_BLUE, "Ask AI...", d * 0.35),
        ("b2", 550, 760, 380, 110, HEX_GREEN, "Answer ready", d * 0.52),
        ("b3", 620, 920, 310, 96, HEX_YEL, "No hard rules", d * 0.68),
    ]
    for bid, bx, by, bw, bh, col, lbl, bat in bubbles:
        s.add(
            f'<g id="{s.id(bid)}">'
            f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="28" fill="rgba(15,23,42,0.92)" stroke="{col}" stroke-width="6"/>'
            f'</g>'
        )
        txt_col = WHITE if col != HEX_YEL else YEL
        s.text(bid + "t", bx + bw / 2, by + bh / 2 + 12, lbl, 34, txt_col, 800)
        s.enter(bid, {"x": 80, "y": 40, "scale": 0.7, "svgOrigin": f"{bx + bw / 2} {by + bh / 2}"}, at=bat, dur=0.45, ease="back.out(1.8)")
        s.enter(bid + "t", {"x": 80, "y": 40, "scale": 0.7, "svgOrigin": f"{bx + bw / 2} {by + bh / 2}"}, at=bat, dur=0.45, ease="back.out(1.8)")
        s.loop(bid, {"y": -14}, 1.0, at=bat + 0.5)
        s.loop(bid + "t", {"y": -14}, 1.0, at=bat + 0.5)

    return s.build()


def _gear_path(cx, cy, r_outer, r_inner, teeth=8):
    pts = []
    for i in range(teeth * 2):
        ang = i * math.pi / teeth
        r = r_outer if i % 2 == 0 else r_inner
        pts.append(f"{cx + r * math.cos(ang):.1f},{cy + r * math.sin(ang):.1f}")
    return f'M{" L".join(pts)} Z'


def scene_3(p, d, a, sc):
    """9-14s CURIOSITY_BUILD_UP
    VO: How did AI jump from rigid logic rules to machines that learn themselves?
    Direction: A rigid flowchart of locked gears morphs into a pulsing, self-wiring web of nodes.
    """
    s = Scene(p, d, a)
    # Left/Top-half: rigid flowchart of locked gears
    s.add(
        f'<g id="{s.id("flow")}">'
        f'<rect x="140" y="540" width="220" height="90" rx="12" fill="rgba(148,163,184,0.18)" stroke="#94a3b8" stroke-width="6"/>'
        f'<rect x="140" y="730" width="220" height="90" rx="12" fill="rgba(148,163,184,0.18)" stroke="#94a3b8" stroke-width="6"/>'
        f'<path d="M250 630 V730" stroke="#94a3b8" stroke-width="6"/>'
        f'<path id="{s.id("g1")}" d="{_gear_path(200, 960, 64, 46)}" fill="none" stroke="{HEX_RED}" stroke-width="8"/>'
        f'<circle cx="200" cy="960" r="18" fill="{HEX_RED}"/>'
        f'<path id="{s.id("g2")}" d="{_gear_path(315, 1020, 56, 40)}" fill="none" stroke="{HEX_ORANGE}" stroke-width="8"/>'
        f'<circle cx="315" cy="1020" r="16" fill="{HEX_ORANGE}"/>'
        f'</g>'
    )
    s.text("f1", 250, 598, "IF RULE", 34, WHITE, 800)
    s.text("f2", 250, 788, "LOCKED", 34, RED, 800)
    s.enter("flow", {"x": -50}, at=0.05, dur=0.4)
    s.enter("f1", {"x": -50}, at=0.05, dur=0.4)
    s.enter("f2", {"x": -50}, at=0.1, dur=0.4)
    # Gears jitter as if stuck
    s.from_to("g1", {"rotation": -6, "svgOrigin": "200 960"}, {"rotation": 6, "repeat": 5, "yoyo": True, "svgOrigin": "200 960"}, at=0.5, dur=0.12, ease="none")
    s.from_to("g2", {"rotation": 6, "svgOrigin": "315 1020"}, {"rotation": -6, "repeat": 5, "yoyo": True, "svgOrigin": "315 1020"}, at=0.5, dur=0.12, ease="none")

    # Jump arrow from rigid rules to self-wiring web
    jump_at = d * 0.42
    s.arrow("jmp", 400, 820, 540, 820, YEL, width=10)
    s.enter("jmp", {"scaleX": 0, "transformOrigin": "0% 50%"}, at=jump_at, dur=0.4)

    # Fade/dim rigid side as the web takes over
    s.to("flow", {"opacity": 0.28, "scale": 0.9, "svgOrigin": "250 800"}, at=jump_at + 0.2, dur=0.5)
    s.to("f1", {"opacity": 0.28}, at=jump_at + 0.2, dur=0.5)
    s.to("f2", {"opacity": 0.28}, at=jump_at + 0.2, dur=0.5)

    # Right: pulsing, self-wiring web of nodes
    web_nodes = [
        (630, 620), (630, 860), (630, 1100),
        (800, 720), (800, 990),
        (940, 860),
    ]
    web_edges = [
        (0, 3), (0, 4), (1, 3), (1, 4), (2, 3), (2, 4),
        (3, 5), (4, 5),
    ]
    for ei, (u, v) in enumerate(web_edges):
        x1, y1 = web_nodes[u]
        x2, y2 = web_nodes[v]
        length = math.hypot(x2 - x1, y2 - y1)
        eid = f"we{ei}"
        s.add(f'<line id="{s.id(eid)}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" '
              f'stroke="{HEX_GREEN}" stroke-width="6" stroke-dasharray="{length:.1f}" stroke-dashoffset="{length:.1f}" {s.glow}/>')
        s.draw(eid, length, at=jump_at + 0.25 + ei * 0.08, dur=0.45)

    for ni, (nx, ny) in enumerate(web_nodes):
        nid = f"wn{ni}"
        s.add(f'<circle id="{s.id(nid)}" cx="{nx}" cy="{ny}" r="26" fill="{HEX_BLUE}" stroke="#fff" stroke-width="5" {s.glow}/>')
        s.enter(nid, {"scale": 0.1, "svgOrigin": f"{nx} {ny}"}, at=jump_at + 0.15 + ni * 0.07, dur=0.35, ease="back.out(2)")
        s.loop(nid, {"scale": 1.18, "svgOrigin": f"{nx} {ny}"}, 0.55, at=jump_at + 0.9 + (ni % 3) * 0.15)

    return s.build()


def scene_4(p, d, a, sc):
    """14-23s CORE_EXPLANATION
    VO: Two rival ideas split AI. Symbolism programmed explicit if-then rules into 1970s expert systems. Connectionism wired artificial neurons to learn patterns directly from data.
    Direction: Split screen: on the left, `1970s` if-then logic blocks stack into a rigid tree; on the right, layered neuron nodes light up as data points flow through.
    """
    s = Scene(p, d, a)
    # Split screen divider
    s.add(f'<line id="{s.id("div")}" x1="540" y1="450" x2="540" y2="1400" stroke="rgba(255,255,255,0.28)" stroke-width="5" stroke-dasharray="16 14"/>')
    s.enter("div", {"scaleY": 0, "transformOrigin": "50% 0%"}, at=0.1, dur=0.5)

    # LEFT: Symbolism (1970s) rigid if-then tree
    s.text("sym", 270, 500, "Symbolism", 44, ORANGE, 900)
    s.text("s70", 270, 555, "1970s", 36, WHITE, 700)
    s.enter("sym", {"y": -20}, at=0.2, dur=0.4)
    s.enter("s70", {"y": -20}, at=0.3, dur=0.4)

    tree_boxes = [
        ("tb0", 170, 620, 200, 76, "IF X = 1", d * 0.22),
        ("tb1", 80, 810, 170, 72, "THEN A", d * 0.30),
        ("tb2", 290, 810, 170, 72, "ELSE B", d * 0.34),
        ("tb3", 80, 1000, 170, 72, "RULE 1", d * 0.40),
        ("tb4", 290, 1000, 170, 72, "RULE 2", d * 0.44),
    ]
    tree_lines = [
        ("tl0", "M270 696 V750 H165 V810", 220, d * 0.27),
        ("tl1", "M270 696 V750 H375 V810", 220, d * 0.31),
        ("tl2", "M165 882 V1000", 120, d * 0.37),
        ("tl3", "M375 882 V1000", 120, d * 0.41),
    ]
    for lid, path_d, plen, lat in tree_lines:
        s.add(f'<path id="{s.id(lid)}" d="{path_d}" fill="none" stroke="{HEX_ORANGE}" stroke-width="6" '
              f'stroke-dasharray="{plen}" stroke-dashoffset="{plen}"/>')
        s.draw(lid, plen, at=lat, dur=0.35)

    for bid, bx, by, bw, bh, lbl, bat in tree_boxes:
        s.add(f'<rect id="{s.id(bid)}" x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="12" '
              f'fill="rgba(249,115,22,0.16)" stroke="{HEX_ORANGE}" stroke-width="5"/>')
        s.text(bid + "t", bx + bw / 2, by + bh / 2 + 11, lbl, 30, WHITE, 800)
        s.enter(bid, {"scale": 0.4, "svgOrigin": f"{bx + bw / 2} {by + bh / 2}"}, at=bat, dur=0.35, ease="back.out(1.7)")
        s.enter(bid + "t", {"scale": 0.4, "svgOrigin": f"{bx + bw / 2} {by + bh / 2}"}, at=bat, dur=0.35, ease="back.out(1.7)")

    # RIGHT: Connectionism (layered neuron nodes + flowing data points)
    con_at = d * 0.50
    s.text("con", 810, 500, "Connectionism", 42, BLUE, 900)
    s.text("dat", 810, 555, "Data patterns", 34, GREEN, 700)
    s.enter("con", {"y": -20}, at=con_at, dur=0.4)
    s.enter("dat", {"y": -20}, at=con_at + 0.1, dur=0.4)

    clayers = [
        [(620, 680), (620, 840), (620, 1000)],
        [(790, 640), (790, 780), (790, 920), (790, 1060)],
        [(960, 750), (960, 950)],
    ]
    for li in range(len(clayers) - 1):
        for i1, (x1, y1) in enumerate(clayers[li]):
            for i2, (x2, y2) in enumerate(clayers[li + 1]):
                eid = f"ce{li}_{i1}_{i2}"
                s.add(f'<line id="{s.id(eid)}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" '
                      f'stroke="rgba(96,165,250,0.45)" stroke-width="4"/>')
                s.enter(eid, {"opacity": 0}, at=con_at + 0.15 + li * 0.15, dur=0.35)

    for li, col in enumerate(clayers):
        for ni, (nx, ny) in enumerate(col):
            nid = f"cn{li}_{ni}"
            s.add(f'<circle id="{s.id(nid)}" cx="{nx}" cy="{ny}" r="22" fill="#1e293b" stroke="{HEX_BLUE}" stroke-width="5"/>')
            s.enter(nid, {"scale": 0.2, "svgOrigin": f"{nx} {ny}"}, at=con_at + 0.1 + li * 0.15, dur=0.35)
            # Light up as data passes through
            lit_at = con_at + 0.6 + li * 0.55
            s.to(nid, {"fill": HEX_GREEN, "stroke": "#fff"}, at=lit_at, dur=0.35)
            s.loop(nid, {"scale": 1.15, "svgOrigin": f"{nx} {ny}"}, 0.6, at=lit_at + 0.4 + ni * 0.08)

    # Flowing data points from left to right across the right panel
    for pi in range(4):
        py0 = 680 + (pi % 3) * 160
        py1 = 750 + (pi % 2) * 200
        pid = f"dp{pi}"
        s.add(f'<circle id="{s.id(pid)}" cx="585" cy="{py0}" r="11" fill="{HEX_YEL}" {s.glow}/>')
        s.from_to(pid, {"x": 0, "y": 0, "opacity": 0},
                  {"x": 385, "y": py1 - py0, "opacity": 1, "repeat": 2, "repeatDelay": 0.15},
                  at=con_at + 0.45 + pi * 0.22, dur=1.1, ease="power1.inOut")

    return s.build()


def scene_5(p, d, a, sc):
    """23-29s THE_BIG_REVEAL
    VO: Here's the twist: 1986 backpropagation revived neural networks, and 2012 AlexNet proved deep learning worked.
    Direction: Backward-flowing `1986` error waves re-ignite dim neuron weights, then surge into a `2012` deep-layer stack classifying an image.
    """
    s = Scene(p, d, a)
    # TOP: 1986 Backpropagation (backward error waves re-ignite dim weights)
    s.text("y86", 200, 520, "1986", 58, ORANGE, 900)
    s.text("bp", 420, 520, "Backprop", 40, WHITE, 800)
    s.enter("y86", {"x": -30}, at=0.1, dur=0.35)
    s.enter("bp", {"x": -20}, at=0.2, dur=0.35)

    bp_layers = [
        [(230, 620), (230, 780)],
        [(540, 600), (540, 700), (540, 800)],
        [(850, 700)],
    ]
    bp_edges = []
    for li in range(len(bp_layers) - 1):
        for i1, (x1, y1) in enumerate(bp_layers[li]):
            for i2, (x2, y2) in enumerate(bp_layers[li + 1]):
                eid = f"be{li}_{i1}_{i2}"
                bp_edges.append((eid, li, x1, y1, x2, y2))
                s.add(f'<line id="{s.id(eid)}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#475569" stroke-width="5"/>')

    bp_nodes = []
    for li, col in enumerate(bp_layers):
        for ni, (nx, ny) in enumerate(col):
            nid = f"bn{li}_{ni}"
            bp_nodes.append((nid, li, nx, ny))
            s.add(f'<circle id="{s.id(nid)}" cx="{nx}" cy="{ny}" r="22" fill="#1e293b" stroke="#64748b" stroke-width="5"/>')

    # Backward error waves (right to left)
    for wi in range(2):
        wy = 650 + wi * 100
        wid = f"wave{wi}"
        s.add(f'<circle id="{s.id(wid)}" cx="850" cy="{wy}" r="14" fill="{HEX_ORANGE}" {s.glow}/>')
        s.from_to(wid, {"x": 0, "opacity": 0}, {"x": -620, "opacity": 1}, at=0.4 + wi * 0.25, dur=1.2, ease="power2.inOut")

    # Re-ignite right-to-left: li=2 -> li=1 -> li=0
    for eid, li, x1, y1, x2, y2 in bp_edges:
        ign_at = 0.7 + (1 - li) * 0.45
        s.to(eid, {"stroke": HEX_YEL, "strokeWidth": 7}, at=ign_at, dur=0.35)
    for nid, li, nx, ny in bp_nodes:
        ign_at = 0.55 + (2 - li) * 0.45
        s.to(nid, {"fill": HEX_GREEN, "stroke": "#fff"}, at=ign_at, dur=0.35)

    # BOTTOM: 2012 AlexNet deep-layer stack classifying an image
    alex_at = d * 0.48
    s.text("y12", 200, 960, "2012", 58, BLUE, 900)
    s.text("ax", 420, 960, "AlexNet", 40, WHITE, 800)
    s.enter("y12", {"x": -30}, at=alex_at, dur=0.35)
    s.enter("ax", {"x": -20}, at=alex_at + 0.1, dur=0.35)

    # Input image box on left
    s.add(
        f'<g id="{s.id("img")}">'
        f'<rect x="120" y="1060" width="140" height="140" rx="18" fill="rgba(96,165,250,0.18)" stroke="{HEX_BLUE}" stroke-width="6"/>'
        f'<path d="M145 1170 L180 1125 L210 1155 L235 1130 L245 1170 Z" fill="{HEX_BLUE}"/>'
        f'<circle cx="170" cy="1100" r="12" fill="{HEX_YEL}"/>'
        f'</g>'
    )
    s.enter("img", {"scale": 0.4, "svgOrigin": "190 1130"}, at=alex_at + 0.1, dur=0.35)

    # 5 deep layers lighting up sequentially
    for k in range(5):
        lx = 320 + k * 84
        lh = 190 - k * 18
        ly = 1130 - lh / 2
        lid = f"dl{k}"
        s.add(f'<rect id="{s.id(lid)}" x="{lx}" y="{ly:.0f}" width="44" height="{lh:.0f}" rx="10" '
              f'fill="rgba(52,211,153,0.18)" stroke="{HEX_BLUE}" stroke-width="5"/>')
        s.enter(lid, {"scaleY": 0, "transformOrigin": "50% 50%"}, at=alex_at + 0.25 + k * 0.16, dur=0.3)
        s.to(lid, {"fill": HEX_GREEN, "stroke": "#fff"}, at=alex_at + 0.4 + k * 0.16, dur=0.25)
        s.loop(lid, {"opacity": 0.65}, 0.5, at=alex_at + 1.2 + k * 0.08)

    # Output classification check
    s.icon("check", "cls", 880, 1130, 110, GREEN)
    s.enter("cls", {"scale": 0.2, "svgOrigin": "880 1130"}, at=alex_at + 1.1, dur=0.4, ease="back.out(2.5)")
    s.loop("cls", {"scale": 1.12, "svgOrigin": "880 1130"}, 0.6, at=alex_at + 1.6)

    return s.build()


def scene_6(p, d, a, sc):
    """29-34s REAL_WORLD_APPLICATION
    VO: That connectionist leap now powers ChatGPT, facial recognition, and voice assistants on massive datasets.
    Direction: Three glowing data streams feed a central neural core that branches out into face-scan, voice-wave, and chat icons.
    """
    s = Scene(p, d, a)
    cx, cy = 500, 920

    # Three glowing data streams feeding the central core from the left
    stream_ys = [680, 920, 1160]
    stream_cols = [HEX_BLUE, HEX_GREEN, HEX_YEL]
    for i, (sy, col) in enumerate(zip(stream_ys, stream_cols)):
        mid_y = sy - 8 if sy == cy else sy
        path_d = f"M110 {sy} C260 {mid_y} 330 {cy} {cx - 70} {cy}"
        sid = f"st{i}"
        s.add(f'<path id="{s.id(sid)}" d="{path_d}" fill="none" stroke="{col}" stroke-width="7" '
              f'stroke-dasharray="440" stroke-dashoffset="440"/>')
        s.draw(sid, 440, at=0.15 + i * 0.12, dur=0.6)
        # Moving data packet
        pid = f"pk{i}"
        s.add(f'<circle id="{s.id(pid)}" cx="110" cy="{sy}" r="12" fill="{col}" {s.glow}/>')
        s.from_to(pid, {"x": 0, "y": 0, "opacity": 0},
                  {"x": cx - 180, "y": cy - sy, "opacity": 1, "repeat": 2, "repeatDelay": 0.2},
                  at=0.45 + i * 0.18, dur=0.9, ease="power1.inOut")

    # Central neural core
    s.add(
        f'<g id="{s.id("core")}">'
        f'<circle cx="{cx}" cy="{cy}" r="88" fill="rgba(96,165,250,0.18)" stroke="{HEX_BLUE}" stroke-width="8" {s.glow}/>'
        f'<circle cx="{cx}" cy="{cy}" r="52" fill="rgba(52,211,153,0.28)" stroke="{HEX_GREEN}" stroke-width="6"/>'
        f'<circle cx="{cx}" cy="{cy}" r="20" fill="{HEX_YEL}"/>'
        f'</g>'
    )
    s.enter("core", {"scale": 0.2, "svgOrigin": f"{cx} {cy}"}, at=0.25, dur=0.5, ease="back.out(2)")
    s.loop("core", {"scale": 1.09, "svgOrigin": f"{cx} {cy}"}, 0.7, at=0.8)

    # Branching out to 3 icons on the right: Face-scan, Voice-wave, Chat
    targets = [
        ("face", 830, 640, HEX_BLUE, "Face ID", d * 0.42),
        ("voice", 830, 920, HEX_GREEN, "Voice", d * 0.54),
        ("chat", 830, 1200, HEX_YEL, "ChatGPT", d * 0.66),
    ]
    for kind, tx, ty, col, lbl, tat in targets:
        bid = f"br_{kind}"
        bpath = f"M{cx + 75} {cy} C680 {cy} 680 {ty} {tx - 80} {ty}"
        s.add(f'<path id="{s.id(bid)}" d="{bpath}" fill="none" stroke="{col}" stroke-width="6" '
              f'stroke-dasharray="360" stroke-dashoffset="360"/>')
        s.draw(bid, 360, at=tat - 0.2, dur=0.45)

        gid = f"tg_{kind}"
        if kind == "face":
            inner = (f'<rect x="{tx - 60}" y="{ty - 60}" width="120" height="120" rx="24" fill="#0f172a" stroke="{col}" stroke-width="6"/>'
                     f'<circle cx="{tx}" cy="{ty - 8}" r="30" fill="none" stroke="{col}" stroke-width="5"/>'
                     f'<circle cx="{tx - 11}" cy="{ty - 14}" r="4" fill="{col}"/><circle cx="{tx + 11}" cy="{ty - 14}" r="4" fill="{col}"/>')
        elif kind == "voice":
            inner = (f'<rect x="{tx - 60}" y="{ty - 60}" width="120" height="120" rx="24" fill="#0f172a" stroke="{col}" stroke-width="6"/>'
                     f'<line x1="{tx - 24}" y1="{ty - 15}" x2="{tx - 24}" y2="{ty + 15}" stroke="{col}" stroke-width="8" stroke-linecap="round"/>'
                     f'<line x1="{tx}" y1="{ty - 32}" x2="{tx}" y2="{ty + 32}" stroke="{col}" stroke-width="8" stroke-linecap="round"/>'
                     f'<line x1="{tx + 24}" y1="{ty - 20}" x2="{tx + 24}" y2="{ty + 20}" stroke="{col}" stroke-width="8" stroke-linecap="round"/>')
        else:
            inner = (f'<rect x="{tx - 60}" y="{ty - 60}" width="120" height="120" rx="24" fill="#0f172a" stroke="{col}" stroke-width="6"/>'
                     f'<rect x="{tx - 34}" y="{ty - 24}" width="68" height="44" rx="12" fill="none" stroke="{col}" stroke-width="5"/>'
                     f'<polygon points="{tx - 12},{ty + 20} {tx - 22},{ty + 36} {tx + 4},{ty + 20}" fill="{col}"/>')
        s.add(f'<g id="{s.id(gid)}">{inner}</g>')
        s.text(gid + "l", tx, ty + 96, lbl, 34, WHITE, 800)
        s.enter(gid, {"scale": 0.3, "svgOrigin": f"{tx} {ty}"}, at=tat, dur=0.4, ease="back.out(2)")
        s.enter(gid + "l", {"y": 15}, at=tat + 0.08, dur=0.35)
        s.loop(gid, {"y": -10}, 0.8, at=tat + 0.5)

    return s.build()


def scene_7(p, d, a, sc):
    """34-38s STRONG_CLOSING
    VO: Rules started AI, but neural networks taught machines to learn.
    Direction: Next-episode card.
    """
    s = Scene(p, d, a)
    # Next-episode card
    s.add(
        f'<g id="{s.id("card")}">'
        f'<rect x="140" y="560" width="800" height="700" rx="40" fill="rgba(15,23,42,0.92)" stroke="{HEX_BLUE}" stroke-width="8" {s.glow}/>'
        f'<rect x="380" y="620" width="320" height="58" rx="29" fill="rgba(96,165,250,0.2)" stroke="{HEX_BLUE}" stroke-width="4"/>'
        f'</g>'
    )
    s.text("tag", 540, 661, "UP NEXT", 34, BLUE, 900)
    s.text("nxt", 540, 790, "Backpropagation", 64, WHITE, 900)
    s.text("sub", 540, 1140, "How networks learn", 40, GREEN, 800)

    # Mini neural graph in card center
    s.add(
        f'<g id="{s.id("mini")}">'
        f'<line x1="360" y1="920" x2="540" y2="870" stroke="{HEX_GREEN}" stroke-width="6"/>'
        f'<line x1="360" y1="920" x2="540" y2="990" stroke="{HEX_GREEN}" stroke-width="6"/>'
        f'<line x1="540" y1="870" x2="720" y2="930" stroke="{HEX_YEL}" stroke-width="6"/>'
        f'<line x1="540" y1="990" x2="720" y2="930" stroke="{HEX_YEL}" stroke-width="6"/>'
        f'<circle cx="360" cy="920" r="24" fill="{HEX_BLUE}" stroke="#fff" stroke-width="4"/>'
        f'<circle cx="540" cy="870" r="24" fill="{HEX_GREEN}" stroke="#fff" stroke-width="4"/>'
        f'<circle cx="540" cy="990" r="24" fill="{HEX_GREEN}" stroke="#fff" stroke-width="4"/>'
        f'<circle cx="720" cy="930" r="24" fill="{HEX_YEL}" stroke="#fff" stroke-width="4"/>'
        f'</g>'
    )
    s.arrow("go", 770, 1126, 860, 1126, YEL, width=9)

    s.enter("card", {"scale": 0.88, "y": 40, "svgOrigin": "540 910"}, at=0.05, dur=0.5, ease="back.out(1.4)")
    s.enter("tag", {"y": 20}, at=0.2, dur=0.35)
    s.enter("nxt", {"y": 20}, at=0.3, dur=0.4)
    s.enter("mini", {"scale": 0.4, "svgOrigin": "540 930"}, at=0.4, dur=0.45, ease="back.out(1.8)")
    s.enter("sub", {"y": 20}, at=0.55, dur=0.35)
    s.enter("go", {"x": -30}, at=0.65, dur=0.35)
    s.loop("mini", {"scale": 1.07, "svgOrigin": "540 930"}, 0.75, at=0.95)
    s.loop("go", {"x": 18}, 0.55, at=1.0)
    return s.build()
