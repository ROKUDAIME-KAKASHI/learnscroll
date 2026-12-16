"""Bespoke animations for clip-custom-smxfzkpi8: Is Renting a PG Building in Bengaluru Worth It?

One function per scene, written from that scene's visual direction. Kit and rules: engine/visuals/kit.py
"""
from engine.visuals.kit import BLUE, GREEN, ORANGE, RED, WHITE, YEL, Scene, math  # noqa: F401

HEX_RED, HEX_ORANGE, HEX_GREEN, HEX_BLUE, HEX_YEL = "#ef4444", "#f97316", "#34d399", "#60a5fa", "#facc15"


def scene_1(p, d, a, sc):
    """0-4s HOOK
    VO: Can you actually profit leasing a Bengaluru PG building with ₹10 lakh upfront?
    Direction: A multi-story Bengaluru PG building rises into frame as a `₹10 lakh` deposit coin stack drops beside it.
    """
    s = Scene(p, d, a)
    # Ground baseline
    s.add(f'<line id="{s.id("gnd")}" x1="100" y1="1320" x2="980" y2="1320" stroke="rgba(255,255,255,0.45)" stroke-width="6" stroke-linecap="round"/>')
    s.enter("gnd", {"scaleX": 0, "transformOrigin": "50% 50%"}, at=0.0, dur=0.35)

    # Multi-story PG building on the left (x=160..540, y=560..1320)
    b_parts = [
        '<rect x="160" y="560" width="380" height="760" rx="18" fill="rgba(30,41,59,0.95)" stroke="rgba(255,255,255,0.85)" stroke-width="8"/>',
        '<rect x="200" y="520" width="300" height="40" rx="10" fill="rgba(148,163,184,0.6)"/>',
        '<rect x="295" y="1180" width="110" height="140" rx="10" fill="rgba(96,165,250,0.35)" stroke="#fff" stroke-width="4"/>',
    ]
    s.add(f'<g id="{s.id("bldg")}">' + "".join(b_parts) + "</g>")
    s.enter("bldg", {"scaleY": 0, "transformOrigin": "50% 100%"}, at=0.1, dur=0.75, ease="power3.out")

    # Building windows (4 floors x 3 cols) popping on
    for row in range(4):
        for col in range(3):
            wx = 205 + col * 105
            wy = 615 + row * 130
            wid = f"w{row}{col}"
            s.add(f'<rect id="{s.id(wid)}" x="{wx}" y="{wy}" width="72" height="78" rx="10" fill="{HEX_YEL}" opacity="0"/>')
            s.to(wid, {"opacity": 0.9}, at=0.75 + (3 - row) * 0.15 + col * 0.05, dur=0.25)

    # Deposit coin stack dropping on the right (cx=780)
    for i in range(7):
        cy = 1280 - i * 54
        cid = f"coin{i}"
        s.add(
            f'<g id="{s.id(cid)}">'
            f'<ellipse cx="780" cy="{cy}" rx="110" ry="28" fill="#ca8a04" stroke="#fef08a" stroke-width="4"/>'
            f'<ellipse cx="780" cy="{cy - 14}" rx="110" ry="26" fill="{HEX_YEL}" stroke="#fef9c3" stroke-width="3"/>'
            f'</g>'
        )
        s.enter(cid, {"y": -260}, at=0.45 + i * 0.14, dur=0.38, ease="bounce.out")

    s.counter("dep", 780, 810, 10, at=0.5, dur=1.2, prefix="₹", suffix=" lakh", size=64, color=YEL)
    s.text("lbl", 780, 725, "UPFRONT", 34, WHITE, 800)
    s.enter("lbl", {"y": 20}, at=0.4, dur=0.35)
    s.loop("dep", {"scale": 1.06, "svgOrigin": "780 810"}, cycle=0.7, at=1.8)
    return s.build()


