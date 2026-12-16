"""Bespoke animations for clip-custom-smx9cbqhj: Rust vs GraphQL

One function per scene, written from that scene's visual direction. Kit and rules: engine/visuals/kit.py
"""
from engine.visuals.kit import BLUE, GREEN, ORANGE, RED, WHITE, YEL, Scene, math  # noqa: F401

HEX_RUST = "#f97316"
HEX_STEEL = "#94a3b8"
HEX_GQL = "#e879f9"
HEX_CYAN = "#38bdf8"
HEX_GREEN = "#34d399"
HEX_DARK = "#0f172a"


def _gear_path(cx: float, cy: float, r_out: float, r_in: float, teeth: int = 8) -> str:
    """Return an SVG path string for a crisp mechanical gear."""
    pts = []
    step = (2 * math.pi) / teeth
    for i in range(teeth):
        a0 = i * step
        a1 = a0 + step * 0.18
        a2 = a0 + step * 0.32
        a3 = a0 + step * 0.68
        a4 = a0 + step * 0.82
        for ang, r in ((a0, r_in), (a1, r_in), (a2, r_out), (a3, r_out), (a4, r_in)):
            pts.append(f"{cx + r * math.cos(ang):.1f} {cy + r * math.sin(ang):.1f}")
    return "M" + " L".join(pts) + " Z"


def _gear_svg(s: Scene, key: str, cx: float, cy: float, r_out: float = 115, r_in: float = 88,
              teeth: int = 8, fill: str = HEX_RUST, stroke: str = "#fff") -> None:
    d_path = _gear_path(cx, cy, r_out, r_in, teeth)
    inner_r = r_in * 0.45
    s.add(
        f'<g id="{s.id(key)}" {s.glow}>'
        f'<path d="{d_path}" fill="{fill}" fill-opacity="0.24" stroke="{stroke}" stroke-width="7" stroke-linejoin="round"/>'
        f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{inner_r:.1f}" fill="{HEX_DARK}" stroke="{stroke}" stroke-width="7"/>'
        f'</g>'
    )


def _hex_graph_svg(s: Scene, key: str, cx: float, cy: float, r: float = 105,
                   stroke: str = HEX_GQL, node_fill: str = HEX_GQL) -> None:
    verts = []
    for i in range(6):
        ang = -math.pi / 2 + i * (math.pi / 3)
        verts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    poly = " ".join(f"{x:.1f},{y:.1f}" for x, y in verts)
    tri = f"{verts[0][0]:.1f},{verts[0][1]:.1f} {verts[2][0]:.1f},{verts[2][1]:.1f} {verts[4][0]:.1f},{verts[4][1]:.1f}"
    nodes = "".join(
        f'<circle cx="{x:.1f}" cy="{y:.1f}" r="16" fill="{node_fill}" stroke="#fff" stroke-width="4"/>'
        for x, y in verts
    )
    s.add(
        f'<g id="{s.id(key)}" {s.glow}>'
        f'<polygon points="{poly}" fill="{stroke}" fill-opacity="0.16" stroke="{stroke}" stroke-width="7" stroke-linejoin="round"/>'
        f'<polygon points="{tri}" fill="none" stroke="{stroke}" stroke-width="5" stroke-linejoin="round"/>'
        f'{nodes}'
        f'</g>'
    )


