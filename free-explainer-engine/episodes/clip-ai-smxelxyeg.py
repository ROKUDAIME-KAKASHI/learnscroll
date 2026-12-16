"""Bespoke animations for clip-ai-smxelxyeg: Symbolism vs. Connectionism in AI

One function per scene, written from that scene's visual direction. Kit and rules: engine/visuals/kit.py
"""
from engine.visuals.kit import BLUE, GREEN, ORANGE, RED, WHITE, YEL, Scene, math  # noqa: F401

HEX_CYAN = "#38bdf8"
HEX_ORANGE = "#fb923c"
HEX_GREEN = "#34d399"
HEX_RED = "#ef4444"
HEX_YEL = "#facc15"


def scene_1(p, d, a, sc):
    """0-4s HOOK
    VO: For 70 years, AI engineers have fought over two completely opposite brains.
    Direction: A glowing brain splits down the center as a `70`-year timeline ticks forward, revealing a crisp logic tree on the left and a pulsing neural web on the right.
    """
    s = Scene(p, d, a)

    # Top 70-year timeline bar (placed below episode title)
    s.add('<rect x="200" y="565" width="680" height="18" rx="9" fill="rgba(255,255,255,0.14)"/>'
          f'<rect id="{s.id("tfill")}" x="200" y="565" width="680" height="18" rx="9" fill="{HEX_YEL}"/>')
    s.set("tfill", {"scaleX": 0.02, "transformOrigin": "0% 50%"}, 0)
    s.to("tfill", {"scaleX": 1.0, "transformOrigin": "0% 50%"}, at=0.15, dur=max(1.5, d * 0.7), ease="power2.out")
    s.counter("yrs", 540, 535, 70, at=0.15, dur=max(1.5, d * 0.7), suffix=" yrs", size=54, color=YEL)

    # Left: crisp logic tree (revealed when brain splits)
    tree_lines = [
        (300, 790, 210, 910), (300, 790, 390, 910),
        (210, 910, 150, 1040), (210, 910, 270, 1040),
        (390, 910, 330, 1040), (390, 910, 450, 1040),
    ]
    tree_svg = "".join(
        f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{HEX_CYAN}" stroke-width="5" stroke-linecap="round"/>'
        for x1, y1, x2, y2 in tree_lines
    )
    tree_nodes = [(300, 790), (210, 910), (390, 910), (150, 1040), (270, 1040), (330, 1040), (450, 1040)]
    tree_svg += "".join(
        f'<rect x="{nx - 18}" y="{ny - 18}" width="36" height="36" rx="8" fill="#0f172a" stroke="{HEX_CYAN}" stroke-width="5"/>'
        for nx, ny in tree_nodes
    )
    s.add(f'<g id="{s.id("tree")}" opacity="0">{tree_svg}</g>')

    # Right: pulsing neural web (revealed when brain splits)
    web_nodes = [(720, 800), (860, 820), (670, 940), (790, 930), (920, 950), (730, 1070), (870, 1060)]
    web_edges = [(0, 2), (0, 3), (1, 3), (1, 4), (2, 3), (3, 4), (2, 5), (3, 5), (3, 6), (4, 6), (0, 1)]
    web_svg = "".join(
        f'<line x1="{web_nodes[i][0]}" y1="{web_nodes[i][1]}" x2="{web_nodes[j][0]}" y2="{web_nodes[j][1]}" '
        f'stroke="{HEX_ORANGE}" stroke-width="4" stroke-opacity="0.7"/>'
        for i, j in web_edges
    )
    web_svg += "".join(
        f'<circle cx="{nx}" cy="{ny}" r="18" fill="#0f172a" stroke="{HEX_ORANGE}" stroke-width="5"/>'
        for nx, ny in web_nodes
    )
    s.add(f'<g id="{s.id("web")}" opacity="0" {s.glow}>{web_svg}</g>')

    # Brain halves (initially joined at x=540, then split apart)
    s.add(
        f'<g id="{s.id("bl")}" {s.glow}>'
        f'<path d="M536 700 C410 700 320 790 320 920 C320 1060 400 1170 536 1170 Z" '
        f'fill="rgba(56,189,248,0.16)" stroke="{HEX_CYAN}" stroke-width="10" stroke-linejoin="round"/>'
        f'</g>'
        f'<g id="{s.id("br")}" {s.glow}>'
        f'<path d="M544 700 C670 700 760 790 760 920 C760 1060 680 1170 544 1170 Z" '
        f'fill="rgba(251,146,60,0.16)" stroke="{HEX_ORANGE}" stroke-width="10" stroke-linejoin="round"/>'
        f'</g>'
    )
    s.enter("bl", {"scale": 0.6, "svgOrigin": "540 935"}, at=0.05, dur=0.45, ease="back.out(1.6)")
    s.enter("br", {"scale": 0.6, "svgOrigin": "540 935"}, at=0.05, dur=0.45, ease="back.out(1.6)")

    # Split brain halves apart
    split_t = 0.65
    s.to("bl", {"x": -220, "opacity": 0.35}, at=split_t, dur=0.7, ease="power3.inOut")
    s.to("br", {"x": 220, "opacity": 0.35}, at=split_t, dur=0.7, ease="power3.inOut")

    # Reveal logic tree and neural web
    s.to("tree", {"opacity": 1}, at=split_t + 0.25, dur=0.5)
    s.to("web", {"opacity": 1}, at=split_t + 0.25, dur=0.5)
    s.loop("web", {"scale": 1.06, "svgOrigin": "795 935"}, cycle=0.75, at=split_t + 0.75)
    s.loop("tree", {"y": -8}, cycle=0.9, at=split_t + 0.75)

    s.text("lbl-l", 300, 1270, "Symbolic", 44, BLUE, 800)
    s.text("lbl-r", 785, 1270, "Connectionist", 44, ORANGE, 800)
    s.enter("lbl-l", {"y": 20}, at=split_t + 0.4, dur=0.4)
    s.enter("lbl-r", {"y": 20}, at=split_t + 0.4, dur=0.4)

    return s.build()


