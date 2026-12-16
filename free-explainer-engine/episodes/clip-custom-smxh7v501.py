"""Bespoke animations for clip-custom-smxh7v501: The Art of Outcome-Based Education

One function per scene, written from that scene's visual direction. Kit and rules: engine/visuals/kit.py
"""
from engine.visuals.kit import BLUE, GREEN, ORANGE, RED, WHITE, YEL, Scene, math  # noqa: F401

HEX_GREEN = "#34d399"
HEX_BLUE = "#38bdf8"
HEX_YEL = "#facc15"
HEX_ORANGE = "#fb923c"
HEX_RED = "#ef4444"


def scene_1(p, d, a, sc):
    """0-4s HOOK
    VO: You can score 100% on a test and still not apply it—why?
    Direction: An exam sheet stamps `100%` in green, then slides away as an unrolled blueprint unfolds and pulses.
    """
    s = Scene(p, d, a)

    # Exam sheet group
    sheet_svg = (
        '<rect x="300" y="540" width="480" height="620" rx="26" fill="rgba(248,250,252,0.95)" '
        'stroke="rgba(148,163,184,0.8)" stroke-width="6"/>'
        '<rect x="355" y="610" width="210" height="22" rx="11" fill="#94a3b8"/>'
        '<rect x="355" y="675" width="370" height="16" rx="8" fill="#cbd5e1"/>'
        '<rect x="355" y="725" width="330" height="16" rx="8" fill="#cbd5e1"/>'
        '<rect x="355" y="775" width="360" height="16" rx="8" fill="#cbd5e1"/>'
        '<rect x="355" y="825" width="290" height="16" rx="8" fill="#cbd5e1"/>'
        '<rect x="355" y="875" width="340" height="16" rx="8" fill="#cbd5e1"/>'
        '<rect x="355" y="925" width="250" height="16" rx="8" fill="#cbd5e1"/>'
    )
    s.group("sheet", sheet_svg)

    # Green 100% stamp
    stamp_svg = (
        f'<g transform="rotate(-10 585 960)">'
        f'<rect x="440" y="895" width="290" height="130" rx="22" fill="rgba(52,211,153,0.16)" '
        f'stroke="{HEX_GREEN}" stroke-width="10"/>'
        f'</g>'
    )
    s.group("stamp", stamp_svg)
    s.text("pct", 585, 985, "100%", 76, GREEN, 900)

    s.enter("sheet", {"y": 60, "scale": 0.92, "svgOrigin": "540 850"}, at=0.05, dur=0.35)
    s.enter("stamp", {"scale": 2.2, "svgOrigin": "585 960"}, at=0.35, dur=0.3, ease="back.out(2.2)")
    s.enter("pct", {"scale": 2.2, "svgOrigin": "585 960"}, at=0.35, dur=0.3, ease="back.out(2.2)")

    # Slide exam + stamp away
    slide_at = max(1.3, d * 0.45)
    s.to("sheet", {"x": -950, "opacity": 0}, at=slide_at, dur=0.55, ease="power2.in")
    s.to("stamp", {"x": -950, "opacity": 0}, at=slide_at, dur=0.55, ease="power2.in")
    s.to("pct", {"x": -950, "opacity": 0}, at=slide_at, dur=0.55, ease="power2.in")

    # Unrolled blueprint
    bp_x, bp_y, bp_w, bp_h = 160, 590, 760, 520
    grid_lines = []
    for gx in range(bp_x + 76, bp_x + bp_w, 76):
        grid_lines.append(f'<line x1="{gx}" y1="{bp_y}" x2="{gx}" y2="{bp_y + bp_h}" stroke="rgba(56,189,248,0.22)" stroke-width="2"/>')
    for gy in range(bp_y + 74, bp_y + bp_h, 74):
        grid_lines.append(f'<line x1="{bp_x}" y1="{gy}" x2="{bp_x + bp_w}" y2="{gy}" stroke="rgba(56,189,248,0.22)" stroke-width="2"/>')

    bp_svg = (
        f'<rect x="{bp_x}" y="{bp_y}" width="{bp_w}" height="{bp_h}" rx="20" fill="rgba(14,116,144,0.35)" '
        f'stroke="{HEX_BLUE}" stroke-width="8" {s.glow}/>'
        + "".join(grid_lines)
        + f'<rect x="{bp_x - 24}" y="{bp_y - 16}" width="44" height="{bp_h + 32}" rx="22" fill="#0ea5e9" stroke="#e0f2fe" stroke-width="4"/>'
        + f'<rect x="{bp_x + bp_w - 20}" y="{bp_y - 16}" width="44" height="{bp_h + 32}" rx="22" fill="#0ea5e9" stroke="#e0f2fe" stroke-width="4"/>'
    )
    s.group("blueprint", bp_svg)

    # Blueprint schematic lines inside
    s.add(f'<circle id="{s.id("bp-ring")}" cx="540" cy="850" r="135" fill="none" stroke="{HEX_YEL}" stroke-width="7" '
          f'stroke-dasharray="850" stroke-dashoffset="850"/>')
    s.add(f'<path id="{s.id("bp-tri")}" d="M540 735 L645 915 L435 915 Z" fill="none" stroke="{HEX_GREEN}" stroke-width="7" '
          f'stroke-linejoin="round" stroke-dasharray="700" stroke-dashoffset="700"/>')
    s.text("bp-lbl", 540, 1055, "REAL SKILLS", 40, BLUE, 800)

    bp_at = slide_at + 0.2
    s.enter("blueprint", {"scaleX": 0.08, "svgOrigin": "540 850"}, at=bp_at, dur=0.55, ease="power3.out")
    s.draw("bp-ring", 850, at=bp_at + 0.25, dur=0.7)
    s.draw("bp-tri", 700, at=bp_at + 0.35, dur=0.7)
    s.enter("bp-lbl", {"y": 20}, at=bp_at + 0.5, dur=0.35)
    s.loop("blueprint", {"scale": 1.03, "svgOrigin": "540 850"}, cycle=0.65, at=bp_at + 0.7)

    return s.build()


