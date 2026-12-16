"""Bespoke animations for clip-custom-smxg4ch55: Should You Buy a Car Just to Rent It Out?

One function per scene, written from that scene's visual direction. Kit and rules: engine/visuals/kit.py
"""
from engine.visuals.kit import BLUE, GREEN, ORANGE, RED, WHITE, YEL, Scene, math  # noqa: F401

HEX_RED, HEX_ORANGE, HEX_GREEN, HEX_BLUE, HEX_YEL = "#ef4444", "#f97316", "#34d399", "#60a5fa", "#facc15"


def _car_hatchback(s: Scene, gid: str, cx: float, cy: float, scale: float = 1.0,
                   body: str = "#e2e8f0", accent: str = HEX_BLUE):
    """Draw a clean side-profile hatchback centered near (cx, cy)."""
    s.add(
        f'<g id="{s.id(gid)}"><g transform="translate({cx:.0f},{cy:.0f}) scale({scale:.2f})">'
        f'<path d="M-150 28 L-145 -8 L-95 -18 L-45 -68 L65 -68 L125 -15 L150 5 L150 28 Z" '
        f'fill="{body}" stroke="rgba(255,255,255,0.9)" stroke-width="6" stroke-linejoin="round"/>'
        f'<path d="M-78 -14 L-40 -54 L52 -54 L96 -14 Z" fill="{accent}" opacity="0.75"/>'
        f'<circle cx="-88" cy="34" r="28" fill="#0f172a" stroke="#fff" stroke-width="8"/>'
        f'<circle cx="-88" cy="34" r="10" fill="#94a3b8"/>'
        f'<circle cx="92" cy="34" r="28" fill="#0f172a" stroke="#fff" stroke-width="8"/>'
        f'<circle cx="92" cy="34" r="10" fill="#94a3b8"/>'
        f'</g></g>'
    )


def _car_sedan(s: Scene, gid: str, cx: float, cy: float, scale: float = 1.0,
               body: str = "#e2e8f0", accent: str = HEX_RED):
    """Draw a clean side-profile sedan centered near (cx, cy)."""
    s.add(
        f'<g id="{s.id(gid)}"><g transform="translate({cx:.0f},{cy:.0f}) scale({scale:.2f})">'
        f'<path d="M-165 28 L-160 -5 L-110 -15 L-55 -66 L55 -66 L105 -15 L160 -5 L165 28 Z" '
        f'fill="{body}" stroke="rgba(255,255,255,0.9)" stroke-width="6" stroke-linejoin="round"/>'
        f'<path d="M-86 -14 L-48 -52 L48 -52 L88 -14 Z" fill="{accent}" opacity="0.7"/>'
        f'<circle cx="-95" cy="34" r="28" fill="#0f172a" stroke="#fff" stroke-width="8"/>'
        f'<circle cx="-95" cy="34" r="10" fill="#94a3b8"/>'
        f'<circle cx="95" cy="34" r="28" fill="#0f172a" stroke="#fff" stroke-width="8"/>'
        f'<circle cx="95" cy="34" r="10" fill="#94a3b8"/>'
        f'</g></g>'
    )


