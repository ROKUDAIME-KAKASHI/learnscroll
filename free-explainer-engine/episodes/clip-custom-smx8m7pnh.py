"""Bespoke animations for clip-custom-smx8m7pnh: How Algorithms Guess

One function per scene, written from that scene's visual direction. Kit and rules: engine/visuals/kit.py
"""
from engine.visuals.kit import BLUE, GREEN, ORANGE, RED, WHITE, YEL, Scene, math  # noqa: F401

HEX_BLUE, HEX_GREEN, HEX_ORANGE, HEX_RED, HEX_YEL = (
    "#60a5fa",
    "#34d399",
    "#f97316",
    "#ef4444",
    "#facc15",
)


def scene_1(p, d, a, sc):
    """0-4s HOOK
    VO: Your phone finishes your sentences—yet algorithms never actually guess.
    Direction: A glowing brain-like circuit icon beside dice with a red X, transforming into clean probability bars.
    """
    s = Scene(p, d, a)
    # Brain circuit (left) and dice (right)
    s.icon("brain", "br", 340, 670, 180, BLUE)
    s.icon("dice", "dc", 740, 670, 170, WHITE)
    # Red X over the dice
    s.add(
        f'<g id="{s.id("x")}" opacity="0">'
        f'<line x1="650" y1="580" x2="830" y2="760" stroke="{HEX_RED}" stroke-width="20" stroke-linecap="round"/>'
        f'<line x1="830" y1="580" x2="650" y2="760" stroke="{HEX_RED}" stroke-width="20" stroke-linecap="round"/>'
        "</g>"
    )
    s.enter("br", {"scale": 0.4, "svgOrigin": "340 670"}, at=0.05, dur=0.4, ease="back.out(2)")
    s.enter("dc", {"scale": 0.4, "svgOrigin": "740 670"}, at=0.15, dur=0.4, ease="back.out(2)")
    s.from_to(
        "x",
        {"scale": 0.3, "opacity": 0, "svgOrigin": "740 670"},
        {"scale": 1, "opacity": 1, "svgOrigin": "740 670"},
        at=0.65,
        dur=0.35,
        ease="back.out(3)",
    )

    # Probability bars rising below
    bars = [
        ("bar0", 300, 1080, 110, 260, HEX_GREEN, "72%"),
        ("bar1", 495, 1190, 110, 150, HEX_BLUE, "21%"),
        ("bar2", 690, 1260, 110, 80, HEX_ORANGE, "7%"),
    ]
    for idx, (key, bx, by, bw, bh, col, lbl) in enumerate(bars):
        s.add(
            f'<rect x="{bx}" y="1020" width="{bw}" height="320" rx="18" fill="rgba(255,255,255,0.08)"/>'
            f'<rect id="{s.id(key)}" x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="18" style="fill:{col}" {s.glow if idx == 0 else ""}/>'
        )
        s.text(f"bl{idx}", bx + bw / 2, 1390, lbl, 38, WHITE, 800)
        s.set(key, {"scaleY": 0, "transformOrigin": "50% 100%"}, 0)
        s.set(f"bl{idx}", {"opacity": 0}, 0)
        t_bar = 1.2 + idx * 0.18
        s.to(key, {"scaleY": 1, "transformOrigin": "50% 100%"}, at=t_bar, dur=0.55, ease="back.out(1.6)")
        s.to(f"bl{idx}", {"opacity": 1}, at=t_bar + 0.2, dur=0.3)

    s.to("dc", {"opacity": 0.25}, at=1.2, dur=0.4)
    s.to("x", {"opacity": 0.45}, at=1.2, dur=0.4)
    s.loop("br", {"scale": 1.06, "svgOrigin": "340 670"}, 0.7, at=1.5)
    s.loop("bar0", {"opacity": 0.78}, 0.55, at=2.0)
    return s.build()


