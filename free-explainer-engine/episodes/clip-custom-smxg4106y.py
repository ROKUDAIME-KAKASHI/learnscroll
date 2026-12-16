"""Bespoke animations for clip-custom-smxg4106y: Is Buying a Car for Zoomcar Good Passive Income?

One function per scene, written from that scene's visual direction. Kit and rules: engine/visuals/kit.py
"""
from engine.visuals.kit import BLUE, GREEN, ORANGE, RED, WHITE, YEL, Scene, math  # noqa: F401

HEX_RED = "#ef4444"
HEX_ORANGE = "#f97316"
HEX_GREEN = "#34d399"
HEX_YEL = "#fbbf24"
HEX_BLUE = "#38bdf8"


def scene_1(p, d, a, sc):
    """0-4s HOOK
    VO: Buying a car for Zoomcar? That passive income actually loses money.
    Direction: A shiny new car key drops onto a stack of coins, which cracks and sinks downward.
    """
    s = Scene(p, d, a)
    # Coin stack (6 coins, bottom to top)
    s.add(f'<g id="{s.id("stack")}">')
    for i in range(6):
        cy = 1230 - i * 44
        s.add(
            f'<g id="{s.id(f"c{i}")}">'
            f'<ellipse cx="540" cy="{cy + 12}" rx="170" ry="38" fill="#b45309"/>'
            f'<ellipse id="{s.id(f"ct{i}")}" cx="540" cy="{cy}" rx="170" ry="38" '
            f'fill="{HEX_YEL}" stroke="#fef08a" stroke-width="4"/>'
            f'</g>'
        )
    # Jagged crack across the stack
    s.add(
        f'<path id="{s.id("crack")}" d="M540 970 L515 1035 L565 1095 L520 1165 L555 1245" '
        f'fill="none" stroke="{HEX_RED}" stroke-width="10" stroke-linecap="round" '
        f'stroke-linejoin="round" stroke-dasharray="360" stroke-dashoffset="360"/>'
    )
    s.add("</g>")

    # Impact ring
    s.add(
        f'<ellipse id="{s.id("ring")}" cx="540" cy="990" rx="180" ry="44" '
        f'fill="none" stroke="{HEX_RED}" stroke-width="8" opacity="0"/>'
    )

    # Shiny car key above
    s.icon("key", "key", 540, 860, 200, WHITE)
    s.add(
        f'<path id="{s.id("glint")}" d="M460 760 L472 790 L502 802 L472 814 L460 844 '
        f'L448 814 L418 802 L448 790 Z" fill="{HEX_YEL}" opacity="0"/>'
    )

    # Key starts high and drops onto the coin stack
    s.from_to("key", {"y": -340, "rotation": -18, "svgOrigin": "540 860"}, {"y": 0, "rotation": 8, "svgOrigin": "540 860"}, at=0.15, dur=0.55, ease="power3.in")
    s.from_to("glint", {"scale": 0.2, "opacity": 0, "svgOrigin": "460 802"}, {"scale": 1.1, "opacity": 1, "svgOrigin": "460 802"}, at=0.2, dur=0.25)
    s.to("glint", {"opacity": 0}, at=0.55, dur=0.2)

    impact = 0.72
    s.draw("crack", 360, at=impact, dur=0.35, ease="power2.out")
    s.from_to("ring", {"scale": 0.6, "opacity": 1, "svgOrigin": "540 990"}, {"scale": 1.9, "opacity": 0, "svgOrigin": "540 990"}, at=impact, dur=0.55, ease="power2.out")

    # Coins turn red and sink downward
    for i in range(6):
        s.to(f"ct{i}", {"fill": HEX_RED, "stroke": "#fca5a5"}, at=impact + 0.05, dur=0.3)
        offset_x = -18 if i % 2 == 0 else 18
        s.to(f"c{i}", {"y": 140 + (5 - i) * 14, "x": offset_x, "rotation": -4 if i % 2 == 0 else 5, "svgOrigin": "540 1100"},
             at=impact + 0.1, dur=max(0.8, d * 0.35), ease="power2.in")
    s.to("key", {"y": 140, "rotation": 18, "svgOrigin": "540 860"}, at=impact + 0.1, dur=max(0.8, d * 0.35), ease="power2.in")
    s.to("crack", {"y": 140}, at=impact + 0.1, dur=max(0.8, d * 0.35), ease="power2.in")

    # Continuous subtle sink/pulse at the end
    s.loop("stack", {"y": 12}, cycle=0.7, at=impact + 0.9)
    return s.build()