def scene_2(p, d, a, sc):
    """4-9s RELATABLE_CONNECTION
    VO: Most classes race to finish a syllabus before the final exam even arrives.
    Direction: A stack of textbook chapters races across a calendar track while a progress bar fills toward an exam icon.
    """
    s = Scene(p, d, a)

    # Calendar track
    s.add('<rect x="120" y="540" width="840" height="310" rx="28" fill="rgba(255,255,255,0.06)" '
          'stroke="rgba(255,255,255,0.28)" stroke-width="5"/>')
    for idx in range(6):
        tx = 190 + idx * 135
        s.add(f'<line x1="{tx}" y1="540" x2="{tx}" y2="850" stroke="rgba(255,255,255,0.14)" stroke-width="4" stroke-dasharray="10 10"/>')
        s.add(f'<circle cx="{tx}" cy="585" r="10" fill="rgba(255,255,255,0.35)"/>')

    # Finish line on calendar
    s.add(f'<line x1="875" y1="560" x2="875" y2="830" stroke="{HEX_RED}" stroke-width="8" stroke-dasharray="16 10"/>')
    s.text("cal-lbl", 540, 505, "SEMESTER TRACK", 36, WHITE, 800)
    s.enter("cal-lbl", {"y": -20}, at=0.1, dur=0.35)

    # Racing stack of textbook chapters
    books_svg = (
        f'<g transform="skewX(-8)">'
        f'<rect x="130" y="730" width="160" height="52" rx="10" fill="{HEX_BLUE}" stroke="#fff" stroke-width="4"/>'
        f'<rect x="142" y="672" width="150" height="52" rx="10" fill="{HEX_ORANGE}" stroke="#fff" stroke-width="4"/>'
        f'<rect x="154" y="614" width="140" height="52" rx="10" fill="{HEX_YEL}" stroke="#fff" stroke-width="4"/>'
        f'<line x1="80" y1="640" x2="132" y2="640" stroke="#fff" stroke-width="6" stroke-linecap="round"/>'
        f'<line x1="60" y1="698" x2="122" y2="698" stroke="#fff" stroke-width="6" stroke-linecap="round"/>'
        f'<line x1="72" y1="756" x2="112" y2="756" stroke="#fff" stroke-width="6" stroke-linecap="round"/>'
        f'</g>'
    )
    s.group("books", books_svg)
    s.enter("books", {"x": -120}, at=0.15, dur=0.35)
    s.to("books", {"x": 555}, at=0.5, dur=max(1.8, d * 0.65), ease="power2.inOut")
    s.loop("books", {"y": -10}, cycle=0.22, at=0.5, until=d - 0.3)

    # Progress bar toward exam icon
    s.add('<rect x="140" y="1095" width="640" height="54" rx="27" fill="rgba(255,255,255,0.12)" '
          'stroke="rgba(255,255,255,0.28)" stroke-width="4"/>')
    s.add(f'<rect id="{s.id("pbar")}" x="148" y="1103" width="624" height="38" rx="19" fill="{HEX_ORANGE}"/>')
    s.set("pbar", {"scaleX": 0.04, "transformOrigin": "0% 50%"}, 0)

    s.icon("doc", "exam", 875, 1122, 130, RED)
    s.text("ex-lbl", 875, 1230, "FINAL EXAM", 34, RED, 900)
    s.enter("exam", {"scale": 0.4, "svgOrigin": "875 1122"}, at=0.25, dur=0.4)
    s.enter("ex-lbl", {"y": 20}, at=0.35, dur=0.35)

    fill_dur = max(1.8, d * 0.65)
    s.to("pbar", {"scaleX": 1.0, "fill": HEX_RED, "transformOrigin": "0% 50%"}, at=0.5, dur=fill_dur, ease="power1.in")
    s.loop("exam", {"scale": 1.12, "svgOrigin": "875 1122"}, cycle=0.35, at=0.5 + fill_dur * 0.75)

    return s.build()


