"""Bespoke animations for clip-custom-smxfzatsa: Is Leasing a Bengaluru PG Worth It?

One function per scene, written from that scene's visual direction. Kit and rules: engine/visuals/kit.py
"""
from engine.visuals.kit import BLUE, GREEN, ORANGE, RED, WHITE, YEL, Scene, math  # noqa: F401

HEX_GREEN = "#34d399"
HEX_RED = "#ef4444"
HEX_ORANGE = "#f97316"
HEX_BLUE = "#60a5fa"
HEX_YEL = "#facc15"


def scene_1(p, d, a, sc):
    """0-4s HOOK
    VO: You don't need crores for Bengaluru real estate—just one leased building.
    Direction: A price tag reading `₹5 Cr` shatters as a sleek key slides into a multi-story Bengaluru PG building.
    """
    s = Scene(p, d, a)
    # Multi-story Bengaluru PG building on the right
    bx, by, bw, bh = 510, 520, 410, 790
    s.add(
        f'<g id="{s.id("bldg")}">'
        f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="22" fill="rgba(15,23,42,0.92)" stroke="rgba(255,255,255,0.85)" stroke-width="8"/>'
        f'<rect x="{bx + 125}" y="{by - 58}" width="160" height="58" rx="12" fill="rgba(255,255,255,0.12)" stroke="rgba(255,255,255,0.7)" stroke-width="5"/>'
        f'<rect x="{bx + 150}" y="{by + bh - 150}" width="110" height="150" rx="14" fill="rgba(255,255,255,0.16)" stroke="rgba(255,255,255,0.65)" stroke-width="5"/>'
        f'</g>'
    )
    s.text("pg", bx + 205, by - 16, "PG", 38, YEL, 900)

    # 3x4 grid of windows that light up when the key unlocks the building
    win_ids = []
    for row in range(4):
        for col in range(3):
            wx = bx + 44 + col * 116
            wy = by + 56 + row * 140
            wid = f"w{row}_{col}"
            win_ids.append(wid)
            s.add(f'<rect id="{s.id(wid)}" x="{wx}" y="{wy}" width="84" height="88" rx="12" style="fill:#1e293b" stroke="rgba(255,255,255,0.28)" stroke-width="4"/>')

    # Price tag "₹5 Cr" on the left
    s.add(
        f'<g id="{s.id("tag")}">'
        f'<path d="M130 690 L380 690 L440 770 L380 850 L130 850 Z" fill="rgba(239,68,68,0.22)" stroke="{HEX_RED}" stroke-width="8" stroke-linejoin="round"/>'
        f'<circle cx="170" cy="770" r="14" fill="{HEX_RED}"/>'
        f'</g>'
    )
    s.text("price", 285, 788, "₹5 Cr", 64, RED, 900)

    # Shatter shards (hidden initially)
    shards = [
        ("sh0", "M150 700 L240 710 L210 770 Z", -120, -130, -35),
        ("sh1", "M240 710 L360 695 L320 770 Z", 40, -150, 28),
        ("sh2", "M360 695 L435 770 L330 780 Z", 140, -80, 45),
        ("sh3", "M140 780 L230 775 L190 845 Z", -130, 120, -40),
        ("sh4", "M230 775 L330 780 L300 848 Z", 20, 150, 32),
        ("sh5", "M330 780 L435 770 L380 848 Z", 130, 110, 50),
    ]
    for sid, path_d, _, _, _ in shards:
        s.add(f'<path id="{s.id(sid)}" d="{path_d}" fill="{HEX_RED}" opacity="0"/>')

    # Sleek golden key sliding in toward the building door
    s.add(
        f'<g id="{s.id("key")}" {s.glow}>'
        f'<circle cx="195" cy="1235" r="46" fill="none" stroke="{HEX_YEL}" stroke-width="14"/>'
        f'<circle cx="195" cy="1235" r="16" fill="{HEX_YEL}"/>'
        f'<path d="M241 1235 L465 1235 L465 1272 M420 1235 L420 1264" fill="none" stroke="{HEX_YEL}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>'
        f'</g>'
    )

    s.enter("bldg", {"y": 60}, at=0.0, dur=0.45)
    s.enter("pg", {"scale": 0.4, "svgOrigin": f"{bx + 205} {by - 28}"}, at=0.15, dur=0.4)
    s.enter("tag", {"x": -80, "rotation": -8, "svgOrigin": "280 770"}, at=0.1, dur=0.4)
    s.enter("price", {"x": -80}, at=0.1, dur=0.4)

    # Tag trembles then shatters
    shatter_t = 1.35
    s.from_to("tag", {"x": -8}, {"x": 8, "repeat": 4, "yoyo": True}, at=shatter_t - 0.25, dur=0.05, ease="none")
    s.set("tag", {"opacity": 0}, shatter_t)
    s.set("price", {"opacity": 0}, shatter_t)
    for sid, _, dx, dy, rot in shards:
        s.from_to(sid, {"opacity": 0.95, "x": 0, "y": 0, "rotation": 0, "svgOrigin": "285 770"},
                  {"opacity": 0, "x": dx, "y": dy, "rotation": rot, "svgOrigin": "285 770"},
                  at=shatter_t, dur=0.55, ease="power2.out")

    # Key slides into lock and turns
    key_t = shatter_t + 0.15
    s.enter("key", {"x": -120}, at=key_t - 0.15, dur=0.35)
    s.to("key", {"x": 225}, at=key_t, dur=0.65, ease="power3.inOut")
    s.to("key", {"rotation": -25, "svgOrigin": "420 1235"}, at=key_t + 0.65, dur=0.25, ease="back.out(2)")

    # Windows light up bottom-to-top
    lit_start = key_t + 0.85
    for idx, wid in enumerate(reversed(win_ids)):
        s.to(wid, {"fill": HEX_YEL if idx % 3 != 1 else HEX_GREEN}, at=lit_start + idx * 0.06, dur=0.2)
    s.loop("key", {"y": -6}, cycle=0.7, at=lit_start + 0.4)
    return s.build()