def scene_2(p, d, a, sc):
    """4-9s RELATABLE_CONNECTION
    VO: Every time your phone unlocks your face or plays chess, it picks a side.
    Direction: A smartphone screen scans a grid of facial landmarks on one half while a chess piece slides along branching move lines on the other.
    """
    s = Scene(p, d, a)
    s.add('<line x1="540" y1="470" x2="540" y2="1360" stroke="rgba(255,255,255,0.2)" stroke-width="4" stroke-dasharray="14 12"/>')

    # Left: Smartphone scanning facial landmarks
    s.add(f'<g id="{s.id("phone")}">'
          f'<rect x="120" y="550" width="300" height="580" rx="40" fill="rgba(15,23,42,0.92)" stroke="#e2e8f0" stroke-width="8"/>'
          f'<rect x="225" y="575" width="90" height="14" rx="7" fill="rgba(255,255,255,0.25)"/>'
          f'<ellipse cx="270" cy="830" rx="88" ry="118" fill="none" stroke="rgba(56,189,248,0.45)" stroke-width="4"/>'
          f'</g>')
    landmarks = [
        (232, 795), (308, 795), (270, 845),
        (235, 895), (270, 905), (305, 895),
        (205, 835), (335, 835), (270, 745),
    ]
    lm_edges = [(0, 1), (0, 2), (1, 2), (2, 3), (2, 4), (2, 5), (3, 4), (4, 5), (6, 0), (7, 1), (8, 0), (8, 1)]
    mesh = "".join(
        f'<line x1="{landmarks[i][0]}" y1="{landmarks[i][1]}" x2="{landmarks[j][0]}" y2="{landmarks[j][1]}" '
        f'stroke="{HEX_CYAN}" stroke-width="2.5" stroke-opacity="0.55"/>'
        for i, j in lm_edges
    )
    mesh += "".join(
        f'<circle cx="{lx}" cy="{ly}" r="7" fill="{HEX_CYAN}"/>'
        for lx, ly in landmarks
    )
    s.add(f'<g id="{s.id("mesh")}">{mesh}</g>')
    s.add(f'<rect id="{s.id("scan")}" x="145" y="690" width="250" height="8" rx="4" fill="{HEX_GREEN}" {s.glow}/>')
    s.icon("check", "unlock", 270, 640, 64, GREEN)
    s.set("unlock", {"opacity": 0, "scale": 0.4, "svgOrigin": "270 640"}, 0)

    s.enter("phone", {"y": 40}, at=0.1, dur=0.45)
    s.enter("mesh", {"opacity": 0}, at=0.35, dur=0.4)
    s.loop("scan", {"y": 270}, cycle=0.9, at=0.4)
    s.to("unlock", {"opacity": 1, "scale": 1, "svgOrigin": "270 640"}, at=d * 0.55, dur=0.35, ease="back.out(2.5)")
    s.text("lbl-f", 270, 1210, "Face Unlock", 40, BLUE, 800)
    s.enter("lbl-f", {"y": 20}, at=0.4, dur=0.4)

    # Right: Chess piece sliding along branching move lines
    bx, by, cs = 635, 560, 85
    board = ""
    for r in range(4):
        for c in range(4):
            col = "rgba(255,255,255,0.14)" if (r + c) % 2 == 0 else "rgba(255,255,255,0.04)"
            board += f'<rect x="{bx + c * cs}" y="{by + r * cs}" width="{cs}" height="{cs}" fill="{col}"/>'
    s.add(f'<g id="{s.id("board")}">{board}'
          f'<rect x="{bx}" y="{by}" width="{cs * 4}" height="{cs * 4}" fill="none" stroke="rgba(255,255,255,0.4)" stroke-width="5"/></g>')

    # Branching move lines from start (col 1, row 3) -> mid (col 2, row 1) -> target (col 3, row 0)
    p0 = (bx + 1.5 * cs, by + 3.5 * cs)
    p1 = (bx + 2.5 * cs, by + 1.5 * cs)
    p1_alt = (bx + 0.5 * cs, by + 1.5 * cs)
    p2 = (bx + 3.5 * cs, by + 0.5 * cs)
    p2_alt = (bx + 1.5 * cs, by + 0.5 * cs)
    s.add(
        f'<line id="{s.id("m1a")}" x1="{p0[0]}" y1="{p0[1]}" x2="{p1_alt[0]}" y2="{p1_alt[1]}" stroke="rgba(255,255,255,0.3)" stroke-width="5" stroke-dasharray="10 8"/>'
        f'<line id="{s.id("m1")}" x1="{p0[0]}" y1="{p0[1]}" x2="{p1[0]}" y2="{p1[1]}" stroke="{HEX_YEL}" stroke-width="7" stroke-linecap="round"/>'
        f'<line id="{s.id("m2a")}" x1="{p1[0]}" y1="{p1[1]}" x2="{p2_alt[0]}" y2="{p2_alt[1]}" stroke="rgba(255,255,255,0.3)" stroke-width="5" stroke-dasharray="10 8"/>'
        f'<line id="{s.id("m2")}" x1="{p1[0]}" y1="{p1[1]}" x2="{p2[0]}" y2="{p2[1]}" stroke="{HEX_YEL}" stroke-width="7" stroke-linecap="round"/>'
    )
    # Stylized geometric chess piece centered at p0
    s.add(
        f'<g id="{s.id("piece")}" {s.glow}>'
        f'<circle cx="{p0[0]}" cy="{p0[1] - 18}" r="16" fill="{HEX_ORANGE}"/>'
        f'<path d="M{p0[0] - 20} {p0[1] + 22} L{p0[0] - 10} {p0[1] - 4} L{p0[0] + 10} {p0[1] - 4} L{p0[0] + 20} {p0[1] + 22} Z" fill="{HEX_ORANGE}"/>'
        f'</g>'
    )
    s.enter("board", {"y": 40}, at=0.2, dur=0.45)
    s.enter("piece", {"scale": 0.4, "svgOrigin": f"{p0[0]} {p0[1]}"}, at=0.45, dur=0.35, ease="back.out(2)")
    s.enter("m1a", {"opacity": 0}, at=0.7, dur=0.3)
    s.enter("m1", {"opacity": 0}, at=0.8, dur=0.3)
    s.to("piece", {"x": p1[0] - p0[0], "y": p1[1] - p0[1]}, at=1.1, dur=0.7, ease="power2.inOut")
    s.enter("m2a", {"opacity": 0}, at=1.7, dur=0.3)
    s.enter("m2", {"opacity": 0}, at=1.8, dur=0.3)
    s.to("piece", {"x": p2[0] - p0[0], "y": p2[1] - p0[1]}, at=2.1, dur=0.7, ease="power2.inOut")
    s.loop("piece", {"scale": 1.12, "svgOrigin": f"{p0[0]} {p0[1]}"}, cycle=0.6, at=2.9)

    s.text("lbl-c", 805, 1210, "Chess Engine", 40, ORANGE, 800)
    s.enter("lbl-c", {"y": 20}, at=0.5, dur=0.4)
    return s.build()