def scene_3(p, d, a, sc):
    """9-14s CURIOSITY_BUILD_UP
    VO: So what changes when education measures what you can actually do, not memorize?
    Direction: A glowing magnifying glass sweeps over a head silhouette, transforming floating pages into interlocking spinning gears.
    """
    s = Scene(p, d, a)

    # Head silhouette
    head_svg = (
        '<path d="M360 1240 C360 1120 390 1070 400 1020 C340 970 315 885 320 790 '
        'C328 630 435 535 555 535 C685 535 775 630 775 765 C775 820 795 855 820 885 '
        'C835 903 822 928 795 935 L778 940 C772 1005 745 1060 685 1085 L685 1240 Z" '
        'fill="rgba(30,41,59,0.85)" stroke="rgba(148,163,184,0.75)" stroke-width="8"/>'
    )
    s.group("head", head_svg)
    s.enter("head", {"y": 40, "scale": 0.94, "svgOrigin": "560 880"}, at=0.1, dur=0.45)

    # Three floating pages inside the head that transform into interlocking gears
    pts = [(460, 745, 76, 1), (620, 735, 64, -1), (545, 890, 70, 1)]
    for idx, (gx, gy, gr, dir_sign) in enumerate(pts):
        pg = (
            f'<rect x="{gx - 28}" y="{gy - 36}" width="56" height="72" rx="8" fill="#f8fafc" stroke="#94a3b8" stroke-width="4"/>'
            f'<line x1="{gx - 16}" y1="{gy - 16}" x2="{gx + 16}" y2="{gy - 16}" stroke="#64748b" stroke-width="4"/>'
            f'<line x1="{gx - 16}" y1="{gy}" x2="{gx + 14}" y2="{gy}" stroke="#64748b" stroke-width="4"/>'
            f'<line x1="{gx - 16}" y1="{gy + 16}" x2="{gx + 10}" y2="{gy + 16}" stroke="#64748b" stroke-width="4"/>'
        )
        s.group(f"pg{idx}", pg)
        s.enter(f"pg{idx}", {"scale": 0.4, "svgOrigin": f"{gx} {gy}"}, at=0.2 + idx * 0.1, dur=0.35)
        s.loop(f"pg{idx}", {"y": -10}, cycle=0.5, at=0.5, until=0.8 + idx * 0.45)

        gear_col = [GREEN, BLUE, YEL][idx]
        s.icon("gear", f"gr{idx}", gx, gy, gr * 2.1, gear_col)
        s.set(f"gr{idx}", {"opacity": 0, "scale": 0.2, "svgOrigin": f"{gx} {gy}"}, 0)

        swap_t = 0.95 + idx * 0.55
        s.to(f"pg{idx}", {"opacity": 0, "scale": 0.2, "svgOrigin": f"{gx} {gy}"}, at=swap_t, dur=0.25)
        s.to(f"gr{idx}", {"opacity": 1, "scale": 1.0, "svgOrigin": f"{gx} {gy}"}, at=swap_t + 0.1, dur=0.35, ease="back.out(2)")
        s.to(f"gr{idx}", {"rotation": 360 * dir_sign, "svgOrigin": f"{gx} {gy}"}, at=swap_t + 0.15, dur=max(1.5, d - swap_t - 0.1), ease="none")

    # Glowing magnifying glass sweeping across
    glass_svg = (
        f'<circle cx="420" cy="790" r="130" fill="rgba(56,189,248,0.14)" stroke="{HEX_BLUE}" stroke-width="14" {s.glow}/>'
        f'<line x1="512" y1="882" x2="615" y2="985" stroke="{HEX_YEL}" stroke-width="22" stroke-linecap="round"/>'
    )
    s.group("lens", glass_svg)
    s.enter("lens", {"x": -180, "scale": 0.7, "svgOrigin": "420 790"}, at=0.3, dur=0.45)
    s.to("lens", {"x": 250, "y": 30}, at=0.75, dur=max(1.6, d * 0.52), ease="power1.inOut")
    s.loop("lens", {"scale": 1.06, "svgOrigin": "420 790"}, cycle=0.55, at=0.8 + d * 0.5)

    return s.build()