def scene_2(p, d, a, sc):
    """4-9s RELATABLE_CONNECTION
    VO: You picture strangers paying your monthly EMI while you check earnings on your phone.
    Direction: A smartphone screen slides up showing a booking calendar filling with icons while an EMI bill shrinks.
    """
    s = Scene(p, d, a)
    # Smartphone on left-center
    s.add(f'<g id="{s.id("phone")}">')
    s.add('<rect x="130" y="490" width="470" height="860" rx="52" fill="#0f172a" stroke="#e2e8f0" stroke-width="10"/>')
    s.add('<rect x="295" y="518" width="140" height="16" rx="8" fill="#334155"/>')
    s.add('<rect x="165" y="565" width="400" height="720" rx="28" fill="#1e293b"/>')
    s.text("cal-lbl", 365, 625, "BOOKINGS", 34, WHITE, 800)

    # 3x3 calendar cells inside phone
    cell_positions = []
    for row in range(3):
        for col in range(3):
            cx = 195 + col * 120
            cy = 670 + row * 175
            idx = row * 3 + col
            cell_positions.append((idx, cx, cy))
            s.add(f'<rect id="{s.id(f"cell{idx}")}" x="{cx}" y="{cy}" width="100" height="145" rx="16" '
                  f'fill="rgba(255,255,255,0.08)" stroke="rgba(255,255,255,0.22)" stroke-width="3"/>')
            s.icon("car", f"bcar{idx}", cx + 50, cy + 72, 64, GREEN)
            s.set(f"bcar{idx}", {"opacity": 0, "scale": 0.2, "svgOrigin": f"{cx + 50} {cy + 72}"}, 0)
    s.add("</g>")

    # EMI Bill card on right
    s.add(f'<g id="{s.id("emi")}">')
    s.add('<rect x="650" y="640" width="320" height="520" rx="28" fill="#1e293b" stroke="#94a3b8" stroke-width="6"/>')
    s.text("emi-lbl", 810, 715, "MONTHLY EMI", 32, WHITE, 800)
    s.add('<rect x="705" y="760" width="210" height="330" rx="18" fill="rgba(255,255,255,0.08)"/>')
    s.add(f'<rect id="{s.id("emi-bar")}" x="705" y="760" width="210" height="330" rx="18" fill="{HEX_RED}"/>')
    s.add("</g>")

    # Slide phone up and bring in EMI card
    s.enter("phone", {"y": 240}, at=0.1, dur=0.55, ease="power3.out")
    s.enter("emi", {"x": 160}, at=0.25, dur=0.55, ease="power3.out")

    # Fill booking calendar icons sequentially while shrinking EMI bar
    step = max(0.22, (d * 0.6) / 9)
    for idx, cx, cy in cell_positions:
        t = 0.6 + idx * step
        s.to(f"cell{idx}", {"fill": "rgba(52,211,153,0.22)", "stroke": HEX_GREEN}, at=t, dur=0.2)
        s.to(f"bcar{idx}", {"opacity": 1, "scale": 1, "svgOrigin": f"{cx + 50} {cy + 72}"}, at=t, dur=0.3, ease="back.out(2.2)")

    s.to("emi-bar", {"scaleY": 0.14, "fill": HEX_GREEN, "transformOrigin": "50% 100%"}, at=0.7, dur=max(1.2, d * 0.6), ease="power2.inOut")
    s.loop("phone", {"y": -10}, cycle=1.1, at=1.2)
    return s.build()


