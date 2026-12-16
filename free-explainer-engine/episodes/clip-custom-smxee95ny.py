"""Bespoke animations for clip-custom-smxee95ny: What Is a Board of Studies?

One function per scene, written from that scene's visual direction. Kit and rules: engine/visuals/kit.py
"""
from engine.visuals.kit import BLUE, GREEN, ORANGE, RED, WHITE, YEL, Scene, math  # noqa: F401

HEX_SLATE = "#1e293b"
HEX_NAVY = "#0f172a"
HEX_GOLD = "#facc15"
HEX_TEAL = "#2dd4bf"
HEX_BLUE = "#60a5fa"
HEX_GREEN = "#34d399"
HEX_ORANGE = "#fb923c"
HEX_RED = "#f87171"


def _gear_path(cx: float, cy: float, r_outer: float, r_inner: float, teeth: int = 8) -> str:
    """Build a crisp SVG gear path centered at (cx, cy)."""
    pts = []
    step = 2 * math.pi / (teeth * 4)
    for i in range(teeth * 4):
        ang = i * step - math.pi / 2
        r = r_outer if (i % 4 in (0, 1)) else r_inner
        pts.append(f"{cx + r * math.cos(ang):.1f},{cy + r * math.sin(ang):.1f}")
    return "M" + " L".join(pts) + " Z"


def _person_silhouette(cx: float, cy: float, fill: str, cap_color: str | None = None, scale: float = 1.0) -> str:
    """Stylized bust silhouette with optional academic mortarboard cap."""
    r_head = 28 * scale
    bw = 54 * scale
    bh = 52 * scale
    parts = [
        f'<circle cx="{cx:.1f}" cy="{cy - 24 * scale:.1f}" r="{r_head:.1f}" fill="{fill}"/>',
        f'<path d="M{cx - bw:.1f} {cy + 46 * scale:.1f} '
        f'C{cx - bw:.1f} {cy + 8 * scale:.1f}, {cx + bw:.1f} {cy + 8 * scale:.1f}, {cx + bw:.1f} {cy + 46 * scale:.1f} '
        f'L{cx + bw:.1f} {cy + bh:.1f} L{cx - bw:.1f} {cy + bh:.1f} Z" fill="{fill}"/>',
    ]
    if cap_color:
        cw = 38 * scale
        parts.append(
            f'<polygon points="{cx:.1f},{cy - 68 * scale:.1f} {cx + cw:.1f},{cy - 54 * scale:.1f} '
            f'{cx:.1f},{cy - 40 * scale:.1f} {cx - cw:.1f},{cy - 54 * scale:.1f}" fill="{cap_color}"/>'
        )
        parts.append(
            f'<line x1="{cx + cw - 4:.1f}" y1="{cy - 54 * scale:.1f}" '
            f'x2="{cx + cw - 4:.1f}" y2="{cy - 32 * scale:.1f}" stroke="{cap_color}" stroke-width="4" stroke-linecap="round"/>'
        )
    return "".join(parts)