def scene_1(p, d, a, sc):
    """0-4s HOOK
    VO: Rust vs GraphQL isn't a battle—they solve two different problems for you.
    Direction: Two glowing emblems—a steel gear for Rust and a hexagonal node graph for GraphQL—square off, then slide onto `2` separate parallel tracks instead of colliding.
    """
    s = Scene(p, d, a)
    # Two parallel tracks (initially hidden)
    s.add(
        f'<line id="{s.id("trk1")}" x1="120" y1="680" x2="960" y2="680" stroke="{HEX_RUST}" stroke-width="8" stroke-dasharray="18 12" opacity="0"/>'
        f'<line id="{s.id("trk2")}" x1="120" y1="1120" x2="960" y2="1120" stroke="{HEX_GQL}" stroke-width="8" stroke-dasharray="18 12" opacity="0"/>'
    )
    _gear_svg(s, "rust", 260, 900, r_out=115, r_in=88, teeth=8, fill=HEX_RUST, stroke=HEX_RUST)
    _hex_graph_svg(s, "gql", 820, 900, r=105, stroke=HEX_GQL, node_fill=HEX_GQL)
    s.text("rlbl", 260, 1065, "RUST", 42, ORANGE, 800)
    s.text("glbl", 820, 1065, "GRAPHQL", 42, HEX_GQL, 800)
    s.text("trk_num", 540, 490, "2 TRACKS", 52, WHITE, 900)
    s.set("trk_num", {"opacity": 0}, 0)

    # Enter and square off toward center
    s.enter("rust", {"x": -140, "scale": 0.6, "svgOrigin": "260 900"}, at=0.05, dur=0.45)
    s.enter("gql", {"x": 140, "scale": 0.6, "svgOrigin": "820 900"}, at=0.05, dur=0.45)
    s.enter("rlbl", {"opacity": 0}, at=0.15, dur=0.3)
    s.enter("glbl", {"opacity": 0}, at=0.15, dur=0.3)

    s.to("rust", {"x": 160}, at=0.55, dur=0.55, ease="power2.in")
    s.to("gql", {"x": -160}, at=0.55, dur=0.55, ease="power2.in")
    s.to("rlbl", {"opacity": 0}, at=0.95, dur=0.2)
    s.to("glbl", {"opacity": 0}, at=0.95, dur=0.2)

    # Separate onto 2 parallel tracks instead of colliding
    split_t = max(1.15, d * 0.34)
    s.from_to("trk1", {"opacity": 0, "scaleX": 0.1, "transformOrigin": "50% 50%"},
              {"opacity": 0.75, "scaleX": 1}, at=split_t, dur=0.45)
    s.from_to("trk2", {"opacity": 0, "scaleX": 0.1, "transformOrigin": "50% 50%"},
              {"opacity": 0.75, "scaleX": 1}, at=split_t, dur=0.45)
    s.to("trk_num", {"opacity": 1}, at=split_t + 0.2, dur=0.35)

    s.to("rust", {"x": 0, "y": -220}, at=split_t, dur=0.6, ease="back.out(1.5)")
    s.to("gql", {"x": 0, "y": 220}, at=split_t, dur=0.6, ease="back.out(1.5)")

    # Glide forward in parallel along the tracks until the end
    glide_t = split_t + 0.65
    s.to("rust", {"x": 520, "y": -220, "rotation": 180, "transformOrigin": "50% 50%"}, at=glide_t, dur=max(0.8, d - glide_t), ease="power1.inOut")
    s.to("gql", {"x": -520, "y": 220}, at=glide_t, dur=max(0.8, d - glide_t), ease="power1.inOut")
    return s.build()