def scene_2(p, d, a, sc):
    """4-9s RELATABLE_CONNECTION
    VO: Every month, thousands of tech workers and students hunt for beds near IT hubs.
    Direction: Commuter pins stream from tech parks and metro stations toward a glowing `2 km` radius around the building.
    """
    s = Scene(p, d, a)
    cx, cy, r_km = 540, 930, 270
    # 2 km glowing radius ring
    s.add(f'<circle id="{s.id("ring2")}" cx="{cx}" cy="{cy}" r="{r_km + 55}" fill="none" stroke="rgba(52,211,153,0.18)" stroke-width="6" stroke-dasharray="14 14"/>')
    s.add(f'<circle id="{s.id("ring")}" cx="{cx}" cy="{cy}" r="{r_km}" fill="rgba(52,211,153,0.08)" stroke="{HEX_GREEN}" stroke-width="8" {s.glow}/>')
    s.text("rad", cx, cy - r_km - 26, "2 km", 48, GREEN, 900)

    # Central PG building icon
    s.add(
        f'<g id="{s.id("pg")}">'
        f'<rect x="{cx - 72}" y="{cy - 92}" width="144" height="184" rx="16" fill="#0f172a" stroke="#fff" stroke-width="7"/>'
        f'<rect x="{cx - 44}" y="{cy - 62}" width="32" height="32" rx="6" fill="{HEX_YEL}"/>'
        f'<rect x="{cx + 12}" y="{cy - 62}" width="32" height="32" rx="6" fill="{HEX_YEL}"/>'
        f'<rect x="{cx - 44}" y="{cy - 12}" width="32" height="32" rx="6" fill="{HEX_YEL}"/>'
        f'<rect x="{cx + 12}" y="{cy - 12}" width="32" height="32" rx="6" fill="{HEX_YEL}"/>'
        f'<rect x="{cx - 24}" y="{cy + 42}" width="48" height="50" rx="8" fill="{HEX_GREEN}"/>'
        f'</g>'
    )

    # Top-left: IT Park hub
    s.add(
        f'<g id="{s.id("it")}">'
        f'<rect x="110" y="490" width="90" height="180" rx="12" fill="rgba(96,165,250,0.22)" stroke="{HEX_BLUE}" stroke-width="6"/>'
        f'<rect x="210" y="540" width="75" height="130" rx="10" fill="rgba(96,165,250,0.18)" stroke="{HEX_BLUE}" stroke-width="6"/>'
        f'</g>'
    )
    s.text("itlbl", 195, 468, "IT Park", 38, BLUE, 800)

    # Bottom-right: Metro hub
    s.add(
        f'<g id="{s.id("met")}">'
        f'<rect x="780" y="1210" width="170" height="120" rx="22" fill="rgba(250,204,21,0.16)" stroke="{HEX_YEL}" stroke-width="6"/>'
        f'<rect x="810" y="1235" width="46" height="40" rx="8" fill="{HEX_YEL}"/>'
        f'<rect x="874" y="1235" width="46" height="40" rx="8" fill="{HEX_YEL}"/>'
        f'<circle cx="825" cy="1302" r="10" fill="#fff"/><circle cx="905" cy="1302" r="10" fill="#fff"/>'
        f'</g>'
    )
    s.text("metlbl", 865, 1378, "Metro", 38, YEL, 800)

    s.enter("ring", {"scale": 0.4, "svgOrigin": f"{cx} {cy}"}, at=0.1, dur=0.5)
    s.enter("pg", {"scale": 0.5, "svgOrigin": f"{cx} {cy}"}, at=0.15, dur=0.45, ease="back.out(2)")
    s.enter("rad", {"y": 20}, at=0.35, dur=0.4)
    s.enter("it", {"x": -40}, at=0.2, dur=0.45).enter("itlbl", {"x": -40}, at=0.25, dur=0.4)
    s.enter("met", {"x": 40}, at=0.3, dur=0.45).enter("metlbl", {"x": 40}, at=0.35, dur=0.4)

    # Streaming commuter pins from IT Park and Metro toward the PG building
    n_pins = 10
    span = max(1.8, d - 1.2)
    for i in range(n_pins):
        from_it = (i % 2 == 0)
        sx = (200 + (i % 3) * 30) if from_it else (830 + (i % 3) * 28)
        sy = (610 + (i % 2) * 30) if from_it else (1240 - (i % 2) * 25)
        ang = (0.3 + i * 0.62)
        tx = cx + math.cos(ang) * (120 + (i % 3) * 38)
        ty = cy + math.sin(ang) * (120 + (i % 3) * 38)
        col = HEX_BLUE if from_it else HEX_YEL
        s.add(
            f'<g id="{s.id(f"pin{i}")}">'
            f'<path d="M{sx:.0f} {sy - 26:.0f} C{sx - 20:.0f} {sy - 26:.0f} {sx - 20:.0f} {sy + 4:.0f} {sx:.0f} {sy + 18:.0f} '
            f'C{sx + 20:.0f} {sy + 4:.0f} {sx + 20:.0f} {sy - 26:.0f} {sx:.0f} {sy - 26:.0f} Z" fill="{col}" stroke="#fff" stroke-width="3"/>'
            f'<circle cx="{sx:.0f}" cy="{sy - 10:.0f}" r="6" fill="#0f172a"/>'
            f'</g>'
        )
        t0 = 0.45 + (span * i / n_pins) * 0.72
        s.enter(f"pin{i}", {"scale": 0.2, "svgOrigin": f"{sx:.0f} {sy:.0f}"}, at=t0, dur=0.22)
        s.to(f"pin{i}", {"x": tx - sx, "y": ty - sy}, at=t0 + 0.12, dur=1.05, ease="power2.inOut")

    s.loop("ring", {"scale": 1.05, "svgOrigin": f"{cx} {cy}"}, cycle=0.9, at=0.8)
    return s.build()