def scene_1(p, d, a, sc):
    """0-4s HOOK
    VO: Your professors never picked your syllabus alone—one board shaped every exam.
    Direction: A thick syllabus binder slides onto a desk while an official seal stamps across an exam paper as a glowing committee table rises behind it.
    """
    s = Scene(p, d, a)

    # Background glowing committee table rising behind the desk
    table_seats = "".join(
        f'<circle cx="{540 + 250 * math.cos(ang):.1f}" cy="{690 + 85 * math.sin(ang):.1f}" r="28" '
        f'fill="rgba(96,165,250,0.32)" stroke="{HEX_BLUE}" stroke-width="4"/>'
        for ang in (-2.5, -1.95, -1.57, -1.19, -0.64)
    )
    s.add(
        f'<g id="{s.id("board")}" {s.glow}>'
        f'{table_seats}'
        f'<ellipse cx="540" cy="740" rx="340" ry="88" fill="rgba(30,41,59,0.92)" stroke="{HEX_BLUE}" stroke-width="6"/>'
        f'<ellipse cx="540" cy="740" rx="260" ry="52" fill="none" stroke="rgba(255,255,255,0.22)" stroke-width="3"/>'
        f'</g>'
    )
    s.text("board_lbl", 540, 752, "BOARD OF STUDIES", 30, BLUE, 800)

    # Desk surface
    s.add(
        f'<g id="{s.id("desk")}">'
        f'<rect x="100" y="1210" width="880" height="36" rx="12" fill="rgba(148,163,184,0.35)" stroke="rgba(255,255,255,0.4)" stroke-width="3"/>'
        f'<rect x="150" y="1246" width="36" height="140" rx="8" fill="rgba(148,163,184,0.2)"/>'
        f'<rect x="894" y="1246" width="36" height="140" rx="8" fill="rgba(148,163,184,0.2)"/>'
        f'</g>'
    )

    # Thick syllabus binder sliding onto the left side of the desk
    s.add(
        f'<g id="{s.id("binder")}">'
        f'<rect x="170" y="920" width="260" height="290" rx="18" fill="{HEX_SLATE}" stroke="{HEX_BLUE}" stroke-width="8"/>'
        f'<rect x="170" y="920" width="54" height="290" rx="14" fill="{HEX_BLUE}"/>'
        f'<circle cx="197" cy="985" r="10" fill="{HEX_NAVY}"/><circle cx="197" cy="1065" r="10" fill="{HEX_NAVY}"/><circle cx="197" cy="1145" r="10" fill="{HEX_NAVY}"/>'
        f'<rect x="252" y="975" width="144" height="58" rx="10" fill="rgba(255,255,255,0.12)"/>'
        f'</g>'
    )
    s.text("bin_lbl", 324, 1015, "SYLLABUS", 28, WHITE, 800)

    # Exam paper on the right side of the desk
    s.add(
        f'<g id="{s.id("exam")}">'
        f'<rect x="570" y="885" width="300" height="325" rx="16" fill="rgba(248,250,252,0.95)" stroke="rgba(148,163,184,0.6)" stroke-width="5"/>'
        f'<rect x="610" y="925" width="130" height="20" rx="6" fill="{HEX_SLATE}"/>'
        f'<line x1="610" y1="985" x2="830" y2="985" stroke="#94a3b8" stroke-width="8" stroke-linecap="round"/>'
        f'<line x1="610" y1="1030" x2="810" y2="1030" stroke="#cbd5e1" stroke-width="8" stroke-linecap="round"/>'
        f'<line x1="610" y1="1075" x2="780" y2="1075" stroke="#cbd5e1" stroke-width="8" stroke-linecap="round"/>'
        f'<line x1="610" y1="1120" x2="820" y2="1120" stroke="#cbd5e1" stroke-width="8" stroke-linecap="round"/>'
        f'</g>'
    )
    s.text("ex_lbl", 675, 941, "EXAM", 24, WHITE, 800)

    # Official seal stamping across the exam paper
    s.add(
        f'<g id="{s.id("seal")}">'
        f'<circle cx="765" cy="1095" r="70" fill="rgba(185,28,28,0.16)" stroke="#dc2626" stroke-width="9"/>'
        f'<circle cx="765" cy="1095" r="52" fill="none" stroke="#dc2626" stroke-width="4" stroke-dasharray="10 7"/>'
        f'</g>'
    )
    s.text("seal_txt", 765, 1105, "APPROVED", 22, "#dc2626", 900)
    s.add(f'<circle id="{s.id("ring")}" cx="765" cy="1095" r="76" fill="none" stroke="#dc2626" stroke-width="6" opacity="0"/>')

    # Animations
    s.enter("desk", {"y": 60}, at=0.05, dur=0.45)
    s.enter("board", {"y": 140, "scale": 0.85, "svgOrigin": "540 740"}, at=0.15, dur=0.85, ease="power3.out")
    s.enter("board_lbl", {"y": 140}, at=0.25, dur=0.75)

    s.enter("binder", {"x": -260}, at=0.25, dur=0.65, ease="power3.out")
    s.enter("bin_lbl", {"x": -260}, at=0.25, dur=0.65, ease="power3.out")

    s.enter("exam", {"y": 50}, at=0.4, dur=0.55)
    s.enter("ex_lbl", {"y": 50}, at=0.4, dur=0.55)

    stamp_at = max(1.4, d * 0.55)
    s.enter("seal", {"scale": 2.4, "svgOrigin": "765 1095"}, at=stamp_at, dur=0.32, ease="power4.in")
    s.enter("seal_txt", {"scale": 2.4, "svgOrigin": "765 1095"}, at=stamp_at, dur=0.32, ease="power4.in")
    s.from_to("ring", {"scale": 0.9, "opacity": 0.95, "svgOrigin": "765 1095"},
              {"scale": 1.85, "opacity": 0, "svgOrigin": "765 1095"}, at=stamp_at + 0.28, dur=0.55, ease="power2.out")

    s.loop("board", {"y": -10}, cycle=1.1, at=1.1)
    s.loop("board_lbl", {"y": -10}, cycle=1.1, at=1.1)
    return s.build()