def scene_3(p, d, a, sc):
    """9-14s CURIOSITY_BUILD_UP
    VO: So if bookings bring cash every week, why do many owners quit?
    Direction: A rental car drives across a calendar week while a wrench and question mark pop above its hood.
    """
    s = Scene(p, d, a)
    days = ["MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN"]
    # Calendar week strip
    for i, day in enumerate(days):
        bx = 100 + i * 128
        s.add(f'<rect id="{s.id(f"d{i}")}" x="{bx}" y="1090" width="112" height="140" rx="16" '
              f'fill="rgba(255,255,255,0.08)" stroke="rgba(255,255,255,0.25)" stroke-width="4"/>')
        s.text(f"dl{i}", bx + 56, 1172, day, 28, WHITE, 800)

    # Road line above calendar
    s.add('<line x1="90" y1="1045" x2="990" y2="1045" stroke="rgba(255,255,255,0.35)" stroke-width="6" stroke-dasharray="20 14"/>')

    # Rental car + hood popups grouped so they travel together
    s.icon("car", "car", 180, 960, 180, BLUE)
    # Wrench (custom crisp SVG) + Question mark above hood
    s.add(
        f'<g id="{s.id("wrench")}" opacity="0">'
        f'<path d="M685 680 L745 740 M660 655 A28 28 0 1 0 700 695 L685 680 L672 693 L657 678 Z" '
        f'fill="none" stroke="{HEX_ORANGE}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>'
        f'<circle cx="752" cy="747" r="14" fill="{HEX_ORANGE}"/>'
        f'</g>'
    )
    s.text("qmark", 845, 735, "?", 150, YEL, 900)
    s.set("qmark", {"opacity": 0, "scale": 0.2, "svgOrigin": "845 690"}, 0)

    # Car enters and drives across Monday -> Friday
    s.enter("car", {"x": -220}, at=0.1, dur=0.45, ease="power2.out")
    drive_dur = max(1.6, d * 0.55)
    s.to("car", {"x": 580}, at=0.45, dur=drive_dur, ease="power1.inOut")

    # Days light up green as the car drives across
    for i in range(6):
        s.to(f"d{i}", {"fill": "rgba(52,211,153,0.25)", "stroke": HEX_GREEN}, at=0.45 + i * (drive_dur / 6), dur=0.2)

    # Pop wrench & question mark above the hood
    pop_t = 0.45 + drive_dur * 0.82
    s.from_to("wrench", {"opacity": 0, "scale": 0.2, "y": 60, "svgOrigin": "710 705"},
              {"opacity": 1, "scale": 1, "y": 0, "svgOrigin": "710 705"}, at=pop_t, dur=0.45, ease="back.out(2.5)")
    s.to("qmark", {"opacity": 1, "scale": 1, "svgOrigin": "845 690"}, at=pop_t + 0.12, dur=0.45, ease="back.out(2.8)")
    s.to("d6", {"fill": "rgba(239,68,68,0.28)", "stroke": HEX_RED}, at=pop_t + 0.15, dur=0.25)

    # Rocking motion until end
    s.loop("wrench", {"rotation": -14, "svgOrigin": "710 705"}, cycle=0.45, at=pop_t + 0.5)
    s.loop("qmark", {"y": -18}, cycle=0.5, at=pop_t + 0.55)
    return s.build()