def scene_2(p, d, a, sc):
    """4-9s RELATABLE_CONNECTION
    VO: Every time you tap an app, code runs on a server and fetches data.
    Direction: A smartphone screen lights up on a tap, sending a glowing pulse into a server rack that pulls data blocks from a database cylinder.
    """
    s = Scene(p, d, a)
    # Paths connecting phone -> server -> database
    s.add(
        f'<line id="{s.id("l1")}" x1="275" y1="880" x2="430" y2="880" stroke="rgba(255,255,255,0.28)" stroke-width="6" stroke-dasharray="12 10"/>'
        f'<line id="{s.id("l2")}" x1="650" y1="880" x2="780" y2="880" stroke="rgba(255,255,255,0.28)" stroke-width="6" stroke-dasharray="12 10"/>'
    )
    # Smartphone (left)
    s.add(
        f'<g id="{s.id("phone")}">'
        f'<rect x="105" y="710" width="170" height="340" rx="28" fill="{HEX_DARK}" stroke="#fff" stroke-width="8"/>'
        f'<rect id="{s.id("scr")}" x="123" y="745" width="134" height="255" rx="14" fill="rgba(56,189,248,0.18)"/>'
        f'<circle cx="190" cy="1024" r="10" fill="rgba(255,255,255,0.5)"/>'
        f'</g>'
        f'<circle id="{s.id("tap")}" cx="190" cy="860" r="24" fill="none" stroke="{HEX_CYAN}" stroke-width="6" opacity="0"/>'
    )
    # Server rack (center)
    s.add(
        f'<g id="{s.id("srv")}">'
        f'<rect x="430" y="700" width="220" height="360" rx="22" fill="{HEX_DARK}" stroke="{HEX_RUST}" stroke-width="8"/>'
        f'<rect x="455" y="735" width="170" height="72" rx="12" fill="rgba(255,255,255,0.08)"/>'
        f'<rect x="455" y="835" width="170" height="72" rx="12" fill="rgba(255,255,255,0.08)"/>'
        f'<rect x="455" y="935" width="170" height="72" rx="12" fill="rgba(255,255,255,0.08)"/>'
        f'<circle id="{s.id("led1")}" cx="482" cy="771" r="10" fill="{HEX_STEEL}"/>'
        f'<circle id="{s.id("led2")}" cx="482" cy="871" r="10" fill="{HEX_STEEL}"/>'
        f'<circle id="{s.id("led3")}" cx="482" cy="971" r="10" fill="{HEX_STEEL}"/>'
        f'</g>'
    )
    # Database cylinder (right)
    s.add(
        f'<g id="{s.id("db")}">'
        f'<path d="M780 760 v230 a100 34 0 0 0 200 0 v-230" fill="rgba(56,189,248,0.12)" stroke="{HEX_CYAN}" stroke-width="8"/>'
        f'<ellipse cx="880" cy="760" rx="100" ry="34" fill="{HEX_DARK}" stroke="{HEX_CYAN}" stroke-width="8"/>'
        f'<path d="M780 840 a100 34 0 0 0 200 0" fill="none" stroke="{HEX_CYAN}" stroke-width="5" opacity="0.65"/>'
        f'<path d="M780 920 a100 34 0 0 0 200 0" fill="none" stroke="{HEX_CYAN}" stroke-width="5" opacity="0.65"/>'
        f'</g>'
    )
    # Glowing pulse & data blocks
    s.add(f'<circle id="{s.id("pulse")}" cx="260" cy="880" r="18" fill="{HEX_CYAN}" {s.glow} opacity="0"/>')
    for i in range(3):
        s.add(f'<rect id="{s.id(f"blk{i}")}" x="858" y="{795 + i * 65}" width="44" height="36" rx="8" fill="{HEX_GREEN}" {s.glow} opacity="0"/>')

    s.enter("phone", {"y": 40}, at=0.1, dur=0.45)
    s.enter("srv", {"y": 40}, at=0.2, dur=0.45)
    s.enter("db", {"y": 40}, at=0.3, dur=0.45)

    # Tap lights up screen
    s.from_to("tap", {"scale": 0.4, "opacity": 1, "svgOrigin": "190 860"},
              {"scale": 2.4, "opacity": 0, "svgOrigin": "190 860"}, at=0.55, dur=0.55)
    s.to("scr", {"fill": "rgba(56,189,248,0.65)"}, at=0.65, dur=0.35)

    # Pulse travels to server, LEDs activate, then pulls data blocks from DB
    s.set("pulse", {"opacity": 1}, 0.9)
    s.to("pulse", {"x": 270}, at=0.9, dur=0.65, ease="power2.inOut")
    for idx, led in enumerate(("led1", "led2", "led3")):
        s.to(led, {"fill": HEX_GREEN}, at=1.55 + idx * 0.15, dur=0.2)
    s.to("pulse", {"x": 600}, at=1.85, dur=0.6, ease="power2.inOut")
    s.to("pulse", {"opacity": 0}, at=2.45, dur=0.15)

    # Data blocks pull from DB -> server -> phone
    for i in range(3):
        t0 = 2.45 + i * 0.25
        s.set(f"blk{i}", {"opacity": 1}, t0)
        s.to(f"blk{i}", {"x": -340}, at=t0, dur=0.75, ease="power2.out")
        s.to(f"blk{i}", {"x": -690, "opacity": 0}, at=t0 + 0.85, dur=0.75, ease="power2.in")
    s.loop("led2", {"opacity": 0.35}, 0.4, at=2.2)
    return s.build()