def scene_3(p, d, a, sc):
    """9-14s CURIOSITY_BUILD_UP
    VO: One follows strict human rules, while the other learns from raw data. Which wins?
    Direction: Rigid rule blocks snap into a neat chain on the left while streams of raw data dots flow into an interconnected node mesh on the right.
    """
    s = Scene(p, d, a)

    # Left: Rigid rule blocks snapping into a neat chain
    labels = ["IF", "AND", "THEN", "OUT"]
    for i, lbl in enumerate(labels):
        by = 540 + i * 165
        bid = f"rb{i}"
        s.add(
            f'<g id="{s.id(bid)}">'
            f'<rect x="145" y="{by}" width="250" height="96" rx="14" fill="rgba(56,189,248,0.16)" stroke="{HEX_CYAN}" stroke-width="6"/>'
            f'</g>'
        )
        s.text(f"rbt{i}", 270, by + 62, lbl, 42, WHITE, 900)
        t_snap = 0.2 + i * 0.35
        s.enter(bid, {"y": -70, "scale": 0.85, "svgOrigin": f"270 {by + 48}"}, at=t_snap, dur=0.35, ease="back.out(2.2)")
        s.enter(f"rbt{i}", {"y": -70, "opacity": 0}, at=t_snap, dur=0.35, ease="back.out(2.2)")
        if i < 3:
            s.arrow(f"arr{i}", 270, by + 102, 270, by + 158, BLUE, 6)
            s.enter(f"arr{i}", {"scaleY": 0, "transformOrigin": "50% 0%"}, at=t_snap + 0.18, dur=0.25)

    # Right: Interconnected node mesh + streams of raw data dots
    layers = [
        [(690, 620), (690, 790), (690, 960), (690, 1130)],
        [(830, 705), (830, 875), (830, 1045)],
        [(955, 790), (955, 960)],
    ]
    mesh_lines = ""
    for l1, l2 in zip(layers, layers[1:]):
        for x1, y1 in l1:
            for x2, y2 in l2:
                mesh_lines += f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{HEX_ORANGE}" stroke-width="3" stroke-opacity="0.45"/>'
    s.add(f'<g id="{s.id("nmesh")}">{mesh_lines}</g>')
    for li, layer in enumerate(layers):
        for ni, (nx, ny) in enumerate(layer):
            nid = f"mn{li}_{ni}"
            s.add(f'<circle id="{s.id(nid)}" cx="{nx}" cy="{ny}" r="22" fill="#0f172a" stroke="{HEX_ORANGE}" stroke-width="5"/>')
            s.enter(nid, {"scale": 0.3, "svgOrigin": f"{nx} {ny}"}, at=0.3 + li * 0.25, dur=0.35, ease="back.out(2)")

    # Streaming raw data dots flowing into input layer
    for k in range(6):
        dy = 620 + (k % 4) * 170 + (15 if k >= 4 else -15)
        did = f"dot{k}"
        s.add(f'<circle id="{s.id(did)}" cx="530" cy="{dy}" r="11" fill="{HEX_YEL}" {s.glow}/>')
        s.from_to(did, {"x": 0, "opacity": 0}, {"x": 150, "opacity": 1}, at=0.5 + k * 0.25, dur=0.55, ease="power1.in")
        s.to(did, {"x": 300, "opacity": 0}, at=1.05 + k * 0.25, dur=0.45)

    s.loop("nmesh", {"opacity": 0.45}, cycle=0.6, at=1.2)

    # Question mark for "Which wins?"
    s.text("qmark", 540, 1340, "Which Wins?", 58, YEL, 900)
    s.enter("qmark", {"scale": 0.4, "svgOrigin": "540 1320"}, at=d * 0.68, dur=0.4, ease="back.out(2.5)")
    s.loop("qmark", {"scale": 1.08, "svgOrigin": "540 1320"}, cycle=0.5, at=d * 0.78)
    return s.build()


