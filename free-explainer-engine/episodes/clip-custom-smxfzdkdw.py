"""Bespoke animations for clip-custom-smxfzdkdw: Petrol Tanker vs. Fortuner: Asset or Trap?

One function per scene, written from that scene's visual direction. Kit and rules: engine/visuals/kit.py
"""
from engine.visuals.kit import BLUE, GREEN, ORANGE, RED, WHITE, YEL, Scene, math  # noqa: F401

HEX_GREEN = "#34d399"
HEX_RED = "#ef4444"
HEX_AMBER = "#f59e0b"
HEX_BLUE = "#38bdf8"
HEX_SLATE = "#334155"
HEX_SUV = "#e2e8f0"


def _suv_svg(prefix: str, cx: float, cy: float, scale: float = 1.0, body: str = HEX_SUV,
             wheel_ids: tuple[str, str] | None = None) -> str:
    """Luxury SUV profile centered around (cx, cy), facing right."""
    w1 = f' id="{wheel_ids[0]}"' if wheel_ids else ""
    w2 = f' id="{wheel_ids[1]}"' if wheel_ids else ""
    return (
        f'<g transform="translate({cx:.1f},{cy:.1f}) scale({scale:.3f})">'
        # shadow
        '<ellipse cx="0" cy="64" rx="145" ry="12" fill="rgba(0,0,0,0.35)"/>'
        # main body
        f'<path d="M-142 36 L-142 -6 L-120 -18 L-82 -56 L52 -56 L98 -16 L142 -6 L146 36 Z" '
        f'fill="{body}" stroke="#0f172a" stroke-width="5" stroke-linejoin="round"/>'
        # roof rack
        '<path d="M-74 -62 L46 -62" stroke="#94a3b8" stroke-width="6" stroke-linecap="round"/>'
        # windows
        '<path d="M-76 -48 L-20 -48 L-20 -14 L-106 -14 Z" fill="#0f172a" opacity="0.88"/>'
        '<path d="M-10 -48 L46 -48 L82 -14 L-10 -14 Z" fill="#0f172a" opacity="0.88"/>'
        # headlight & taillight
        '<rect x="128" y="-2" width="16" height="14" rx="4" fill="#fef08a"/>'
        '<rect x="-144" y="-2" width="12" height="14" rx="3" fill="#ef4444"/>'
        # wheel arches
        '<circle cx="-86" cy="36" r="32" fill="#0f172a"/>'
        '<circle cx="88" cy="36" r="32" fill="#0f172a"/>'
        # front & rear wheels (outer g positions, inner g rotates around 0,0)
        f'<g transform="translate(-86,36)"><g{w1}>'
        '<circle r="24" fill="#1e293b" stroke="#cbd5e1" stroke-width="5"/>'
        '<circle r="9" fill="#94a3b8"/>'
        '<line x1="-18" y1="0" x2="18" y2="0" stroke="#94a3b8" stroke-width="3"/>'
        '<line x1="0" y1="-18" x2="0" y2="18" stroke="#94a3b8" stroke-width="3"/>'
        '</g></g>'
        f'<g transform="translate(88,36)"><g{w2}>'
        '<circle r="24" fill="#1e293b" stroke="#cbd5e1" stroke-width="5"/>'
        '<circle r="9" fill="#94a3b8"/>'
        '<line x1="-18" y1="0" x2="18" y2="0" stroke="#94a3b8" stroke-width="3"/>'
        '<line x1="0" y1="-18" x2="0" y2="18" stroke="#94a3b8" stroke-width="3"/>'
        '</g></g>'
        '</g>'
    )