def scene_3(p, d, a, sc):
    """9-14s CURIOSITY_BUILD_UP
    VO: So is leasing a whole building for a PG actually worthwhile today?
    Direction: A scale tilts between a thick lease contract and a stack of monthly rent receipts.
    """
    s = Scene(p, d, a)
    fx, fy = 540, 650
    # Fulcrum & stand
    s.add(
        f'<rect x="524" y="{fy}" width="32" height="580" rx="12" fill="rgba(255,255,255,0.28)"/>'
        f'<rect x="370" y="1210" width="340" height="36" rx="18" fill="rgba(255,255,255,0.4)"/>'
        f'<circle cx="{fx}" cy="{fy}" r="22" fill="{HEX_YEL}"/>'
    )

    # Beam group (pivots around fx, fy)
    s.add(f'<rect id="{s.id("beam")}" x="190" y="{fy - 10}" width="700" height="20" rx="10" fill="#fff"/>')

    # Left side: thick Lease contract
    lx = 235
    s.add(
        f'<g id="{s.id("left")}">'
        f'<line x1="{lx}" y1="{fy}" x2="{lx}" y2="910" stroke="rgba(255,255,255,0.5)" stroke-width="6"/>'
        f'<path d="M{lx - 110} 910 L{lx + 110} 910 L{lx + 85} 942 L{lx - 85} 942 Z" fill="rgba(255,255,255,0.65)"/>'
        f'<rect x="{lx - 78}" y="760" width="156" height="150" rx="12" fill="rgba(249,115,22,0.22)" stroke="{HEX_ORANGE}" stroke-width="7"/>'
        f'<line x1="{lx - 48}" y1="805" x2="{lx + 48}" y2="805" stroke="#fff" stroke-width="6" stroke-linecap="round"/>'
        f'<line x1="{lx - 48}" y1="838" x2="{lx + 48}" y2="838" stroke="#fff" stroke-width="6" stroke-linecap="round"/>'
        f'<line x1="{lx - 48}" y1="871" x2="{lx + 16}" y2="871" stroke="{HEX_ORANGE}" stroke-width="6" stroke-linecap="round"/>'
        f'</g>'
    )
    s.text("llbl", lx, 1005, "Lease", 42, ORANGE, 800)

    # Right side: stack of monthly rent receipts
    rx = 845
    s.add(
        f'<g id="{s.id("right")}">'
        f'<line x1="{rx}" y1="{fy}" x2="{rx}" y2="910" stroke="rgba(255,255,255,0.5)" stroke-width="6"/>'
        f'<path d="M{rx - 110} 910 L{rx + 110} 910 L{rx + 85} 942 L{rx - 85} 942 Z" fill="rgba(255,255,255,0.65)"/>'
        f'</g>'
    )
    for k in range(5):
        ry = 874 - k * 34
        s.add(
            f'<g id="{s.id(f"rec{k}")}">'
            f'<rect x="{rx - 78}" y="{ry}" width="156" height="28" rx="7" fill="{HEX_GREEN}" stroke="#064e3b" stroke-width="3"/>'
            f'<text x="{rx}" y="{ry + 21}" text-anchor="middle" font-size="20" font-weight="900" fill="#064e3b">₹</text>'
            f'</g>'
        )
        s.set(f"rec{k}", {"opacity": 0, "y": -40}, 0)

    s.text("rlbl", rx, 1005, "Rent Receipts", 40, GREEN, 800)
    s.text("q", fx, 535, "?", 96, YEL, 900)

    # Initial state: tilted left (heavy lease)
    s.set("beam", {"rotation": -14, "svgOrigin": f"{fx} {fy}"}, 0)
    s.set("left", {"y": 78}, 0).set("llbl", {"y": 78}, 0)
    s.set("right", {"y": -78}, 0).set("rlbl", {"y": -78}, 0)

    s.enter("q", {"scale": 0.2, "svgOrigin": f"{fx} 535"}, at=0.2, dur=0.45, ease="back.out(3)")

    # Receipts drop onto right pan and tip the scale to the right
    rec_span = max(1.4, d * 0.5)
    for k in range(5):
        tk = 0.65 + k * (rec_span / 5)
        s.to(f"rec{k}", {"opacity": 1, "y": -78 + (k * 0)}, at=tk, dur=0.28, ease="power2.out")

    tip_at = 0.65 + rec_span * 0.45
    tip_dur = max(1.1, d * 0.35)
    s.to("beam", {"rotation": 12, "svgOrigin": f"{fx} {fy}"}, at=tip_at, dur=tip_dur, ease="power2.inOut")
    s.to("left", {"y": -66}, at=tip_at, dur=tip_dur, ease="power2.inOut")
    s.to("llbl", {"y": -66}, at=tip_at, dur=tip_dur, ease="power2.inOut")
    s.to("right", {"y": 66}, at=tip_at, dur=tip_dur, ease="power2.inOut")
    s.to("rlbl", {"y": 66}, at=tip_at, dur=tip_dur, ease="power2.inOut")
    for k in range(5):
        s.to(f"rec{k}", {"y": 66}, at=max(tip_at, 0.65 + k * (rec_span / 5) + 0.28), dur=0.5, ease="power2.inOut")

    s.loop("q", {"scale": 1.12, "svgOrigin": f"{fx} 535"}, cycle=0.75, at=tip_at + 0.5)
    return s.build()


