"""Bespoke animations for clip-custom-smxemasmv: Structure of Complexity

One function per scene, written from that scene's visual direction. Kit and rules: engine/visuals/kit.py
"""
from engine.visuals.kit import BLUE, GREEN, ORANGE, RED, WHITE, YEL, Scene, math  # noqa: F401

HEX_BLUE = "#38bdf8"
HEX_GREEN = "#34d399"
HEX_YEL = "#facc15"
HEX_ORANGE = "#fb923c"
HEX_RED = "#ef4444"
HEX_SLATE = "#1e293b"


def _hex_pts(cx: float, cy: float, r: float) -> str:
    pts = []
    for i in range(6):
        ang = math.radians(60 * i - 30)
        pts.append(f"{cx + r * math.cos(ang):.1f},{cy + r * math.sin(ang):.1f}")
    return " ".join(pts)


def _gear_path(cx: float, cy: float, r_outer: float, r_inner: float, teeth: int = 8) -> str:
    pts = []
    step = 2 * math.pi / (teeth * 2)
    for i in range(teeth * 2):
        r = r_outer if i % 2 == 0 else r_inner
        a1 = i * step
        a2 = a1 + step * 0.65
        pts.append(f"{cx + r * math.cos(a1):.1f},{cy + r * math.sin(a1):.1f}")
        pts.append(f"{cx + r * math.cos(a2):.1f},{cy + r * math.sin(a2):.1f}")
    return "M" + " L".join(pts) + " Z"


def scene_1(p, d, a, sc):
    """0-5s HOOK
    VO: Your brain packs 86 billion neurons—yet it isn't one giant tangled web.
    Direction: A glowing brain silhouette filled with `86 billion` pulsing neuron nodes zooms in, untangling a chaotic hairball of lines into clean geometric clusters.
    """
    s = Scene(p, d, a)
    s.counter("cnt", 540, 480, 86, at=0.15, dur=max(1.0, d * 0.45), suffix=" billion", size=68, color=YEL)

    # Brain silhouette centered at (540, 920)
    brain_d = (
        "M540 640 C420 630 310 700 295 815 C245 845 245 940 295 985 "
        "C305 1075 390 1130 485 1125 C510 1165 570 1165 595 1125 "
        "C690 1130 775 1075 785 985 C835 940 835 845 785 815 "
        "C770 700 660 630 540 640 Z"
    )
    brain_inner = (
        f'<path d="{brain_d}" fill="rgba(56,189,248,0.08)" stroke="{HEX_BLUE}" stroke-width="8" {s.glow}/>'
        f'<path d="M540 655 C525 760 555 890 540 1110" fill="none" stroke="rgba(56,189,248,0.35)" stroke-width="5" stroke-dasharray="10 10"/>'
    )
    s.group("brain", brain_inner)
    s.enter("brain", {"scale": 0.75, "svgOrigin": "540 900"}, at=0.05, dur=0.6)
    s.to("brain", {"scale": 1.12, "svgOrigin": "540 900"}, at=0.65, dur=max(1.5, d - 0.8), ease="power1.inOut")

    # Chaotic hairball of lines that untangles/fades
    hair_lines = [
        (350, 770, 710, 1020), (370, 1010, 690, 740), (330, 890, 750, 860),
        (430, 700, 620, 1070), (650, 710, 410, 1040), (380, 820, 680, 960),
        (480, 690, 560, 1090), (340, 950, 730, 790),
    ]
    hair_svg = "".join(
        f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{HEX_RED}" stroke-width="5" opacity="0.85"/>'
        for x1, y1, x2, y2 in hair_lines
    )
    s.group("hair", hair_svg)
    s.enter("hair", {"opacity": 0}, at=0.15, dur=0.35)
    s.to("hair", {"opacity": 0, "scale": 0.6, "svgOrigin": "540 900"}, at=max(0.8, d * 0.42), dur=0.7)

    # Clean geometric neuron clusters (3 triangular/hexagonal modules inside the brain)
    clusters = [
        ("c1", 410, 810, HEX_BLUE, [(0, -45), (-40, 28), (40, 28)]),
        ("c2", 670, 810, HEX_GREEN, [(0, -45), (-40, 28), (40, 28)]),
        ("c3", 540, 995, HEX_YEL, [(0, -48), (-46, 30), (46, 30)]),
    ]
    for cid, cx, cy, col, pts in clusters:
        edges = "".join(
            f'<line x1="{cx + pts[i][0]}" y1="{cy + pts[i][1]}" '
            f'x2="{cx + pts[(i + 1) % 3][0]}" y2="{cy + pts[(i + 1) % 3][1]}" '
            f'stroke="{col}" stroke-width="5" opacity="0.9"/>'
            for i in range(3)
        )
        nodes = "".join(
            f'<circle cx="{cx + dx}" cy="{cy + dy}" r="14" fill="{col}" {s.glow}/>'
            for dx, dy in pts
        )
        s.group(cid, edges + nodes)
        s.set(cid, {"opacity": 0, "scale": 0.3, "svgOrigin": f"{cx} {cy}"}, 0)
        s.to(cid, {"opacity": 1, "scale": 1.0, "svgOrigin": f"{cx} {cy}"}, at=d * 0.45, dur=0.65, ease="back.out(2)")
        s.loop(cid, {"scale": 1.09, "svgOrigin": f"{cx} {cy}"}, 0.75, at=d * 0.65)

    # Inter-cluster bridges
    bridges = (
        f'<line x1="450" y1="810" x2="630" y2="810" stroke="#fff" stroke-width="4" stroke-dasharray="8 8" opacity="0.7"/>'
        f'<line x1="430" y1="840" x2="515" y2="955" stroke="#fff" stroke-width="4" stroke-dasharray="8 8" opacity="0.7"/>'
        f'<line x1="650" y1="840" x2="565" y2="955" stroke="#fff" stroke-width="4" stroke-dasharray="8 8" opacity="0.7"/>'
    )
    s.group("bridges", bridges)
    s.set("bridges", {"opacity": 0}, 0)
    s.to("bridges", {"opacity": 1}, at=d * 0.6, dur=0.5)
    return s.build()