def scene_2(p, d, a, sc):
    """4-9s RELATABLE_CONNECTION
    VO: You type three words, and your keyboard predicts the next one before you tap.
    Direction: A smartphone keyboard typing three dots while three suggestion pills pop up above it, the center pill lighting up green.
    """
    s = Scene(p, d, a)
    # Smartphone frame
    s.add(
        f'<g id="{s.id("phone")}">'
        '<rect x="220" y="470" width="640" height="920" rx="52" fill="rgba(15,23,42,0.92)" stroke="#e2e8f0" stroke-width="10"/>'
        '<rect x="252" y="530" width="576" height="800" rx="28" fill="rgba(30,41,59,0.65)"/>'
        # Input box
        '<rect x="284" y="575" width="512" height="100" rx="22" fill="rgba(255,255,255,0.08)" stroke="rgba(255,255,255,0.22)" stroke-width="4"/>'
        "</g>"
    )
    s.enter("phone", {"y": 50}, at=0.05, dur=0.45)

    # Three typed word pills/dots appearing in sequence
    for i, wx in enumerate((340, 460, 580)):
        s.add(
            f'<rect id="{s.id(f"w{i}")}" x="{wx - 40}" y="608" width="88" height="34" rx="17" fill="{HEX_BLUE}"/>'
        )
        s.set(f"w{i}", {"scale": 0, "svgOrigin": f"{wx} 625"}, 0)
        s.to(f"w{i}", {"scale": 1, "svgOrigin": f"{wx} 625"}, at=0.35 + i * 0.42, dur=0.3, ease="back.out(2.5)")

    # Blinking cursor
    s.add(f'<rect id="{s.id("cur")}" x="650" y="598" width="8" height="54" rx="4" fill="{HEX_YEL}"/>')
    s.loop("cur", {"opacity": 0.1}, 0.4, at=0.3, ease="none")

    # Three suggestion pills above keyboard
    pills = [(360, "p0", "THE"), (540, "p1", "NEXT"), (720, "p2", "BEST")]
    for idx, (px, pk, label) in enumerate(pills):
        s.add(
            f'<g id="{s.id(pk)}">'
            f'<rect id="{s.id(pk + "bg")}" x="{px - 76}" y="715" width="152" height="66" rx="33" '
            f'fill="rgba(255,255,255,0.12)" stroke="rgba(255,255,255,0.3)" stroke-width="4"/>'
            "</g>"
        )
        s.text(f"pt{idx}", px, 760, label, 30, WHITE, 800)
        s.set(pk, {"scale": 0, "opacity": 0, "svgOrigin": f"{px} 748"}, 0)
        s.set(f"pt{idx}", {"opacity": 0}, 0)
        t_pop = 1.65 + idx * 0.15
        s.to(pk, {"scale": 1, "opacity": 1, "svgOrigin": f"{px} 748"}, at=t_pop, dur=0.35, ease="back.out(2.4)")
        s.to(f"pt{idx}", {"opacity": 1}, at=t_pop + 0.05, dur=0.25)

    # Keyboard grid
    for row in range(3):
        cols = 6 if row < 2 else 4
        kw = 76 if row < 2 else 112
        gap = 12
        total_w = cols * kw + (cols - 1) * gap
        start_x = 540 - total_w / 2
        ky = 840 + row * 115
        for col in range(cols):
            kx = start_x + col * (kw + gap)
            key_id = f"k{row}_{col}"
            s.add(
                f'<rect id="{s.id(key_id)}" x="{kx:.0f}" y="{ky}" width="{kw}" height="88" rx="14" '
                'fill="rgba(255,255,255,0.14)"/>'
            )

    # Simulate 3 key taps matching the 3 words
    for idx, kid in enumerate(("k0_2", "k1_4", "k2_1")):
        t_tap = 0.3 + idx * 0.42
        s.to(kid, {"fill": HEX_BLUE}, at=t_tap, dur=0.12)
        s.to(kid, {"fill": "rgba(255,255,255,0.14)"}, at=t_tap + 0.18, dur=0.15)

    # Center pill lights up green
    t_win = max(2.2, d * 0.55)
    s.to("p1bg", {"fill": HEX_GREEN, "stroke": "#ffffff"}, at=t_win, dur=0.35)
    s.to("p1", {"scale": 1.12, "svgOrigin": "540 748"}, at=t_win, dur=0.35, ease="back.out(2.5)")
    s.loop("p1", {"scale": 1.06, "svgOrigin": "540 748"}, 0.6, at=t_win + 0.45)
    return s.build()


