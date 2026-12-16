"""Bespoke animations for clip-custom-smx8mc52k: Diversification of Funds for Future Wealth

One function per scene, written from that scene's visual direction. Kit and rules: engine/visuals/kit.py
"""
from engine.visuals.kit import BLUE, GREEN, ORANGE, RED, WHITE, YEL, Scene, math  # noqa: F401

HEX_GOLD = "#fbbf24"
HEX_RED = "#ef4444"
HEX_BLUE = "#38bdf8"
HEX_GREEN = "#34d399"
HEX_ORANGE = "#f97316"
HEX_SLATE = "#334155"


def scene_1(p, d, a, sc):
    """0-4s HOOK
    VO: Putting 100% of your money in one asset isn't bold—it's fragile.
    Direction: A single golden coin stack labeled `100%` balances on a thin glass pillar that cracks and tilts sharply downward.
    """
    s = Scene(p, d, a)
    # Base floor
    s.add('<line x1="220" y1="1330" x2="860" y2="1330" stroke="rgba(255,255,255,0.35)" stroke-width="8" stroke-linecap="round"/>')

    # Thin glass pillar
    s.add(
        f'<rect id="{s.id("pillar")}" x="518" y="880" width="44" height="450" rx="10" '
        f'fill="rgba(186,230,253,0.22)" stroke="#bae6fd" stroke-width="5"/>'
    )
    # Jagged crack path inside the glass pillar
    s.add(
        f'<path id="{s.id("crack")}" d="M540 890 L525 975 L556 1055 L524 1145 L552 1235 L536 1320" '
        f'fill="none" stroke="{HEX_RED}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" '
        f'stroke-dasharray="460" stroke-dashoffset="460"/>'
    )

    # Balancing plank + single golden coin stack
    coins = "".join(
        f'<ellipse cx="540" cy="{845 - i * 32}" rx="105" ry="22" fill="{HEX_GOLD}" stroke="#fef08a" stroke-width="4"/>'
        for i in range(5)
    )
    s.add(
        f'<g id="{s.id("stack")}">'
        f'<rect x="330" y="862" width="420" height="22" rx="11" fill="#e2e8f0"/>'
        f'{coins}'
        f'</g>'
    )
    s.text("pct", 540, 560, "100%", 96, YEL, 900)
    s.text("lbl", 540, 625, "ONE ASSET", 36, WHITE, 800)

    s.enter("pillar", {"scaleY": 0, "transformOrigin": "540px 1330px"}, at=0.05, dur=0.4)
    s.enter("stack", {"y": -60, "opacity": 0}, at=0.15, dur=0.45, ease="bounce.out")
    s.enter("pct", {"scale": 0.4, "svgOrigin": "540 560"}, at=0.1, dur=0.4, ease="back.out(2)")
    s.enter("lbl", {"opacity": 0}, at=0.2, dur=0.35)

    crack_t = max(0.9, d * 0.42)
    s.draw("crack", 460, at=crack_t, dur=0.35, ease="power2.in")
    s.to("pillar", {"stroke": HEX_RED, "fill": "rgba(239,68,68,0.22)"}, at=crack_t, dur=0.25)
    s.to("pct", {"fill": HEX_RED}, at=crack_t + 0.1, dur=0.25)

    tilt_t = crack_t + 0.25
    s.to("stack", {"rotation": 24, "y": 115, "x": 55, "svgOrigin": "540 880"}, at=tilt_t, dur=0.55, ease="power2.in")
    s.loop("stack", {"rotation": 28, "svgOrigin": "540 880"}, cycle=0.32, at=tilt_t + 0.55)
    return s.build()