def scene_2(p, d, a, sc):
    """4-9s RELATABLE_CONNECTION
    VO: Think about your toughest college subject, its textbook list, and its grading rules.
    Direction: Three stacked icons—a lecture notebook, a row of textbooks, and a graded rubric sheet—flip open in sequence and link together with crisp glowing lines.
    """
    s = Scene(p, d, a)

    # Connecting glowing lines between the 3 stacked cards (no s.glow on straight vertical lines)
    s.add(
        f'<path id="{s.id("link1")}" d="M540 705 L540 805" fill="none" stroke="{HEX_BLUE}" stroke-width="8" '
        f'stroke-linecap="round" stroke-dasharray="110" stroke-dashoffset="110"/>'
        f'<path id="{s.id("link2")}" d="M540 1025 L540 1125" fill="none" stroke="{HEX_GREEN}" stroke-width="8" '
        f'stroke-linecap="round" stroke-dasharray="110" stroke-dashoffset="110"/>'
    )

    # 1. Lecture Notebook (top)
    s.add(
        f'<g id="{s.id("nb")}">'
        f'<rect x="270" y="485" width="540" height="220" rx="24" fill="rgba(30,41,59,0.9)" stroke="{HEX_BLUE}" stroke-width="6"/>'
        f'<rect x="315" y="515" width="160" height="160" rx="12" fill="rgba(96,165,250,0.18)" stroke="{HEX_BLUE}" stroke-width="4"/>'
        f'<line x1="345" y1="560" x2="445" y2="560" stroke="#fff" stroke-width="6" stroke-linecap="round"/>'
        f'<line x1="345" y1="595" x2="430" y2="595" stroke="#94a3b8" stroke-width="6" stroke-linecap="round"/>'
        f'<line x1="345" y1="630" x2="440" y2="630" stroke="#94a3b8" stroke-width="6" stroke-linecap="round"/>'
        f'</g>'
    )
    s.text("nb_t", 640, 608, "LECTURE NOTES", 34, WHITE, 800)

    # 2. Row of Textbooks (middle)
    s.add(
        f'<g id="{s.id("books")}">'
        f'<rect x="270" y="805" width="540" height="220" rx="24" fill="rgba(30,41,59,0.9)" stroke="{HEX_GOLD}" stroke-width="6"/>'
        f'<rect x="320" y="845" width="44" height="140" rx="8" fill="{HEX_BLUE}"/>'
        f'<rect x="372" y="835" width="46" height="150" rx="8" fill="{HEX_GOLD}"/>'
        f'<rect x="426" y="852" width="44" height="133" rx="8" fill="{HEX_ORANGE}"/>'
        f'</g>'
    )
    s.text("bk_t", 640, 928, "TEXTBOOK LIST", 34, WHITE, 800)

    # 3. Graded Rubric Sheet (bottom)
    s.add(
        f'<g id="{s.id("rubric")}">'
        f'<rect x="270" y="1125" width="540" height="220" rx="24" fill="rgba(30,41,59,0.9)" stroke="{HEX_GREEN}" stroke-width="6"/>'
        f'<rect x="315" y="1160" width="160" height="150" rx="14" fill="rgba(52,211,153,0.16)" stroke="{HEX_GREEN}" stroke-width="4"/>'
        f'<path d="M345 1235 L375 1265 L435 1200" fill="none" stroke="{HEX_GREEN}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>'
        f'</g>'
    )
    s.text("rb_t", 640, 1248, "GRADING RULES", 34, WHITE, 800)

    # Sequence flip-open animations
    t1, t2, t3 = 0.2, d * 0.34, d * 0.64
    s.enter("nb", {"scaleY": 0.1, "svgOrigin": "540 595"}, at=t1, dur=0.55, ease="back.out(1.6)")
    s.enter("nb_t", {"scale": 0.7, "svgOrigin": "640 595"}, at=t1 + 0.12, dur=0.45)

    s.draw("link1", 110, at=t2 - 0.25, dur=0.4)
    s.enter("books", {"scaleY": 0.1, "svgOrigin": "540 915"}, at=t2, dur=0.55, ease="back.out(1.6)")
    s.enter("bk_t", {"scale": 0.7, "svgOrigin": "640 915"}, at=t2 + 0.12, dur=0.45)

    s.draw("link2", 110, at=t3 - 0.25, dur=0.4)
    s.enter("rubric", {"scaleY": 0.1, "svgOrigin": "540 1235"}, at=t3, dur=0.55, ease="back.out(1.6)")
    s.enter("rb_t", {"scale": 0.7, "svgOrigin": "640 1235"}, at=t3 + 0.12, dur=0.45)

    # Subtle continuous float
    s.loop("nb", {"y": -6}, cycle=1.3, at=t1 + 0.6)
    s.loop("books", {"y": -6}, cycle=1.3, at=t2 + 0.6)
    s.loop("rubric", {"y": -6}, cycle=1.3, at=t3 + 0.6)
    return s.build()