def scene_3(p, d, a, sc):
    """9-14s CURIOSITY_BUILD_UP
    VO: So why do developers compare a systems language to an API query tool?
    Direction: A split blueprint unfolds: on the left, a CPU chip with `0` garbage-collector pauses; on the right, a single API arrow selecting `3` specific data fields.
    """
    s = Scene(p, d, a)
    # Blueprint divider
    s.add(f'<line id="{s.id("div")}" x1="540" y1="470" x2="540" y2="1380" stroke="rgba(255,255,255,0.28)" stroke-width="5" stroke-dasharray="14 12"/>')
    s.enter("div", {"scaleY": 0, "transformOrigin": "50% 50%"}, at=0.1, dur=0.5)

    # Left: CPU chip + 0 GC pauses
    pins = []
    for k in range(4):
        off = 175 + k * 60
        pins.append(f'<rect x="{off}" y="605" width="16" height="35" rx="4" fill="{HEX_STEEL}"/>')
        pins.append(f'<rect x="{off}" y="900" width="16" height="35" rx="4" fill="{HEX_STEEL}"/>')
        oy = 675 + k * 58
        pins.append(f'<rect x="115" y="{oy}" width="35" height="16" rx="4" fill="{HEX_STEEL}"/>')
        pins.append(f'<rect x="390" y="{oy}" width="35" height="16" rx="4" fill="{HEX_STEEL}"/>')
    s.add(
        f'<g id="{s.id("cpu")}">'
        + "".join(pins)
        + f'<rect x="150" y="640" width="240" height="260" rx="24" fill="{HEX_DARK}" stroke="{HEX_RUST}" stroke-width="8"/>'
        + f'<rect id="{s.id("die")}" x="198" y="688" width="144" height="164" rx="14" fill="rgba(249,115,22,0.22)" stroke="{HEX_RUST}" stroke-width="5"/>'
        + '</g>'
    )
    s.text("gc_num", 270, 1090, "0 PAUSES", 48, GREEN, 900)
    s.text("cpu_lbl", 270, 560, "SYSTEMS", 38, ORANGE, 800)

    s.enter("cpu", {"scale": 0.5, "svgOrigin": "270 770"}, at=0.25, dur=0.55, ease="back.out(1.6)")
    s.enter("cpu_lbl", {"opacity": 0}, at=0.35, dur=0.35)
    s.enter("gc_num", {"y": 25}, at=0.8, dur=0.45)
    s.loop("die", {"opacity": 0.45}, 0.55, at=0.9)

    # Right: API arrow selecting 3 specific data fields out of 5
    s.text("api_lbl", 810, 560, "API QUERY", 38, HEX_GQL, 800)
    s.enter("api_lbl", {"opacity": 0}, at=0.45, dur=0.35)
    selected = {0, 2, 4}
    for i in range(5):
        fy = 640 + i * 74
        s.add(f'<rect id="{s.id(f"fld{i}")}" x="690" y="{fy}" width="260" height="50" rx="12" fill="rgba(255,255,255,0.12)" stroke="rgba(255,255,255,0.4)" stroke-width="4"/>')
        s.enter(f"fld{i}", {"x": 40}, at=0.5 + i * 0.08, dur=0.35)
    s.arrow("api_arr", 565, 790, 675, 790, color=HEX_GQL, width=11)
    s.enter("api_arr", {"x": -40}, at=1.1, dur=0.4)

    sel_t = max(1.4, d * 0.35)
    for i in range(5):
        if i in selected:
            s.to(f"fld{i}", {"fill": "rgba(52,211,153,0.35)", "stroke": HEX_GREEN}, at=sel_t + i * 0.12, dur=0.35)
        else:
            s.to(f"fld{i}", {"opacity": 0.2}, at=sel_t + 0.2, dur=0.4)
    s.text("fld_num", 810, 1090, "3 FIELDS", 48, HEX_GQL, 900)
    s.enter("fld_num", {"y": 25}, at=sel_t + 0.4, dur=0.45)
    s.loop("api_arr", {"x": 14}, 0.6, at=sel_t + 0.5)
    return s.build()