def _tanker_svg(prefix: str, cx: float, cy: float, scale: float = 1.0,
                tank_fill: str = HEX_AMBER, fuel_fill_id: str | None = None,
                wheel_ids: tuple[str, str, str] | None = None) -> str:
    """Commercial petrol tanker truck centered around (cx, cy), facing right."""
    w1 = f' id="{wheel_ids[0]}"' if wheel_ids else ""
    w2 = f' id="{wheel_ids[1]}"' if wheel_ids else ""
    w3 = f' id="{wheel_ids[2]}"' if wheel_ids else ""
    clip_attr = f' clip-path="url(#{prefix}-tank-clip)"' if fuel_fill_id else ""
    tank_inner = (
        f'<rect x="-152" y="-66" width="212" height="86" rx="43" fill="rgba(255,255,255,0.12)" '
        f'stroke="#e2e8f0" stroke-width="5"/>'
        f'<g{clip_attr}>'
        f'<rect id="{fuel_fill_id}" x="-152" y="-66" width="212" height="86" fill="{tank_fill}"/>'
        '</g>'
    ) if fuel_fill_id else (
        f'<rect x="-152" y="-66" width="212" height="86" rx="43" fill="{tank_fill}" '
        f'stroke="#e2e8f0" stroke-width="5"/>'
    )
    return (
        f'<g transform="translate({cx:.1f},{cy:.1f}) scale({scale:.3f})">'
        '<ellipse cx="0" cy="64" rx="165" ry="12" fill="rgba(0,0,0,0.35)"/>'
        # chassis bar
        '<rect x="-152" y="18" width="296" height="18" rx="6" fill="#475569"/>'
        # cylindrical tank
        f'{tank_inner}'
        # tank straps & top hatch
        '<rect x="-95" y="-66" width="10" height="86" fill="rgba(15,23,42,0.35)"/>'
        '<rect x="-10" y="-66" width="10" height="86" fill="rgba(15,23,42,0.35)"/>'
        '<rect x="-65" y="-76" width="38" height="12" rx="4" fill="#cbd5e1"/>'
        # hazard diamond
        '<polygon points="-46,-36 -30,-20 -46,-4 -62,-20" fill="#ef4444" stroke="#fff" stroke-width="2.5"/>'
        # cab
        '<path d="M68 20 L68 -48 L112 -48 L146 -12 L152 20 Z" fill="#334155" stroke="#e2e8f0" stroke-width="5" stroke-linejoin="round"/>'
        '<path d="M80 -38 L108 -38 L134 -12 L80 -12 Z" fill="#38bdf8" opacity="0.85"/>'
        '<rect x="142" y="2" width="12" height="12" rx="3" fill="#fef08a"/>'
        # wheels (outer g positions, inner g rotates around 0,0)
        f'<g transform="translate(-112,38)"><g{w1}><circle r="24" fill="#1e293b" stroke="#cbd5e1" stroke-width="5"/><circle r="8" fill="#94a3b8"/><line x1="-16" y1="0" x2="16" y2="0" stroke="#94a3b8" stroke-width="3"/></g></g>'
        f'<g transform="translate(-52,38)"><g{w2}><circle r="24" fill="#1e293b" stroke="#cbd5e1" stroke-width="5"/><circle r="8" fill="#94a3b8"/><line x1="-16" y1="0" x2="16" y2="0" stroke="#94a3b8" stroke-width="3"/></g></g>'
        f'<g transform="translate(110,38)"><g{w3}><circle r="24" fill="#1e293b" stroke="#cbd5e1" stroke-width="5"/><circle r="8" fill="#94a3b8"/><line x1="-16" y1="0" x2="16" y2="0" stroke="#94a3b8" stroke-width="3"/></g></g>'
        '</g>'
    )