def scene_2(p, d, a, sc):
    """4-9s RELATABLE_CONNECTION
    VO: Around tech hubs like Whitefield and Electronic City, workers constantly hunt for affordable beds.
    Direction: Commuter pins stream from glowing tech-park icons toward apartment blocks filling up with lit windows.
    """
    s = Scene(p, d, a)

    # Tech hubs on the left
    hubs = [("wf", 210, 680, "Whitefield"), ("ec", 210, 1120, "E-City")]
    for key, hx, hy, label in hubs:
        s.add(f'<circle id="{s.id(key + "g")}" cx="{hx}" cy="{hy}" r="115" fill="{s.rgba(BLUE, 0.2)}" {s.glow}/>')
        s.add(
            f'<g id="{s.id(key)}">'
            f'<rect x="{hx - 58}" y="{hy - 62}" width="50" height="124" rx="8" fill="{HEX_BLUE}" opacity="0.9"/>'
            f'<rect x="{hx + 4}" y="{hy - 90}" width="54" height="152" rx="8" fill="#38bdf8" opacity="0.95"/>'
            f'</g>'
        )
        s.text(key + "t", hx, hy + 130, label, 36, BLUE, 800)
        s.enter(key, {"scale": 0.3, "svgOrigin": f"{hx} {hy}"}, at=0.1, dur=0.45, ease="back.out(2)")
        s.enter(key + "t", {"y": 18}, at=0.25, dur=0.35)
        s.loop(key + "g", {"scale": 1.18, "opacity": 0.35, "svgOrigin": f"{hx} {hy}"}, cycle=0.9, at=0.5)

    # Apartment blocks on the right
    blocks = [("b1", 700, 520), ("b2", 700, 960)]
    for bk, bx, by in blocks:
        s.add(f'<rect id="{s.id(bk)}" x="{bx}" y="{by}" width="250" height="330" rx="18" fill="rgba(30,41,59,0.95)" stroke="rgba(255,255,255,0.8)" stroke-width="7"/>')
        s.enter(bk, {"x": 80}, at=0.2, dur=0.5)
        for r in range(3):
            for c in range(3):
                wx, wy = bx + 28 + c * 70, by + 35 + r * 92
                wid = f"{bk}w{r}{c}"
                s.add(f'<rect id="{s.id(wid)}" x="{wx}" y="{wy}" width="48" height="60" rx="8" fill="{HEX_GREEN}" opacity="0.12"/>')
                t_on = 0.8 + (r * 3 + c) * (d * 0.32 / 9)
                s.to(wid, {"opacity": 0.95}, at=t_on, dur=0.25)

    # Dashed commuter routes + streaming pins
    paths = [
        ("p1", 320, 680, 680, 680),
        ("p2", 320, 1120, 680, 1120),
        ("p3", 310, 740, 680, 1060),
    ]
    for k, x1, y1, x2, y2 in paths:
        s.add(f'<line id="{s.id(k)}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="rgba(255,255,255,0.22)" stroke-width="5" stroke-dasharray="14 12"/>')
        s.enter(k, {"opacity": 0}, at=0.35, dur=0.4)
        for j in range(3):
            pid = f"{k}m{j}"
            s.add(f'<circle id="{s.id(pid)}" cx="{x1}" cy="{y1}" r="14" fill="{HEX_YEL}" {s.glow}/>')
            s.from_to(
                pid,
                {"x": 0, "y": 0, "opacity": 0},
                {"x": x2 - x1, "y": y2 - y1, "opacity": 1, "repeat": max(1, int((d - 0.6) / 1.1)), "repeatDelay": 0.15},
                at=0.45 + j * 0.35,
                dur=0.95,
                ease="power1.inOut",
            )
    return s.build()