def scene_4(p, d, a, sc):
    """14-23s CORE_EXPLANATION
    VO: Leasing skips buying costs. Instead of one family paying flat rent, thirty beds generate steady cash flow, with short contracts that adjust to demand.
    Direction: One single-family rent bar splits into `30` glowing bed icons filling up to `85%` occupancy while an `11-month` calendar flips upward.
    """
    s = Scene(p, d, a)
    # Top: single-family rent bar
    s.add(f'<rect id="{s.id("fbar")}" x="190" y="470" width="700" height="72" rx="22" fill="rgba(148,163,184,0.35)" stroke="#fff" stroke-width="5"/>')
    s.text("flbl", 540, 520, "1 Family", 42, WHITE, 800)

    # Middle: 6x5 grid of 30 bed icons
    cols, rows = 6, 5
    gx0, gy0, dx, dy = 165, 625, 134, 96
    filled_target = 26  # 26 / 30 ≈ 85%
    for i in range(30):
        c, r = i % cols, i // cols
        bx = gx0 + c * dx
        by = gy0 + r * dy
        s.add(
            f'<g id="{s.id(f"bed{i}")}">'
            f'<rect x="{bx}" y="{by + 18}" width="92" height="34" rx="8" fill="rgba(255,255,255,0.14)" stroke="rgba(255,255,255,0.45)" stroke-width="4"/>'
            f'<rect x="{bx + 8}" y="{by + 6}" width="30" height="16" rx="5" fill="rgba(255,255,255,0.3)"/>'
            f'<rect id="{s.id(f"bf{i}")}" x="{bx + 4}" y="{by + 22}" width="84" height="26" rx="6" fill="{HEX_GREEN}" opacity="0"/>'
            f'</g>'
        )
        s.set(f"bed{i}", {"opacity": 0, "scale": 0.4, "svgOrigin": f"{bx + 46} {by + 26}"}, 0)

    s.counter("occ", 540, 1130, 85, at=1.2, dur=max(2.2, d * 0.42), suffix="%", size=72, color=GREEN)
    s.text("occlbl", 540, 1178, "Occupancy", 34, WHITE, 700)

    # Bottom: 11-month flipping calendar
    s.add(
        f'<g id="{s.id("cal")}">'
        f'<rect x="370" y="1235" width="340" height="185" rx="22" fill="rgba(15,23,42,0.92)" stroke="{HEX_YEL}" stroke-width="7"/>'
        f'<rect x="370" y="1235" width="340" height="48" rx="16" fill="{HEX_YEL}"/>'
        f'</g>'
    )
    s.text("caltop", 540, 1272, "Short Lease", 30, (15, 23, 42), 900)
    s.text("calnum", 540, 1372, "11-month", 54, WHITE, 900)

    s.enter("fbar", {"scaleX": 0.2, "svgOrigin": "540 506"}, at=0.1, dur=0.45)
    s.enter("flbl", {"y": 15}, at=0.2, dur=0.35)

    # Bar shrinks/splits into 30 beds
    split_t = 0.9
    s.to("fbar", {"opacity": 0.28, "scaleX": 0.45, "svgOrigin": "540 506"}, at=split_t, dur=0.5)
    for i in range(30):
        ti = split_t + 0.1 + i * 0.045
        s.to(f"bed{i}", {"opacity": 1, "scale": 1, "svgOrigin": f"{gx0 + (i % cols) * dx + 46} {gy0 + (i // cols) * dy + 26}"},
             at=ti, dur=0.25, ease="back.out(2)")
        if i < filled_target:
            s.to(f"bf{i}", {"opacity": 1}, at=ti + 0.45, dur=0.22)

    # Calendar enters and flips upward in second half
    cal_t = max(2.2, d * 0.52)
    s.enter("cal", {"y": 50}, at=cal_t, dur=0.45)
    s.enter("caltop", {"y": 50}, at=cal_t, dur=0.45)
    s.enter("calnum", {"y": 50}, at=cal_t, dur=0.45)
    s.loop("calnum", {"scaleY": 0.15, "svgOrigin": "540 1350"}, cycle=0.55, at=cal_t + 0.6)
    return s.build()


