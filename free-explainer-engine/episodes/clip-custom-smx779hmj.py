"""Bespoke animations for clip-custom-smx779hmj: How Psychology Actually Spots a Lie

One function per scene, written from that scene's visual direction. Kit and rules: engine/visuals/kit.py
"""
from engine.visuals.kit import BLUE, GREEN, ORANGE, RED, WHITE, YEL, Scene, math  # noqa: F401

HEX_RED, HEX_ORANGE, HEX_GREEN, HEX_BLUE, HEX_YEL = "#ef4444", "#f97316", "#34d399", "#60a5fa", "#facc15"


def scene_1(p, d, a, sc):
    """0-4s HOOK
    VO: You spot lies only 54% of the time—not far above a coin flip.
    Direction: A spinning coin lands next to a truth-or-lie meter climbing to `54%`, just above the `50%` chance line.
    """
    s = Scene(p, d, a)
    # Left: spinning coin
    s.add(f'<g id="{s.id("coin")}">'
          f'<circle cx="290" cy="920" r="145" fill="rgba(250,204,21,0.16)" stroke="{HEX_YEL}" stroke-width="12" {s.glow}/>'
          f'<circle cx="290" cy="920" r="112" fill="none" stroke="rgba(250,204,21,0.55)" stroke-width="4" stroke-dasharray="12 10"/>'
          '</g>')
    s.text("coin-lbl", 290, 942, "50/50", 54, YEL, 900)
    s.text("coin-sub", 290, 1130, "COIN FLIP", 34, WHITE, 700)

    # Right: truth-or-lie accuracy meter (y=540..1240, h=700)
    mx, my, mw, mh = 640, 540, 150, 700
    y50 = my + mh * 0.5
    s.add(f'<rect x="{mx}" y="{my}" width="{mw}" height="{mh}" rx="28" fill="rgba(255,255,255,0.06)" '
          'stroke="rgba(255,255,255,0.75)" stroke-width="8"/>')
    s.add(f'<rect id="{s.id("fill")}" x="{mx + 16}" y="{my + 16}" width="{mw - 32}" height="{mh - 32}" rx="18" '
          f'style="fill:{HEX_ORANGE}" {s.glow}/>')
    s.set("fill", {"scaleY": 0.02, "transformOrigin": "50% 100%"}, 0)

    # 50% chance reference line
    s.add(f'<line id="{s.id("c50")}" x1="{mx - 35}" y1="{y50:.0f}" x2="{mx + mw + 35}" y2="{y50:.0f}" '
          'stroke="rgba(255,255,255,0.85)" stroke-width="5" stroke-dasharray="14 10"/>')
    s.text("t50", mx + mw + 95, y50 + 14, "50%", 40, WHITE, 800)

    s.counter("pct", mx + mw / 2, my - 45, 54, at=0.35, dur=max(1.2, d * 0.55), suffix="%", size=78, color=YEL)

    # Animate coin flip & meter climb
    s.enter("coin", {"scale": 0.4, "svgOrigin": "290 920"}, at=0.05, dur=0.35, ease="back.out(1.7)")
    s.from_to("coin", {"scaleX": 1, "svgOrigin": "290 920"},
              {"scaleX": 0.12, "repeat": 5, "yoyo": True, "svgOrigin": "290 920"}, at=0.45, dur=0.15, ease="sine.inOut")
    s.enter("coin-lbl", {"opacity": 0}, at=1.1, dur=0.3)
    s.enter("coin-sub", {"y": 20}, at=0.4, dur=0.4)
    s.enter("c50", {"scaleX": 0, "transformOrigin": "0% 50%"}, at=0.2, dur=0.4)
    s.enter("t50", {"x": 20}, at=0.3, dur=0.35)
    s.to("fill", {"scaleY": 0.54, "fill": HEX_YEL, "transformOrigin": "50% 100%"},
         at=0.35, dur=max(1.2, d * 0.55), ease="power2.out")
    s.loop("fill", {"opacity": 0.78}, 0.55, at=max(1.6, d * 0.65))
    return s.build()