def scene_2(p, d, a, sc):
    """4-9s RELATABLE_CONNECTION
    VO: When your paycheck, savings, and stocks all depend on one industry, one downturn hits hard.
    Direction: Three linked tiles—paycheck, savings, and stock—sit inside one sector box; when a storm cloud drops on the box, all three sink together.
    """
    s = Scene(p, d, a)
    # Sector box + 3 linked tiles grouped so they sink together
    tiles = [
        ("t1", 170, "PAYCHECK", HEX_BLUE),
        ("t2", 440, "SAVINGS", HEX_GREEN),
        ("t3", 710, "STOCKS", HEX_GOLD),
    ]
    tile_svg = (
        f'<rect id="{s.id("sector")}" x="125" y="700" width="830" height="440" rx="34" '
        f'fill="rgba(255,255,255,0.05)" stroke="{HEX_ORANGE}" stroke-width="6"/>'
        f'<line x1="370" y1="920" x2="440" y2="920" stroke="#fff" stroke-width="8" stroke-dasharray="10 8"/>'
        f'<line x1="640" y1="920" x2="710" y2="920" stroke="#fff" stroke-width="8" stroke-dasharray="10 8"/>'
    )
    for tk, tx, lbl, col in tiles:
        tile_svg += (
            f'<rect x="{tx}" y="810" width="200" height="220" rx="24" fill="rgba(15,23,42,0.88)" stroke="{col}" stroke-width="6"/>'
            f'<circle cx="{tx + 100}" cy="885" r="30" fill="{col}" opacity="0.25"/>'
        )
    s.group("cluster", tile_svg)
    s.text("sec-lbl", 540, 760, "ONE INDUSTRY", 34, ORANGE, 900)
    for tk, tx, lbl, col in tiles:
        s.text(tk + "l", tx + 100, 985, lbl, 30, WHITE, 800)

    # Storm cloud + lightning bolt above
    s.add(
        f'<g id="{s.id("cloud")}">'
        f'<path d="M390 585 Q360 585 360 550 Q360 515 395 512 Q415 465 470 465 Q520 465 545 495 '
        f'Q575 475 615 485 Q665 495 670 545 Q705 550 700 585 Z" fill="#475569" stroke="#cbd5e1" stroke-width="5"/>'
        f'<path id="{s.id("bolt")}" d="M550 585 L515 655 L555 655 L520 730" fill="none" stroke="{HEX_RED}" '
        f'stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>'
        f'</g>'
    )

    s.enter("cluster", {"scale": 0.85, "opacity": 0, "svgOrigin": "540 920"}, at=0.1, dur=0.5)
    s.enter("sec-lbl", {"opacity": 0}, at=0.25, dur=0.35)
    for idx, (tk, _, _, _) in enumerate(tiles):
        s.enter(tk + "l", {"opacity": 0, "y": 15}, at=0.25 + idx * 0.1, dur=0.35)

    storm_t = max(1.2, d * 0.42)
    s.enter("cloud", {"y": -120, "opacity": 0}, at=storm_t, dur=0.45, ease="power2.out")
    sink_t = storm_t + 0.35
    s.to("cluster", {"y": 145}, at=sink_t, dur=0.75, ease="power2.in")
    s.to("sec-lbl", {"y": 145, "fill": HEX_RED}, at=sink_t, dur=0.75, ease="power2.in")
    for tk, _, _, _ in tiles:
        s.to(tk + "l", {"y": 145}, at=sink_t, dur=0.75, ease="power2.in")
    s.to("sector", {"stroke": HEX_RED}, at=sink_t, dur=0.3)
    s.loop("cloud", {"y": 14}, cycle=0.45, at=sink_t + 0.3)
    s.loop("cluster", {"y": 162}, cycle=0.55, at=sink_t + 0.75)
    return s.build()