def scene_5(p, d, a, sc):
    """23-29s THE_BIG_REVEAL
    VO: But here's the twist. Operators only clear 10 to 12 percent if fixed lease rent stays low.
    Direction: A yield gauge climbs to `12%`, then a heavy fixed-rent block presses down, showing break-even at `65%` occupancy.
    """
    s = Scene(p, d, a)
    # Semicircular Yield Gauge
    cx, cy, r = 540, 800, 225
    x0, y0 = cx - r, cy
    x1, y1 = cx + r, cy
    arc_len = math.pi * r
    s.add(f'<path d="M{x0} {y0} A{r} {r} 0 0 1 {x1} {y1}" fill="none" stroke="rgba(255,255,255,0.14)" stroke-width="34" stroke-linecap="round"/>')
    s.add(f'<path id="{s.id("arc")}" d="M{x0} {y0} A{r} {r} 0 0 1 {x1} {y1}" fill="none" stroke="{HEX_GREEN}" stroke-width="34" '
          f'stroke-linecap="round" stroke-dasharray="{arc_len:.1f}" stroke-dashoffset="{arc_len:.1f}" {s.glow}/>')
    s.counter("yld", cx, cy - 28, 12, at=0.35, dur=max(1.2, d * 0.34), suffix="%", size=84, color=GREEN)
    s.text("yldlbl", cx, cy + 28, "Operator Yield", 36, WHITE, 700)

    # Heavy fixed-rent block pressing down onto a cushion/bar
    s.add(f'<rect id="{s.id("blk")}" x="290" y="885" width="500" height="125" rx="20" fill="rgba(239,68,68,0.28)" stroke="{HEX_RED}" stroke-width="8"/>')
    s.text("blklbl", 540, 962, "Fixed Rent", 46, RED, 900)
    s.set("blk", {"y": -140, "opacity": 0}, 0).set("blklbl", {"y": -140, "opacity": 0}, 0)

    # Break-even occupancy bar at 65%
    bx, by, bw = 190, 1210, 700
    s.add(f'<rect x="{bx}" y="{by}" width="{bw}" height="52" rx="26" fill="rgba(255,255,255,0.12)"/>')
    s.add(f'<rect id="{s.id("be")}" x="{bx}" y="{by}" width="{bw * 0.65:.0f}" height="52" rx="26" fill="{HEX_ORANGE}"/>')
    s.add(f'<line id="{s.id("mark")}" x1="{bx + bw * 0.65:.0f}" y1="{by - 22}" x2="{bx + bw * 0.65:.0f}" y2="{by + 74}" stroke="{HEX_YEL}" stroke-width="8" stroke-linecap="round"/>')
    s.text("belbl", 540, by + 118, "65% Break-Even", 44, YEL, 900)

    s.set("be", {"scaleX": 0, "transformOrigin": "0% 50%"}, 0)
    s.set("mark", {"opacity": 0}, 0)
    s.set("belbl", {"opacity": 0}, 0)

    # Gauge climbs to 12% (about 65% of semicircle for visual clarity)
    s.from_to("arc", {"attr": {"stroke-dashoffset": arc_len}}, {"attr": {"stroke-dashoffset": arc_len * 0.35}},
              at=0.35, dur=max(1.2, d * 0.34), ease="power2.out")

    # Heavy fixed-rent block drops and presses down
    drop_t = max(1.6, d * 0.42)
    s.to("blk", {"y": 40, "opacity": 1}, at=drop_t, dur=0.45, ease="bounce.out")
    s.to("blklbl", {"y": 40, "opacity": 1}, at=drop_t, dur=0.45, ease="bounce.out")

    # Break-even bar fills to 65%
    be_t = drop_t + 0.35
    s.to("be", {"scaleX": 1, "transformOrigin": "0% 50%"}, at=be_t, dur=0.8, ease="power2.out")
    s.to("mark", {"opacity": 1}, at=be_t + 0.5, dur=0.25)
    s.to("belbl", {"opacity": 1}, at=be_t + 0.55, dur=0.35)
    s.loop("mark", {"opacity": 0.45}, cycle=0.5, at=be_t + 0.9)
    return s.build()