def scene_2(p, d, a, sc):
    """4-9s RELATABLE_CONNECTION
    VO: When a friend dodges your eyes or fidgets, you probably assume they're lying.
    Direction: Shifting eyes dart left and right while jittery hands fidget, stamped with a red myth X.
    """
    s = Scene(p, d, a)
    # Shifting eyes at y=660
    for side, cx in (("l", 370), ("r", 710)):
        s.add(f'<ellipse cx="{cx}" cy="660" rx="125" ry="72" fill="rgba(255,255,255,0.08)" stroke="#fff" stroke-width="8"/>'
              f'<circle id="{s.id("pup-" + side)}" cx="{cx}" cy="660" r="36" fill="{HEX_BLUE}"/>'
              f'<circle id="{s.id("iris-" + side)}" cx="{cx}" cy="660" r="14" fill="#0f172a"/>')
        s.enter("pup-" + side, {"scale": 0.2, "svgOrigin": f"{cx} 660"}, at=0.1, dur=0.35)
        # Dart left, then right, then left
        s.to("pup-" + side, {"x": -48}, at=0.5, dur=0.35, ease="power2.inOut")
        s.to("iris-" + side, {"x": -48}, at=0.5, dur=0.35, ease="power2.inOut")
        s.to("pup-" + side, {"x": 48}, at=1.1, dur=0.35, ease="power2.inOut")
        s.to("iris-" + side, {"x": 48}, at=1.1, dur=0.35, ease="power2.inOut")
        s.loop("pup-" + side, {"x": -42}, 0.45, at=1.7)
        s.loop("iris-" + side, {"x": -42}, 0.45, at=1.7)

    # Jittery hands below at y=1060
    for side, hx, sign in (("hl", 360, -1), ("hr", 720, 1)):
        s.add(f'<g id="{s.id(side)}">'
              f'<rect x="{hx - 55}" y="1020" width="110" height="140" rx="28" fill="rgba(255,255,255,0.1)" stroke="#fff" stroke-width="7"/>'
              f'<rect x="{hx - 40}" y="950" width="22" height="75" rx="11" fill="rgba(255,255,255,0.85)"/>'
              f'<rect x="{hx - 11}" y="932" width="22" height="92" rx="11" fill="rgba(255,255,255,0.85)"/>'
              f'<rect x="{hx + 18}" y="948" width="22" height="76" rx="11" fill="rgba(255,255,255,0.85)"/>'
              '</g>')
        s.enter(side, {"y": 60}, at=0.25, dur=0.45)
        s.loop(side, {"rotation": 7 * sign, "y": -14, "svgOrigin": f"{hx} 1080"}, 0.18, at=0.7, ease="sine.inOut")

    # Red Myth X stamp
    stamp_at = max(1.8, d * 0.56)
    s.add(f'<path id="{s.id("x1")}" d="M260 540 L820 1180" fill="none" stroke="{HEX_RED}" stroke-width="26" '
          f'stroke-linecap="round" stroke-dasharray="900" stroke-dashoffset="900" {s.glow}/>')
    s.add(f'<path id="{s.id("x2")}" d="M820 540 L260 1180" fill="none" stroke="{HEX_RED}" stroke-width="26" '
          f'stroke-linecap="round" stroke-dasharray="900" stroke-dashoffset="900" {s.glow}/>')
    s.text("myth", 540, 1330, "COMMON MYTH", 54, RED, 900)
    s.draw("x1", 900, at=stamp_at, dur=0.32, ease="power3.out")
    s.draw("x2", 900, at=stamp_at + 0.18, dur=0.32, ease="power3.out")
    s.enter("myth", {"scale": 0.4, "svgOrigin": "540 1330"}, at=stamp_at + 0.25, dur=0.35, ease="back.out(2.5)")
    return s.build()