def scene_1(p, d, a, sc):
    """0-4s HOOK
    VO: Renting out your car pays 60% of each trip—yet buying one for it rarely works.
    Direction: A car key slides onto a scale opposite a stack of coins, the host share gauge filling to `60%` before tipping down.
    """
    s = Scene(p, d, a)
    # Top host share gauge filling to 60%
    s.text("lbl", 540, 470, "HOST SHARE", 36, WHITE, 800)
    s.add('<rect x="200" y="510" width="680" height="58" rx="29" fill="rgba(255,255,255,0.10)" stroke="rgba(255,255,255,0.5)" stroke-width="4"/>'
          f'<rect id="{s.id("gbar")}" x="208" y="518" width="664" height="42" rx="21" style="fill:{HEX_GREEN}" {s.glow}/>')
    s.set("gbar", {"scaleX": 0.02, "transformOrigin": "0% 50%"}, 0)
    s.counter("pct", 540, 665, 60, at=0.25, dur=d * 0.45, suffix="%", size=84, color=GREEN)
    s.to("gbar", {"scaleX": 0.60, "transformOrigin": "0% 50%"}, at=0.25, dur=d * 0.45, ease="power2.out")

    # Balance scale fulcrum + beam
    s.add('<polygon points="540,1130 480,1270 600,1270" fill="rgba(255,255,255,0.25)" stroke="rgba(255,255,255,0.8)" stroke-width="6"/>'
          '<rect x="380" y="1270" width="320" height="24" rx="12" fill="rgba(255,255,255,0.35)"/>')

    # Beam group pivoting around (540, 1130)
    s.add(f'<g id="{s.id("beam")}">'
          '<rect x="210" y="1116" width="660" height="22" rx="11" fill="#e2e8f0"/>'
          '<rect x="220" y="1080" width="170" height="18" rx="9" fill="rgba(255,255,255,0.75)"/>'
          '<rect x="690" y="1080" width="170" height="18" rx="9" fill="rgba(255,255,255,0.75)"/>'
          '<circle cx="540" cy="1127" r="18" fill="#facc15"/>'
          '</g>')
    s.enter("beam", {"opacity": 0, "y": 30}, at=0.1, dur=0.35)

    # Car key sliding onto left pan
    s.add(f'<g id="{s.id("key")}">'
          '<circle cx="265" cy="1005" r="42" fill="none" stroke="#60a5fa" stroke-width="14"/>'
          '<circle cx="265" cy="1005" r="14" fill="#60a5fa"/>'
          '<rect x="302" y="994" width="96" height="22" rx="8" fill="#e2e8f0"/>'
          '<rect x="352" y="1016" width="16" height="22" rx="4" fill="#e2e8f0"/>'
          '<rect x="378" y="1016" width="16" height="28" rx="4" fill="#e2e8f0"/>'
          '</g>')
    s.enter("key", {"x": -180, "opacity": 0}, at=0.35, dur=0.45, ease="power2.out")

    # Stack of coins on right pan
    for i in range(4):
        s.icon("coin", f"c{i}", 775, 1030 - i * 44, 72, YEL)
        s.enter(f"c{i}", {"y": -120, "opacity": 0}, at=0.35 + i * 0.1, dur=0.3, ease="bounce.out")

    # Tip the scale down toward the car cost side after 60% fills
    tip_at = max(1.4, d * 0.58)
    s.to("beam", {"rotation": -14, "svgOrigin": "540 1127"}, at=tip_at, dur=0.55, ease="back.out(1.4)")
    s.to("key", {"y": 72, "rotation": -10, "svgOrigin": "310 1005"}, at=tip_at, dur=0.55, ease="back.out(1.4)")
    for i in range(4):
        s.to(f"c{i}", {"y": -64}, at=tip_at, dur=0.55, ease="back.out(1.4)")
    s.to("gbar", {"fill": HEX_ORANGE}, at=tip_at + 0.1, dur=0.35)
    s.loop("key", {"y": 64}, 0.8, at=tip_at + 0.6)
    return s.build()