def scene_6(p, d, a, sc):
    """29-34s REAL_WORLD_APPLICATION
    VO: In Bengaluru, check water supply, 70 square feet per bed, and explicit PG lease clauses.
    Direction: Three checklist stamps—a water tank, a `70 sq ft` room grid, and a signed PG clause—snap green.
    """
    s = Scene(p, d, a)
    cards = [
        ("c1", 500, "Water Supply"),
        ("c2", 815, "70 sq ft"),
        ("c3", 1130, "PG Clause"),
    ]
    for cid, cy, label in cards:
        s.add(f'<rect id="{s.id(cid)}" x="130" y="{cy}" width="820" height="230" rx="28" fill="rgba(15,23,42,0.9)" stroke="rgba(255,255,255,0.28)" stroke-width="5"/>')
        s.text(cid + "lbl", 510, cy + 130, label, 50, WHITE, 800)

    # 1. Water tank icon (left of card 1)
    s.add(
        f'<rect x="195" y="545" width="110" height="140" rx="18" fill="none" stroke="{HEX_BLUE}" stroke-width="7"/>'
        f'<rect id="{s.id("wat")}" x="204" y="575" width="92" height="101" rx="10" fill="{HEX_BLUE}"/>'
    )
    s.set("wat", {"scaleY": 0.15, "transformOrigin": "50% 100%"}, 0)

    # 2. 70 sq ft room grid (left of card 2)
    s.add(
        f'<g id="{s.id("grid")}">'
        f'<rect x="190" y="865" width="120" height="120" rx="12" fill="rgba(250,204,21,0.16)" stroke="{HEX_YEL}" stroke-width="6"/>'
        f'<line x1="250" y1="865" x2="250" y2="985" stroke="{HEX_YEL}" stroke-width="3" stroke-dasharray="8 6"/>'
        f'<line x1="190" y1="925" x2="310" y2="925" stroke="{HEX_YEL}" stroke-width="3" stroke-dasharray="8 6"/>'
        f'</g>'
    )

    # 3. Signed PG clause (left of card 3)
    s.add(
        f'<g id="{s.id("doc")}">'
        f'<rect x="195" y="1175" width="110" height="140" rx="14" fill="rgba(255,255,255,0.08)" stroke="#fff" stroke-width="6"/>'
        f'<line x1="218" y1="1212" x2="282" y2="1212" stroke="rgba(255,255,255,0.65)" stroke-width="6" stroke-linecap="round"/>'
        f'<line x1="218" y1="1244" x2="282" y2="1244" stroke="rgba(255,255,255,0.65)" stroke-width="6" stroke-linecap="round"/>'
        f'<path id="{s.id("sig")}" d="M216 1288 Q236 1264 252 1288 T288 1282" fill="none" stroke="{HEX_GREEN}" stroke-width="6" stroke-linecap="round" stroke-dasharray="110" stroke-dashoffset="110"/>'
        f'</g>'
    )

    # Green check stamps on the right of each card
    times = [0.45, d * 0.36, d * 0.66]
    for idx, (cid, cy, _) in enumerate(cards):
        st_id = f"st{idx}"
        sx, sy = 855, cy + 115
        s.add(
            f'<g id="{s.id(st_id)}" {s.glow}>'
            f'<circle cx="{sx}" cy="{sy}" r="46" fill="{HEX_GREEN}"/>'
            f'<path d="M{sx - 20} {sy + 2} L{sx - 5} {sy + 17} L{sx + 22} {sy - 14}" fill="none" stroke="#064e3b" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>'
            f'</g>'
        )
        t_card = idx * 0.2
        s.enter(cid, {"x": -40}, at=t_card, dur=0.35)
        s.enter(cid + "lbl", {"x": -20}, at=t_card + 0.08, dur=0.35)
        s.enter(st_id, {"scale": 2.1, "svgOrigin": f"{sx} {sy}"}, at=times[idx], dur=0.32, ease="back.out(2.5)")
        s.to(cid, {"stroke": HEX_GREEN}, at=times[idx], dur=0.25)

    s.to("wat", {"scaleY": 0.9, "transformOrigin": "50% 100%"}, at=0.3, dur=0.65, ease="power2.out")
    s.enter("grid", {"scale": 0.4, "svgOrigin": "250 925"}, at=times[1] - 0.3, dur=0.35)
    s.draw("sig", 110, at=times[2] - 0.35, dur=0.45)
    s.loop("st2", {"scale": 1.08, "svgOrigin": "855 1245"}, cycle=0.6, at=times[2] + 0.35)
    return s.build()