def scene_3(p, d, a, sc):
    """9-14s CURIOSITY_BUILD_UP
    VO: So after rent, food, and power bills, how much cash actually lands in your pocket?
    Direction: A revenue meter fills up while three valves labeled rent, food, and power drain into a smaller profit jar.
    """
    s = Scene(p, d, a)
    # Top revenue meter tank
    s.text("revt", 540, 470, "REVENUE", 36, BLUE, 800)
    s.add('<rect x="200" y="500" width="680" height="120" rx="24" fill="rgba(255,255,255,0.06)" stroke="#fff" stroke-width="7"/>')
    s.add(f'<rect id="{s.id("rev")}" x="214" y="514" width="652" height="92" rx="16" fill="{HEX_BLUE}"/>')
    s.enter("revt", {"y": 15}, at=0.1, dur=0.3)
    s.from_to("rev", {"scaleX": 0.05, "transformOrigin": "0% 50%"}, {"scaleX": 1, "transformOrigin": "0% 50%"}, at=0.2, dur=1.1, ease="power2.out")

    # Three pipes + spinning valves (Rent, Food, Power)
    valves = [("rent", 280, "Rent"), ("food", 540, "Food"), ("pow", 800, "Power")]
    for k, vx, lbl in valves:
        s.add(f'<rect x="{vx - 12}" y="620" width="24" height="310" fill="rgba(255,255,255,0.16)"/>')
        s.add(f'<rect id="{s.id(k + "dr")}" x="{vx - 8}" y="620" width="16" height="310" fill="{HEX_RED}" opacity="0"/>')
        s.add(
            f'<g id="{s.id(k + "v")}">'
            f'<circle cx="{vx}" cy="775" r="46" fill="rgba(15,23,42,0.95)" stroke="{HEX_ORANGE}" stroke-width="8"/>'
            f'<line x1="{vx - 30}" y1="775" x2="{vx + 30}" y2="775" stroke="#fff" stroke-width="7" stroke-linecap="round"/>'
            f'<line x1="{vx}" y1="745" x2="{vx}" y2="805" stroke="#fff" stroke-width="7" stroke-linecap="round"/>'
            f'</g>'
        )
        s.text(k + "l", vx, 865, lbl, 34, ORANGE, 800)
        s.enter(k + "v", {"scale": 0.2, "svgOrigin": f"{vx} 775"}, at=0.5, dur=0.4, ease="back.out(2)")
        s.to(k + "v", {"rotation": 180, "svgOrigin": f"{vx} 775"}, at=1.1, dur=0.9, ease="power2.inOut")
        s.to(k + "dr", {"opacity": 0.85}, at=1.2, dur=0.4)

    # Collector manifold feeding smaller profit jar
    s.add('<path d="M280 930 L540 1010 L800 930 M540 930 L540 1050" fill="none" stroke="rgba(255,255,255,0.3)" stroke-width="14" stroke-linecap="round"/>')
    s.add('<rect x="390" y="1050" width="300" height="320" rx="34" fill="rgba(255,255,255,0.06)" stroke="#fff" stroke-width="8"/>')
    s.add(f'<rect id="{s.id("jar")}" x="406" y="1280" width="268" height="74" rx="18" fill="{HEX_GREEN}" {s.glow}/>')
    s.from_to("jar", {"scaleY": 0.05, "transformOrigin": "50% 100%"}, {"scaleY": 1, "transformOrigin": "50% 100%"}, at=1.8, dur=1.2, ease="power2.out")
    s.text("prof", 540, 1175, "Profit ?", 52, YEL, 900)
    s.enter("prof", {"scale": 0.4, "svgOrigin": "540 1175"}, at=2.1, dur=0.45, ease="back.out(3)")
    s.loop("jar", {"opacity": 0.7}, cycle=0.6, at=3.0)
    return s.build()