def scene_2(p, d, a, sc):
    """4-9s RELATABLE_CONNECTION
    VO: You see idle cars on rental apps and think a secondhand car could pay itself.
    Direction: A parked secondhand hatchback in a driveway pulses with a glowing calendar icon as weekend dates light up.
    """
    s = Scene(p, d, a)
    # Driveway pad + subtle house outline
    s.add('<polygon points="80,1290 1000,1290 880,1110 200,1110" fill="rgba(148,163,184,0.14)" stroke="rgba(255,255,255,0.25)" stroke-width="4"/>'
          '<path d="M120 1110 L120 930 L260 830 L400 930 L400 1110" fill="rgba(255,255,255,0.05)" stroke="rgba(255,255,255,0.25)" stroke-width="4"/>')

    # Parked secondhand hatchback
    _car_hatchback(s, "car", 380, 1140, scale=1.25, body="#cbd5e1", accent=HEX_BLUE)
    s.enter("car", {"x": -120, "opacity": 0}, at=0.15, dur=0.55, ease="power2.out")
    s.loop("car", {"y": -8}, 1.1, at=0.8)

    # Glowing weekend calendar card
    cx, cy = 530, 500
    s.add(f'<g id="{s.id("cal")}">'
          f'<rect x="{cx}" y="{cy}" width="420" height="390" rx="28" fill="rgba(15,23,42,0.88)" stroke="rgba(255,255,255,0.8)" stroke-width="6"/>'
          f'<rect x="{cx}" y="{cy}" width="420" height="78" rx="28" fill="rgba(96,165,250,0.28)"/>'
          '</g>')
    s.text("cal_t", cx + 210, cy + 52, "WEEKEND", 36, BLUE, 800)
    s.enter("cal", {"scale": 0.7, "opacity": 0, "svgOrigin": "740 695"}, at=0.3, dur=0.45, ease="back.out(1.6)")
    s.enter("cal_t", {"opacity": 0}, at=0.4, dur=0.3)

    # 4x2 grid of date cells; rightmost two columns are Sat & Sun
    days = ["THU", "FRI", "SAT", "SUN"]
    for col, day in enumerate(days):
        s.text(f"d{col}", cx + 62 + col * 98, cy + 122, day, 24, WHITE, 700)
    weekend_cells = []
    for row in range(2):
        for col in range(4):
            rx = cx + 24 + col * 98
            ry = cy + 148 + row * 105
            is_wknd = col >= 2
            cid = f"cell_{row}_{col}"
            s.add(f'<rect id="{s.id(cid)}" x="{rx}" y="{ry}" width="78" height="82" rx="16" '
                  f'fill="rgba(255,255,255,0.08)" stroke="rgba(255,255,255,0.2)" stroke-width="3"/>')
            if is_wknd:
                weekend_cells.append((cid, rx + 39, ry + 41))

    for idx, (cid, wx, wy) in enumerate(weekend_cells):
        t = 0.8 + idx * (d * 0.16)
        s.to(cid, {"fill": HEX_GREEN, "stroke": "#ffffff"}, at=t, dur=0.28)
        s.icon("coin", f"wc{idx}", wx, wy, 48, YEL)
        s.enter(f"wc{idx}", {"scale": 0.2, "opacity": 0, "svgOrigin": f"{wx} {wy}"}, at=t + 0.05, dur=0.3, ease="back.out(2.5)")

    s.loop("cal", {"y": -10}, 1.3, at=1.2)
    return s.build()


def scene_3(p, d, a, sc):
    """9-14s CURIOSITY_BUILD_UP
    VO: So why does a car you already own beat buying one just for passive income?
    Direction: Two car silhouettes side by side—a brand-new loan car with a red EMI bar vs. an owned used car with a green bar.
    """
    s = Scene(p, d, a)
    # Center divider
    s.add('<line x1="540" y1="460" x2="540" y2="1380" stroke="rgba(255,255,255,0.22)" stroke-width="4" stroke-dasharray="14 12"/>')

    # Left: Brand-new loan car + tall red EMI bar
    s.text("l_lbl", 270, 510, "NEW LOAN CAR", 34, RED, 800)
    _car_sedan(s, "new_car", 270, 670, scale=0.95, body="#f8fafc", accent=HEX_RED)
    s.add('<rect x="195" y="790" width="150" height="470" rx="22" fill="rgba(255,255,255,0.07)" stroke="rgba(255,255,255,0.35)" stroke-width="4"/>'
          f'<rect id="{s.id("emi_bar")}" x="211" y="806" width="118" height="438" rx="16" style="fill:{HEX_RED}" {s.glow}/>')
    s.set("emi_bar", {"scaleY": 0.05, "transformOrigin": "50% 100%"}, 0)
    s.text("emi_txt", 270, 1320, "HIGH EMI", 34, RED, 800)

    # Right: Owned used car + low green upkeep bar
    s.text("r_lbl", 810, 510, "OWNED USED CAR", 34, GREEN, 800)
    _car_hatchback(s, "used_car", 810, 670, scale=0.95, body="#cbd5e1", accent=HEX_GREEN)
    s.add('<rect x="735" y="790" width="150" height="470" rx="22" fill="rgba(255,255,255,0.07)" stroke="rgba(255,255,255,0.35)" stroke-width="4"/>'
          f'<rect id="{s.id("own_bar")}" x="751" y="1124" width="118" height="120" rx="16" style="fill:{HEX_GREEN}" {s.glow}/>')
    s.set("own_bar", {"scaleY": 0.05, "transformOrigin": "50% 100%"}, 0)
    s.text("own_txt", 810, 1320, "NO EMI", 34, GREEN, 800)

    s.enter("new_car", {"x": -80, "opacity": 0}, at=0.15, dur=0.45)
    s.enter("used_car", {"x": 80, "opacity": 0}, at=0.25, dur=0.45)
    s.to("emi_bar", {"scaleY": 1.0, "transformOrigin": "50% 100%"}, at=0.5, dur=d * 0.45, ease="power2.out")
    s.to("own_bar", {"scaleY": 1.0, "transformOrigin": "50% 100%"}, at=0.65, dur=d * 0.35, ease="power2.out")

    # Curiosity search icon at center
    s.icon("search", "why", 540, 960, 110, YEL)
    s.enter("why", {"scale": 0.2, "opacity": 0, "svgOrigin": "540 960"}, at=d * 0.55, dur=0.4, ease="back.out(2.5)")
    s.loop("why", {"scale": 1.08, "svgOrigin": "540 960"}, 0.75, at=d * 0.75)
    return s.build()