def scene_7(p, d, a, sc):
    """34-38s STRONG_CLOSING
    VO: Pick the right location, and one smart lease beats owning a flat.
    Direction: Next-episode card.
    """
    s = Scene(p, d, a)
    # Left: smaller owned flat
    s.add(
        f'<g id="{s.id("flat")}">'
        f'<rect x="170" y="760" width="220" height="220" rx="22" fill="rgba(148,163,184,0.16)" stroke="rgba(148,163,184,0.65)" stroke-width="7"/>'
        f'<rect x="215" y="810" width="54" height="54" rx="8" fill="rgba(148,163,184,0.35)"/>'
        f'<rect x="291" y="810" width="54" height="54" rx="8" fill="rgba(148,163,184,0.35)"/>'
        f'</g>'
    )
    s.text("flatlbl", 280, 1035, "Owned Flat", 36, (148, 163, 184), 800)

    # Right: glowing smart PG lease rising higher
    s.add(
        f'<g id="{s.id("smart")}" {s.glow}>'
        f'<rect x="590" y="540" width="290" height="440" rx="26" fill="rgba(52,211,153,0.18)" stroke="{HEX_GREEN}" stroke-width="8"/>'
        f'<rect x="640" y="595" width="75" height="75" rx="10" fill="{HEX_YEL}"/>'
        f'<rect x="755" y="595" width="75" height="75" rx="10" fill="{HEX_YEL}"/>'
        f'<rect x="640" y="705" width="75" height="75" rx="10" fill="{HEX_YEL}"/>'
        f'<rect x="755" y="705" width="75" height="75" rx="10" fill="{HEX_YEL}"/>'
        f'<rect x="695" y="850" width="80" height="130" rx="12" fill="{HEX_GREEN}"/>'
        f'</g>'
    )
    s.text("smartlbl", 735, 1035, "Smart Lease", 40, GREEN, 900)
    s.arrow("up", 930, 880, 930, 560, GREEN, 11)

    # Next-episode card at the bottom
    s.add(
        f'<g id="{s.id("next")}">'
        f'<rect x="160" y="1160" width="760" height="210" rx="30" fill="rgba(15,23,42,0.92)" stroke="{HEX_YEL}" stroke-width="6"/>'
        f'<circle cx="835" cy="1265" r="44" fill="{HEX_YEL}"/>'
        f'<path d="M822 1244 L858 1265 L822 1286 Z" fill="#0f172a"/>'
        f'</g>'
    )
    s.text("nxt1", 460, 1242, "Next Episode", 34, YEL, 800)
    s.text("nxt2", 460, 1308, "70 Sq Ft Rules", 46, WHITE, 900)

    s.enter("flat", {"y": 40}, at=0.1, dur=0.45)
    s.enter("flatlbl", {"y": 20}, at=0.2, dur=0.4)
    s.enter("smart", {"scaleY": 0.3, "transformOrigin": "50% 100%"}, at=0.3, dur=0.6, ease="back.out(1.6)")
    s.enter("smartlbl", {"y": 20}, at=0.45, dur=0.4)
    s.enter("up", {"y": 80}, at=0.6, dur=0.5, ease="power2.out")
    s.enter("next", {"y": 50}, at=0.9, dur=0.5)
    s.enter("nxt1", {"y": 30}, at=1.0, dur=0.4)
    s.enter("nxt2", {"y": 30}, at=1.1, dur=0.4)
    s.loop("up", {"y": -18}, cycle=0.7, at=1.2)
    return s.build()