def scene_4(p, d, a, sc):
    """14-23s CORE_EXPLANATION
    VO: Leasing a 30-bed building costs around ₹75,000 monthly, plus a 6-to-10-month deposit. Charge ₹7,000 per bed and gross revenue hits ₹2.1 lakh.
    Direction: Thirty bed icons snap into a building grid while a counter climbs from `₹75,000` lease cost to `₹2.1 lakh` gross revenue.
    """
    s = Scene(p, d, a)
    # Top metrics row
    s.text("lt", 250, 480, "Lease Cost", 32, ORANGE, 800)
    s.text("lv", 250, 545, "₹75,000", 52, ORANGE, 900)
    s.text("gt", 790, 480, "Gross Revenue", 32, GREEN, 800)
    s.counter("gv", 790, 545, 2.1, at=1.2, dur=max(2.5, d * 0.6), prefix="₹", suffix=" lakh", size=54, color=GREEN, decimals=1, start=0.75)
    s.enter("lt", {"y": 15}, at=0.1, dur=0.35).enter("lv", {"scale": 0.5, "svgOrigin": "250 545"}, at=0.2, dur=0.4)
    s.enter("gt", {"y": 15}, at=0.8, dur=0.35)

    # Building grid frame for 30 beds (6 cols x 5 rows)
    s.add(f'<rect id="{s.id("frm")}" x="130" y="610" width="820" height="670" rx="28" fill="rgba(30,41,59,0.75)" stroke="rgba(255,255,255,0.75)" stroke-width="7"/>')
    s.enter("frm", {"scale": 0.9, "svgOrigin": "540 945"}, at=0.1, dur=0.4)

    span = max(2.5, d * 0.65)
    for i in range(30):
        col = i % 6
        row = i // 6
        bx = 185 + col * 124
        by = 655 + row * 122
        bid = f"bed{i}"
        s.add(
            f'<g id="{s.id(bid)}">'
            f'<rect x="{bx}" y="{by + 24}" width="92" height="44" rx="8" fill="{HEX_BLUE}" opacity="0.9"/>'
            f'<rect x="{bx + 6}" y="{by + 8}" width="32" height="22" rx="6" fill="#fff"/>'
            f'<line x1="{bx}" y1="{by + 68}" x2="{bx}" y2="{by + 84}" stroke="#cbd5e1" stroke-width="6" stroke-linecap="round"/>'
            f'<line x1="{bx + 92}" y1="{by + 68}" x2="{bx + 92}" y2="{by + 84}" stroke="#cbd5e1" stroke-width="6" stroke-linecap="round"/>'
            f'</g>'
        )
        t_snap = 0.5 + (i / 30) * span
        s.enter(bid, {"scale": 0.1, "svgOrigin": f"{bx + 46} {by + 45}"}, at=t_snap, dur=0.28, ease="back.out(2.2)")

    # Bottom revenue bar climbing past lease cost
    s.add('<rect x="160" y="1335" width="760" height="44" rx="22" fill="rgba(255,255,255,0.12)"/>')
    s.add(f'<rect id="{s.id("bar")}" x="160" y="1335" width="760" height="44" rx="22" fill="{HEX_GREEN}"/>')
    s.from_to("bar", {"scaleX": 0.35, "fill": HEX_ORANGE, "transformOrigin": "0% 50%"}, {"scaleX": 1.0, "fill": HEX_GREEN, "transformOrigin": "0% 50%"},
              at=1.2, dur=max(2.5, d * 0.6), ease="power2.out")
    s.loop("gv", {"scale": 1.05, "svgOrigin": "790 545"}, cycle=0.75, at=d - 1.8)
    return s.build()