def scene_3(p, d, a, sc):
    """9-14s CURIOSITY_BUILD_UP
    VO: How does a machine know what you want without reading your mind?
    Direction: A magnifying glass scanning a stream of binary digits and a glowing question mark pulsing over a microchip.
    """
    s = Scene(p, d, a)
    # Glowing question mark above microchip
    s.text("qm", 540, 560, "?", 150, YEL, 900)
    s.icon("chip", "cp", 540, 760, 210, BLUE)
    s.enter("cp", {"scale": 0.4, "svgOrigin": "540 760"}, at=0.1, dur=0.45, ease="back.out(2)")
    s.enter("qm", {"scale": 0.2, "svgOrigin": "540 520"}, at=0.25, dur=0.45, ease="back.out(3)")
    s.loop("qm", {"scale": 1.14, "svgOrigin": "540 520"}, 0.65, at=0.75)

    # Stream of binary digits in 3 rows
    rows = [
        ("0110 1010 1101", 1040),
        ("1011 0101 0010", 1150),
        ("0101 1010 1110", 1260),
    ]
    for idx, (bits, ry) in enumerate(rows):
        s.text(f"bin{idx}", 540, ry, bits, 44, WHITE, 700)
        s.enter(f"bin{idx}", {"x": -60 + idx * 30}, at=0.4 + idx * 0.18, dur=0.5)

    # Highlight bar sweeping with the magnifying glass
    s.add(
        f'<rect id="{s.id("scan")}" x="240" y="990" width="140" height="300" rx="24" '
        f'fill="{s.rgba(GREEN, 0.22)}" stroke="{HEX_GREEN}" stroke-width="5"/>'
    )
    s.icon("search", "mag", 310, 1140, 160, GREEN)
    s.enter("scan", {"opacity": 0}, at=0.5, dur=0.35)
    s.enter("mag", {"scale": 0.4, "svgOrigin": "310 1140"}, at=0.5, dur=0.4)
    s.loop("scan", {"x": 460}, 1.35, at=0.9)
    s.loop("mag", {"x": 460}, 1.35, at=0.9)
    return s.build()


def scene_4(p, d, a, sc):
    """14-23s CORE_EXPLANATION
    VO: It turns past examples into numbers. Every candidate gets a probability score from patterns in training data.
    Direction: Three candidate nodes (`72%`, `21%`, `7%`) connected to a training-data grid, with animated probability bars filling to scale.
    """
    s = Scene(p, d, a)
    # Training data 5x3 grid at top
    grid_x0, grid_y0 = 260, 470
    for r in range(3):
        for c in range(5):
            idx = r * 5 + c
            tx = grid_x0 + c * 118
            ty = grid_y0 + r * 76
            col = HEX_BLUE if (r + c) % 2 == 0 else HEX_GREEN
            s.add(
                f'<rect id="{s.id(f"g{idx}")}" x="{tx}" y="{ty}" width="92" height="54" rx="12" '
                f'fill="rgba(255,255,255,0.12)" stroke="{col}" stroke-width="3"/>'
            )
            s.enter(f"g{idx}", {"scale": 0.3, "svgOrigin": f"{tx + 46} {ty + 27}"}, at=0.1 + idx * 0.06, dur=0.3)
            if idx % 3 == 0:
                s.to(f"g{idx}", {"fill": col}, at=0.8 + idx * 0.08, dur=0.3)

    s.text("td", 540, 745, "TRAINING DATA", 32, BLUE, 800)
    s.enter("td", {"opacity": 0}, at=0.4, dur=0.4)

    # Connecting lines from grid to 3 candidate rows
    rows = [
        ("c0", 870, 72, HEX_GREEN, GREEN),
        ("c1", 1045, 21, HEX_BLUE, BLUE),
        ("c2", 1220, 7, HEX_ORANGE, ORANGE),
    ]
    for idx, (key, cy, pct, hex_col, rgb_col) in enumerate(rows):
        path_d = f"M540 765 L540 {cy - 55} L220 {cy - 55} L220 {cy}"
        s.add(
            f'<path id="{s.id(f"ln{idx}")}" d="{path_d}" fill="none" stroke="rgba(255,255,255,0.28)" '
            'stroke-width="5" stroke-dasharray="600" stroke-dashoffset="600"/>'
        )
        t_row = max(1.4, d * 0.22) + idx * 0.65
        s.draw(f"ln{idx}", 600, at=t_row - 0.35, dur=0.5)

        # Candidate node circle + bar track + proportional fill bar + counter
        s.add(
            f'<circle id="{s.id(f"nd{idx}")}" cx="220" cy="{cy}" r="42" fill="{hex_col}" fill-opacity="0.22" '
            f'stroke="{hex_col}" stroke-width="7"/>'
            f'<rect x="300" y="{cy - 26}" width="440" height="52" rx="26" fill="rgba(255,255,255,0.1)"/>'
            f'<rect id="{s.id(f"pb{idx}")}" x="300" y="{cy - 26}" width="440" height="52" rx="26" '
            f'style="fill:{hex_col}" {s.glow if idx == 0 else ""}/>'
        )
        s.set(f"pb{idx}", {"scaleX": 0, "transformOrigin": "0% 50%"}, 0)
        s.enter(f"nd{idx}", {"scale": 0.2, "svgOrigin": f"220 {cy}"}, at=t_row, dur=0.35, ease="back.out(2.5)")
        s.to(f"pb{idx}", {"scaleX": pct / 100.0, "transformOrigin": "0% 50%"}, at=t_row + 0.15, dur=0.9, ease="power2.out")
        s.counter(f"pc{idx}", 850, cy + 20, pct, at=t_row + 0.15, dur=0.9, suffix="%", size=54, color=rgb_col)

    s.loop("pb0", {"opacity": 0.78}, 0.65, at=max(3.5, d * 0.6))
    return s.build()