def scene_3(p, d, a, sc):
    """9-14s CURIOSITY_BUILD_UP
    VO: Who actually decides what you must learn—and what gets cut from your degree?
    Direction: A branching curriculum tree splits into glowing topic nodes while outdated pages peel away and new topic tiles snap into place.
    """
    s = Scene(p, d, a)

    # Branching curriculum tree
    branches = [
        ("tr", "M540 1350 L540 1120", 240, False),
        ("bl", "M540 1120 C420 1050, 320 980, 270 860", 390, True),
        ("br", "M540 1120 C660 1050, 760 980, 810 860", 390, True),
        ("bm", "M540 1120 L540 810", 320, False),
        ("tl", "M270 860 C240 740, 260 660, 320 600", 300, True),
        ("tr2", "M810 860 C840 740, 820 660, 760 600", 300, True),
    ]
    for key, path_d, length, use_glow in branches:
        gl = s.glow if use_glow else ""
        s.add(
            f'<path id="{s.id(key)}" d="{path_d}" fill="none" stroke="{HEX_BLUE}" stroke-width="10" '
            f'stroke-linecap="round" stroke-dasharray="{length}" stroke-dashoffset="{length}" {gl}/>'
        )
    s.add(f'<circle id="{s.id("root")}" cx="540" cy="1350" r="24" fill="{HEX_BLUE}" {s.glow}/>')

    # Glowing topic nodes
    nodes = [(270, 860), (810, 860), (540, 810), (320, 600), (760, 600)]
    for i, (nx, ny) in enumerate(nodes):
        s.add(f'<circle id="{s.id(f"nd{i}")}" cx="{nx}" cy="{ny}" r="20" fill="{HEX_GOLD}" {s.glow}/>')

    # Outdated pages that peel away
    s.add(
        f'<g id="{s.id("old1")}">'
        f'<rect x="145" y="755" width="160" height="190" rx="14" fill="rgba(100,116,139,0.75)" stroke="{HEX_RED}" stroke-width="5"/>'
        f'<line x1="175" y1="795" x2="275" y2="905" stroke="{HEX_RED}" stroke-width="8" stroke-linecap="round"/>'
        f'<line x1="275" y1="795" x2="175" y2="905" stroke="{HEX_RED}" stroke-width="8" stroke-linecap="round"/>'
        f'</g>'
    )
    s.add(
        f'<g id="{s.id("old2")}">'
        f'<rect x="775" y="755" width="160" height="190" rx="14" fill="rgba(100,116,139,0.75)" stroke="{HEX_RED}" stroke-width="5"/>'
        f'<line x1="805" y1="795" x2="905" y2="905" stroke="{HEX_RED}" stroke-width="8" stroke-linecap="round"/>'
        f'<line x1="905" y1="795" x2="805" y2="905" stroke="{HEX_RED}" stroke-width="8" stroke-linecap="round"/>'
        f'</g>'
    )

    # New topic tiles snapping into place
    tiles = [
        ("tile1", 215, 550, 210, 96, "CORE THEORY", HEX_TEAL),
        ("tile2", 435, 730, 210, 96, "AI & DATA", HEX_GREEN),
        ("tile3", 655, 550, 210, 96, "LAB SKILLS", HEX_GOLD),
    ]
    for key, x, y, w, h, label, col in tiles:
        s.add(
            f'<g id="{s.id(key)}" {s.glow}>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="18" fill="{HEX_SLATE}" stroke="{col}" stroke-width="6"/>'
            f'</g>'
        )
        s.text(key + "_t", x + w / 2, y + h / 2 + 10, label, 28, WHITE, 800)

    # Timing
    s.enter("root", {"scale": 0, "svgOrigin": "540 1350"}, at=0.05, dur=0.35, ease="back.out(2)")
    s.draw("tr", 240, at=0.2, dur=0.5)
    s.draw("bl", 390, at=0.55, dur=0.6)
    s.draw("br", 390, at=0.55, dur=0.6)
    s.draw("bm", 320, at=0.7, dur=0.6)
    s.draw("tl", 300, at=0.95, dur=0.5)
    s.draw("tr2", 300, at=0.95, dur=0.5)

    for i, (nx, ny) in enumerate(nodes):
        s.enter(f"nd{i}", {"scale": 0, "svgOrigin": f"{nx} {ny}"}, at=0.85 + i * 0.12, dur=0.35, ease="back.out(2.4)")

    # Outdated pages appear then peel away
    peel_at = d * 0.48
    s.enter("old1", {"scale": 0.6, "svgOrigin": "225 850"}, at=0.65, dur=0.4)
    s.enter("old2", {"scale": 0.6, "svgOrigin": "855 850"}, at=0.75, dur=0.4)
    s.to("old1", {"x": -220, "y": 140, "rotation": -28, "opacity": 0, "svgOrigin": "225 850"}, at=peel_at, dur=0.85, ease="power2.in")
    s.to("old2", {"x": 220, "y": 140, "rotation": 28, "opacity": 0, "svgOrigin": "855 850"}, at=peel_at + 0.1, dur=0.85, ease="power2.in")

    # New topic tiles snap in
    snap_at = d * 0.62
    for idx, (key, x, y, w, h, _, _) in enumerate(tiles):
        cx, cy = x + w / 2, y + h / 2
        t = snap_at + idx * 0.18
        s.enter(key, {"scale": 0.2, "y": -40, "svgOrigin": f"{cx:.0f} {cy:.0f}"}, at=t, dur=0.45, ease="back.out(2.2)")
        s.enter(key + "_t", {"scale": 0.2, "y": -40, "svgOrigin": f"{cx:.0f} {cy:.0f}"}, at=t, dur=0.45, ease="back.out(2.2)")
        s.loop(key, {"y": -7}, cycle=1.1, at=t + 0.5)
        s.loop(key + "_t", {"y": -7}, cycle=1.1, at=t + 0.5)

    return s.build()