def scene_1(p, d, a, sc):
    """0-4s HOOK
    VO: Don't buy a ₹45 lakh Fortuner before pricing a petrol tanker.
    Direction: A luxury SUV and a cylindrical petrol tanker truck slide onto opposite sides of a balance scale, both settling at `₹45L`.
    """
    s = Scene(p, d, a)
    # Balance scale pedestal & fulcrum
    s.add(
        f'<g id="{s.id("stand")}">'
        '<rect x="430" y="1350" width="220" height="28" rx="14" fill="#475569"/>'
        '<rect x="524" y="1110" width="32" height="245" rx="12" fill="#64748b"/>'
        '<polygon points="540,1085 505,1135 575,1135" fill="#94a3b8"/>'
        '</g>'
    )
    # Pivoting balance beam + pans
    s.add(
        f'<g id="{s.id("beam")}">'
        '<rect x="170" y="1096" width="740" height="20" rx="10" fill="#e2e8f0"/>'
        '<circle cx="540" cy="1106" r="18" fill="#f59e0b" stroke="#0f172a" stroke-width="5"/>'
        '<rect x="155" y="1040" width="230" height="16" rx="8" fill="#94a3b8"/>'
        '<rect x="264" y="1056" width="12" height="44" fill="#94a3b8"/>'
        '<rect x="695" y="1040" width="230" height="16" rx="8" fill="#94a3b8"/>'
        '<rect x="804" y="1056" width="12" height="44" fill="#94a3b8"/>'
        '</g>'
    )
    # SUV on left, Tanker on right
    s.add(f'<g id="{s.id("suv")}">{_suv_svg(p, 270, 965, 0.92)}</g>')
    s.add(f'<g id="{s.id("tanker")}">{_tanker_svg(p, 810, 965, 0.88)}</g>')

    # Price tags & equals badge
    s.text("p_suv", 270, 790, "₹45L", 72, WHITE, 900)
    s.text("p_tank", 810, 790, "₹45L", 72, YEL, 900)
    s.text("eq", 540, 790, "=", 84, GREEN, 900)
    s.text("lbl_suv", 270, 860, "FORTUNER", 32, (148, 163, 184), 700)
    s.text("lbl_tank", 810, 860, "TANKER", 32, (251, 191, 36), 700)

    s.set("p_suv", {"opacity": 0}, 0).set("p_tank", {"opacity": 0}, 0).set("eq", {"opacity": 0}, 0)
    s.set("lbl_suv", {"opacity": 0}, 0).set("lbl_tank", {"opacity": 0}, 0)

    s.enter("stand", {"y": 70}, at=0.0, dur=0.4)
    s.enter("beam", {"scaleX": 0.4, "svgOrigin": "540 1106"}, at=0.1, dur=0.45)

    # SUV lands on left -> beam tips left
    s.enter("suv", {"x": -340, "y": -60}, at=0.25, dur=0.55, ease="power3.out")
    s.to("beam", {"rotation": -8, "svgOrigin": "540 1106"}, at=0.45, dur=0.45, ease="power2.out")
    s.to("suv", {"y": 24}, at=0.45, dur=0.45, ease="power2.out")
    s.enter("p_suv", {"y": 30}, at=0.55, dur=0.35)
    s.enter("lbl_suv", {"y": 20}, at=0.6, dur=0.35)

    # Tanker lands on right -> scale balances out
    t_tank = max(1.1, d * 0.42)
    s.enter("tanker", {"x": 340, "y": -60}, at=t_tank, dur=0.55, ease="power3.out")
    s.to("beam", {"rotation": 0, "svgOrigin": "540 1106"}, at=t_tank + 0.2, dur=0.7, ease="elastic.out(1, 0.55)")
    s.to("suv", {"y": 0}, at=t_tank + 0.2, dur=0.7, ease="elastic.out(1, 0.55)")
    s.enter("p_tank", {"y": 30}, at=t_tank + 0.3, dur=0.35)
    s.enter("lbl_tank", {"y": 20}, at=t_tank + 0.35, dur=0.35)
    s.enter("eq", {"scale": 0.2, "svgOrigin": "540 770"}, at=t_tank + 0.45, dur=0.4, ease="back.out(2.5)")

    # Subtle live balance micro-sway until end
    s.loop("beam", {"rotation": 1.2, "svgOrigin": "540 1106"}, cycle=0.8, at=t_tank + 0.95)
    return s.build()