def scene_5(p, d, a, sc):
    """23-29s THE_BIG_REVEAL
    VO: But here's the twist: food, staff, commercial power, and security eat most of that, leaving 15 to 20% margin.
    Direction: Stacked expense bars for mess food, staff, commercial electricity, and 24x7 security slice down the gross bar to a `15–20%` net profit sliver.
    """
    s = Scene(p, d, a)
    # Gross revenue bar on the left (x=180..410, y=500..1360, height=860)
    s.add(f'<rect id="{s.id("gross")}" x="180" y="500" width="230" height="860" rx="22" fill="rgba(96,165,250,0.28)" stroke="#fff" stroke-width="6"/>')
    s.enter("gross", {"scaleY": 0, "transformOrigin": "50% 100%"}, at=0.1, dur=0.5)

    # Stacked expense slices dropping onto the gross bar from top (total 82% = ~705px)
    slices = [
        ("rent", 500, 305, "#f97316", "Lease"),
        ("food", 805, 190, "#ef4444", "Mess Food"),
        ("staf", 995, 110, "#e11d48", "Staff"),
        ("pow", 1105, 100, "#be123c", "Power & Security"),
    ]
    for idx, (k, sy, sh, col, lbl) in enumerate(slices):
        t0 = 0.65 + idx * 0.65
        s.add(f'<rect id="{s.id(k)}" x="188" y="{sy}" width="214" height="{sh - 4}" rx="12" fill="{col}"/>')
        s.enter(k, {"x": 260, "opacity": 0}, at=t0, dur=0.45, ease="power3.out")
        s.text(k + "t", 680, sy + sh / 2 + 12, lbl, 38, WHITE, 800)
        s.enter(k + "t", {"x": 40}, at=t0 + 0.1, dur=0.35)

    # Remaining 15-20% net profit sliver at the bottom (y=1205..1360, height=155 -> ~18%)
    s.add(f'<rect id="{s.id("net")}" x="188" y="1205" width="214" height="148" rx="14" fill="{HEX_GREEN}" {s.glow}/>')
    s.enter("net", {"scale": 0.85, "svgOrigin": "295 1279"}, at=3.2, dur=0.45, ease="back.out(2)")
    s.text("nett", 680, 1270, "15–20% Net", 56, GREEN, 900)
    s.enter("nett", {"scale": 0.5, "svgOrigin": "680 1270"}, at=3.3, dur=0.45, ease="back.out(2.5)")
    s.loop("net", {"opacity": 0.72}, cycle=0.55, at=3.8)
    return s.build()


def scene_6(p, d, a, sc):
    """29-34s REAL_WORLD_APPLICATION
    VO: You break even near 70% occupancy, so keeping lease rent under 40% of revenue is essential.
    Direction: An occupancy slider sweeps past a `70%` break-even line as the net cash gauge flips from red to green.
    """
    s = Scene(p, d, a)
    # Occupancy slider track (x=140..940, width=800, y=620)
    s.text("occl", 540, 500, "Occupancy", 38, WHITE, 800)
    s.add('<rect x="140" y="606" width="800" height="28" rx="14" fill="rgba(255,255,255,0.16)"/>')
    s.add(f'<rect id="{s.id("trk")}" x="140" y="606" width="800" height="28" rx="14" fill="{HEX_GREEN}"/>')
    # 70% break-even marker at x = 140 + 800 * 0.7 = 700
    s.add(f'<line id="{s.id("be")}" x1="700" y1="555" x2="700" y2="685" stroke="{HEX_YEL}" stroke-width="8" stroke-linecap="round"/>')
    s.text("bet", 700, 540, "70% Break-Even", 32, YEL, 900)
    s.add(f'<circle id="{s.id("knob")}" cx="460" cy="620" r="30" fill="#fff" stroke="{HEX_BLUE}" stroke-width="8"/>')
    s.counter("occp", 540, 745, 85, at=0.4, dur=max(1.8, d * 0.5), suffix="%", size=64, color=GREEN, start=40)

    s.enter("occl", {"y": 15}, at=0.1, dur=0.3).enter("be", {"scaleY": 0, "transformOrigin": "50% 50%"}, at=0.25, dur=0.35)
    s.enter("bet", {"y": 15}, at=0.3, dur=0.3)
    s.from_to("trk", {"scaleX": 0.4, "fill": HEX_RED, "transformOrigin": "0% 50%"}, {"scaleX": 0.85, "fill": HEX_GREEN, "transformOrigin": "0% 50%"},
              at=0.4, dur=max(1.8, d * 0.5), ease="power2.inOut")
    s.to("knob", {"x": 360}, at=0.4, dur=max(1.8, d * 0.5), ease="power2.inOut")

    # Semi-circular net cash gauge below (cx=540, cy=1170, r=210)
    cx, cy, r = 540, 1170, 210
    x0, y0 = cx - r, cy
    x1, y1 = cx + r, cy
    s.add(f'<path d="M{x0} {y0} A{r} {r} 0 0 1 {cx} {cy - r}" fill="none" stroke="{HEX_RED}" stroke-width="32" stroke-linecap="round" opacity="0.75"/>')
    s.add(f'<path d="M{cx} {cy - r} A{r} {r} 0 0 1 {x1} {y1}" fill="none" stroke="{HEX_GREEN}" stroke-width="32" stroke-linecap="round" opacity="0.85"/>')
    s.add(f'<line id="{s.id("ndl")}" x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy - 175}" stroke="#fff" stroke-width="12" stroke-linecap="round"/>')
    s.add(f'<circle cx="{cx}" cy="{cy}" r="22" fill="#fff"/>')
    s.from_to("ndl", {"rotation": -55, "svgOrigin": f"{cx} {cy}"}, {"rotation": 48, "svgOrigin": f"{cx} {cy}"},
              at=0.4, dur=max(1.8, d * 0.5), ease="power2.inOut")

    s.text("rentc", 540, 1300, "Rent < 40%", 46, GREEN, 900)
    s.enter("rentc", {"scale": 0.5, "svgOrigin": "540 1300"}, at=max(1.5, d * 0.52), dur=0.4, ease="back.out(2)")
    s.loop("rentc", {"scale": 1.06, "svgOrigin": "540 1300"}, cycle=0.7, at=d - 1.2)
    return s.build()