def scene_3(p, d, a, sc):
    """9-14s CURIOSITY_BUILD_UP
    VO: So how do you grow wealth for decades without betting everything on one winner?
    Direction: A single trophy pedestal splits into multiple empty slots arranged in a circle around a glowing question mark.
    """
    s = Scene(p, d, a)
    cx, cy = 540, 920

    # Initial single trophy pedestal in center
    s.add(
        f'<g id="{s.id("ped")}">'
        f'<rect x="465" y="950" width="150" height="120" rx="14" fill="{HEX_SLATE}" stroke="{HEX_GOLD}" stroke-width="5"/>'
        f'<text x="540" y="1022" text-anchor="middle" fill="{HEX_GOLD}" font-size="36" font-weight="900">1</text>'
        f'</g>'
    )
    s.icon("star", "trophy", cx, 870, 120, YEL)

    # 6 empty slots in a circle
    r = 280
    for i in range(6):
        ang = math.radians(-90 + i * 60)
        sx = cx + r * math.cos(ang)
        sy = cy + r * math.sin(ang)
        dx = cx - sx
        dy = cy - sy
        s.add(
            f'<g id="{s.id(f"slot{i}")}">'
            f'<circle cx="{sx:.1f}" cy="{sy:.1f}" r="64" fill="rgba(56,189,248,0.08)" '
            f'stroke="{HEX_BLUE}" stroke-width="5" stroke-dasharray="14 10"/>'
            f'</g>'
        )
        s.set(f"slot{i}", {"x": dx, "y": dy, "scale": 0.2, "opacity": 0, "svgOrigin": f"{sx:.1f} {sy:.1f}"}, 0)

    # Central glowing question mark
    s.add(
        f'<circle id="{s.id("qring")}" cx="{cx}" cy="{cy}" r="95" fill="rgba(251,191,36,0.16)" '
        f'stroke="{HEX_GOLD}" stroke-width="6" {s.glow}/>'
    )
    s.text("q", cx, cy + 36, "?", 116, YEL, 900)
    s.set("qring", {"scale": 0.2, "opacity": 0, "svgOrigin": f"{cx} {cy}"}, 0)
    s.set("q", {"scale": 0.2, "opacity": 0, "svgOrigin": f"{cx} {cy}"}, 0)

    s.enter("ped", {"y": 40, "opacity": 0}, at=0.1, dur=0.4)
    s.enter("trophy", {"scale": 0.3, "svgOrigin": f"{cx} 870"}, at=0.15, dur=0.45, ease="back.out(2)")

    split_t = max(1.1, d * 0.32)
    s.to("ped", {"scale": 0.2, "opacity": 0, "svgOrigin": f"{cx} 1000"}, at=split_t, dur=0.35)
    s.to("trophy", {"scale": 0.2, "opacity": 0, "svgOrigin": f"{cx} 870"}, at=split_t, dur=0.35)

    for i in range(6):
        s.to(f"slot{i}", {"x": 0, "y": 0, "scale": 1, "opacity": 1}, at=split_t + 0.15 + i * 0.06, dur=0.55, ease="back.out(1.7)")
        s.loop(f"slot{i}", {"scale": 1.08, "svgOrigin": f"{cx + r * math.cos(math.radians(-90 + i * 60)):.1f} {cy + r * math.sin(math.radians(-90 + i * 60)):.1f}"},
               cycle=0.85, at=split_t + 0.8 + i * 0.08)

    s.to("qring", {"scale": 1, "opacity": 1}, at=split_t + 0.4, dur=0.5, ease="back.out(2.2)")
    s.to("q", {"scale": 1, "opacity": 1}, at=split_t + 0.45, dur=0.5, ease="back.out(2.2)")
    s.loop("qring", {"scale": 1.08, "svgOrigin": f"{cx} {cy}"}, cycle=0.75, at=split_t + 1.0)
    return s.build()