def scene_4(p, d, a, sc):
    """14-23s CORE_EXPLANATION
    VO: Outcome-Based Education flips the script. Instead of starting with chapters, teachers define clear skills first, then design every lesson and test backward.
    Direction: A target icon locks in at the top, and three backward arrows draw down to connect curriculum, lessons, and assessments.
    """
    s = Scene(p, d, a)

    # Top target outcome
    s.add(f'<circle id="{s.id("halo")}" cx="540" cy="535" r="115" fill="none" stroke="{HEX_YEL}" stroke-width="6" opacity="0.5"/>')
    s.icon("target", "tgt", 540, 535, 160, YEL)
    s.text("tgt-lbl", 540, 675, "CLEAR SKILLS", 42, YEL, 900)

    s.enter("tgt", {"scale": 0.2, "svgOrigin": "540 535"}, at=0.2, dur=0.5, ease="back.out(2.2)")
    s.enter("halo", {"scale": 0.4, "svgOrigin": "540 535"}, at=0.35, dur=0.5)
    s.enter("tgt-lbl", {"y": 20}, at=0.45, dur=0.35)
    s.loop("halo", {"scale": 1.22, "opacity": 0.15, "svgOrigin": "540 535"}, cycle=0.8, at=0.9)

    # Three backward arrows drawing downward to Curriculum, Lessons, Assessments
    cards = [
        ("cur", 220, "book", "CURRICULUM", GREEN, "M500 725 C430 850 220 860 220 990", 390),
        ("les", 540, "bulb", "LESSONS", BLUE, "M540 725 L540 990", 265),
        ("ass", 860, "check", "ASSESSMENTS", ORANGE, "M580 725 C650 850 860 860 860 990", 390),
    ]

    for idx, (key, cx, ic, lbl, col, path_d, plen) in enumerate(cards):
        hex_col = s.rgb(col)
        t_arrow = d * (0.26 + idx * 0.16)
        s.add(f'<path id="{s.id(key + "-p")}" d="{path_d}" fill="none" stroke="{hex_col}" stroke-width="10" '
              f'stroke-linecap="round" stroke-dasharray="{plen}" stroke-dashoffset="{plen}" {s.glow}/>')
        s.add(f'<path id="{s.id(key + "-h")}" d="M{cx - 22} 965 L{cx} 998 L{cx + 22} 965" fill="none" '
              f'stroke="{hex_col}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round" opacity="0"/>')

        card_svg = (
            f'<rect x="{cx - 135}" y="1015" width="270" height="250" rx="28" fill="rgba(15,23,42,0.88)" '
            f'stroke="{hex_col}" stroke-width="6"/>'
        )
        s.group(key + "-card", card_svg)
        s.icon(ic, key + "-ic", cx, 1105, 110, col)
        s.text(key + "-lbl", cx, 1225, lbl, 30, WHITE, 800)

        s.set(key + "-card", {"opacity": 0, "y": 30}, 0)
        s.set(key + "-ic", {"opacity": 0, "scale": 0.4, "svgOrigin": f"{cx} 1105"}, 0)
        s.set(key + "-lbl", {"opacity": 0, "y": 15}, 0)

        s.draw(key + "-p", plen, at=t_arrow, dur=0.75, ease="power2.out")
        s.to(key + "-h", {"opacity": 1}, at=t_arrow + 0.6, dur=0.2)
        s.to(key + "-card", {"opacity": 1, "y": 0}, at=t_arrow + 0.55, dur=0.4, ease="back.out(1.6)")
        s.to(key + "-ic", {"opacity": 1, "scale": 1, "svgOrigin": f"{cx} 1105"}, at=t_arrow + 0.65, dur=0.35, ease="back.out(2)")
        s.to(key + "-lbl", {"opacity": 1, "y": 0}, at=t_arrow + 0.72, dur=0.3)

    # Gentle unified pulse once all three are connected
    s.loop("les-card", {"y": -10}, cycle=0.7, at=d * 0.78)
    s.loop("cur-card", {"y": -8}, cycle=0.7, at=d * 0.80)
    s.loop("ass-card", {"y": -8}, cycle=0.7, at=d * 0.82)

    return s.build()