def scene_7(p, d, a, sc):
    """34-38s STRONG_CLOSING
    VO: Near tech parks at 85% occupancy, a Bengaluru PG pays—miss it, and rent wins.
    Direction: Next-episode card.
    """
    s = Scene(p, d, a)
    # Next-episode card centered at y=600..1220
    s.add(f'<rect id="{s.id("card")}" x="130" y="600" width="820" height="620" rx="36" fill="rgba(30,41,59,0.9)" stroke="rgba(255,255,255,0.28)" stroke-width="6"/>')
    s.enter("card", {"scale": 0.9, "y": 40, "svgOrigin": "540 910"}, at=0.05, dur=0.5, ease="power3.out")

    s.add(f'<rect id="{s.id("pill")}" x="360" y="675" width="360" height="60" rx="30" fill="{s.rgba(GREEN, 0.22)}" stroke="{HEX_GREEN}" stroke-width="4"/>')
    s.text("nextl", 540, 718, "NEXT EPISODE", 32, GREEN, 900)
    s.enter("pill", {"scale": 0.4, "svgOrigin": "540 705"}, at=0.25, dur=0.4, ease="back.out(2)")
    s.enter("nextl", {"opacity": 0}, at=0.3, dur=0.35)

    s.text("t1", 540, 860, "Owning vs. Leasing", 56, WHITE, 900)
    s.text("t2", 540, 935, "Which Pays More?", 48, YEL, 800)
    s.enter("t1", {"y": 24}, at=0.45, dur=0.4)
    s.enter("t2", {"y": 24}, at=0.6, dur=0.4)

    # Play button badge
    s.add(
        f'<g id="{s.id("play")}">'
        f'<circle cx="540" cy="1090" r="68" fill="{HEX_GREEN}" {s.glow}/>'
        f'<path d="M522 1058 L576 1090 L522 1122 Z" fill="#0f172a"/>'
        f'</g>'
    )
    s.enter("play", {"scale": 0.2, "svgOrigin": "540 1090"}, at=0.8, dur=0.45, ease="back.out(2.5)")
    s.loop("play", {"scale": 1.09, "svgOrigin": "540 1090"}, cycle=0.65, at=1.35)
    return s.build()