def scene_3(p, d, a, sc):
    """9-14s CURIOSITY_BUILD_UP
    VO: So if shifty eyes aren't a tell, how can psychology actually spot a lie?
    Direction: A magnifying glass scans a silhouette head as question marks orbit and focus into a glowing brain.
    """
    s = Scene(p, d, a)
    # Silhouette head + shoulders
    s.add(f'<g id="{s.id("head")}">'
          '<path d="M350 1320 C350 1170 430 1130 540 1130 C650 1130 730 1170 730 1320 Z" '
          'fill="rgba(255,255,255,0.08)" stroke="rgba(255,255,255,0.5)" stroke-width="7"/>'
          '<circle cx="540" cy="880" r="205" fill="rgba(255,255,255,0.08)" stroke="rgba(255,255,255,0.75)" stroke-width="8"/>'
          '</g>')
    # Glowing brain inside head
    s.add(f'<g id="{s.id("brain")}" {s.glow}>'
          f'<ellipse cx="495" cy="865" rx="75" ry="95" fill="rgba(96,165,250,0.35)" stroke="{HEX_BLUE}" stroke-width="7"/>'
          f'<ellipse cx="585" cy="865" rx="75" ry="95" fill="rgba(96,165,250,0.35)" stroke="{HEX_BLUE}" stroke-width="7"/>'
          f'<path d="M460 835 Q500 805 530 845 M550 845 Q585 805 620 835 M465 900 Q505 925 535 890 M545 890 Q580 925 615 900" '
          f'fill="none" stroke="{HEX_YEL}" stroke-width="6" stroke-linecap="round"/>'
          '</g>')
    s.set("brain", {"opacity": 0.25, "scale": 0.9, "svgOrigin": "540 865"}, 0)

    # Orbiting question marks that focus inward
    q_coords = ((250, 620), (830, 620), (220, 1020), (860, 1020))
    for i, (qx, qy) in enumerate(q_coords):
        key = f"q{i}"
        s.text(key, qx, qy, "?", 86, YEL, 900)
        s.enter(key, {"scale": 0.2, "svgOrigin": f"{qx} {qy}"}, at=0.15 + i * 0.12, dur=0.35, ease="back.out(2.2)")
        s.to(key, {"x": (540 - qx) * 0.52, "y": (865 - qy) * 0.52, "opacity": 0.25, "scale": 0.5},
             at=d * 0.45 + i * 0.08, dur=0.75, ease="power2.inOut")

    # Magnifying glass sweeping across head and locking on brain
    s.add(f'<g id="{s.id("mag")}">'
          f'<circle cx="540" cy="865" r="135" fill="rgba(250,204,21,0.08)" stroke="{HEX_YEL}" stroke-width="14"/>'
          f'<line x1="635" y1="960" x2="760" y2="1085" stroke="{HEX_YEL}" stroke-width="22" stroke-linecap="round"/>'
          '</g>')
    s.enter("head", {"y": 40}, at=0.05, dur=0.5)
    s.from_to("mag", {"x": -220, "y": -140, "opacity": 0}, {"x": -120, "y": 40, "opacity": 1}, at=0.2, dur=0.65)
    s.to("mag", {"x": 130, "y": -50}, at=0.95, dur=0.75, ease="sine.inOut")
    s.to("mag", {"x": 0, "y": 0}, at=1.8, dur=0.7, ease="back.out(1.6)")
    s.to("brain", {"opacity": 1, "scale": 1.08, "svgOrigin": "540 865"}, at=1.9, dur=0.6, ease="power2.out")
    s.loop("brain", {"scale": 1.0, "svgOrigin": "540 865"}, 0.65, at=2.6)
    return s.build()