def scene_4(p, d, a, sc):
    """14-23s CORE_EXPLANATION
    VO: Symbolic AI uses explicit if-then logic, like a giant flowchart. Connectionism wires millions of weighted nodes together, tuning them through data instead of rules.
    Direction: An if-then flowchart lights up step by step on the left, then fades as millions of weighted connections brighten and adjust across layered neural nodes on the right.
    """
    s = Scene(p, d, a)
    t_mid = d * 0.45

    # Left: Explicit IF-THEN flowchart
    s.add(
        f'<g id="{s.id("fc")}">'
        f'<polygon id="{s.id("fc1")}" points="270,540 410,635 270,730 130,635" fill="rgba(56,189,248,0.14)" stroke="{HEX_CYAN}" stroke-width="6"/>'
        f'<line id="{s.id("fcl1")}" x1="130" y1="635" x2="175" y2="850" stroke="{HEX_CYAN}" stroke-width="6"/>'
        f'<line id="{s.id("fcl2")}" x1="410" y1="635" x2="365" y2="850" stroke="{HEX_CYAN}" stroke-width="6"/>'
        f'<rect id="{s.id("fc2")}" x="95" y="850" width="160" height="90" rx="14" fill="rgba(52,211,153,0.16)" stroke="{HEX_GREEN}" stroke-width="6"/>'
        f'<rect id="{s.id("fc3")}" x="285" y="850" width="160" height="90" rx="14" fill="rgba(239,68,68,0.16)" stroke="{HEX_RED}" stroke-width="6"/>'
        f'<line id="{s.id("fcl3")}" x1="175" y1="940" x2="270" y2="1080" stroke="{HEX_GREEN}" stroke-width="6"/>'
        f'<rect id="{s.id("fc4")}" x="165" y="1080" width="210" height="90" rx="14" fill="rgba(56,189,248,0.2)" stroke="{HEX_CYAN}" stroke-width="6"/>'
        f'</g>'
    )
    s.text("fct1", 270, 648, "IF True", 34, WHITE, 800)
    s.text("fct2", 175, 908, "YES", 34, GREEN, 900)
    s.text("fct3", 365, 908, "NO", 34, RED, 900)
    s.text("fct4", 270, 1138, "THEN A", 34, WHITE, 800)

    # Step-by-step highlight on left
    for idx, k in enumerate(("fc1", "fc2", "fc4")):
        s.from_to(k, {"opacity": 0.35}, {"opacity": 1}, at=0.2 + idx * 0.7, dur=0.35)
    # Fade left flowchart when narration shifts to Connectionism
    s.to("fc", {"opacity": 0.22}, at=t_mid, dur=0.5)
    for tkey in ("fct1", "fct2", "fct3", "fct4"):
        s.to(tkey, {"opacity": 0.22}, at=t_mid, dur=0.5)

    # Right: Layered neural nodes with weighted connections adjusting
    nn_layers = [
        [(580, 600), (580, 760), (580, 920), (580, 1080)],
        [(710, 560), (710, 720), (710, 880), (710, 1040), (710, 1200)],
        [(840, 620), (840, 780), (840, 940), (840, 1100)],
        [(960, 740), (960, 920)],
    ]
    edge_idx = 0
    for l1, l2 in zip(nn_layers, nn_layers[1:]):
        for i, (x1, y1) in enumerate(l1):
            for j, (x2, y2) in enumerate(l2):
                eid = f"we{edge_idx}"
                w0 = 2 + ((i + j) % 3)
                w1 = 7 if (i + j) % 2 == 0 else 2
                col = HEX_YEL if (i + j) % 2 == 0 else HEX_ORANGE
                s.add(f'<line id="{s.id(eid)}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" '
                      f'stroke="{col}" stroke-width="{w0}" stroke-opacity="0.25"/>')
                s.to(eid, {"attr": {"stroke-width": w1}, "strokeOpacity": 0.9}, at=t_mid + 0.3 + (edge_idx % 6) * 0.18, dur=0.55)
                edge_idx += 1

    for li, layer in enumerate(nn_layers):
        for ni, (nx, ny) in enumerate(layer):
            nid = f"nn{li}_{ni}"
            s.add(f'<circle id="{s.id(nid)}" cx="{nx}" cy="{ny}" r="20" fill="#0f172a" stroke="{HEX_ORANGE}" stroke-width="5"/>')
            s.to(nid, {"scale": 1.18, "svgOrigin": f"{nx} {ny}"}, at=t_mid + 0.25 + li * 0.25, dur=0.4)

    s.counter("wcnt", 770, 480, 1.0, at=t_mid + 0.2, dur=max(1.2, d * 0.28), suffix="M+", size=52, color=YEL, decimals=1, start=0.1)
    s.text("wlbl", 770, 1280, "Weighted Nodes", 38, ORANGE, 800)
    s.enter("wlbl", {"y": 20}, at=t_mid + 0.3, dur=0.4)
    s.loop("nn3_0", {"scale": 1.25, "svgOrigin": "960 740"}, cycle=0.55, at=t_mid + 1.0)
    s.loop("nn3_1", {"scale": 1.25, "svgOrigin": "960 920"}, cycle=0.55, at=t_mid + 1.25)
    return s.build()