def scene_5(p, d, a, sc):
    """23-29s THE_BIG_REVEAL
    VO: But here's the twist: the algorithm isn't thinking—it just picks the highest-scoring option.
    Direction: A decision tree with three branches where the `72%` branch lights up bright gold and wins while the others fade.
    """
    s = Scene(p, d, a)
    # Root node
    s.add(
        f'<circle id="{s.id("root")}" cx="540" cy="540" r="56" fill="rgba(96,165,250,0.22)" '
        f'stroke="{HEX_BLUE}" stroke-width="9"/>'
    )
    s.enter("root", {"scale": 0.3, "svgOrigin": "540 540"}, at=0.05, dur=0.4, ease="back.out(2)")

    branches = [
        ("b0", "M540 596 C540 720 240 720 240 900", 240, "21%", HEX_BLUE, BLUE),
        ("b1", "M540 596 L540 900", 540, "72%", HEX_BLUE, WHITE),
        ("b2", "M540 596 C540 720 840 720 840 900", 840, "7%", HEX_BLUE, BLUE),
    ]
    for idx, (bk, path_d, nx, lbl, col, tcol) in enumerate(branches):
        s.add(
            f'<path id="{s.id(bk)}" d="{path_d}" fill="none" stroke="{col}" stroke-width="10" '
            'stroke-linecap="round" stroke-dasharray="520" stroke-dashoffset="520"/>'
            f'<circle id="{s.id(f"n{idx}")}" cx="{nx}" cy="960" r="64" fill="rgba(30,41,59,0.9)" '
            f'stroke="{col}" stroke-width="8"/>'
        )
        s.text(f"t{idx}", nx, 978, lbl, 42, tcol, 900)
        s.set(f"n{idx}", {"scale": 0, "svgOrigin": f"{nx} 960"}, 0)
        s.set(f"t{idx}", {"opacity": 0}, 0)
        s.draw(bk, 520, at=0.35 + idx * 0.18, dur=0.7)
        s.to(f"n{idx}", {"scale": 1, "svgOrigin": f"{nx} 960"}, at=0.85 + idx * 0.15, dur=0.35, ease="back.out(2.2)")
        s.to(f"t{idx}", {"opacity": 1}, at=0.95 + idx * 0.15, dur=0.25)

    # Reveal: 72% branch lights up bright gold and wins while others fade
    t_win = max(1.8, d * 0.45)
    s.to("b1", {"stroke": HEX_YEL, "strokeWidth": 16}, at=t_win, dur=0.35)
    s.to("n1", {"stroke": HEX_YEL, "fill": "rgba(250,204,21,0.22)", "scale": 1.18, "svgOrigin": "540 960"}, at=t_win, dur=0.4, ease="back.out(2.4)")
    s.to("t1", {"fill": HEX_YEL}, at=t_win, dur=0.3)

    for lose in ("b0", "b2", "n0", "n2", "t0", "t2"):
        s.to(lose, {"opacity": 0.22}, at=t_win + 0.1, dur=0.45)

    s.icon("check", "win", 540, 1180, 140, YEL)
    s.enter("win", {"scale": 0.2, "svgOrigin": "540 1180"}, at=t_win + 0.25, dur=0.4, ease="back.out(3)")
    s.loop("n1", {"scale": 1.12, "svgOrigin": "540 960"}, 0.6, at=t_win + 0.55)
    return s.build()