def scene_4(p, d, a, sc):
    """14-23s CORE_EXPLANATION
    VO: Nervousness hits truth-tellers too, so body language fails. Instead, psychologists target cognitive load—inventing a lie taxes your working memory.
    Direction: Two brains compare load: a calm green truth memory path vs. a red liar brain juggling gears until its meter hits `100%`.
    """
    s = Scene(p, d, a)
    s.add('<line x1="540" y1="470" x2="540" y2="1370" stroke="rgba(255,255,255,0.2)" stroke-width="4" stroke-dasharray="14 12"/>')

    # Left: Truth brain (calm green)
    s.text("lbl-t", 270, 520, "TRUTH", 46, GREEN, 900)
    s.add(f'<g id="{s.id("bt")}">'
          f'<ellipse cx="235" cy="720" rx="68" ry="86" fill="rgba(52,211,153,0.2)" stroke="{HEX_GREEN}" stroke-width="7"/>'
          f'<ellipse cx="305" cy="720" rx="68" ry="86" fill="rgba(52,211,153,0.2)" stroke="{HEX_GREEN}" stroke-width="7"/>'
          '</g>')
    s.add(f'<path id="{s.id("path-t")}" d="M160 950 C210 890 330 1010 380 950" fill="none" stroke="{HEX_GREEN}" '
          'stroke-width="10" stroke-linecap="round" stroke-dasharray="320" stroke-dashoffset="320"/>')
    s.add('<rect x="130" y="1140" width="280" height="36" rx="18" fill="rgba(255,255,255,0.12)"/>'
          f'<rect id="{s.id("bar-t")}" x="130" y="1140" width="280" height="36" rx="18" style="fill:{HEX_GREEN}"/>')
    s.set("bar-t", {"scaleX": 0.08, "transformOrigin": "0% 50%"}, 0)
    s.counter("pct-t", 270, 1255, 30, at=0.8, dur=1.4, suffix="%", size=54, color=GREEN)

    # Right: Liar brain (red, juggling gears, 100% load)
    s.text("lbl-l", 810, 520, "LIE", 46, RED, 900)
    s.add(f'<g id="{s.id("bl")}" {s.glow}>'
          f'<ellipse cx="775" cy="720" rx="68" ry="86" fill="rgba(239,68,68,0.22)" stroke="{HEX_RED}" stroke-width="7"/>'
          f'<ellipse cx="845" cy="720" rx="68" ry="86" fill="rgba(239,68,68,0.22)" stroke="{HEX_RED}" stroke-width="7"/>'
          '</g>')
    for idx, (gx, gy, sz, dirn) in enumerate(((730, 950, 88, 1), (825, 920, 74, -1), (890, 995, 68, 1))):
        s.icon("gear", f"g{idx}", gx, gy, sz, ORANGE if idx == 1 else RED)
        s.enter(f"g{idx}", {"scale": 0.2, "svgOrigin": f"{gx} {gy}"}, at=1.2 + idx * 0.2, dur=0.4)
        s.to(f"g{idx}", {"rotation": 360 * dirn * 3, "svgOrigin": f"{gx} {gy}"},
             at=1.5 + idx * 0.15, dur=max(2.0, d - 1.8), ease="none")

    s.add('<rect x="670" y="1140" width="280" height="36" rx="18" fill="rgba(255,255,255,0.12)"/>'
          f'<rect id="{s.id("bar-l")}" x="670" y="1140" width="280" height="36" rx="18" style="fill:{HEX_ORANGE}"/>')
    s.set("bar-l", {"scaleX": 0.08, "transformOrigin": "0% 50%"}, 0)
    s.counter("pct-l", 810, 1255, 100, at=1.4, dur=max(1.8, d * 0.55), suffix="%", size=54, color=RED)

    s.enter("lbl-t", {"y": -20}, at=0.1, dur=0.4)
    s.enter("lbl-l", {"y": -20}, at=0.2, dur=0.4)
    s.enter("bt", {"scale": 0.7, "svgOrigin": "270 720"}, at=0.2, dur=0.5)
    s.enter("bl", {"scale": 0.7, "svgOrigin": "810 720"}, at=0.35, dur=0.5)
    s.draw("path-t", 320, at=0.7, dur=0.9)
    s.to("bar-t", {"scaleX": 0.30, "transformOrigin": "0% 50%"}, at=0.8, dur=1.4)
    s.loop("bt", {"scale": 1.03, "svgOrigin": "270 720"}, 1.1, at=1.2)
    s.to("bar-l", {"scaleX": 1.0, "fill": HEX_RED, "transformOrigin": "0% 50%"},
         at=1.4, dur=max(1.8, d * 0.55), ease="power2.inOut")
    s.loop("bl", {"x": 8}, 0.1, at=max(2.8, d * 0.65))
    return s.build()