def scene_5(p, d, a, sc):
    """23-29s THE_BIG_REVEAL
    VO: But here's the twist—rules break on messy photos, while neural nets hide their reasoning.
    Direction: A noisy camera photo shatters the rigid rule chain on the left, while the neural web on the right glows brightly behind a frosted glass veil.
    """
    s = Scene(p, d, a)
    s.add('<line x1="540" y1="470" x2="540" y2="1360" stroke="rgba(255,255,255,0.2)" stroke-width="4" stroke-dasharray="14 12"/>')

    # Left: Noisy camera photo + rigid rule chain that shatters
    px, py = 140, 480
    noise_colors = ["#64748b", "#94a3b8", "#334155", "#facc15", "#ef4444", "#38bdf8"]
    pixels = ""
    for r in range(4):
        for c in range(6):
            col = noise_colors[(r * 5 + c * 3) % len(noise_colors)]
            pixels += f'<rect x="{px + 20 + c * 36}" y="{py + 20 + r * 36}" width="32" height="32" rx="4" fill="{col}" opacity="0.85"/>'
    s.add(f'<g id="{s.id("photo")}">'
          f'<rect x="{px}" y="{py}" width="260" height="184" rx="18" fill="#0f172a" stroke="#e2e8f0" stroke-width="6"/>'
          f'{pixels}</g>')

    for i in range(3):
        by = 790 + i * 130
        s.add(f'<rect id="{s.id(f"brk{i}")}" x="145" y="{by}" width="250" height="86" rx="12" fill="rgba(56,189,248,0.16)" stroke="{HEX_CYAN}" stroke-width="6"/>')

    impact_t = 0.85
    s.enter("photo", {"y": -80, "scale": 0.8, "svgOrigin": "270 572"}, at=0.15, dur=0.45)
    s.to("photo", {"y": 140}, at=impact_t - 0.2, dur=0.25, ease="power3.in")

    # Rule blocks shatter & turn red
    shatter_moves = [(-65, -25, -24), (70, 15, 22), (-45, 35, -18)]
    for i, (dx, dy, rot) in enumerate(shatter_moves):
        by = 790 + i * 130 + 43
        s.to(f"brk{i}", {"x": dx, "y": dy, "rotation": rot, "stroke": HEX_RED, "fill": "rgba(239,68,68,0.22)", "svgOrigin": f"270 {by}"},
             at=impact_t, dur=0.45, ease="back.out(1.8)")

    s.text("err", 270, 1300, "Rules Break", 44, RED, 900)
    s.enter("err", {"scale": 0.3, "svgOrigin": "270 1245"}, at=impact_t + 0.15, dur=0.35, ease="back.out(2.5)")

    # Right: Glowing neural web behind a frosted glass veil
    rn = [(700, 680), (880, 680), (650, 840), (790, 830), (930, 840), (720, 990), (860, 990)]
    re_edges = [(0, 2), (0, 3), (1, 3), (1, 4), (2, 5), (3, 5), (3, 6), (4, 6), (0, 1), (5, 6)]
    rweb = "".join(
        f'<line x1="{rn[i][0]}" y1="{rn[i][1]}" x2="{rn[j][0]}" y2="{rn[j][1]}" stroke="{HEX_ORANGE}" stroke-width="5"/>'
        for i, j in re_edges
    ) + "".join(f'<circle cx="{x}" cy="{y}" r="22" fill="{HEX_YEL}"/>' for x, y in rn)
    s.add(f'<g id="{s.id("rweb")}" {s.glow}>{rweb}</g>')
    s.loop("rweb", {"scale": 1.07, "svgOrigin": "790 835"}, cycle=0.7, at=0.3)

    # Frosted glass veil sliding over the neural web
    s.add(
        f'<g id="{s.id("veil")}">'
        f'<rect x="595" y="590" width="390" height="490" rx="28" fill="rgba(255,255,255,0.22)" stroke="rgba(255,255,255,0.65)" stroke-width="5"/>'
        f'<line x1="635" y1="640" x2="735" y2="740" stroke="rgba(255,255,255,0.45)" stroke-width="10" stroke-linecap="round"/>'
        f'<line x1="635" y1="700" x2="695" y2="760" stroke="rgba(255,255,255,0.35)" stroke-width="8" stroke-linecap="round"/>'
        f'</g>'
    )
    veil_t = d * 0.45
    s.enter("veil", {"y": -140, "opacity": 0}, at=veil_t, dur=0.6, ease="power2.out")
    s.to("rweb", {"opacity": 0.45}, at=veil_t + 0.1, dur=0.5)
    s.text("bbox", 790, 1300, "Hidden Logic", 44, ORANGE, 900)
    s.enter("bbox", {"y": 20}, at=veil_t + 0.3, dur=0.4)
    return s.build()