def scene_4(p, d, a, sc):
    """14-23s CORE_EXPLANATION
    VO: Rust builds the engine—fast, memory-safe code without a garbage collector. GraphQL is the menu—clients ask for exact fields in one request.
    Direction: Rust's memory blocks lock tightly into a gear engine with zero leaks, while a GraphQL query trims away extra payload boxes into `1` compact packet.
    """
    s = Scene(p, d, a)
    # Top half: Rust engine + 4 memory blocks locking in tightly
    s.text("r_hdr", 230, 500, "RUST ENGINE", 40, ORANGE, 800)
    _gear_svg(s, "eng", 540, 680, r_out=125, r_in=96, teeth=10, fill=HEX_RUST, stroke=HEX_RUST)
    s.enter("r_hdr", {"opacity": 0}, at=0.1, dur=0.35)
    s.enter("eng", {"scale": 0.4, "svgOrigin": "540 680"}, at=0.15, dur=0.5, ease="back.out(1.5)")
    s.to("eng", {"rotation": 360, "svgOrigin": "540 680"}, at=0.7, dur=max(3.0, d - 0.8), ease="none")

    mem_targets = [(-170, -70), (170, -70), (-170, 70), (170, 70)]
    for i, (dx, dy) in enumerate(mem_targets):
        bx, by = 540 + dx * 2.1 - 36, 680 + dy * 1.4 - 24
        s.add(f'<rect id="{s.id(f"mem{i}")}" x="{bx:.0f}" y="{by:.0f}" width="72" height="48" rx="10" fill="{HEX_GREEN}" stroke="#fff" stroke-width="4" opacity="0"/>')
        t_in = 0.7 + i * 0.35
        s.set(f"mem{i}", {"opacity": 1}, t_in)
        s.to(f"mem{i}", {"x": -dx * 1.1, "y": -dy * 0.4}, at=t_in, dur=0.6, ease="back.out(1.7)")

    # Divider
    s.add('<line x1="160" y1="910" x2="920" y2="910" stroke="rgba(255,255,255,0.2)" stroke-width="4" stroke-dasharray="12 10"/>')

    # Bottom half: GraphQL trims extra payload boxes into 1 compact packet
    gql_t = max(3.2, d * 0.45)
    s.text("g_hdr", 250, 990, "GRAPHQL MENU", 40, HEX_GQL, 800)
    s.enter("g_hdr", {"opacity": 0}, at=gql_t, dur=0.35)

    for i in range(5):
        bx = 175 + i * 155
        s.add(f'<rect id="{s.id(f"pay{i}")}" x="{bx}" y="1080" width="120" height="90" rx="14" fill="rgba(255,255,255,0.14)" stroke="{HEX_GQL}" stroke-width="5"/>')
        s.enter(f"pay{i}", {"y": 30}, at=gql_t + 0.1 + i * 0.08, dur=0.35)

    trim_t = gql_t + 1.0
    for i in (1, 3, 4):
        s.to(f"pay{i}", {"scale": 0.1, "opacity": 0, "svgOrigin": f"{235 + i * 155} 1125"}, at=trim_t, dur=0.45, ease="power2.in")
    for i in (0, 2):
        s.to(f"pay{i}", {"x": 480 - (175 + i * 155), "fill": HEX_CYAN, "stroke": "#fff"}, at=trim_t + 0.45, dur=0.6, ease="power3.inOut")

    s.add(f'<rect id="{s.id("pkt")}" x="455" y="1065" width="170" height="120" rx="22" fill="{HEX_GQL}" stroke="#fff" stroke-width="7" {s.glow} opacity="0"/>')
    s.text("pkt_lbl", 540, 1275, "1 PACKET", 48, HEX_CYAN, 900)
    s.set("pkt_lbl", {"opacity": 0}, 0)
    pkt_t = trim_t + 1.05
    s.from_to("pkt", {"scale": 0.4, "opacity": 0, "svgOrigin": "540 1125"},
              {"scale": 1, "opacity": 1, "svgOrigin": "540 1125"}, at=pkt_t, dur=0.45, ease="back.out(2)")
    s.to("pkt_lbl", {"opacity": 1}, at=pkt_t + 0.15, dur=0.35)
    s.loop("pkt", {"y": -10}, 0.55, at=pkt_t + 0.5)
    return s.build()