def scene_4(p, d, a, sc):
    """14-23s CORE_EXPLANATION
    VO: Diversification spreads your funds across uncorrelated assets—like stocks, bonds, and cash. When one asset dips, another often holds steady or rises.
    Direction: A central fund reservoir pours into three separate buckets—stocks, bonds, and cash—while a dip in the stock curve is offset by rising bond and steady cash bars.
    """
    s = Scene(p, d, a)
    # Central fund reservoir at top
    s.add(
        f'<rect id="{s.id("res")}" x="390" y="470" width="300" height="110" rx="24" '
        f'fill="rgba(251,191,36,0.22)" stroke="{HEX_GOLD}" stroke-width="6" {s.glow}/>'
    )
    s.text("res-t", 540, 540, "YOUR FUNDS", 38, YEL, 900)

    # 3 pouring streams
    streams = [
        ("st-l", "M450 580 Q320 650 220 755", 260, HEX_BLUE),
        ("st-c", "M540 580 L540 755", 180, HEX_GREEN),
        ("st-r", "M630 580 Q760 650 860 755", 260, HEX_GOLD),
    ]
    for sk, path_d, plen, col in streams:
        s.add(
            f'<path id="{s.id(sk)}" d="{path_d}" fill="none" stroke="{col}" stroke-width="10" '
            f'stroke-linecap="round" stroke-dasharray="{plen}" stroke-dashoffset="{plen}"/>'
        )

    # 3 asset buckets + performance bars below
    buckets = [
        ("b1", 220, "STOCKS", HEX_BLUE, 180),
        ("b2", 540, "BONDS", HEX_GREEN, 160),
        ("b3", 860, "CASH", HEX_GOLD, 150),
    ]
    for bk, bx, lbl, col, bh in buckets:
        s.add(
            f'<g id="{s.id(bk)}">'
            f'<rect x="{bx - 105}" y="760" width="210" height="160" rx="20" fill="rgba(15,23,42,0.85)" stroke="{col}" stroke-width="6"/>'
            f'</g>'
        )
        s.text(bk + "l", bx, 855, lbl, 34, WHITE, 900)
        # Baseline & live performance bar below each bucket
        s.add(f'<line x1="{bx - 80}" y1="1310" x2="{bx + 80}" y2="1310" stroke="rgba(255,255,255,0.3)" stroke-width="5"/>')
        s.add(
            f'<rect id="{s.id(bk + "bar")}" x="{bx - 48}" y="{1310 - bh}" width="96" height="{bh}" rx="14" '
            f'fill="{col}" opacity="0.9"/>'
        )

    s.enter("res", {"y": -40, "opacity": 0}, at=0.1, dur=0.45)
    s.enter("res-t", {"opacity": 0}, at=0.2, dur=0.35)

    for idx, (sk, _, plen, _) in enumerate(streams):
        s.draw(sk, plen, at=0.45 + idx * 0.15, dur=0.65)

    for idx, (bk, bx, _, _, _) in enumerate(buckets):
        s.enter(bk, {"scale": 0.7, "opacity": 0, "svgOrigin": f"{bx} 840"}, at=0.75 + idx * 0.12, dur=0.45, ease="back.out(1.6)")
        s.enter(bk + "l", {"opacity": 0}, at=0.85 + idx * 0.12, dur=0.35)
        s.enter(bk + "bar", {"scaleY": 0, "transformOrigin": "50% 100%"}, at=1.1 + idx * 0.12, dur=0.55)

    # Uncorrelated motion: Stocks dip while Bonds rise and Cash holds steady
    shift_t = max(2.2, d * 0.52)
    s.to("b1bar", {"scaleY": 0.42, "fill": HEX_RED, "transformOrigin": "50% 100%"}, at=shift_t, dur=0.9, ease="power2.inOut")
    s.to("b2bar", {"scaleY": 1.38, "transformOrigin": "50% 100%"}, at=shift_t + 0.1, dur=0.9, ease="power2.out")
    s.to("b3bar", {"scaleY": 1.02, "transformOrigin": "50% 100%"}, at=shift_t + 0.15, dur=0.7)

    # Gentle recovery/pulse through end of scene
    s.loop("b2bar", {"scaleY": 1.45, "transformOrigin": "50% 100%"}, cycle=0.75, at=shift_t + 1.1)
    s.loop("b3bar", {"scaleY": 1.05, "transformOrigin": "50% 100%"}, cycle=0.9, at=shift_t + 1.1)
    return s.build()