def scene_5(p, d, a, sc):
    """23-29s THE_BIG_REVEAL
    VO: Here's the secret: ask someone to tell their story backward, and a liar's story crumbles.
    Direction: A timeline of `1-2-3-4` story blocks flips backward to `4-3-2-1`, causing fabricated red blocks to crack and fall.
    """
    s = Scene(p, d, a)
    xs = (190, 420, 660, 890)
    # Forward timeline label
    s.text("fwd", 540, 560, "FORWARD", 40, WHITE, 800)
    s.enter("fwd", {"opacity": 0}, at=0.1, dur=0.35)

    # 4 story blocks
    for i, bx in enumerate(xs):
        num = i + 1
        col = HEX_RED if num in (2, 3) else HEX_BLUE
        s.add(f'<g id="{s.id(f"b{num}")}">'
              f'<rect x="{bx - 80}" y="640" width="160" height="160" rx="24" fill="rgba(255,255,255,0.08)" '
              f'stroke="{col}" stroke-width="8"/>'
              f'<text x="{bx}" y="742" text-anchor="middle" fill="#fff" font-size="64" font-weight="900">{num}</text>'
              '</g>')
        s.enter(f"b{num}", {"y": -50, "scale": 0.6, "svgOrigin": f"{bx} 720"}, at=0.15 + i * 0.1, dur=0.4)

    # Reverse sweep arrow
    s.add(f'<path id="{s.id("rev")}" d="M880 560 C680 460 400 460 200 560" fill="none" stroke="{HEX_YEL}" '
          'stroke-width="12" stroke-linecap="round" stroke-dasharray="760" stroke-dashoffset="760"/>')
    s.text("bwd", 540, 560, "REVERSE ORDER", 42, YEL, 900)
    s.set("bwd", {"opacity": 0}, 0)

    flip_at = d * 0.34
    s.to("fwd", {"opacity": 0}, at=flip_at - 0.1, dur=0.2)
    s.draw("rev", 760, at=flip_at, dur=0.55)
    s.to("bwd", {"opacity": 1}, at=flip_at + 0.15, dur=0.35)

    # Flip blocks to 4-3-2-1 positions (dx moves 1->4, 2->3, 3->2, 4->1)
    shifts = (700, 240, -240, -700)
    for i, dx in enumerate(shifts):
        num = i + 1
        s.to(f"b{num}", {"x": dx, "y": 140}, at=flip_at + 0.35 + i * 0.06, dur=0.65, ease="power2.inOut")

    # Crack & drop fabricated blocks 2 & 3
    crumble_at = d * 0.62
    for num, rot in ((2, -24), (3, 22)):
        bx = xs[num - 1]
        s.add(f'<path id="{s.id(f"cr{num}")}" d="M{bx - 20} 790 L{bx + 15} 855 L{bx - 12} 910 L{bx + 20} 940" '
              f'fill="none" stroke="{HEX_YEL}" stroke-width="7" stroke-linecap="round" stroke-dasharray="220" stroke-dashoffset="220"/>')
        s.set(f"cr{num}", {"x": shifts[num - 1]}, 0)
        s.draw(f"cr{num}", 220, at=crumble_at, dur=0.28)
        s.to(f"b{num}", {"y": 460, "rotation": rot, "opacity": 0.25, "svgOrigin": f"{bx} 720"},
             at=crumble_at + 0.2, dur=0.75, ease="power2.in")
        s.to(f"cr{num}", {"y": 320, "opacity": 0}, at=crumble_at + 0.25, dur=0.6)

    return s.build()


def scene_6(p, d, a, sc):
    """29-34s REAL_WORLD_APPLICATION
    VO: Police interviewers use reverse-order questions to overload deception while real memories stay intact.
    Direction: An interview desk shows a truth timeline staying locked together while a deceptive timeline gaps apart under reverse-order arrows.
    """
    s = Scene(p, d, a)
    # Desk surface
    s.add('<rect x="110" y="1240" width="860" height="28" rx="14" fill="rgba(255,255,255,0.22)"/>')
    s.text("t-lbl", 210, 560, "REAL MEMORY", 36, GREEN, 900)
    s.text("f-lbl", 210, 920, "DECEPTION", 36, RED, 900)
    s.enter("t-lbl", {"x": -30}, at=0.1, dur=0.35)
    s.enter("f-lbl", {"x": -30}, at=0.2, dur=0.35)

    bx_list = (180, 420, 660, 900)
    # Top track: truth timeline stays locked
    for i, bx in enumerate(bx_list):
        s.add(f'<rect id="{s.id(f"tb{i}")}" x="{bx - 75}" y="610" width="150" height="110" rx="20" '
              f'fill="rgba(52,211,153,0.18)" stroke="{HEX_GREEN}" stroke-width="7"/>')
        s.enter(f"tb{i}", {"scale": 0.5, "svgOrigin": f"{bx} 665"}, at=0.15 + i * 0.08, dur=0.35)
        if i < 3:
            s.add(f'<line id="{s.id(f"tc{i}")}" x1="{bx + 75}" y1="665" x2="{bx + 165}" y2="665" '
                  f'stroke="{HEX_GREEN}" stroke-width="8"/>')
            s.enter(f"tc{i}", {"scaleX": 0, "transformOrigin": "0% 50%"}, at=0.25 + i * 0.08, dur=0.3)

    # Bottom track: deceptive timeline gaps apart
    for i, bx in enumerate(bx_list):
        s.add(f'<rect id="{s.id(f"fb{i}")}" x="{bx - 75}" y="970" width="150" height="110" rx="20" '
              f'fill="rgba(239,68,68,0.18)" stroke="{HEX_RED}" stroke-width="7"/>')
        s.enter(f"fb{i}", {"scale": 0.5, "svgOrigin": f"{bx} 1025"}, at=0.25 + i * 0.08, dur=0.35)

    # Reverse-order sweep arrow
    s.arrow("rev-arr", 920, 825, 160, 825, YEL, width=12)
    s.enter("rev-arr", {"x": 180}, at=d * 0.35, dur=0.6, ease="power2.out")

    # Under reverse load: truth pulses green; deception drifts apart with gaps
    s.loop("tb0", {"scale": 1.04, "svgOrigin": "180 665"}, 0.55, at=d * 0.55)
    s.loop("tb3", {"scale": 1.04, "svgOrigin": "900 665"}, 0.55, at=d * 0.55)

    gap_shifts = (-65, -22, 35, 75)
    for i, dx in enumerate(gap_shifts):
        s.to(f"fb{i}", {"x": dx, "y": 24 if i % 2 else -18, "opacity": 0.45},
             at=d * 0.48 + i * 0.06, dur=0.65, ease="power2.out")
    for k, gx in enumerate((300, 545, 785)):
        s.text(f"gap{k}", gx, 1045, "?", 52, RED, 900)
        s.enter(f"gap{k}", {"scale": 0.2, "svgOrigin": f"{gx} 1045"}, at=d * 0.62 + k * 0.1, dur=0.35, ease="back.out(2)")
    return s.build()