def scene_2(p, d, a, sc):
    """5-10s RELATABLE_CONNECTION
    VO: Open your phone, a city, or your body—they all share the exact same blueprint.
    Direction: A smartphone circuit board morphs into a city street grid and then into a human ribcage, with glowing blueprint lines tracing the same branching pattern across all three.
    """
    s = Scene(p, d, a)

    # 1. Smartphone circuit board
    phone_svg = (
        '<rect x="370" y="590" width="340" height="620" rx="44" fill="rgba(15,23,42,0.85)" stroke="#94a3b8" stroke-width="10"/>'
        '<rect x="405" y="645" width="270" height="510" rx="18" fill="rgba(56,189,248,0.08)" stroke="rgba(56,189,248,0.45)" stroke-width="4"/>'
        '<rect x="490" y="830" width="100" height="100" rx="14" fill="rgba(56,189,248,0.25)" stroke="#38bdf8" stroke-width="5"/>'
    )
    s.group("phone", phone_svg)
    s.text("lbl_phone", 540, 1340, "Phone", 48, BLUE, 800)

    # 2. City street grid
    city_svg = '<rect x="240" y="600" width="600" height="600" rx="28" fill="rgba(15,23,42,0.7)" stroke="#64748b" stroke-width="6"/>'
    for gx in range(300, 800, 120):
        city_svg += f'<line x1="{gx}" y1="620" x2="{gx}" y2="1180" stroke="rgba(148,163,184,0.4)" stroke-width="6"/>'
    for gy in range(660, 1180, 120):
        city_svg += f'<line x1="260" y1="{gy}" x2="820" y2="{gy}" stroke="rgba(148,163,184,0.4)" stroke-width="6"/>'
    city_svg += '<rect x="480" y="840" width="120" height="120" rx="12" fill="rgba(52,211,153,0.25)" stroke="#34d399" stroke-width="5"/>'
    s.group("city", city_svg)
    s.text("lbl_city", 540, 1340, "City", 48, GREEN, 800)

    # 3. Human ribcage
    rib_svg = '<line x1="540" y1="610" x2="540" y2="1190" stroke="#e2e8f0" stroke-width="14" stroke-linecap="round"/>'
    for i, ry in enumerate(range(670, 1130, 85)):
        span = 160 + (20 if i in (1, 2, 3) else -20)
        rib_svg += (
            f'<path d="M540 {ry} C{540 - span} {ry - 15} {540 - span} {ry + 55} {540 - span * 0.45:.0f} {ry + 65}" '
            f'fill="none" stroke="rgba(248,250,252,0.75)" stroke-width="10" stroke-linecap="round"/>'
            f'<path d="M540 {ry} C{540 + span} {ry - 15} {540 + span} {ry + 55} {540 + span * 0.45:.0f} {ry + 65}" '
            f'fill="none" stroke="rgba(248,250,252,0.75)" stroke-width="10" stroke-linecap="round"/>'
        )
    s.group("body", rib_svg)
    s.text("lbl_body", 540, 1340, "Body", 48, YEL, 800)

    # Stage transitions
    s.set("city", {"opacity": 0}, 0).set("lbl_city", {"opacity": 0}, 0)
    s.set("body", {"opacity": 0}, 0).set("lbl_body", {"opacity": 0}, 0)

    s.enter("phone", {"scale": 0.85, "svgOrigin": "540 900"}, at=0.05, dur=0.4)
    s.enter("lbl_phone", {"y": 20}, at=0.1, dur=0.3)

    t_city = d * 0.34
    s.to("phone", {"opacity": 0, "scale": 1.15, "svgOrigin": "540 900"}, at=t_city - 0.15, dur=0.4)
    s.to("lbl_phone", {"opacity": 0}, at=t_city - 0.15, dur=0.25)
    s.from_to("city", {"opacity": 0, "scale": 0.8, "svgOrigin": "540 900"}, {"opacity": 1, "scale": 1, "svgOrigin": "540 900"}, at=t_city, dur=0.45)
    s.to("lbl_city", {"opacity": 1}, at=t_city + 0.1, dur=0.3)

    t_body = d * 0.66
    s.to("city", {"opacity": 0, "scale": 1.15, "svgOrigin": "540 900"}, at=t_body - 0.15, dur=0.4)
    s.to("lbl_city", {"opacity": 0}, at=t_body - 0.15, dur=0.25)
    s.from_to("body", {"opacity": 0, "scale": 0.8, "svgOrigin": "540 900"}, {"opacity": 1, "scale": 1, "svgOrigin": "540 900"}, at=t_body, dur=0.45)
    s.to("lbl_body", {"opacity": 1}, at=t_body + 0.1, dur=0.3)

    # Shared glowing branching blueprint overlay drawn progressively across all three
    branches = [
        ("b_spine", "M540 650 L540 1150", 500, 0.2),
        ("b_l1", "M540 760 L410 760 L410 680", 220, d * 0.25),
        ("b_r1", "M540 760 L670 760 L670 680", 220, d * 0.25),
        ("b_l2", "M540 900 L350 900 L350 820", 280, d * 0.45),
        ("b_r2", "M540 900 L730 900 L730 820", 280, d * 0.45),
        ("b_l3", "M540 1040 L400 1040 L400 1120", 220, d * 0.65),
        ("b_r3", "M540 1040 L680 1040 L680 1120", 220, d * 0.65),
    ]
    for bid, path_d, plen, start_t in branches:
        s.add(f'<path id="{s.id(bid)}" d="{path_d}" fill="none" stroke="{HEX_YEL}" stroke-width="7" '
              f'stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="{plen}" stroke-dashoffset="{plen}" {s.glow}/>')
        s.draw(bid, plen, at=start_t, dur=0.65)
        s.loop(bid, {"opacity": 0.55}, 0.7, at=start_t + 0.7)

    return s.build()