def scene_4(p, d, a, sc):
    """14-23s CORE_EXPLANATION
    VO: That is the Board of Studies. It is a university committee that designs syllabi, updates course content, and sets exam patterns.
    Direction: A central Board of Studies emblem connects three rotating gears labeled for syllabus design, content updates, and exam standards, feeding into an Academic Council arch.
    """
    s = Scene(p, d, a)

    # Academic Council Arch at top
    s.add(
        f'<g id="{s.id("arch")}" {s.glow}>'
        f'<path d="M230 620 L230 550 A310 150 0 0 1 850 550 L850 620" fill="rgba(30,41,59,0.85)" stroke="{HEX_GOLD}" stroke-width="8"/>'
        f'<rect x="200" y="615" width="680" height="26" rx="8" fill="{HEX_GOLD}"/>'
        f'</g>'
    )
    s.text("arch_t", 540, 560, "ACADEMIC COUNCIL", 34, YEL, 900)

    # Conduit lines from gears -> central emblem -> Academic Council arch (no s.glow on straight vertical lines)
    conduits = [
        ("c1", "M300 840 L470 930", 200, True),
        ("c2", "M780 840 L610 930", 200, True),
        ("c3", "M540 1160 L540 1055", 120, False),
        ("c_up", "M540 860 L540 645", 220, False),
    ]
    for key, path_d, length, use_glow in conduits:
        gl = s.glow if use_glow else ""
        s.add(
            f'<path id="{s.id(key)}" d="{path_d}" fill="none" stroke="{HEX_BLUE}" stroke-width="8" '
            f'stroke-linecap="round" stroke-dasharray="{length}" stroke-dashoffset="{length}" {gl}/>'
        )

    # Three rotating gears
    gears = [
        ("g1", 265, 825, 110, 84, HEX_BLUE, "SYLLABUS DESIGN", 265, 975, 1),
        ("g2", 815, 825, 110, 84, HEX_TEAL, "CONTENT UPDATES", 815, 975, -1),
        ("g3", 540, 1265, 110, 84, HEX_GREEN, "EXAM STANDARDS", 540, 1410, 1),
    ]
    for key, cx, cy, ro, ri, col, lbl, lx, ly, direction in gears:
        s.add(
            f'<g id="{s.id(key)}">'
            f'<path d="{_gear_path(cx, cy, ro, ri, 8)}" fill="{HEX_SLATE}" stroke="{col}" stroke-width="7" stroke-linejoin="round"/>'
            f'<circle cx="{cx}" cy="{cy}" r="36" fill="{HEX_NAVY}" stroke="{col}" stroke-width="6"/>'
            f'</g>'
        )
        s.text(key + "_l", lx, ly, lbl, 26, WHITE, 800)

    # Central Board of Studies emblem
    s.add(
        f'<g id="{s.id("emblem")}" {s.glow}>'
        f'<polygon points="540,860 635,905 620,1010 540,1055 460,1010 445,905" '
        f'fill="{HEX_NAVY}" stroke="{HEX_GOLD}" stroke-width="8" stroke-linejoin="round"/>'
        f'</g>'
    )
    s.text("emb_t", 540, 968, "BoS", 46, YEL, 900)

    # Animations timed to VO
    s.enter("emblem", {"scale": 0.2, "svgOrigin": "540 955"}, at=0.15, dur=0.6, ease="back.out(2)")
    s.enter("emb_t", {"scale": 0.2, "svgOrigin": "540 955"}, at=0.2, dur=0.55, ease="back.out(2)")

    gear_times = [d * 0.25, d * 0.44, d * 0.62]
    for idx, (key, cx, cy, _, _, _, _, lx, ly, direction) in enumerate(gears):
        gt = gear_times[idx]
        s.enter(key, {"scale": 0, "svgOrigin": f"{cx} {cy}"}, at=gt, dur=0.5, ease="back.out(1.8)")
        s.enter(key + "_l", {"y": 20}, at=gt + 0.15, dur=0.4)
        s.draw(f"c{idx + 1}", 200, at=gt + 0.25, dur=0.45)
        # Continuous rotation until end of scene
        rot_deg = 180 * direction
        s.to(key, {"rotation": rot_deg, "svgOrigin": f"{cx} {cy}"}, at=gt + 0.3, dur=max(1.2, d - gt - 0.3), ease="none")

    arch_at = d * 0.74
    s.draw("c_up", 220, at=arch_at, dur=0.5)
    s.enter("arch", {"y": -40, "scale": 0.9, "svgOrigin": "540 560"}, at=arch_at + 0.15, dur=0.55, ease="power3.out")
    s.enter("arch_t", {"y": -40}, at=arch_at + 0.2, dur=0.5)
    s.loop("arch", {"opacity": 0.78}, cycle=0.9, at=arch_at + 0.7)
    return s.build()