def scene_4(p, d, a, sc):
    """14-23s CORE_EXPLANATION
    VO: Platforms keep around 40% per booking. You still pay for servicing, tires, insurance, and faster wear from strangers.
    Direction: A booking fare bar splits `40%` to the platform and `60%` to the owner, while wrench, tire, and insurance icons chip away at the owner's share.
    """
    s = Scene(p, d, a)
    # Booking fare bar at top (total width 840 from x=120 to x=960)
    s.text("fare_lbl", 540, 465, "BOOKING FARE", 34, WHITE, 800)
    s.add('<rect x="120" y="500" width="840" height="86" rx="22" fill="rgba(255,255,255,0.08)" stroke="rgba(255,255,255,0.5)" stroke-width="4"/>'
          f'<rect id="{s.id("plat")}" x="126" y="506" width="330" height="74" rx="18" style="fill:{HEX_BLUE}"/>'
          f'<rect id="{s.id("host")}" x="462" y="506" width="492" height="74" rx="18" style="fill:{HEX_GREEN}" {s.glow}/>')
    s.set("plat", {"scaleX": 0.02, "transformOrigin": "0% 50%"}, 0)
    s.set("host", {"scaleX": 0.02, "transformOrigin": "0% 50%"}, 0)
    s.text("p40", 291, 635, "40% PLATFORM", 30, BLUE, 800)
    s.text("h60", 708, 635, "60% OWNER", 30, GREEN, 800)

    s.to("plat", {"scaleX": 1.0, "transformOrigin": "0% 50%"}, at=0.2, dur=0.55, ease="power2.out")
    s.to("host", {"scaleX": 1.0, "transformOrigin": "0% 50%"}, at=0.45, dur=0.55, ease="power2.out")

    # Owner net share gauge below that gets chipped away
    s.text("net_lbl", 540, 745, "OWNER NET", 32, WHITE, 700)
    s.add('<rect x="180" y="775" width="720" height="64" rx="20" fill="rgba(255,255,255,0.08)" stroke="rgba(255,255,255,0.35)" stroke-width="4"/>'
          f'<rect id="{s.id("net")}" x="186" y="781" width="708" height="52" rx="16" style="fill:{HEX_GREEN}"/>')
    s.set("net", {"scaleX": 1.0, "transformOrigin": "0% 50%"}, 0)

    # Three expense rows chipping away at owner's share:
    # 1. Wrench (Servicing)
    s.add(f'<g id="{s.id("wrench")}">'
          '<rect x="195" y="965" width="90" height="22" rx="10" fill="#f97316"/>'
          '<circle cx="195" cy="976" r="24" fill="#f97316"/>'
          '<rect x="172" y="968" width="24" height="16" fill="#0f172a"/>'
          '</g>')
    s.text("exp1", 445, 988, "SERVICING", 36, ORANGE, 800)

    # 2. Tire (Tires & Wear)
    s.icon("tire", "tire_ic", 230, 1125, 86, ORANGE)
    s.text("exp2", 445, 1138, "TIRES & WEAR", 36, ORANGE, 800)

    # 3. Shield (Insurance)
    s.add(f'<g id="{s.id("shield")}">'
          '<path d="M230 1235 L272 1252 L265 1300 C260 1325 230 1340 230 1340 C230 1340 200 1325 195 1300 L188 1252 Z" '
          'fill="none" stroke="#ef4444" stroke-width="10" stroke-linejoin="round"/>'
          '<path d="M230 1254 L230 1320 M208 1284 L252 1284" stroke="#ef4444" stroke-width="8" stroke-linecap="round"/>'
          '</g>')
    s.text("exp3", 445, 1295, "INSURANCE", 36, RED, 800)

    # Deduction pills on right
    ded_labels = [("-15%", 988, ORANGE), ("-15%", 1138, ORANGE), ("-15%", 1295, RED)]
    for idx, (dlbl, yy, col) in enumerate(ded_labels):
        s.text(f"dl{idx}", 810, yy, dlbl, 40, col, 900)

    t1, t2, t3 = d * 0.34, d * 0.54, d * 0.74
    s.enter("wrench", {"x": -100, "opacity": 0}, at=t1, dur=0.4, ease="back.out(1.8)")
    s.enter("exp1", {"opacity": 0}, at=t1 + 0.05, dur=0.3)
    s.enter("dl0", {"scale": 0.4, "opacity": 0, "svgOrigin": "810 988"}, at=t1 + 0.1, dur=0.35)
    s.to("net", {"scaleX": 0.72, "fill": HEX_YEL, "transformOrigin": "0% 50%"}, at=t1 + 0.15, dur=0.45)

    s.enter("tire_ic", {"x": -100, "opacity": 0}, at=t2, dur=0.4, ease="back.out(1.8)")
    s.enter("exp2", {"opacity": 0}, at=t2 + 0.05, dur=0.3)
    s.enter("dl1", {"scale": 0.4, "opacity": 0, "svgOrigin": "810 1138"}, at=t2 + 0.1, dur=0.35)
    s.to("net", {"scaleX": 0.44, "fill": HEX_ORANGE, "transformOrigin": "0% 50%"}, at=t2 + 0.15, dur=0.45)

    s.enter("shield", {"x": -100, "opacity": 0}, at=t3, dur=0.4, ease="back.out(1.8)")
    s.enter("exp3", {"opacity": 0}, at=t3 + 0.05, dur=0.3)
    s.enter("dl2", {"scale": 0.4, "opacity": 0, "svgOrigin": "810 1295"}, at=t3 + 0.1, dur=0.35)
    s.to("net", {"scaleX": 0.18, "fill": HEX_RED, "transformOrigin": "0% 50%"}, at=t3 + 0.15, dur=0.45)

    s.loop("tire_ic", {"rotation": 360, "svgOrigin": "230 1125"}, 1.6, at=t2 + 0.4, ease="none")
    return s.build()