def scene_3(p, d, a, sc):
    """10-15s CURIOSITY_BUILD_UP
    VO: How do billions of tiny parts work together without collapsing from a single tiny error?
    Direction: A single node in an interconnected web flashes red, sending a shockwave that threatens to topple a chain of gears before freezing on a question pulse.
    """
    s = Scene(p, d, a)

    # Interconnected web at top
    web_nodes = [(300, 560), (460, 510), (620, 520), (780, 580), (390, 680), (560, 670), (720, 700)]
    web_edges = [(0, 1), (1, 2), (2, 3), (0, 4), (1, 4), (1, 5), (2, 5), (2, 6), (3, 6), (4, 5), (5, 6)]
    web_svg = "".join(
        f'<line x1="{web_nodes[i][0]}" y1="{web_nodes[i][1]}" x2="{web_nodes[j][0]}" y2="{web_nodes[j][1]}" '
        f'stroke="rgba(148,163,184,0.45)" stroke-width="4"/>'
        for i, j in web_edges
    )
    web_svg += "".join(
        f'<circle cx="{nx}" cy="{ny}" r="14" fill="{HEX_BLUE}"/>'
        for nx, ny in web_nodes[1:]
    )
    s.group("web", web_svg)
    s.enter("web", {"opacity": 0}, at=0.05, dur=0.35)

    # Single faulty node at (300, 560) + shockwave rings
    s.add(f'<circle id="{s.id("bad")}" cx="300" cy="560" r="18" fill="{HEX_BLUE}" {s.glow}/>')
    s.add(f'<circle id="{s.id("wave")}" cx="300" cy="560" r="30" fill="none" stroke="{HEX_RED}" stroke-width="8" opacity="0"/>')
    s.to("bad", {"fill": HEX_RED, "scale": 1.6, "svgOrigin": "300 560"}, at=0.35, dur=0.25, ease="back.out(3)")
    s.from_to("wave", {"scale": 0.4, "opacity": 0.95, "svgOrigin": "300 560"},
              {"scale": 11.0, "opacity": 0, "svgOrigin": "300 560"}, at=0.45, dur=1.2, ease="power2.out")

    # Chain of 4 gears below
    gears = [
        ("g1", 320, 930, 88, 70, 10, 1),
        ("g2", 475, 1020, 78, 60, 9, -1),
        ("g3", 625, 1110, 88, 70, 10, 1),
        ("g4", 775, 1200, 74, 58, 8, -1),
    ]
    freeze_t = d * 0.72
    for gid, gx, gy, ro, ri, teeth, dir_sign in gears:
        gp = _gear_path(gx, gy, ro, ri, teeth)
        s.add(f'<path id="{s.id(gid)}" d="{gp}" fill="rgba(56,189,248,0.18)" stroke="{HEX_BLUE}" stroke-width="6"/>')
        s.enter(gid, {"scale": 0.4, "svgOrigin": f"{gx} {gy}"}, at=0.1, dur=0.4)
        # Spin smoothly until shockwave hits, then wobble & turn red-orange, then freeze
        s.to(gid, {"rotation": 120 * dir_sign, "svgOrigin": f"{gx} {gy}"}, at=0.3, dur=freeze_t - 0.3, ease="none")
        hit_t = d * 0.36 + (int(gid[1]) - 1) * 0.14
        s.to(gid, {"stroke": HEX_RED, "fill": "rgba(239,68,68,0.28)", "y": 24, "rotation": 140 * dir_sign, "svgOrigin": f"{gx} {gy}"},
             at=hit_t, dur=0.35, ease="power2.in")

    # Question pulse that freezes the collapse
    s.text("qmark", 540, 980, "?", 240, YEL, 900)
    s.set("qmark", {"opacity": 0, "scale": 0.3, "svgOrigin": "540 900"}, 0)
    s.to("qmark", {"opacity": 1, "scale": 1.0, "svgOrigin": "540 900"}, at=freeze_t, dur=0.4, ease="back.out(2.5)")
    s.loop("qmark", {"scale": 1.12, "svgOrigin": "540 900"}, 0.45, at=freeze_t + 0.4)
    return s.build()