def scene_5(p, d, a, sc):
    """23-29s THE_BIG_REVEAL
    VO: But here's the twist: it's not just professors. Outside scholars and industry experts also sit on it.
    Direction: Two professor silhouettes at a round table part smoothly as an external scholar silhouette and an industry briefcase icon slide into the remaining seats.
    """
    s = Scene(p, d, a)

    # Round committee table
    s.add(
        f'<g id="{s.id("table")}" {s.glow}>'
        f'<ellipse cx="540" cy="950" rx="260" ry="185" fill="{HEX_SLATE}" stroke="{HEX_BLUE}" stroke-width="8"/>'
        f'<ellipse cx="540" cy="950" rx="180" ry="120" fill="none" stroke="rgba(255,255,255,0.2)" stroke-width="4" stroke-dasharray="14 10"/>'
        f'</g>'
    )

    # Two professor silhouettes (start facing each other, then part smoothly to top seats)
    s.add(f'<g id="{s.id("prof1")}">{_person_silhouette(340, 895, HEX_BLUE, HEX_GOLD, 1.05)}</g>')
    s.add(f'<g id="{s.id("prof2")}">{_person_silhouette(740, 895, HEX_BLUE, HEX_GOLD, 1.05)}</g>')
    s.text("prof_lbl", 540, 960, "FACULTY", 32, WHITE, 800)

    # External scholar silhouette (bottom-left seat)
    s.add(
        f'<g id="{s.id("scholar")}">'
        f'{_person_silhouette(330, 1185, HEX_TEAL, None, 1.05)}'
        f'<rect x="295" y="1200" width="70" height="44" rx="8" fill="{HEX_NAVY}" stroke="{HEX_GOLD}" stroke-width="4"/>'
        f'<line x1="330" y1="1200" x2="330" y2="1244" stroke="{HEX_GOLD}" stroke-width="3"/>'
        f'</g>'
    )
    s.text("sch_t", 330, 1295, "EXTERNAL SCHOLAR", 26, GREEN, 800)

    # Industry briefcase icon (bottom-right seat)
    s.add(
        f'<g id="{s.id("brief")}">'
        f'<rect x="680" y="1145" width="140" height="104" rx="18" fill="{HEX_ORANGE}" stroke="#fff" stroke-width="5"/>'
        f'<path d="M722 1145 L722 1118 C722 1110, 778 1110, 778 1118 L778 1145" fill="none" stroke="#fff" stroke-width="7"/>'
        f'<line x1="680" y1="1192" x2="820" y2="1192" stroke="{HEX_NAVY}" stroke-width="6"/>'
        f'<rect x="738" y="1182" width="24" height="22" rx="4" fill="{HEX_GOLD}"/>'
        f'</g>'
    )
    s.text("ind_t", 750, 1295, "INDUSTRY EXPERT", 26, ORANGE, 800)

    # Animations
    s.enter("table", {"scale": 0.6, "svgOrigin": "540 950"}, at=0.1, dur=0.55, ease="power3.out")
    s.enter("prof1", {"x": -80}, at=0.2, dur=0.5)
    s.enter("prof2", {"x": 80}, at=0.2, dur=0.5)
    s.enter("prof_lbl", {"scale": 0.7, "svgOrigin": "540 950"}, at=0.3, dur=0.4)

    # Professors part smoothly upward
    part_at = d * 0.34
    s.to("prof1", {"x": -10, "y": -160}, at=part_at, dur=0.7, ease="power2.inOut")
    s.to("prof2", {"x": 10, "y": -160}, at=part_at, dur=0.7, ease="power2.inOut")

    # Scholar and Industry briefcase slide into remaining seats
    sch_at = d * 0.48
    ind_at = d * 0.62
    s.enter("scholar", {"x": -140, "y": 80}, at=sch_at, dur=0.6, ease="back.out(1.6)")
    s.enter("sch_t", {"y": 30}, at=sch_at + 0.15, dur=0.45)

    s.enter("brief", {"x": 140, "y": 80}, at=ind_at, dur=0.6, ease="back.out(1.6)")
    s.enter("ind_t", {"y": 30}, at=ind_at + 0.15, dur=0.45)

    # Table collaboration pulse until end
    s.loop("table", {"scale": 1.03, "svgOrigin": "540 950"}, cycle=1.0, at=ind_at + 0.4)
    return s.build()