def scene_5(p, d, a, sc):
    """23-29s THE_BIG_REVEAL
    VO: Here's the twist: you don't pick one. Teams write GraphQL servers in Rust for speed and safety.
    Direction: The GraphQL hexagon snaps directly onto the Rust gear engine, spinning together as requests stream through without slowing down.
    """
    s = Scene(p, d, a)
    _gear_svg(s, "rust_core", 540, 880, r_out=155, r_in=120, teeth=10, fill=HEX_RUST, stroke=HEX_RUST)
    _hex_graph_svg(s, "gql_core", 540, 880, r=92, stroke=HEX_GQL, node_fill=HEX_GQL)
    s.add(f'<circle id="{s.id("ring")}" cx="540" cy="880" r="140" fill="none" stroke="{HEX_CYAN}" stroke-width="10" opacity="0"/>')

    s.from_to("rust_core", {"x": -340, "opacity": 0}, {"x": -220, "opacity": 1}, at=0.1, dur=0.45)
    s.from_to("gql_core", {"x": 340, "opacity": 0}, {"x": 220, "opacity": 1}, at=0.1, dur=0.45)

    snap_t = max(1.1, d * 0.25)
    s.to("rust_core", {"x": 0}, at=snap_t, dur=0.6, ease="power3.inOut")
    s.to("gql_core", {"x": 0}, at=snap_t, dur=0.6, ease="power3.inOut")

    hit_t = snap_t + 0.58
    s.from_to("ring", {"scale": 0.4, "opacity": 1, "svgOrigin": "540 880"},
              {"scale": 2.2, "opacity": 0, "svgOrigin": "540 880"}, at=hit_t, dur=0.6, ease="power2.out")

    # Spin together concentrically at (540, 880)
    spin_dur = max(1.5, d - hit_t)
    s.to("rust_core", {"rotation": 360, "svgOrigin": "540 880"}, at=hit_t, dur=spin_dur, ease="none")
    s.to("gql_core", {"rotation": 360, "svgOrigin": "540 880"}, at=hit_t, dur=spin_dur, ease="none")

    # Requests stream straight through without slowing down
    for i in range(5):
        rt = hit_t + 0.2 + i * 0.55
        if rt < d - 0.3:
            s.add(f'<circle id="{s.id(f"req{i}")}" cx="80" cy="{840 + (i % 3) * 40}" r="18" fill="{HEX_GREEN}" {s.glow} opacity="0"/>')
            s.set(f"req{i}", {"opacity": 1}, rt)
            s.to(f"req{i}", {"x": 920}, at=rt, dur=1.1, ease="none")
    return s.build()


def scene_6(p, d, a, sc):
    """29-34s REAL_WORLD_APPLICATION
    VO: Your phone gets only the JSON it needs, served at native machine speed.
    Direction: A compact JSON packet zips from the combined Rust-GraphQL server straight into the phone UI, filling a user card cleanly.
    """
    s = Scene(p, d, a)
    # Combined Rust + GraphQL server (left)
    _gear_svg(s, "srv_g", 210, 880, r_out=115, r_in=88, teeth=8, fill=HEX_RUST, stroke=HEX_RUST)
    _hex_graph_svg(s, "srv_h", 210, 880, r=66, stroke=HEX_GQL, node_fill=HEX_GQL)
    s.enter("srv_g", {"scale": 0.4, "svgOrigin": "210 880"}, at=0.1, dur=0.4)
    s.enter("srv_h", {"scale": 0.4, "svgOrigin": "210 880"}, at=0.15, dur=0.4)
    s.to("srv_g", {"rotation": 360, "svgOrigin": "210 880"}, at=0.5, dur=max(1.5, d - 0.5), ease="none")

    # Beam to phone
    s.add('<line x1="335" y1="880" x2="625" y2="880" stroke="rgba(255,255,255,0.22)" stroke-width="6" stroke-dasharray="12 10"/>')

    # Phone UI with User Card (right)
    s.add(
        f'<g id="{s.id("ph")}">'
        f'<rect x="635" y="610" width="320" height="560" rx="38" fill="{HEX_DARK}" stroke="#fff" stroke-width="9"/>'
        f'<rect x="660" y="660" width="270" height="450" rx="20" fill="rgba(255,255,255,0.06)"/>'
        f'<rect x="682" y="715" width="226" height="280" rx="20" fill="rgba(255,255,255,0.08)" stroke="rgba(255,255,255,0.2)" stroke-width="4"/>'
        f'<circle id="{s.id("av")}" cx="795" cy="785" r="42" fill="{HEX_CYAN}" opacity="0"/>'
        f'<rect id="{s.id("nm")}" x="712" y="852" width="166" height="24" rx="10" fill="#fff" opacity="0"/>'
        f'<rect id="{s.id("rl")}" x="735" y="894" width="120" height="18" rx="9" fill="{HEX_STEEL}" opacity="0"/>'
        f'<rect id="{s.id("ok")}" x="740" y="936" width="110" height="32" rx="16" fill="{HEX_GREEN}" opacity="0"/>'
        f'</g>'
    )
    s.enter("ph", {"y": 40}, at=0.2, dur=0.45)

    # Compact JSON packet zips across
    s.add(
        f'<g id="{s.id("json")}" opacity="0">'
        f'<rect x="275" y="845" width="90" height="70" rx="14" fill="{HEX_GQL}" stroke="#fff" stroke-width="5" {s.glow}/>'
        f'</g>'
    )
    s.text("braces", 320, 895, "{ }", 34, WHITE, 900)
    s.set("braces", {"opacity": 0}, 0)

    zip_t = 0.65
    s.set("json", {"opacity": 1}, zip_t).set("braces", {"opacity": 1}, zip_t)
    s.to("json", {"x": 380}, at=zip_t, dur=0.7, ease="power2.inOut")
    s.to("braces", {"x": 380}, at=zip_t, dur=0.7, ease="power2.inOut")
    s.to("json", {"opacity": 0}, at=zip_t + 0.7, dur=0.2)
    s.to("braces", {"opacity": 0}, at=zip_t + 0.7, dur=0.2)

    # Fill User Card cleanly
    fill_t = zip_t + 0.75
    s.from_to("av", {"scale": 0.3, "opacity": 0, "svgOrigin": "795 785"},
              {"scale": 1, "opacity": 1, "svgOrigin": "795 785"}, at=fill_t, dur=0.4, ease="back.out(2)")
    s.from_to("nm", {"scaleX": 0, "opacity": 0, "transformOrigin": "0% 50%"},
              {"scaleX": 1, "opacity": 1, "transformOrigin": "0% 50%"}, at=fill_t + 0.2, dur=0.35)
    s.from_to("rl", {"scaleX": 0, "opacity": 0, "transformOrigin": "0% 50%"},
              {"scaleX": 1, "opacity": 1, "transformOrigin": "0% 50%"}, at=fill_t + 0.35, dur=0.35)
    s.from_to("ok", {"scale": 0.4, "opacity": 0, "svgOrigin": "795 952"},
              {"scale": 1, "opacity": 1, "svgOrigin": "795 952"}, at=fill_t + 0.55, dur=0.35, ease="back.out(2)")
    s.loop("ok", {"opacity": 0.65}, 0.5, at=fill_t + 1.0)
    return s.build()