def scene_5(p, d, a, sc):
    """23-29s THE_BIG_REVEAL
    VO: It turns out teaching isn't the finish line—what learners can prove in real life is.
    Direction: A checkered finish line dissolves and shifts forward into a workbench where tools snap into motion.
    """
    s = Scene(p, d, a)

    # Checkered finish line banner
    checks = []
    cols, rows, sz = 12, 3, 56
    ox, oy = 204, 680
    for r in range(rows):
        for c in range(cols):
            fill = "#f8fafc" if (r + c) % 2 == 0 else "#0f172a"
            checks.append(f'<rect x="{ox + c * sz}" y="{oy + r * sz}" width="{sz}" height="{sz}" fill="{fill}"/>')
    finish_svg = (
        f'<rect x="{ox - 8}" y="{oy - 8}" width="{cols * sz + 16}" height="{rows * sz + 16}" rx="14" '
        f'fill="none" stroke="{HEX_RED}" stroke-width="8"/>'
        + "".join(checks)
    )
    s.group("finish", finish_svg)
    s.text("fin-lbl", 540, 635, "FINISH LINE", 42, RED, 900)

    s.enter("finish", {"scaleX": 0.3, "svgOrigin": "540 764"}, at=0.1, dur=0.4)
    s.enter("fin-lbl", {"y": -20}, at=0.15, dur=0.35)

    dissolve_at = d * 0.34
    s.to("finish", {"x": 260, "opacity": 0, "scale": 0.85, "svgOrigin": "540 764"}, at=dissolve_at, dur=0.5, ease="power2.in")
    s.to("fin-lbl", {"opacity": 0, "y": -30}, at=dissolve_at, dur=0.35)

    # Workbench surface
    bench_svg = (
        '<rect x="130" y="1060" width="820" height="44" rx="14" fill="#64748b" stroke="#e2e8f0" stroke-width="5"/>'
        '<rect x="190" y="1104" width="38" height="190" rx="10" fill="#475569"/>'
        '<rect x="852" y="1104" width="38" height="190" rx="10" fill="#475569"/>'
        '<rect x="228" y="1195" width="624" height="22" rx="8" fill="#334155"/>'
    )
    s.group("bench", bench_svg)
    s.set("bench", {"opacity": 0, "y": 80}, 0)
    s.to("bench", {"opacity": 1, "y": 0}, at=dissolve_at + 0.15, dur=0.5, ease="power3.out")

    # Tools snapping onto the workbench
    # Left: wrench
    wrench_svg = (
        f'<path d="M270 960 L355 875 C345 845 360 810 390 795 C415 785 445 795 458 815 '
        f'L422 835 L435 862 L472 842 C478 872 460 905 430 915 C405 925 385 918 370 905 '
        f'L285 990 C272 1002 252 982 270 960 Z" fill="{HEX_BLUE}" stroke="#fff" stroke-width="5"/>'
    )
    s.group("wrench", wrench_svg)
    s.set("wrench", {"opacity": 0, "y": -140}, 0)

    # Center: active gear
    s.icon("gear", "wgear", 540, 910, 195, YEL)
    s.set("wgear", {"opacity": 0, "scale": 0.2, "svgOrigin": "540 910"}, 0)

    # Right: build / code block + check
    s.icon("code", "wcode", 770, 910, 165, GREEN)
    s.set("wcode", {"opacity": 0, "y": -140}, 0)

    s.text("proof-lbl", 540, 1280, "REAL-LIFE PROOF", 44, GREEN, 900)
    s.set("proof-lbl", {"opacity": 0, "y": 20}, 0)

    t_tools = dissolve_at + 0.45
    s.to("wrench", {"opacity": 1, "y": 0}, at=t_tools, dur=0.35, ease="back.out(2)")
    s.to("wgear", {"opacity": 1, "scale": 1, "svgOrigin": "540 910"}, at=t_tools + 0.15, dur=0.35, ease="back.out(2)")
    s.to("wcode", {"opacity": 1, "y": 0}, at=t_tools + 0.3, dur=0.35, ease="back.out(2)")
    s.to("proof-lbl", {"opacity": 1, "y": 0}, at=t_tools + 0.45, dur=0.35)

    # Tools in motion
    s.loop("wrench", {"rotation": -18, "svgOrigin": "360 900"}, cycle=0.4, at=t_tools + 0.35)
    s.to("wgear", {"rotation": 360, "svgOrigin": "540 910"}, at=t_tools + 0.35, dur=max(1.2, d - t_tools - 0.35), ease="none")
    s.loop("wcode", {"scale": 1.1, "svgOrigin": "770 910"}, cycle=0.45, at=t_tools + 0.45)

    return s.build()