def scene_2(p, d, a, sc):
    """4-9s RELATABLE_CONNECTION
    VO: You picture yourself cruising in a luxury SUV, while your savings quietly vanish.
    Direction: The SUV drives forward along a highway while coins steadily drop out of its exhaust pipe and shrink into the road.
    """
    s = Scene(p, d, a)
    # Savings meter at top
    s.text("sav_lbl", 540, 520, "SAVINGS", 34, (148, 163, 184), 800)
    s.add(
        '<rect x="240" y="555" width="600" height="36" rx="18" fill="rgba(255,255,255,0.12)"/>'
        f'<rect id="{s.id("sav_bar")}" x="240" y="555" width="600" height="36" rx="18" fill="{HEX_GREEN}"/>'
    )
    s.set("sav_bar", {"scaleX": 1.0, "transformOrigin": "0% 50%"}, 0)
    s.to("sav_bar", {"scaleX": 0.25, "fill": HEX_RED, "transformOrigin": "0% 50%"}, at=0.4, dur=max(1.5, d - 0.6), ease="power1.inOut")

    # Highway road
    s.add('<rect x="0" y="1060" width="1080" height="190" fill="#1e293b"/>')
    s.add('<line x1="0" y1="1064" x2="1080" y2="1064" stroke="#64748b" stroke-width="6"/>')
    # Scrolling lane dashes
    dashes = "".join(f'<rect x="{x}" y="1145" width="110" height="14" rx="7" fill="#e2e8f0" opacity="0.6"/>' for x in range(-100, 1300, 220))
    s.add(f'<g id="{s.id("lanes")}">{dashes}</g>')
    s.from_to("lanes", {"x": 0}, {"x": -440}, at=0.0, dur=d, ease="none")

    # Cruising SUV
    s.add(f'<g id="{s.id("suv")}">{_suv_svg(p, 620, 960, 1.35, wheel_ids=(s.id("w1"), s.id("w2")))}</g>')
    s.enter("suv", {"x": -240}, at=0.0, dur=0.7, ease="power2.out")
    s.loop("suv", {"y": -8}, cycle=0.4, at=0.5)
    s.to("w1", {"rotation": 1080, "svgOrigin": "0 0"}, at=0.0, dur=d, ease="none")
    s.to("w2", {"rotation": 1080, "svgOrigin": "0 0"}, at=0.0, dur=d, ease="none")

    # Coins dropping from exhaust pipe (approx x=420, y=1010) and shrinking into the road
    n_coins = 6
    step = max(0.45, (d - 0.9) / n_coins)
    for i in range(n_coins):
        cid = f"coin{i}"
        s.add(
            f'<g id="{s.id(cid)}" opacity="0">'
            '<circle cx="420" cy="1015" r="24" fill="#fbbf24" stroke="#b45309" stroke-width="5"/>'
            '<text x="420" y="1024" text-anchor="middle" fill="#78350f" font-size="26" font-weight="900">₹</text>'
            '</g>'
        )
        t0 = 0.4 + i * step
        s.from_to(
            cid,
            {"x": 0, "y": 0, "scale": 1.0, "opacity": 1, "svgOrigin": "420 1015"},
            {"x": -260, "y": 145, "scale": 0.15, "opacity": 0, "svgOrigin": "420 1015"},
            at=t0,
            dur=min(1.1, step * 1.4),
            ease="power2.in",
        )
    return s.build()


def scene_3(p, d, a, sc):
    """9-14s CURIOSITY_BUILD_UP
    VO: But if a tanker hauls fuel for profit, is it always the smarter buy?
    Direction: A glowing question mark rises between the SUV and the petrol tanker as the tanker's tank fills with amber fuel.
    """
    s = Scene(p, d, a)
    s.define(
        f'<clipPath id="{p}-tank-clip">'
        '<rect x="-152" y="-66" width="212" height="86" rx="43"/>'
        '</clipPath>'
    )
    # SUV on left
    s.add(f'<g id="{s.id("suv")}" opacity="0.85">{_suv_svg(p, 250, 960, 0.95)}</g>')
    s.enter("suv", {"x": -180}, at=0.1, dur=0.6)

    # Tanker on right with filling amber fuel
    s.add(f'<g id="{s.id("tanker")}">{_tanker_svg(p, 790, 960, 1.0, tank_fill=HEX_AMBER, fuel_fill_id=s.id("fuel"))}</g>')
    s.set("fuel", {"scaleY": 0.08, "transformOrigin": "50% 100%"}, 0)
    s.enter("tanker", {"x": 200}, at=0.15, dur=0.6)
    s.to("fuel", {"scaleY": 0.92, "transformOrigin": "50% 100%"}, at=0.5, dur=max(1.2, d * 0.62), ease="power2.inOut")

    # Glowing question mark rising between them
    s.add(
        f'<g id="{s.id("q_halo")}" {s.glow}>'
        '<circle cx="540" cy="690" r="115" fill="rgba(250, 204, 21, 0.14)" stroke="rgba(250, 204, 21, 0.45)" stroke-width="6"/>'
        '</g>'
    )
    s.text("qmark", 540, 745, "?", 190, YEL, 900)
    s.enter("q_halo", {"y": 140, "scale": 0.4, "svgOrigin": "540 690"}, at=0.35, dur=0.75, ease="back.out(2)")
    s.enter("qmark", {"y": 140, "scale": 0.4, "svgOrigin": "540 690"}, at=0.35, dur=0.75, ease="back.out(2)")
    s.loop("q_halo", {"scale": 1.12, "svgOrigin": "540 690"}, cycle=0.7, at=1.15)
    s.loop("qmark", {"y": -14}, cycle=0.7, at=1.15)
    return s.build()