def scene_6(p, d, a, sc):
    """29-34s REAL_WORLD_APPLICATION
    VO: Today's AI blends both: neural nets spot patterns, while symbolic logic checks the facts.
    Direction: Pattern signals flow out of a glowing neural mesh into a crisp symbolic checklist that stamps green checkmarks on verified outputs.
    """
    s = Scene(p, d, a)
    s.text("title", 540, 490, "Neuro-Symbolic AI", 52, WHITE, 900)
    s.enter("title", {"y": -20}, at=0.1, dur=0.4)

    # Left: Glowing neural mesh
    mn = [(140, 700), (140, 880), (140, 1060), (290, 790), (290, 970)]
    me = [(0, 3), (1, 3), (1, 4), (2, 4), (0, 4), (2, 3)]
    n_svg = "".join(
        f'<line x1="{mn[i][0]}" y1="{mn[i][1]}" x2="{mn[j][0]}" y2="{mn[j][1]}" stroke="{HEX_ORANGE}" stroke-width="5" stroke-opacity="0.7"/>'
        for i, j in me
    ) + "".join(f'<circle cx="{x}" cy="{y}" r="22" fill="#0f172a" stroke="{HEX_ORANGE}" stroke-width="6"/>' for x, y in mn)
    s.add(f'<g id="{s.id("mesh6")}" {s.glow}>{n_svg}</g>')
    s.enter("mesh6", {"scale": 0.7, "svgOrigin": "215 880"}, at=0.15, dur=0.4)
    s.loop("mesh6", {"scale": 1.05, "svgOrigin": "215 880"}, cycle=0.75, at=0.6)

    # Right: Symbolic checklist card
    s.add(f'<rect id="{s.id("card")}" x="560" y="610" width="420" height="540" rx="28" fill="rgba(15,23,42,0.9)" stroke="{HEX_CYAN}" stroke-width="6"/>')
    s.enter("card", {"x": 50}, at=0.2, dur=0.45)

    for i in range(3):
        ry = 710 + i * 150
        # Signal dot flowing from neural mesh into checklist row
        sig = f"sig{i}"
        s.add(f'<circle id="{s.id(sig)}" cx="310" cy="{790 + (i % 2) * 180}" r="14" fill="{HEX_YEL}" {s.glow}/>')
        t_sig = 0.5 + i * 0.65
        s.from_to(sig, {"x": 0, "y": 0, "opacity": 0}, {"x": 250, "y": ry - (790 + (i % 2) * 180), "opacity": 1}, at=t_sig, dur=0.5, ease="power2.inOut")
        s.to(sig, {"opacity": 0}, at=t_sig + 0.5, dur=0.15)

        # Checklist row + green checkmark stamp
        s.add(f'<rect x="610" y="{ry - 36}" width="210" height="72" rx="14" fill="rgba(56,189,248,0.12)" stroke="{HEX_CYAN}" stroke-width="3"/>')
        s.text(f"chk_t{i}", 715, ry + 12, f"Rule {i + 1}", 34, WHITE, 800)
        s.icon("check", f"chk{i}", 900, ry, 76, GREEN)
        s.set(f"chk{i}", {"scale": 0, "opacity": 0, "svgOrigin": f"900 {ry}"}, 0)
        s.to(f"chk{i}", {"scale": 1, "opacity": 1, "svgOrigin": f"900 {ry}"}, at=t_sig + 0.45, dur=0.35, ease="back.out(2.5)")

    return s.build()