def scene_5(p, d, a, sc):
    """23-29s THE_BIG_REVEAL
    VO: But here's the twist: if you already bought a secondhand car, its depreciation hit is behind you.
    Direction: A depreciation curve drops steeply in the first years, then flattens out where the secondhand car sits.
    """
    s = Scene(p, d, a)
    # Axes
    s.add('<line x1="160" y1="500" x2="160" y2="1240" stroke="rgba(255,255,255,0.5)" stroke-width="6" stroke-linecap="round"/>'
          '<line x1="160" y1="1240" x2="940" y2="1240" stroke="rgba(255,255,255,0.5)" stroke-width="6" stroke-linecap="round"/>')
    s.text("y_lbl", 160, 470, "CAR VALUE", 30, WHITE, 700)
    s.text("x_lbl", 860, 1300, "AGE", 30, WHITE, 700)

    # Steep drop zone shading on left
    s.add(f'<rect id="{s.id("drop_z")}" x="166" y="520" width="290" height="714" fill="rgba(239,68,68,0.12)" rx="12"/>')
    s.enter("drop_z", {"opacity": 0}, at=0.2, dur=0.4)
    s.text("drop_t", 310, 575, "STEEP DROP", 30, RED, 800)

    # Flat used-car zone shading on right
    s.add(f'<rect id="{s.id("flat_z")}" x="464" y="980" width="460" height="254" fill="rgba(52,211,153,0.12)" rx="12"/>')
    s.enter("flat_z", {"opacity": 0}, at=d * 0.45, dur=0.4)
    s.text("flat_t", 694, 1025, "SECOND-HAND", 30, GREEN, 800)

    # Depreciation curve
    s.add(f'<path id="{s.id("curve")}" d="M 180 540 C 245 860, 340 1050, 490 1110 S 770 1150, 910 1165" '
          'fill="none" stroke="#facc15" stroke-width="12" stroke-linecap="round" '
          'stroke-dasharray="980" stroke-dashoffset="980"/>')
    s.draw("curve", 980, at=0.25, dur=d * 0.45)

    # Secondhand car marker sitting on the flat plateau
    _car_hatchback(s, "used_mk", 690, 1105, scale=0.65, body="#34d399", accent="#0f172a")
    s.enter("used_mk", {"scale": 0.2, "opacity": 0, "svgOrigin": "690 1105"}, at=d * 0.55, dur=0.45, ease="back.out(2.2)")
    s.add(f'<circle id="{s.id("ring")}" cx="690" cy="1138" r="24" fill="none" stroke="#34d399" stroke-width="6"/>')
    s.enter("ring", {"scale": 0.2, "opacity": 0, "svgOrigin": "690 1138"}, at=d * 0.6, dur=0.4)
    s.loop("ring", {"scale": 1.35, "opacity": 0.25, "svgOrigin": "690 1138"}, 0.9, at=d * 0.7)
    return s.build()