def scene_4(p, d, a, sc):
    """14-23s CORE_EXPLANATION
    VO: A personal SUV is a depreciating liability—fuel, insurance, and wear drain cash every month. A commercial tanker is a business asset that earns per-kilometer freight.
    Direction: Split screen: on the left, the SUV's value gauge drops downward (`-15%/yr`); on the right, the tanker moves along a route line as green freight-income bars stack up.
    """
    s = Scene(p, d, a)
    # Center split line
    s.add('<line x1="540" y1="450" x2="540" y2="1400" stroke="rgba(255,255,255,0.22)" stroke-width="4" stroke-dasharray="14 12"/>')

    # LEFT: SUV Liability
    s.text("l_lbl", 270, 500, "LIABILITY", 40, RED, 900)
    s.add(f'<g id="{s.id("l_suv")}">{_suv_svg(p, 270, 645, 0.85)}</g>')
    s.enter("l_lbl", {"y": -30}, at=0.1, dur=0.4)
    s.enter("l_suv", {"x": -120}, at=0.15, dur=0.5)

    # Value gauge bar dropping
    s.add(
        '<rect x="130" y="790" width="76" height="360" rx="20" fill="rgba(255,255,255,0.1)"/>'
        f'<rect id="{s.id("val_bar")}" x="130" y="790" width="76" height="360" rx="20" fill="{HEX_RED}"/>'
    )
    s.set("val_bar", {"scaleY": 0.95, "transformOrigin": "50% 100%"}, 0)
    s.to("val_bar", {"scaleY": 0.32, "transformOrigin": "50% 100%"}, at=0.5, dur=max(1.8, d * 0.4), ease="power2.inOut")
    s.arrow("down_arr", 250, 810, 250, 1080, color=RED, width=10)
    s.enter("down_arr", {"y": -40}, at=0.5, dur=0.5)
    s.counter("dep", 365, 960, -15, at=0.6, dur=max(1.5, d * 0.35), suffix="%/yr", size=54, color=RED, start=0)

    # Drain pills
    for idx, label in enumerate(("FUEL", "INSURANCE", "WEAR")):
        py = 1205 + idx * 62
        s.add(
            f'<g id="{s.id(f"drain{idx}")}">'
            f'<rect x="135" y="{py}" width="270" height="46" rx="23" fill="rgba(239,68,68,0.18)" stroke="{HEX_RED}" stroke-width="3"/>'
            f'<text x="270" y="{py + 31}" text-anchor="middle" fill="#fca5a5" font-size="24" font-weight="800">{label}</text>'
            '</g>'
        )
        s.enter(f"drain{idx}", {"x": -40}, at=0.8 + idx * (d * 0.1), dur=0.35)

    # RIGHT: Tanker Asset
    t_r = max(2.2, d * 0.42)
    s.text("r_lbl", 810, 500, "ASSET", 40, GREEN, 900)
    s.enter("r_lbl", {"y": -30}, at=t_r, dur=0.4)

    # Route line + pins
    s.add(
        '<line x1="600" y1="740" x2="1010" y2="740" stroke="#475569" stroke-width="8" stroke-linecap="round"/>'
        '<circle cx="600" cy="740" r="14" fill="#34d399"/>'
        '<circle cx="1010" cy="740" r="14" fill="#fbbf24"/>'
        f'<line id="{s.id("route_prog")}" x1="600" y1="740" x2="1010" y2="740" stroke="{HEX_GREEN}" stroke-width="8" '
        'stroke-linecap="round" stroke-dasharray="410" stroke-dashoffset="410"/>'
    )
    s.add(f'<g id="{s.id("r_tank")}">{_tanker_svg(p, 650, 670, 0.68)}</g>')
    s.enter("r_tank", {"x": -40}, at=t_r + 0.1, dur=0.4)
    move_dur = max(1.5, d - t_r - 0.5)
    s.to("r_tank", {"x": 270}, at=t_r + 0.35, dur=move_dur, ease="power1.inOut")
    s.draw("route_prog", 410, at=t_r + 0.35, dur=move_dur, ease="power1.inOut")

    # Green freight-income bars stacking up
    bar_heights = [110, 175, 240, 310, 380]
    for i, bh in enumerate(bar_heights):
        bx = 615 + i * 78
        by = 1280 - bh
        bid = f"fbar{i}"
        s.add(f'<rect id="{s.id(bid)}" x="{bx}" y="{by}" width="54" height="{bh}" rx="12" fill="{HEX_GREEN}"/>')
        s.set(bid, {"scaleY": 0, "transformOrigin": "50% 100%"}, 0)
        s.to(bid, {"scaleY": 1, "transformOrigin": "50% 100%"}, at=t_r + 0.4 + i * (move_dur / 5.2), dur=0.45, ease="back.out(1.7)")

    s.arrow("up_arr", 975, 1140, 975, 860, color=GREEN, width=10)
    s.enter("up_arr", {"y": 50}, at=t_r + 0.6, dur=0.5)
    return s.build()