def scene_7(p, d, a, sc):
    """34-38s STRONG_CLOSING
    VO: Two opposite brains, one smarter AI. Next: how backpropagation teaches a network.
    Direction: Next-episode card.
    """
    s = Scene(p, d, a)

    # Two opposite halves merge into one unified glowing AI emblem
    s.add(f'<circle id="{s.id("leftc")}" cx="380" cy="680" r="95" fill="rgba(56,189,248,0.22)" stroke="{HEX_CYAN}" stroke-width="8" {s.glow}/>')
    s.add(f'<circle id="{s.id("rightc")}" cx="700" cy="680" r="95" fill="rgba(251,146,60,0.22)" stroke="{HEX_ORANGE}" stroke-width="8" {s.glow}/>')
    s.to("leftc", {"x": 160}, at=0.25, dur=0.8, ease="power3.inOut")
    s.to("rightc", {"x": -160}, at=0.25, dur=0.8, ease="power3.inOut")
    s.text("oneai", 540, 845, "One Smarter AI", 52, WHITE, 900)
    s.enter("oneai", {"y": 20}, at=0.75, dur=0.4)

    # Next-episode card
    s.add(f'<g id="{s.id("nextc")}">'
          f'<rect x="140" y="960" width="800" height="270" rx="32" fill="rgba(15,23,42,0.92)" stroke="{HEX_YEL}" stroke-width="6" {s.glow}/>'
          f'</g>')
    s.text("nx1", 540, 1045, "NEXT EPISODE", 34, YEL, 900)
    s.text("nx2", 540, 1140, "Backpropagation", 58, WHITE, 900)
    s.arrow("nxarr", 480, 1190, 600, 1190, YEL, 8)
    s.enter("nextc", {"y": 60, "scale": 0.92, "svgOrigin": "540 1095"}, at=1.1, dur=0.45, ease="back.out(1.6)")
    s.enter("nx1", {"y": 40}, at=1.2, dur=0.35)
    s.enter("nx2", {"y": 40}, at=1.3, dur=0.35)
    s.enter("nxarr", {"x": -30}, at=1.4, dur=0.35)
    s.loop("nxarr", {"x": 25}, cycle=0.55, at=1.75)

    return s.build()