def scene_4(p, d, a, sc):
    """15-23s CORE_EXPLANATION
    VO: They use nested modules. Simple parts snap into stable clusters, which stack into bigger layers—like cells forming organs.
    Direction: Small dots snap together into stable cluster rings, which lock into larger hexagonal modules that stack upward into a glowing organ-like structure.
    """
    s = Scene(p, d, a)

    # 3 cluster rings that form from snapping dots, then sit inside hexagonal modules stacked upward
    centers = [(360, 1140), (720, 1140), (540, 860)]
    offsets = [(0, -44), (38, -22), (38, 22), (0, 44), (-38, 22), (-38, -22)]
    scatter = [(-130, -110), (140, -90), (150, 90), (0, 140), (-140, 90), (-120, -20)]

    for idx, (cx, cy) in enumerate(centers):
        ring_id = f"ring{idx}"
        s.add(f'<circle id="{s.id(ring_id)}" cx="{cx}" cy="{cy}" r="54" fill="none" stroke="{HEX_BLUE}" stroke-width="5" opacity="0"/>')
        s.to(ring_id, {"opacity": 0.9}, at=0.45 + idx * 0.15, dur=0.3)

        for j, (dx, dy) in enumerate(offsets):
            did = f"d_{idx}_{j}"
            sx, sy = scatter[j]
            s.add(f'<circle id="{s.id(did)}" cx="{cx + dx}" cy="{cy + dy}" r="11" fill="{HEX_GREEN}" {s.glow}/>')
            s.from_to(did, {"x": sx, "y": sy, "opacity": 0}, {"x": 0, "y": 0, "opacity": 1},
                      at=0.1 + idx * 0.15 + j * 0.04, dur=0.55, ease="back.out(1.7)")

        # Hexagonal module locking around each cluster
        hid = f"hex{idx}"
        s.add(f'<polygon id="{s.id(hid)}" points="{_hex_pts(cx, cy, 118)}" fill="rgba(56,189,248,0.12)" '
              f'stroke="{HEX_YEL}" stroke-width="7" opacity="0"/>')
        s.from_to(hid, {"scale": 1.45, "opacity": 0, "svgOrigin": f"{cx} {cy}"},
                  {"scale": 1.0, "opacity": 1, "svgOrigin": f"{cx} {cy}"},
                  at=d * 0.34 + idx * 0.18, dur=0.45, ease="back.out(2)")

    # Top capstone module that stacks upward at d*0.58
    top_hex = f'<polygon points="{_hex_pts(540, 610, 118)}" fill="rgba(52,211,153,0.18)" stroke="{HEX_GREEN}" stroke-width="7"/>'
    top_dots = "".join(
        f'<circle cx="{540 + dx}" cy="{610 + dy}" r="11" fill="{HEX_YEL}"/>'
        for dx, dy in offsets
    )
    s.group("top_mod", top_hex + top_dots)
    s.from_to("top_mod", {"y": -180, "opacity": 0}, {"y": 0, "opacity": 1}, at=d * 0.56, dur=0.6, ease="back.out(1.8)")

    # Glowing organ-like outer contour enveloping the stacked modules
    organ_d = (
        "M540 465 C690 465 860 610 865 880 C870 1130 760 1295 540 1300 "
        "C320 1295 210 1130 215 880 C220 610 390 465 540 465 Z"
    )
    s.add(f'<path id="{s.id("organ")}" d="{organ_d}" fill="rgba(52,211,153,0.08)" stroke="{HEX_GREEN}" stroke-width="8" opacity="0" {s.glow}/>')
    s.to("organ", {"opacity": 1}, at=d * 0.72, dur=0.6)
    s.loop("organ", {"scale": 1.03, "svgOrigin": "540 880"}, 0.9, at=d * 0.78)
    return s.build()