def scene_6(p, d, a, sc):
    """29-34s REAL_WORLD_APPLICATION
    VO: Their reviews keep courses current, so your classroom skills match real-world careers.
    Direction: A rotating review cycle arrows forward from a classroom desk to a modern workplace terminal, lighting up matching skill badges along the bridge.
    """
    s = Scene(p, d, a)

    # Classroom desk (left)
    s.add(
        f'<g id="{s.id("class_desk")}">'
        f'<rect x="110" y="920" width="230" height="170" rx="22" fill="{HEX_SLATE}" stroke="{HEX_BLUE}" stroke-width="6"/>'
        f'<rect x="155" y="955" width="140" height="90" rx="10" fill="rgba(96,165,250,0.2)" stroke="{HEX_BLUE}" stroke-width="4"/>'
        f'<line x1="175" y1="985" x2="275" y2="985" stroke="#fff" stroke-width="6" stroke-linecap="round"/>'
        f'<line x1="175" y1="1015" x2="245" y2="1015" stroke="#cbd5e1" stroke-width="6" stroke-linecap="round"/>'
        f'</g>'
    )
    s.text("cls_t", 225, 1140, "CLASSROOM", 30, BLUE, 800)

    # Modern workplace terminal (right)
    s.add(
        f'<g id="{s.id("terminal")}">'
        f'<rect x="740" y="900" width="230" height="165" rx="20" fill="{HEX_NAVY}" stroke="{HEX_GREEN}" stroke-width="6"/>'
        f'<rect x="762" y="922" width="186" height="106" rx="10" fill="rgba(52,211,153,0.16)"/>'
        f'<path d="M790 995 L825 965 L860 980 L910 940" fill="none" stroke="{HEX_GREEN}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
        f'<rect x="825" y="1065" width="60" height="25" rx="4" fill="{HEX_GREEN}"/>'
        f'</g>'
    )
    s.text("wrk_t", 855, 1140, "CAREERS", 30, GREEN, 800)

    # Bridge line between classroom and workplace (no s.glow on straight horizontal line)
    s.add(
        f'<path id="{s.id("bridge")}" d="M340 1005 L740 1005" fill="none" stroke="rgba(255,255,255,0.22)" stroke-width="10" stroke-linecap="round"/>'
        f'<path id="{s.id("bridge_lit")}" d="M340 1005 L740 1005" fill="none" stroke="{HEX_GOLD}" stroke-width="10" '
        f'stroke-linecap="round" stroke-dasharray="400" stroke-dashoffset="400"/>'
    )

    # Three skill badges along the bridge
    badges = [
        ("b1", 340, "SKILLS"),
        ("b2", 540, "TOOLS"),
        ("b3", 740, "PROJECTS"),
    ]
    for key, bx, lbl in badges:
        s.add(
            f'<g id="{s.id(key)}" {s.glow}>'
            f'<rect x="{bx - 75}" y="1210" width="150" height="64" rx="18" fill="{HEX_SLATE}" stroke="{HEX_GOLD}" stroke-width="4"/>'
            f'</g>'
        )
        s.text(key + "_t", bx, 1252, lbl, 22, WHITE, 800)

    # Rotating review cycle above the bridge
    s.add(
        f'<g id="{s.id("cycle")}" {s.glow}>'
        f'<path d="M540 560 A115 115 0 1 1 428 655" fill="none" stroke="{HEX_GOLD}" stroke-width="10" stroke-linecap="round"/>'
        f'<polygon points="410,640 452,645 432,682" fill="{HEX_GOLD}"/>'
        f'<path d="M540 790 A115 115 0 1 1 652 695" fill="none" stroke="{HEX_TEAL}" stroke-width="10" stroke-linecap="round"/>'
        f'<polygon points="670,710 628,705 648,668" fill="{HEX_TEAL}"/>'
        f'</g>'
    )
    s.text("cyc_t", 540, 685, "REVIEW CYCLE", 24, YEL, 900)

    # Animations
    s.enter("class_desk", {"x": -80}, at=0.1, dur=0.5)
    s.enter("cls_t", {"y": 20}, at=0.2, dur=0.4)
    s.enter("terminal", {"x": 80}, at=0.2, dur=0.5)
    s.enter("wrk_t", {"y": 20}, at=0.3, dur=0.4)

    s.enter("cycle", {"scale": 0.3, "svgOrigin": "540 675"}, at=0.3, dur=0.5, ease="back.out(1.8)")
    s.enter("cyc_t", {"scale": 0.3, "svgOrigin": "540 675"}, at=0.35, dur=0.45)
    s.to("cycle", {"rotation": 360, "svgOrigin": "540 675"}, at=0.6, dur=max(1.5, d - 0.6), ease="none")

    s.draw("bridge_lit", 400, at=d * 0.35, dur=max(1.0, d * 0.45), ease="power2.inOut")

    for idx, (key, bx, _) in enumerate(badges):
        bt = d * (0.4 + idx * 0.14)
        s.enter(key, {"y": 30, "scale": 0.7, "svgOrigin": f"{bx} 1239"}, at=bt, dur=0.4, ease="back.out(2)")
        s.enter(key + "_t", {"y": 30}, at=bt, dur=0.4)
        s.to(key, {"scale": 1.08, "svgOrigin": f"{bx} 1239"}, at=bt + 0.35, dur=0.35)
        s.loop(key, {"y": -6}, cycle=1.0, at=bt + 0.7)
        s.loop(key + "_t", {"y": -6}, cycle=1.0, at=bt + 0.7)

    return s.build()