def scene_7(p, d, a, sc):
    """34-38s STRONG_CLOSING
    VO: Rust is the muscle, GraphQL is the order—next up, how REST compares.
    Direction: Next-episode card.
    """
    s = Scene(p, d, a)
    s.add(
        f'<rect id="{s.id("card")}" x="130" y="610" width="820" height="580" rx="40" '
        f'fill="rgba(15,23,42,0.88)" stroke="{HEX_CYAN}" stroke-width="8" {s.glow}/>'
    )
    s.text("pill", 540, 705, "NEXT EPISODE", 34, HEX_CYAN, 800)
    _hex_graph_svg(s, "g_icon", 390, 900, r=72, stroke=HEX_GQL, node_fill=HEX_GQL)
    s.text("vs", 540, 916, "VS", 44, WHITE, 900)
    s.add(
        f'<g id="{s.id("rest")}" {s.glow}>'
        f'<rect x="625" y="835" width="130" height="130" rx="22" fill="rgba(56,189,248,0.18)" stroke="{HEX_CYAN}" stroke-width="7"/>'
        f'<line x1="652" y1="875" x2="728" y2="875" stroke="{HEX_CYAN}" stroke-width="8" stroke-linecap="round"/>'
        f'<line x1="652" y1="905" x2="728" y2="905" stroke="{HEX_CYAN}" stroke-width="8" stroke-linecap="round"/>'
        f'<line x1="652" y1="935" x2="705" y2="935" stroke="{HEX_CYAN}" stroke-width="8" stroke-linecap="round"/>'
        f'</g>'
    )
    s.text("title", 540, 1085, "GRAPHQL VS REST", 54, WHITE, 900)
    s.arrow("nxt", 450, 1140, 630, 1140, color=GREEN, width=8)

    s.enter("card", {"scale": 0.85, "svgOrigin": "540 900"}, at=0.08, dur=0.45, ease="back.out(1.4)")
    s.enter("pill", {"y": -15}, at=0.25, dur=0.35)
    s.enter("g_icon", {"scale": 0.4, "svgOrigin": "390 900"}, at=0.4, dur=0.45, ease="back.out(2)")
    s.enter("vs", {"opacity": 0}, at=0.55, dur=0.3)
    s.enter("rest", {"scale": 0.4, "svgOrigin": "690 900"}, at=0.6, dur=0.45, ease="back.out(2)")
    s.enter("title", {"y": 20}, at=0.75, dur=0.45)
    s.enter("nxt", {"x": -30}, at=0.95, dur=0.4)
    s.loop("nxt", {"x": 20}, 0.55, at=1.35)
    return s.build()