def scene_5(p, d, a, sc):
    """23-29s THE_BIG_REVEAL
    VO: Here's the twist: each module hides its internal mess, talking to neighbors through a few simple rules.
    Direction: Each hexagonal module closes an opaque shell over its spinning internal gears, leaving only `3` clean glowing ports connecting it to neighboring shells.
    """
    s = Scene(p, d, a)

    mods = [
        ("m1", 320, 960, HEX_BLUE),
        ("m2", 760, 960, HEX_GREEN),
        ("m3", 540, 620, HEX_YEL),
    ]

    for mid, mx, my, col in mods:
        # Spinning internal gears (the "internal mess")
        g1 = _gear_path(mx - 32, my - 18, 48, 36, 7)
        g2 = _gear_path(mx + 34, my + 24, 40, 30, 6)
        s.add(f'<path id="{s.id(mid + "_g1")}" d="{g1}" fill="rgba(251,146,60,0.3)" stroke="{HEX_ORANGE}" stroke-width="5"/>')
        s.add(f'<path id="{s.id(mid + "_g2")}" d="{g2}" fill="rgba(239,68,68,0.3)" stroke="{HEX_RED}" stroke-width="5"/>')
        s.to(mid + "_g1", {"rotation": 360, "svgOrigin": f"{mx - 32} {my - 18}"}, at=0.0, dur=d, ease="none")
        s.to(mid + "_g2", {"rotation": -360, "svgOrigin": f"{mx + 34} {my + 24}"}, at=0.0, dur=d, ease="none")

        # Outer hex frame
        s.add(f'<polygon points="{_hex_pts(mx, my, 155)}" fill="none" stroke="{col}" stroke-width="8"/>')

        # Opaque shell that closes over the gears at d*0.36
        s.add(f'<polygon id="{s.id(mid + "_sh")}" points="{_hex_pts(mx, my, 150)}" fill="{HEX_SLATE}" stroke="{col}" stroke-width="8" opacity="0"/>')
        s.from_to(mid + "_sh", {"scale": 0.2, "opacity": 0, "svgOrigin": f"{mx} {my}"},
                  {"scale": 1.0, "opacity": 0.97, "svgOrigin": f"{mx} {my}"},
                  at=d * 0.36, dur=0.55, ease="power3.out")

    # 3 clean glowing ports connecting the 3 shells
    ports = [
        ("p1", 475, 960, 605, 960),
        ("p2", 395, 830, 465, 745),
        ("p3", 685, 830, 615, 745),
    ]
    t_ports = d * 0.58
    for pid, x1, y1, x2, y2 in ports:
        s.add(f'<line id="{s.id(pid + "_l")}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{HEX_YEL}" stroke-width="8" stroke-linecap="round" opacity="0" {s.glow}/>')
        s.add(f'<circle id="{s.id(pid + "_a")}" cx="{x1}" cy="{y1}" r="14" fill="{HEX_YEL}" opacity="0" {s.glow}/>')
        s.add(f'<circle id="{s.id(pid + "_b")}" cx="{x2}" cy="{y2}" r="14" fill="{HEX_YEL}" opacity="0" {s.glow}/>')
        s.add(f'<circle id="{s.id(pid + "_sig")}" cx="{x1}" cy="{y1}" r="10" fill="#fff" opacity="0"/>')
        s.to(pid + "_l", {"opacity": 1}, at=t_ports, dur=0.35)
        s.to(pid + "_a", {"opacity": 1}, at=t_ports, dur=0.35)
        s.to(pid + "_b", {"opacity": 1}, at=t_ports, dur=0.35)
        s.set(pid + "_sig", {"opacity": 1}, t_ports + 0.2)
        s.loop(pid + "_sig", {"x": x2 - x1, "y": y2 - y1}, 0.65, at=t_ports + 0.2, ease="sine.inOut")

    s.text("ports_lbl", 540, 1250, "3 ports", 58, YEL, 900)
    s.enter("ports_lbl", {"y": 25}, at=t_ports + 0.1, dur=0.4)
    return s.build()