def scene_5(p, d, a, sc):
    """23-29s THE_BIG_REVEAL
    VO: Here's the twist: spreading risk doesn't have to shrink returns. Smooth compounding beats wild swings.
    Direction: Two wealth curves race side by side: a jagged single-asset line drops `50%` and lags behind, while a smoother diversified curve compounds steadily ahead.
    """
    s = Scene(p, d, a)
    # Chart frame
    s.add(
        '<line x1="140" y1="540" x2="140" y2="1240" stroke="rgba(255,255,255,0.35)" stroke-width="6" stroke-linecap="round"/>'
        '<line x1="140" y1="1240" x2="940" y2="1240" stroke="rgba(255,255,255,0.35)" stroke-width="6" stroke-linecap="round"/>'
    )

    # Jagged single-asset path (climbs then drops 50% and lags)
    jag_d = "M150 1170 L290 930 L420 1160 L560 990 L700 1090 L910 980"
    # Smooth diversified compounding curve (climbs steadily ahead)
    smooth_d = "M150 1170 Q340 1090 520 930 T910 610"

    s.add(
        f'<path id="{s.id("jag")}" d="{jag_d}" fill="none" stroke="{HEX_RED}" stroke-width="11" '
        f'stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="1150" stroke-dashoffset="1150"/>'
    )
    s.add(
        f'<path id="{s.id("smooth")}" d="{smooth_d}" fill="none" stroke="{HEX_GREEN}" stroke-width="13" '
        f'stroke-linecap="round" stroke-dasharray="1050" stroke-dashoffset="1050" {s.glow}/>'
    )

    s.text("drop-lbl", 420, 1215, "-50%", 44, RED, 900)
    s.text("jag-lbl", 815, 1110, "SINGLE ASSET", 30, RED, 800)
    s.text("sm-lbl", 790, 565, "DIVERSIFIED", 34, GREEN, 900)
    s.add(f'<circle id="{s.id("dot")}" cx="910" cy="610" r="18" fill="{HEX_GREEN}" stroke="#fff" stroke-width="5" {s.glow}/>')

    s.set("drop-lbl", {"opacity": 0, "scale": 0.4, "svgOrigin": "420 1215"}, 0)
    s.set("jag-lbl", {"opacity": 0}, 0)
    s.set("sm-lbl", {"opacity": 0}, 0)
    s.set("dot", {"scale": 0, "opacity": 0, "svgOrigin": "910 610"}, 0)

    race_dur = max(2.2, d * 0.62)
    s.draw("jag", 1150, at=0.25, dur=race_dur, ease="power1.inOut")
    s.draw("smooth", 1050, at=0.25, dur=race_dur, ease="power1.inOut")

    s.to("drop-lbl", {"opacity": 1, "scale": 1}, at=0.25 + race_dur * 0.42, dur=0.35, ease="back.out(2)")
    s.to("jag-lbl", {"opacity": 1}, at=0.25 + race_dur * 0.85, dur=0.35)
    s.to("sm-lbl", {"opacity": 1}, at=0.25 + race_dur * 0.85, dur=0.35)
    s.to("dot", {"scale": 1, "opacity": 1}, at=0.25 + race_dur * 0.92, dur=0.4, ease="back.out(2.5)")
    s.loop("dot", {"scale": 1.35, "svgOrigin": "910 610"}, cycle=0.7, at=0.25 + race_dur)
    return s.build()


def scene_6(p, d, a, sc):
    """29-34s REAL_WORLD_APPLICATION
    VO: Index funds let you own 500 companies at once, rebalancing automatically as winners change.
    Direction: A single index basket expands into a glowing grid of `500` mini company nodes, with fading nodes smoothly swapped out by rising ones.
    """
    s = Scene(p, d, a)
    s.counter("cnt", 540, 535, 500, at=0.25, dur=max(1.4, d * 0.5), size=92, color=YEL, start=1)
    s.text("sub", 540, 595, "COMPANIES", 34, WHITE, 800)

    # Central index basket ring that expands
    s.add(
        f'<circle id="{s.id("basket")}" cx="540" cy="950" r="110" fill="rgba(56,189,248,0.14)" '
        f'stroke="{HEX_BLUE}" stroke-width="8"/>'
    )
    s.enter("basket", {"scale": 0.3, "svgOrigin": "540 950"}, at=0.05, dur=0.4, ease="back.out(2)")
    s.to("basket", {"scale": 2.9, "opacity": 0.12, "svgOrigin": "540 950"}, at=0.45, dur=0.7, ease="power2.out")

    # 5x5 grid of company nodes representing the 500-company index
    fade_indices = {3, 11, 19}
    cols_x = [260, 400, 540, 680, 820]
    rows_y = [710, 830, 950, 1070, 1190]
    idx = 0
    for r_i, ny in enumerate(rows_y):
        for c_i, nx in enumerate(cols_x):
            nk = f"n{idx}"
            col = HEX_GREEN if (idx % 3 == 0) else (HEX_GOLD if idx % 3 == 1 else HEX_BLUE)
            s.add(
                f'<circle id="{s.id(nk)}" cx="{nx}" cy="{ny}" r="30" fill="{col}" '
                f'stroke="rgba(255,255,255,0.75)" stroke-width="4"/>'
            )
            s.set(nk, {"x": 540 - nx, "y": 950 - ny, "scale": 0.2, "opacity": 0, "svgOrigin": f"{nx} {ny}"}, 0)
            s.to(nk, {"x": 0, "y": 0, "scale": 1, "opacity": 1}, at=0.45 + idx * 0.025, dur=0.45, ease="back.out(1.6)")

            if idx in fade_indices:
                # Fading laggard swapped out by a rising replacement node
                rk = f"rep{idx}"
                s.add(
                    f'<circle id="{s.id(rk)}" cx="{nx}" cy="{ny}" r="34" fill="{HEX_GREEN}" '
                    f'stroke="#fff" stroke-width="5" {s.glow}/>'
                )
                s.set(rk, {"scale": 0, "opacity": 0, "y": 45, "svgOrigin": f"{nx} {ny}"}, 0)
                swap_t = max(1.6, d * 0.52) + (idx % 3) * 0.15
                s.to(nk, {"scale": 0.2, "opacity": 0.15, "svgOrigin": f"{nx} {ny}"}, at=swap_t, dur=0.4)
                s.to(rk, {"scale": 1, "opacity": 1, "y": 0, "svgOrigin": f"{nx} {ny}"}, at=swap_t + 0.2, dur=0.45, ease="back.out(2)")
                s.loop(rk, {"scale": 1.15, "svgOrigin": f"{nx} {ny}"}, cycle=0.75, at=swap_t + 0.7)
            idx += 1

    s.enter("sub", {"opacity": 0}, at=0.2, dur=0.35)
    return s.build()