def scene_7(p, d, a, sc):
    """34-38s STRONG_CLOSING
    VO: Every syllabus starts with that board—turning new knowledge into a trusted degree.
    Direction: Next-episode card.
    """
    s = Scene(p, d, a)

    # Trusted degree scroll / crest
    s.add(
        f'<g id="{s.id("degree")}" {s.glow}>'
        f'<rect x="260" y="530" width="560" height="270" rx="28" fill="{HEX_SLATE}" stroke="{HEX_GOLD}" stroke-width="7"/>'
        f'<circle cx="380" cy="665" r="64" fill="rgba(250,204,21,0.16)" stroke="{HEX_GOLD}" stroke-width="7"/>'
        f'<path d="M352 665 L372 685 L412 642" fill="none" stroke="{HEX_GOLD}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>'
        f'</g>'
    )
    s.text("deg_t1", 615, 650, "TRUSTED DEGREE", 34, WHITE, 900)
    s.text("deg_t2", 615, 705, "BOARD APPROVED", 24, YEL, 800)

    # Next-episode card
    s.add(
        f'<g id="{s.id("next_card")}">'
        f'<rect x="200" y="960" width="680" height="250" rx="30" fill="rgba(15,23,42,0.92)" stroke="{HEX_BLUE}" stroke-width="6"/>'
        f'</g>'
    )
    s.text("nxt_k", 540, 1040, "NEXT EPISODE", 26, BLUE, 800)
    s.text("nxt_t", 540, 1120, "ACADEMIC COUNCIL", 42, WHITE, 900)
    s.arrow("nxt_arr", 490, 1170, 590, 1170, YEL, 8)

    s.enter("degree", {"scale": 0.6, "y": 40, "svgOrigin": "540 665"}, at=0.1, dur=0.55, ease="back.out(1.7)")
    s.enter("deg_t1", {"x": 30}, at=0.2, dur=0.45)
    s.enter("deg_t2", {"x": 30}, at=0.3, dur=0.45)

    s.enter("next_card", {"y": 60, "scale": 0.9, "svgOrigin": "540 1085"}, at=0.45, dur=0.55, ease="power3.out")
    s.enter("nxt_k", {"y": 40}, at=0.55, dur=0.45)
    s.enter("nxt_t", {"y": 40}, at=0.65, dur=0.45)
    s.enter("nxt_arr", {"x": -40}, at=0.75, dur=0.4)

    s.loop("nxt_arr", {"x": 20}, cycle=0.7, at=1.15)
    s.loop("degree", {"y": -8}, cycle=1.2, at=0.8)
    return s.build()