def scene_7(p, d, a, sc):
    """34-38s STRONG_CLOSING
    VO: To spot lies, don't watch their hands—test their memory.
    Direction: Fidgeting hands fade out as a bright memory lock clicks shut, transitioning into a next-episode card.
    """
    s = Scene(p, d, a)
    # Fidgeting hands fade out early
    for side, hx, sign in (("hl", 340, -1), ("hr", 740, 1)):
        s.add(f'<g id="{s.id(side)}">'
              f'<rect x="{hx - 50}" y="980" width="100" height="120" rx="24" fill="rgba(255,255,255,0.08)" stroke="rgba(255,255,255,0.6)" stroke-width="6"/>'
              '</g>')
        s.from_to(side, {"rotation": -6 * sign, "svgOrigin": f"{hx} 1040"},
                  {"rotation": 6 * sign, "repeat": 3, "yoyo": True, "svgOrigin": f"{hx} 1040"}, at=0.05, dur=0.18)
        s.to(side, {"opacity": 0, "y": 40}, at=0.75, dur=0.45)

    # Bright memory lock clicks shut in center
    s.add(f'<path id="{s.id("shackle")}" d="M445 770 V680 C445 595 635 595 635 680 V770" fill="none" '
          f'stroke="{HEX_GREEN}" stroke-width="24" stroke-linecap="round"/>')
    s.add(f'<rect id="{s.id("body")}" x="405" y="770" width="270" height="220" rx="36" fill="rgba(52,211,153,0.2)" '
          f'stroke="{HEX_GREEN}" stroke-width="12" {s.glow}/>')
    s.add(f'<circle id="{s.id("ring")}" cx="540" cy="860" r="185" fill="none" stroke="{HEX_GREEN}" stroke-width="6"/>')
    s.set("ring", {"opacity": 0, "scale": 0.6, "svgOrigin": "540 860"}, 0)

    s.enter("body", {"scale": 0.5, "svgOrigin": "540 880"}, at=0.4, dur=0.45, ease="back.out(1.8)")
    s.from_to("shackle", {"y": -44, "opacity": 0}, {"y": 0, "opacity": 1}, at=0.55, dur=0.5, ease="power2.in")
    s.to("ring", {"opacity": 0.75, "scale": 1.15, "svgOrigin": "540 860"}, at=1.05, dur=0.5, ease="power2.out")
    s.to("ring", {"opacity": 0}, at=1.55, dur=0.4)

    # Next-episode card at bottom
    s.add(f'<rect id="{s.id("card")}" x="200" y="1140" width="680" height="150" rx="28" '
          'fill="rgba(255,255,255,0.08)" stroke="rgba(255,255,255,0.35)" stroke-width="5"/>')
    s.text("next-tag", 540, 1195, "NEXT EPISODE", 28, YEL, 800)
    s.text("next-title", 540, 1255, "MICROEXPRESSIONS", 46, WHITE, 900)
    card_at = max(1.5, d * 0.52)
    s.enter("card", {"y": 40}, at=card_at, dur=0.45)
    s.enter("next-tag", {"y": 25}, at=card_at + 0.1, dur=0.35)
    s.enter("next-title", {"y": 25}, at=card_at + 0.18, dur=0.35)
    s.loop("body", {"scale": 1.03, "svgOrigin": "540 880"}, 0.7, at=1.4)
    return s.build()