def scene_7(p, d, a, sc):
    """34-38s STRONG_CLOSING
    VO: Spread your funds today, and let time build your unbreakable future wealth.
    Direction: Next-episode card.
    """
    s = Scene(p, d, a)
    pillars = [
        ("p1", 240, 630, "STOCKS", HEX_BLUE),
        ("p2", 540, 550, "BONDS", HEX_GREEN),
        ("p3", 840, 630, "CASH", HEX_GOLD),
    ]
    for idx, (pk, px, py, lbl, col) in enumerate(pillars):
        s.add(f'<circle id="{s.id(pk)}" cx="{px}" cy="{py}" r="66" fill="{col}" stroke="#fff" stroke-width="5"/>')
        s.text(pk + "t", px, py + 10, lbl, 24, WHITE, 900)
        s.enter(pk, {"scale": 0.2, "svgOrigin": f"{px} {py}"}, at=0.08 + idx * 0.08, dur=0.4, ease="back.out(2)")
        s.enter(pk + "t", {"opacity": 0}, at=0.12 + idx * 0.08, dur=0.35)
        s.arrow(pk + "a", px, py + 76, 540, 860, color=YEL, width=7)
        s.enter(pk + "a", {"opacity": 0}, at=0.3 + idx * 0.08, dur=0.35)

    # Next-episode card
    s.add(
        f'<g id="{s.id("card")}" {s.glow}>'
        f'<rect x="160" y="880" width="760" height="320" rx="34" fill="rgba(15,23,42,0.92)" stroke="{HEX_GOLD}" stroke-width="6"/>'
        f'</g>'
    )
    s.text("next-tag", 540, 965, "NEXT EPISODE", 34, YEL, 800)
    s.text("next-t1", 540, 1055, "START 10 YEARS", 58, WHITE, 900)
    s.text("next-t2", 540, 1130, "EARLIER", 54, GREEN, 900)

    s.enter("card", {"scale": 0.82, "y": 40, "svgOrigin": "540 1040"}, at=0.45, dur=0.5, ease="back.out(1.6)")
    s.enter("next-tag", {"opacity": 0}, at=0.6, dur=0.3)
    s.enter("next-t1", {"opacity": 0}, at=0.7, dur=0.3)
    s.enter("next-t2", {"opacity": 0}, at=0.8, dur=0.3)
    s.loop("card", {"scale": 1.03, "svgOrigin": "540 1040"}, cycle=1.0, at=1.0)
    return s.build()