def scene_6(p, d, a, sc):
    """29-34s REAL_WORLD_APPLICATION
    VO: That's why software uses libraries, bridges use trusses, and one faulty cell rarely crashes you.
    Direction: Three side-by-side vignettes animate in sync—a code block snapping into a stack, a bridge truss flexing under load, and one red cell popping inside a healthy cluster without spreading.
    """
    s = Scene(p, d, a)
    s.add('<line x1="365" y1="520" x2="365" y2="1320" stroke="rgba(255,255,255,0.16)" stroke-width="4" stroke-dasharray="10 10"/>')
    s.add('<line x1="715" y1="520" x2="715" y2="1320" stroke="rgba(255,255,255,0.16)" stroke-width="4" stroke-dasharray="10 10"/>')

    # Vignette 1 (left, x=190): Code blocks snapping into a stack
    for k, yy in enumerate((1100, 1000, 900)):
        s.add(f'<rect x="95" y="{yy}" width="190" height="72" rx="14" fill="rgba(56,189,248,0.2)" stroke="{HEX_BLUE}" stroke-width="5"/>')
    s.add(f'<rect id="{s.id("lib")}" x="95" y="800" width="190" height="72" rx="14" fill="rgba(250,204,21,0.28)" stroke="{HEX_YEL}" stroke-width="6" {s.glow}/>')
    s.from_to("lib", {"y": -180, "opacity": 0}, {"y": 0, "opacity": 1}, at=0.25, dur=0.65, ease="back.out(1.7)")
    s.text("t_lib", 190, 1270, "Libraries", 38, BLUE, 800)
    s.enter("t_lib", {"y": 20}, at=0.2, dur=0.35)

    # Vignette 2 (center, x=540): Bridge truss flexing under load
    truss_pts = [(400, 1040), (470, 910), (540, 1040), (610, 910), (680, 1040)]
    truss_d = (
        "M400 1040 L680 1040 M470 910 L610 910 "
        "M400 1040 L470 910 L540 1040 L610 910 L680 1040"
    )
    truss_svg = f'<path d="{truss_d}" fill="none" stroke="{HEX_YEL}" stroke-width="8" stroke-linejoin="round" stroke-linecap="round"/>'
    truss_svg += "".join(f'<circle cx="{tx}" cy="{ty}" r="10" fill="#fff"/>' for tx, ty in truss_pts)
    s.group("truss", truss_svg)
    s.arrow("load", 540, 740, 540, 875, RED, 9)
    s.enter("truss", {"scale": 0.8, "svgOrigin": "540 1000"}, at=0.25, dur=0.4)
    s.enter("load", {"y": -60}, at=d * 0.28, dur=0.35)
    s.loop("load", {"y": 26}, 0.55, at=d * 0.35)
    s.loop("truss", {"scaleY": 0.92, "svgOrigin": "540 1040"}, 0.55, at=d * 0.35)
    s.text("t_truss", 540, 1270, "Trusses", 38, YEL, 800)
    s.enter("t_truss", {"y": 20}, at=d * 0.3, dur=0.35)

    # Vignette 3 (right, x=890): Healthy cell cluster, one red cell pops without spreading
    cell_pos = [(890, 960), (890, 875), (964, 918), (964, 1002), (890, 1045), (816, 1002), (816, 918)]
    for idx, (cx, cy) in enumerate(cell_pos):
        if idx == 1:
            continue
        s.add(f'<circle cx="{cx}" cy="{cy}" r="36" fill="rgba(52,211,153,0.22)" stroke="{HEX_GREEN}" stroke-width="6"/>')
    s.add(f'<circle id="{s.id("bad_cell")}" cx="890" cy="875" r="36" fill="rgba(239,68,68,0.45)" stroke="{HEX_RED}" stroke-width="7" {s.glow}/>')
    t_pop = d * 0.55
    s.to("bad_cell", {"scale": 1.35, "svgOrigin": "890 875"}, at=t_pop, dur=0.25)
    s.to("bad_cell", {"scale": 0.0, "opacity": 0, "svgOrigin": "890 875"}, at=t_pop + 0.28, dur=0.3, ease="back.in(2)")
    s.text("t_cell", 890, 1270, "Cells", 38, GREEN, 800)
    s.enter("t_cell", {"y": 20}, at=d * 0.5, dur=0.35)
    return s.build()