def scene_5(p, d, a, sc):
    """23-29s THE_BIG_REVEAL
    VO: Here's the twist—without a fuel contract, safety permits, and a driver, a tanker bleeds cash.
    Direction: Red warning stamps—contract, hazmat permit, and driver—slam onto an idle petrol tanker, flipping its green cash bar into a red maintenance drain.
    """
    s = Scene(p, d, a)
    # Idle tanker in center
    s.add(f'<g id="{s.id("tanker")}">{_tanker_svg(p, 540, 820, 1.32, tank_fill="#64748b")}</g>')
    s.enter("tanker", {"scale": 0.9, "svgOrigin": "540 820"}, at=0.05, dur=0.45)

    # Cash bar below
    s.text("cash_lbl", 540, 1120, "CASH FLOW", 34, (148, 163, 184), 800)
    s.add(
        '<rect x="190" y="1155" width="700" height="52" rx="26" fill="rgba(255,255,255,0.1)"/>'
        f'<rect id="{s.id("cash_bar")}" x="190" y="1155" width="700" height="52" rx="26" fill="{HEX_GREEN}"/>'
    )
    s.set("cash_bar", {"scaleX": 0.9, "transformOrigin": "0% 50%"}, 0)

    # 3 red warning stamps slamming onto tanker
    stamps = [
        ("NO CONTRACT", 300, 670, -10, 0.22 * d),
        ("NO PERMIT", 770, 690, 8, 0.42 * d),
        ("NO DRIVER", 540, 935, -5, 0.62 * d),
    ]
    for idx, (label, sx, sy, ang, sat) in enumerate(stamps):
        sid = f"stamp{idx}"
        s.add(
            f'<g id="{s.id(sid)}" opacity="0">'
            f'<rect x="{sx - 165}" y="{sy - 46}" width="330" height="92" rx="16" '
            f'fill="rgba(127, 29, 29, 0.92)" stroke="{HEX_RED}" stroke-width="6"/>'
            f'<text x="{sx}" y="{sy + 14}" text-anchor="middle" fill="#fecaca" font-size="38" font-weight="900">{label}</text>'
            '</g>'
        )
        s.from_to(
            sid,
            {"scale": 2.3, "rotation": ang - 12, "opacity": 0, "svgOrigin": f"{sx} {sy}"},
            {"scale": 1.0, "rotation": ang, "opacity": 1, "svgOrigin": f"{sx} {sy}"},
            at=sat,
            dur=0.28,
            ease="back.out(2)",
        )
        # Shake tanker on each slam
        s.from_to("tanker", {"x": -14}, {"x": 0}, at=sat + 0.05, dur=0.25, ease="elastic.out(1, 0.3)")

    # Flip cash bar from green to red drain
    flip_at = 0.55 * d
    s.to("cash_bar", {"fill": HEX_RED, "scaleX": 0.22, "transformOrigin": "0% 50%"}, at=flip_at, dur=max(0.8, d * 0.35), ease="power2.inOut")
    s.text("drain_lbl", 540, 1275, "MAINTENANCE DRAIN", 36, RED, 900)
    s.set("drain_lbl", {"opacity": 0}, 0)
    s.enter("drain_lbl", {"y": -20}, at=flip_at + 0.2, dur=0.35)

    # Red cash-drain droplets falling
    for i in range(4):
        did = f"drop{i}"
        dx = 290 + i * 165
        s.add(f'<circle id="{s.id(did)}" cx="{dx}" cy="1215" r="14" fill="{HEX_RED}" opacity="0"/>')
        s.from_to(did, {"y": 0, "opacity": 0.95}, {"y": 140, "opacity": 0}, at=flip_at + 0.15 + i * 0.22, dur=0.75, ease="power2.in")
    return s.build()