def scene_6(p, d, a, sc):
    """29-34s REAL_WORLD_APPLICATION
    VO: Weekend bookings can offset your upkeep and EMIs—if the car stays under the platform's age limit.
    Direction: A vehicle age meter sweeps from `0` to `7.5 years` as a clean secondhand car passes inspection and collects weekend trip badges.
    """
    s = Scene(p, d, a)
    # Semicircular vehicle age meter centered at (540, 820), radius 240
    # Left end (180 deg) = (300, 820), Right end (0 deg) = (780, 820)
    s.add('<path d="M 300 820 A 240 240 0 0 1 780 820" fill="none" stroke="rgba(255,255,255,0.14)" stroke-width="34" stroke-linecap="round"/>'
          f'<path id="{s.id("arc_ok")}" d="M 300 820 A 240 240 0 0 1 730 676" fill="none" stroke="{HEX_GREEN}" stroke-width="34" stroke-linecap="round" '
          'stroke-dasharray="560" stroke-dashoffset="560"/>'
          '<path d="M 730 676 A 240 240 0 0 1 780 820" fill="none" stroke="#ef4444" stroke-width="34" stroke-linecap="round" opacity="0.85"/>')
    s.draw("arc_ok", 560, at=0.2, dur=d * 0.5)

    # Needle pivoting at (540, 820)
    s.add(f'<g id="{s.id("needle")}">'
          '<line x1="540" y1="820" x2="540" y2="610" stroke="#facc15" stroke-width="10" stroke-linecap="round"/>'
          '<circle cx="540" cy="820" r="20" fill="#facc15"/>'
          '</g>')
    s.set("needle", {"rotation": -86, "svgOrigin": "540 820"}, 0)
    s.to("needle", {"rotation": 54, "svgOrigin": "540 820"}, at=0.2, dur=d * 0.5, ease="power2.out")

    s.counter("age", 540, 500, 7.5, at=0.2, dur=d * 0.5, suffix=" yrs", decimals=1, size=68, color=YEL)
    s.text("lim", 830, 755, "LIMIT", 28, RED, 800)

    # Clean secondhand car + inspection check + weekend trip badges
    _car_hatchback(s, "clean_car", 420, 1140, scale=1.05, body="#e2e8f0", accent=HEX_GREEN)
    s.enter("clean_car", {"x": -140, "opacity": 0}, at=0.25, dur=0.5, ease="power2.out")

    s.icon("check", "pass", 620, 1080, 96, GREEN)
    s.enter("pass", {"scale": 2.2, "opacity": 0, "svgOrigin": "620 1080"}, at=d * 0.45, dur=0.3, ease="power3.in")

    for i, lbl in enumerate(["SAT", "SUN", "SAT"]):
        bx = 740 + (i % 2) * 140
        by = 1040 + (i // 2) * 110
        s.add(f'<rect id="{s.id(f"bg{i}")}" x="{bx - 52}" y="{by - 32}" width="104" height="64" rx="18" fill="{HEX_BLUE}"/>')
        s.text(f"bgt{i}", bx, by + 11, lbl, 30, WHITE, 800)
        t = d * (0.48 + i * 0.08)
        s.enter(f"bg{i}", {"scale": 0.3, "opacity": 0, "svgOrigin": f"{bx} {by}"}, at=t, dur=0.3, ease="back.out(2)")
        s.enter(f"bgt{i}", {"opacity": 0}, at=t + 0.05, dur=0.25)

    s.loop("pass", {"scale": 1.08, "svgOrigin": "620 1080"}, 0.8, at=d * 0.7)
    return s.build()


def scene_7(p, d, a, sc):
    """34-38s STRONG_CLOSING
    VO: Rent out an idle car you already own; never buy one expecting effortless cash.
    Direction: Summary card showing an idle owned car turning into a steady upkeep offset, with a next-episode arrow.
    """
    s = Scene(p, d, a)
    # Summary card
    s.add(f'<rect id="{s.id("card")}" x="130" y="480" width="820" height="780" rx="36" '
          'fill="rgba(15,23,42,0.85)" stroke="rgba(255,255,255,0.6)" stroke-width="6"/>')
    s.enter("card", {"scale": 0.9, "opacity": 0, "svgOrigin": "540 870"}, at=0.1, dur=0.4, ease="back.out(1.4)")

    s.text("hdr", 540, 565, "OWNED CAR WINS", 42, GREEN, 900)
    _car_hatchback(s, "own_c", 310, 790, scale=0.82, body="#e2e8f0", accent=HEX_GREEN)
    s.enter("own_c", {"x": -60, "opacity": 0}, at=0.25, dur=0.4)

    # Transformation arrow
    s.arrow("tr_arr", 480, 790, 620, 790, color=YEL, width=10)
    s.enter("tr_arr", {"scaleX": 0, "opacity": 0, "transformOrigin": "0% 50%"}, at=0.45, dur=0.35)

    # Steady upkeep offset coins + check
    for i in range(3):
        s.icon("coin", f"oc{i}", 760, 830 - i * 48, 72, YEL)
        s.enter(f"oc{i}", {"y": 40, "opacity": 0}, at=0.55 + i * 0.1, dur=0.3, ease="back.out(2)")
    s.text("off_lbl", 760, 925, "UPKEEP OFFSET", 28, GREEN, 800)

    # Next-episode pill at bottom of card
    s.add(f'<rect id="{s.id("nxt_bg")}" x="230" y="1060" width="620" height="106" rx="53" '
          'fill="rgba(96,165,250,0.18)" stroke="#60a5fa" stroke-width="5"/>')
    s.text("nxt_t", 495, 1126, "NEXT: DEPRECIATION", 34, BLUE, 800)
    s.add(f'<path id="{s.id("nxt_ar")}" d="M 745 1113 L 790 1113 M 772 1095 L 792 1113 L 772 1131" '
          'fill="none" stroke="#60a5fa" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>')
    s.enter("nxt_bg", {"y": 30, "opacity": 0}, at=d * 0.55, dur=0.35)
    s.enter("nxt_t", {"opacity": 0}, at=d * 0.6, dur=0.3)
    s.enter("nxt_ar", {"opacity": 0}, at=d * 0.6, dur=0.3)
    s.loop("nxt_ar", {"x": 14}, 0.6, at=d * 0.72)
    return s.build()