def scene_4(p, d, a, sc):
    """14-23s CORE_EXPLANATION
    VO: First, platforms take around 40% of every booking. Then your car clocks 30,000 kilometers a year—wearing out clutches, tires, and brakes fast.
    Direction: A coin stack splits with `40%` sliding to a platform icon, while an odometer spins to `30,000 km` and brake pads wear thin.
    """
    s = Scene(p, d, a)
    # --- TOP HALF: 40% platform cut ---
    s.add('<rect x="90" y="450" width="900" height="390" rx="30" fill="rgba(255,255,255,0.04)" stroke="rgba(255,255,255,0.14)" stroke-width="3"/>')
    # 60% base coins (bottom 6) + 40% top coins (top 4)
    for i in range(6):
        cy = 770 - i * 28
        s.add(f'<ellipse cx="260" cy="{cy}" rx="96" ry="20" fill="{HEX_GREEN}" stroke="#a7f3d0" stroke-width="3"/>')
    s.add(f'<g id="{s.id("cut40")}">')
    for i in range(4):
        cy = 602 - i * 28
        s.add(f'<ellipse cx="260" cy="{cy}" rx="96" ry="20" fill="{HEX_YEL}" stroke="#fef08a" stroke-width="3"/>')
    s.add("</g>")

    s.icon("phone", "plat", 820, 645, 160, BLUE)
    s.text("p40", 540, 565, "-40%", 68, RED, 900)
    s.set("p40", {"opacity": 0, "scale": 0.4, "svgOrigin": "540 545"}, 0)
    s.arrow("arr40", 390, 635, 690, 635, RED, 10)
    s.set("arr40", {"opacity": 0}, 0)

    s.enter("plat", {"scale": 0.6, "svgOrigin": "820 645"}, at=0.2, dur=0.45)
    s.to("arr40", {"opacity": 1}, at=0.55, dur=0.3)
    s.to("p40", {"opacity": 1, "scale": 1, "svgOrigin": "540 545"}, at=0.65, dur=0.4, ease="back.out(2.4)")
    s.to("cut40", {"x": 450, "y": 40}, at=0.75, dur=1.1, ease="power2.inOut")

    # --- BOTTOM HALF: 30,000 km odometer + brake pads wearing thin ---
    t_mid = d * 0.38
    s.add('<rect x="90" y="890" width="460" height="440" rx="30" fill="rgba(255,255,255,0.04)" stroke="rgba(255,255,255,0.14)" stroke-width="3"/>')
    s.icon("gauge", "odo-g", 320, 1040, 150, BLUE)
    s.add('<rect x="135" y="1165" width="370" height="110" rx="18" fill="#0f172a" stroke="#475569" stroke-width="4"/>')
    s.counter("km", 320, 1238, 30000, at=t_mid, dur=d * 0.42, suffix=" km", size=50, color=YEL)
    s.enter("odo-g", {"scale": 0.5, "svgOrigin": "320 1040"}, at=t_mid - 0.2, dur=0.4)

    # Brake rotor + pads wearing thin on right
    s.add('<rect x="590" y="890" width="400" height="440" rx="30" fill="rgba(255,255,255,0.04)" stroke="rgba(255,255,255,0.14)" stroke-width="3"/>')
    s.icon("brake", "rotor", 790, 1085, 190, WHITE)
    s.add(f'<rect id="{s.id("padL")}" x="635" y="1025" width="46" height="120" rx="10" fill="{HEX_GREEN}"/>')
    s.add(f'<rect id="{s.id("padR")}" x="899" y="1025" width="46" height="120" rx="10" fill="{HEX_GREEN}"/>')
    s.text("wear-lbl", 790, 1275, "BRAKE WEAR", 32, ORANGE, 800)

    s.enter("rotor", {"scale": 0.4, "svgOrigin": "790 1085"}, at=t_mid, dur=0.4)
    s.enter("padL", {"x": -40}, at=t_mid + 0.1, dur=0.35)
    s.enter("padR", {"x": 40}, at=t_mid + 0.1, dur=0.35)

    wear_t = t_mid + 0.45
    wear_dur = max(1.2, d * 0.42)
    s.to("rotor", {"rotation": 720, "svgOrigin": "790 1085"}, at=wear_t, dur=wear_dur, ease="power1.inOut")
    s.to("padL", {"scaleX": 0.25, "fill": HEX_RED, "transformOrigin": "100% 50%"}, at=wear_t, dur=wear_dur, ease="power2.in")
    s.to("padR", {"scaleX": 0.25, "fill": HEX_RED, "transformOrigin": "0% 50%"}, at=wear_t, dur=wear_dur, ease="power2.in")
    s.loop("wear-lbl", {"opacity": 0.35}, cycle=0.45, at=wear_t + wear_dur * 0.6)
    return s.build()


def scene_5(p, d, a, sc):
    """23-29s THE_BIG_REVEAL
    VO: But here's the twist: rapid depreciation silently erases the resale value you thought you owned.
    Direction: A car silhouette drives forward as its resale value bar drops sharply from `100%` toward `50%`.
    """
    s = Scene(p, d, a)
    # Road at top
    s.add('<line x1="110" y1="745" x2="970" y2="745" stroke="rgba(255,255,255,0.35)" stroke-width="8" stroke-dasharray="28 18"/>')
    s.icon("car", "car", 220, 660, 190, WHITE)

    # Resale value bar
    s.text("rv-lbl", 540, 885, "RESALE VALUE", 40, WHITE, 800)
    s.counter("rv-pct", 540, 995, 50, at=0.55, dur=max(1.5, d * 0.65), suffix="%", size=96, color=RED, start=100)
    s.add('<rect x="140" y="1060" width="800" height="72" rx="36" fill="rgba(255,255,255,0.1)"/>')
    s.add(f'<rect id="{s.id("rv-bar")}" x="140" y="1060" width="800" height="72" rx="36" fill="{HEX_GREEN}"/>')

    # Sharp depreciation curve underneath
    s.add(
        f'<path id="{s.id("curve")}" d="M160 1190 Q420 1210 560 1290 T920 1380" '
        f'fill="none" stroke="{HEX_RED}" stroke-width="10" stroke-linecap="round" '
        f'stroke-dasharray="900" stroke-dashoffset="900"/>'
    )

    drive_dur = max(1.6, d * 0.72)
    s.enter("car", {"x": -180}, at=0.1, dur=0.4)
    s.to("car", {"x": 630}, at=0.45, dur=drive_dur, ease="power1.inOut")
    s.to("rv-bar", {"scaleX": 0.5, "fill": HEX_RED, "transformOrigin": "0% 50%"}, at=0.55, dur=drive_dur, ease="power2.out")
    s.draw("curve", 900, at=0.55, dur=drive_dur, ease="power2.out")
    s.loop("rv-bar", {"opacity": 0.75}, cycle=0.55, at=0.55 + drive_dur)
    return s.build()