def scene_6(p, d, a, sc):
    """29-34s REAL_WORLD_APPLICATION
    VO: Never buy a truck for passive income. Secure the route and license first.
    Direction: A checklist locks in a signed route map and safety badge first, unlocking a green ignition key that starts the tanker moving.
    """
    s = Scene(p, d, a)
    # Checklist items at top
    cards = [
        ("c1", "ROUTE CONTRACT", 510, "map", 0.14 * d),
        ("c2", "SAFETY LICENSE", 660, "shield", 0.34 * d),
    ]
    for cid, label, cy, icon_name, tat in cards:
        s.add(
            f'<g id="{s.id(cid)}">'
            f'<rect x="170" y="{cy}" width="740" height="114" rx="26" fill="rgba(255,255,255,0.08)" stroke="rgba(255,255,255,0.22)" stroke-width="4"/>'
            f'<text x="310" y="{cy + 70}" fill="#ffffff" font-size="38" font-weight="800">{label}</text>'
            '</g>'
        )
        s.icon(icon_name, f"{cid}_ic", 240, cy + 57, 64, YEL)
        s.icon("check", f"{cid}_ok", 830, cy + 57, 64, GREEN)
        s.set(f"{cid}_ok", {"opacity": 0, "scale": 0.2, "svgOrigin": f"830 {cy + 57}"}, 0)
        s.enter(cid, {"x": -60}, at=tat - 0.1, dur=0.35)
        s.enter(f"{cid}_ic", {"x": -60}, at=tat - 0.1, dur=0.35)
        s.to(f"{cid}_ok", {"opacity": 1, "scale": 1.0, "svgOrigin": f"830 {cy + 57}"}, at=tat + 0.15, dur=0.35, ease="back.out(2.5)")

    # Green ignition key turning in center
    t_key = 0.52 * d
    s.add(
        f'<g id="{s.id("key_ring")}" {s.glow}>'
        '<circle cx="540" cy="915" r="76" fill="rgba(52,211,153,0.14)" stroke="#34d399" stroke-width="6"/>'
        '</g>'
        f'<g id="{s.id("key")}">'
        '<circle cx="515" cy="915" r="24" fill="none" stroke="#34d399" stroke-width="9"/>'
        '<path d="M539 915 L595 915 L595 934 M575 915 L575 930" fill="none" stroke="#34d399" stroke-width="9" stroke-linecap="round"/>'
        '</g>'
    )
    s.set("key_ring", {"opacity": 0, "scale": 0.5, "svgOrigin": "540 915"}, 0)
    s.set("key", {"opacity": 0, "scale": 0.5, "svgOrigin": "540 915"}, 0)
    s.to("key_ring", {"opacity": 1, "scale": 1.0, "svgOrigin": "540 915"}, at=t_key, dur=0.3, ease="back.out(2)")
    s.to("key", {"opacity": 1, "scale": 1.0, "rotation": 90, "svgOrigin": "540 915"}, at=t_key, dur=0.4, ease="back.out(2)")

    # Road & Tanker starting to move
    s.add('<line x1="100" y1="1268" x2="980" y2="1268" stroke="#475569" stroke-width="8" stroke-linecap="round"/>')
    s.add(
        f'<g id="{s.id("tanker")}">'
        f'{_tanker_svg(p, 420, 1185, 1.1, tank_fill=HEX_GREEN, wheel_ids=(s.id("tw1"), s.id("tw2"), s.id("tw3")))}'
        f'<polygon id="{s.id("beam")}" points="585,1180 710,1150 710,1220" fill="rgba(254,240,138,0.45)" opacity="0"/>'
        '</g>'
    )
    s.to("beam", {"opacity": 1}, at=t_key + 0.2, dur=0.2)
    move_t = t_key + 0.25
    move_d = max(0.8, d - move_t)
    s.to("tanker", {"x": 220}, at=move_t, dur=move_d, ease="power1.in")
    for wid in ("tw1", "tw2", "tw3"):
        s.to(wid, {"rotation": 720, "svgOrigin": "0 0"}, at=move_t, dur=move_d, ease="power1.in")
    return s.build()