def scene_6(p, d, a, sc):
    """29-34s REAL_WORLD_APPLICATION
    VO: Universities like JAIN align curriculum, teaching, and assessment around those measurable student outcomes.
    Direction: Three concentric rings representing curriculum, teaching, and assessment rotate and align around a central glowing outcome core.
    """
    s = Scene(p, d, a)
    cx, cy = 540, 900

    # Central glowing outcome core
    s.add(f'<circle id="{s.id("core")}" cx="{cx}" cy="{cy}" r="92" fill="rgba(52,211,153,0.28)" '
          f'stroke="{HEX_GREEN}" stroke-width="10" {s.glow}/>')
    s.text("core-lbl", cx, cy + 14, "OUTCOMES", 32, WHITE, 900)
    s.enter("core", {"scale": 0.2, "svgOrigin": f"{cx} {cy}"}, at=0.1, dur=0.45, ease="back.out(2)")
    s.enter("core-lbl", {"scale": 0.4, "svgOrigin": f"{cx} {cy}"}, at=0.2, dur=0.4)

    # Three concentric rings with top alignment notches
    rings = [
        ("r1", 175, HEX_GREEN, -85, "CURRICULUM", 18),
        ("r2", 265, HEX_BLUE, 110, "TEACHING", 18),
        ("r3", 355, HEX_YEL, -135, "ASSESSMENT", 18),
    ]
    for idx, (rkey, rad, col, start_ang, lbl, sw) in enumerate(rings):
        circ = 2 * math.pi * rad
        dash = circ * 0.82
        gap = circ * 0.18
        ring_svg = (
            f'<circle cx="{cx}" cy="{cy}" r="{rad}" fill="none" stroke="{col}" stroke-width="{sw}" '
            f'stroke-linecap="round" stroke-dasharray="{dash:.1f} {gap:.1f}" transform="rotate(-58 {cx} {cy})"/>'
            f'<circle cx="{cx}" cy="{cy - rad}" r="14" fill="#fff" stroke="{col}" stroke-width="6"/>'
        )
        s.group(rkey, ring_svg)
        s.set(rkey, {"rotation": start_ang, "opacity": 0, "svgOrigin": f"{cx} {cy}"}, 0)
        s.to(rkey, {"opacity": 1}, at=0.2 + idx * 0.12, dur=0.35)
        s.to(rkey, {"rotation": 0, "svgOrigin": f"{cx} {cy}"}, at=0.45 + idx * 0.15, dur=max(1.2, d * 0.48), ease="power3.out")

    # Alignment beam & labels once aligned
    align_t = max(1.8, d * 0.62)
    s.add(f'<line id="{s.id("beam")}" x1="{cx}" y1="485" x2="{cx}" y2="{cy - 92}" stroke="{HEX_YEL}" '
          f'stroke-width="8" stroke-linecap="round" stroke-dasharray="330" stroke-dashoffset="330" {s.glow}/>')
    s.draw("beam", 330, at=align_t, dur=0.45)

    s.text("lbl-a", 240, 1345, "CURRICULUM", 28, GREEN, 800)
    s.text("lbl-b", 540, 1345, "TEACHING", 28, BLUE, 800)
    s.text("lbl-c", 840, 1345, "ASSESSMENT", 28, YEL, 800)
    for k, lk in enumerate(("lbl-a", "lbl-b", "lbl-c")):
        s.enter(lk, {"y": 20}, at=0.4 + k * 0.15, dur=0.35)

    s.loop("core", {"scale": 1.08, "svgOrigin": f"{cx} {cy}"}, cycle=0.55, at=align_t)

    return s.build()