def scene_6(p, d, a, sc):
    """29-34s REAL_WORLD_APPLICATION
    VO: Hosting works best for an idle car you already own—not a fresh loan.
    Direction: Two cars sit side by side: an idle paid-off car lights up green while a loan-tagged car tilts red.
    """
    s = Scene(p, d, a)
    s.add('<line x1="540" y1="500" x2="540" y2="1320" stroke="rgba(255,255,255,0.2)" stroke-width="4" stroke-dasharray="14 12"/>')

    # Left: idle paid-off car lights up green
    s.add(f'<circle id="{s.id("haloL")}" cx="270" cy="870" r="165" fill="rgba(52,211,153,0.12)" stroke="{HEX_GREEN}" stroke-width="6" opacity="0"/>')
    s.icon("car", "carL", 270, 870, 190, GREEN)
    s.icon("check", "chk", 270, 620, 110, GREEN)
    s.text("lblL", 270, 1110, "PAID OFF", 42, GREEN, 900)

    # Right: fresh loan car tilts red
    s.add(f'<g id="{s.id("loan-grp")}">')
    s.icon("car", "carR", 810, 870, 190, ORANGE)
    s.add('<rect x="720" y="1055" width="180" height="68" rx="14" fill="rgba(239,68,68,0.2)" stroke="#ef4444" stroke-width="4"/>')
    s.text("lblR", 810, 1102, "FRESH LOAN", 30, RED, 900)
    s.add("</g>")
    s.icon("warning", "warnR", 810, 620, 110, RED)

    s.enter("carL", {"x": -120}, at=0.15, dur=0.45)
    s.enter("carR", {"x": 120}, at=0.25, dur=0.45)
    s.enter("chk", {"scale": 0.2, "svgOrigin": "270 620"}, at=0.55, dur=0.4, ease="back.out(2.5)")
    s.to("haloL", {"opacity": 1}, at=0.55, dur=0.45)

    tilt_t = max(0.8, d * 0.4)
    s.enter("warnR", {"scale": 0.2, "svgOrigin": "810 620"}, at=tilt_t, dur=0.4, ease="back.out(2.5)")
    s.to("loan-grp", {"rotation": 16, "y": 45, "svgOrigin": "810 870"}, at=tilt_t + 0.1, dur=0.6, ease="power2.in")

    s.loop("carL", {"y": -10}, cycle=0.9, at=1.0)
    s.loop("warnR", {"rotation": 8, "svgOrigin": "810 620"}, cycle=0.2, at=tilt_t + 0.5, ease="none")
    return s.build()


def scene_7(p, d, a, sc):
    """34-38s STRONG_CLOSING
    VO: A loan-bought rental isn't passive income—it's a depreciating business.
    Direction: Next-episode card.
    """
    s = Scene(p, d, a)
    # Next-episode card container
    s.add(f'<g id="{s.id("card")}">')
    s.add(f'<rect x="140" y="510" width="800" height="790" rx="40" fill="#0f172a" stroke="{s.rgba(a, 0.75)}" stroke-width="8" {s.glow}/>')
    s.add(f'<rect x="355" y="565" width="370" height="68" rx="34" fill="{s.rgba(a, 0.22)}" stroke="{s.rgb(a)}" stroke-width="4"/>')
    s.text("badge", 540, 611, "NEXT EPISODE", 34, WHITE, 900)

    # Teaser graphic: car + downward value arrow
    s.icon("car", "ncar", 470, 860, 210, WHITE)
    s.arrow("ndown", 680, 740, 680, 960, RED, 14)

    s.text("nt1", 540, 1110, "NEW CAR VALUE", 50, WHITE, 900)
    s.text("nt2", 540, 1185, "DROPS DAY ONE", 50, RED, 900)
    s.add("</g>")

    s.enter("card", {"y": 140, "scale": 0.92, "svgOrigin": "540 905"}, at=0.1, dur=0.55, ease="power3.out")
    s.enter("ncar", {"x": -100}, at=0.4, dur=0.45)
    s.enter("ndown", {"y": -60}, at=0.55, dur=0.45, ease="power2.out")
    s.loop("ndown", {"y": 16}, cycle=0.6, at=1.0)
    return s.build()