def scene_6(p, d, a, sc):
    """29-34s REAL_WORLD_APPLICATION
    VO: From autocomplete to video feeds, every suggestion is math ranking odds in milliseconds.
    Direction: A fast-moving ranked feed of cards snapping into order as a `12 ms` timer ticks and locks in the top match.
    """
    s = Scene(p, d, a)
    # Millisecond timer at top
    s.icon("clock", "clk", 390, 520, 95, YEL)
    s.enter("clk", {"scale": 0.4, "svgOrigin": "390 520"}, at=0.05, dur=0.35)
    s.counter("ms", 590, 542, 12, at=0.2, dur=max(1.2, d * 0.48), suffix=" ms", size=72, color=YEL, start=0)

    # Three feed cards starting out of order and snapping into ranked positions
    cards = [
        ("cd0", 980, 680, "#1 TOP MATCH", HEX_GREEN, GREEN),
        ("cd1", 1160, 860, "#2 RUNNER UP", HEX_BLUE, BLUE),
        ("cd2", 800, 1040, "#3 LOW ODDS", HEX_ORANGE, WHITE),
    ]
    for idx, (ck, start_y, end_y, title, hex_col, rgb_col) in enumerate(cards):
        dy = end_y - start_y
        s.add(
            f'<g id="{s.id(ck)}">'
            f'<rect id="{s.id(ck + "r")}" x="190" y="{start_y}" width="700" height="140" rx="28" '
            f'fill="rgba(255,255,255,0.08)" stroke="{hex_col}" stroke-width="5"/>'
            f'<rect x="230" y="{start_y + 38}" width="64" height="64" rx="16" fill="{hex_col}" fill-opacity="0.28"/>'
            "</g>"
        )
        s.text(f"cl{idx}", 560, start_y + 84, title, 40, rgb_col, 800)
        s.enter(ck, {"opacity": 0, "x": -50 if idx % 2 == 0 else 50}, at=0.25 + idx * 0.12, dur=0.35)
        s.enter(f"cl{idx}", {"opacity": 0, "x": -50 if idx % 2 == 0 else 50}, at=0.25 + idx * 0.12, dur=0.35)
        t_snap = max(1.1, d * 0.35) + idx * 0.12
        s.to(ck, {"y": dy}, at=t_snap, dur=0.65, ease="back.out(1.6)")
        s.to(f"cl{idx}", {"y": dy}, at=t_snap, dur=0.65, ease="back.out(1.6)")

    # Lock in #1 match
    t_lock = max(2.0, d * 0.62)
    s.icon("check", "lk", 815, 750, 76, GREEN)
    s.enter("lk", {"scale": 0.2, "svgOrigin": "815 750"}, at=t_lock, dur=0.35, ease="back.out(3)")
    s.to("cd0r", {"fill": "rgba(52,211,153,0.18)", "strokeWidth": 9}, at=t_lock, dur=0.35)
    s.loop("cd0", {"scale": 1.03, "svgOrigin": "540 750"}, 0.6, at=t_lock + 0.4)
    return s.build()


def scene_7(p, d, a, sc):
    """34-38s STRONG_CLOSING
    VO: Algorithms never guess—they just bet on the best odds.
    Direction: Next-episode card.
    """
    s = Scene(p, d, a)
    # Clean ranked-bars + target emblem
    emblem = (
        f'<rect x="370" y="640" width="84" height="240" rx="18" fill="{HEX_BLUE}" fill-opacity="0.75"/>'
        f'<rect x="498" y="530" width="84" height="350" rx="18" fill="{HEX_GREEN}" {s.glow}/>'
        f'<rect x="626" y="720" width="84" height="160" rx="18" fill="{HEX_ORANGE}" fill-opacity="0.75"/>'
    )
    s.group("emblem", emblem)
    s.enter("emblem", {"scale": 0.5, "svgOrigin": "540 710"}, at=0.1, dur=0.5, ease="back.out(1.7)")
    s.loop("emblem", {"y": -14}, 0.9, at=0.6)

    s.text("tag", 540, 1020, "RANKED BY ODDS", 48, YEL, 900)
    s.enter("tag", {"y": 25}, at=0.3, dur=0.45)

    # Next-episode card
    s.add(
        f'<rect id="{s.id("card")}" x="190" y="1130" width="700" height="140" rx="28" '
        'fill="rgba(255,255,255,0.08)" stroke="rgba(255,255,255,0.35)" stroke-width="4"/>'
    )
    s.text("nxt", 540, 1215, "NEXT: NEURAL NETS", 40, WHITE, 800)
    s.enter("card", {"y": 35}, at=0.5, dur=0.45)
    s.enter("nxt", {"y": 35}, at=0.6, dur=0.45)
    return s.build()