def scene_7(p, d, a, sc):
    """34-38s STRONG_CLOSING
    VO: Real learning isn't passing a test—it's applying what you know.
    Direction: Next-episode card.
    """
    s = Scene(p, d, a)

    # Top payoff emblem: test -> active skill
    s.icon("doc", "tdoc", 360, 670, 135, WHITE)
    s.arrow("tarr", 455, 670, 615, 670, GREEN, 10)
    s.icon("gear", "tgear", 720, 670, 145, GREEN)
    s.enter("tdoc", {"x": -40}, at=0.1, dur=0.35)
    s.enter("tarr", {"scaleX": 0.2, "svgOrigin": "455 670"}, at=0.25, dur=0.35)
    s.enter("tgear", {"scale": 0.3, "svgOrigin": "720 670"}, at=0.35, dur=0.4, ease="back.out(2)")
    s.to("tgear", {"rotation": 360, "svgOrigin": "720 670"}, at=0.4, dur=max(1.5, d - 0.4), ease="none")

    # Next-episode card
    s.add(f'<g id="{s.id("nextc")}">'
          f'<rect x="130" y="920" width="820" height="280" rx="34" fill="rgba(15,23,42,0.92)" '
          f'stroke="{HEX_YEL}" stroke-width="6" {s.glow}/>'
          f'</g>')
    s.text("nx1", 540, 1005, "NEXT EPISODE", 34, YEL, 900)
    s.text("nx2", 540, 1100, "Backward Design", 58, WHITE, 900)
    s.arrow("nxarr", 470, 1155, 610, 1155, YEL, 9)

    s.enter("nextc", {"y": 60, "scale": 0.92, "svgOrigin": "540 1060"}, at=0.75, dur=0.45, ease="back.out(1.6)")
    s.enter("nx1", {"y": 30}, at=0.85, dur=0.35)
    s.enter("nx2", {"y": 30}, at=0.95, dur=0.35)
    s.enter("nxarr", {"x": -30}, at=1.05, dur=0.35)
    s.loop("nxarr", {"x": 26}, cycle=0.5, at=1.4)

    return s.build()