def scene_7(p, d, a, sc):
    """34-38s STRONG_CLOSING
    VO: True complexity isn't a tangled web—it's simple layers stacked to hold.
    Direction: The tangled web dissolves into a clean stacked tower of glowing modules, transitioning to a clean Next-episode card.
    """
    s = Scene(p, d, a)

    # Tangled web that dissolves
    web_lines = [
        (310, 720, 770, 1060), (330, 1080, 740, 700), (290, 900, 790, 870),
        (420, 670, 650, 1110), (660, 680, 410, 1100),
    ]
    web_svg = "".join(
        f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{HEX_RED}" stroke-width="6" opacity="0.85"/>'
        for x1, y1, x2, y2 in web_lines
    )
    s.group("tangle", web_svg)
    s.to("tangle", {"opacity": 0, "scale": 0.5, "svgOrigin": "540 900"}, at=0.2, dur=0.65)

    # Clean stacked tower of 4 glowing modules
    tower_layers = [
        (360, 1100, 360, 90, HEX_BLUE),
        (385, 990, 310, 90, HEX_GREEN),
        (410, 880, 260, 90, HEX_YEL),
        (435, 770, 210, 90, HEX_BLUE),
    ]
    tower_svg = "".join(
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="20" fill="rgba(56,189,248,0.18)" stroke="{col}" stroke-width="7" {s.glow}/>'
        for x, y, w, h, col in tower_layers
    )
    s.group("tower", tower_svg)
    s.from_to("tower", {"opacity": 0, "y": 90}, {"opacity": 1, "y": 0}, at=0.45, dur=0.7, ease="back.out(1.6)")

    # Transition to Next-episode card
    t_card = d * 0.58
    s.to("tower", {"opacity": 0, "scale": 0.85, "svgOrigin": "540 950"}, at=t_card - 0.1, dur=0.35)
    card_svg = (
        f'<rect x="170" y="710" width="740" height="390" rx="34" fill="rgba(15,23,42,0.9)" stroke="{HEX_BLUE}" stroke-width="7" {s.glow}/>'
    )
    s.group("card", card_svg)
    s.text("next_k", 540, 825, "Next Episode", 40, YEL, 800)
    s.text("next_t", 540, 945, "Emergent Behavior", 58, WHITE, 900)
    s.set("card", {"opacity": 0}, 0).set("next_k", {"opacity": 0}, 0).set("next_t", {"opacity": 0}, 0)
    s.from_to("card", {"opacity": 0, "scale": 0.9, "svgOrigin": "540 905"}, {"opacity": 1, "scale": 1, "svgOrigin": "540 905"}, at=t_card, dur=0.45, ease="back.out(1.6)")
    s.to("next_k", {"opacity": 1}, at=t_card + 0.15, dur=0.3)
    s.to("next_t", {"opacity": 1}, at=t_card + 0.25, dur=0.35)
    s.loop("card", {"scale": 1.02, "svgOrigin": "540 905"}, 0.65, at=t_card + 0.5)
    return s.build()
