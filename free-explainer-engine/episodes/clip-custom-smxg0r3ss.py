"""Bespoke animations for clip-custom-smxg0r3ss: Starting a Business in Bengaluru on Any Budget

One function per scene, written from that scene's visual direction. Kit and rules: engine/visuals/kit.py
"""
from engine.visuals.kit import BLUE, GREEN, ORANGE, RED, WHITE, YEL, Scene, math  # noqa: F401

HEX_GOLD = "#fbbf24"
HEX_GREEN = "#34d399"
HEX_BLUE = "#38bdf8"
HEX_RED = "#ef4444"
HEX_DARK = "#0f172a"


def scene_1(p, d, a, sc):
    """0-4s HOOK
    VO: You don't need millions in Bengaluru—some businesses start under ₹50,000.
    Direction: A heavy stack of gold coins shrinks into a compact glowing coin badge labeled `₹50,000` beside a rising Bengaluru skyline silhouette.
    """
    s = Scene(p, d, a)

    # Rising Bengaluru skyline silhouette on the right
    skyline = (
        '<rect x="520" y="960" width="76" height="280" rx="6" fill="rgba(56,189,248,0.22)" stroke="rgba(56,189,248,0.55)" stroke-width="4"/>'
        '<rect x="610" y="810" width="90" height="430" rx="8" fill="rgba(56,189,248,0.28)" stroke="rgba(56,189,248,0.65)" stroke-width="4"/>'
        '<rect x="716" y="700" width="104" height="540" rx="10" fill="rgba(56,189,248,0.34)" stroke="rgba(56,189,248,0.75)" stroke-width="4"/>'
        '<polygon points="768,630 726,700 810,700" fill="rgba(56,189,248,0.5)"/>'
        '<rect x="834" y="870" width="88" height="370" rx="8" fill="rgba(56,189,248,0.25)" stroke="rgba(56,189,248,0.6)" stroke-width="4"/>'
        '<line x1="490" y1="1240" x2="960" y2="1240" stroke="rgba(255,255,255,0.45)" stroke-width="6" stroke-linecap="round"/>'
    )
    s.group("skyline", skyline)
    s.enter("skyline", {"scaleY": 0, "transformOrigin": "720px 1240px"}, at=0.15, dur=0.9, ease="power3.out")

    # Heavy stack of 7 gold coins on the left
    coins = []
    for i in range(7):
        cy = 1160 - i * 56
        coins.append(
            f'<ellipse cx="300" cy="{cy}" rx="125" ry="34" fill="#d97706" stroke="{HEX_GOLD}" stroke-width="5"/>'
            f'<ellipse cx="300" cy="{cy - 12}" rx="125" ry="34" fill="{HEX_GOLD}" stroke="#fef08a" stroke-width="4"/>'
        )
    s.group("stack", "".join(coins))
    s.enter("stack", {"y": -80}, at=0.05, dur=0.45, ease="bounce.out")

    # Shrink heavy stack into compact glowing ₹50,000 coin badge
    shrink_at = max(0.7, d * 0.28)
    s.to("stack", {"scale": 0.25, "y": -60, "opacity": 0, "svgOrigin": "300 980"}, at=shrink_at, dur=0.55, ease="power2.in")

    badge_svg = (
        f'<circle cx="300" cy="940" r="145" fill="rgba(251,191,36,0.18)" stroke="{HEX_GOLD}" stroke-width="10" {s.glow}/>'
        f'<circle cx="300" cy="940" r="118" fill="none" stroke="rgba(254,240,138,0.6)" stroke-width="4" stroke-dasharray="14 10"/>'
    )
    s.group("badge", badge_svg)
    s.text("under", 300, 888, "UNDER", 30, YEL, 800)
    s.text("amt", 300, 965, "₹50,000", 54, WHITE, 900)

    badge_at = shrink_at + 0.35
    s.enter("badge", {"scale": 0.2, "svgOrigin": "300 940"}, at=badge_at, dur=0.5, ease="back.out(2.2)")
    s.enter("under", {"y": 15}, at=badge_at + 0.12, dur=0.35)
    s.enter("amt", {"scale": 0.6, "svgOrigin": "300 950"}, at=badge_at + 0.15, dur=0.4, ease="back.out(2)")
    s.loop("badge", {"scale": 1.06, "svgOrigin": "300 940"}, cycle=0.7, at=badge_at + 0.6)
    return s.build()


def scene_2(p, d, a, sc):
    """4-9s RELATABLE_CONNECTION
    VO: Busy tech workers and packed apartments mean everyday chores become your best customers.
    Direction: Tall apartment towers light up window by window as delivery scooters and laptops connect with glowing order arcs.
    """
    s = Scene(p, d, a)

    # Two tall apartment towers on the left
    s.add(
        '<rect x="120" y="540" width="170" height="720" rx="14" fill="rgba(30,41,59,0.9)" stroke="rgba(255,255,255,0.65)" stroke-width="6"/>'
        '<rect x="320" y="650" width="160" height="610" rx="14" fill="rgba(30,41,59,0.9)" stroke="rgba(255,255,255,0.65)" stroke-width="6"/>'
        '<line x1="80" y1="1260" x2="980" y2="1260" stroke="rgba(255,255,255,0.35)" stroke-width="6" stroke-linecap="round"/>'
    )

    win_coords = []
    for row in range(6):
        for col in range(2):
            win_coords.append((152 + col * 64, 590 + row * 96))
    for row in range(5):
        for col in range(2):
            win_coords.append((348 + col * 62, 700 + row * 96))

    for idx, (wx, wy) in enumerate(win_coords):
        s.add(f'<rect id="{s.id(f"w{idx}")}" x="{wx}" y="{wy}" width="42" height="54" rx="6" fill="rgba(255,255,255,0.12)"/>')
        s.to(f"w{idx}", {"fill": HEX_GOLD, "opacity": 1}, at=0.2 + idx * 0.08, dur=0.25)

    # Laptop on top right
    laptop = (
        '<rect x="690" y="580" width="220" height="145" rx="16" fill="rgba(15,23,42,0.9)" stroke="#38bdf8" stroke-width="8"/>'
        '<rect x="714" y="604" width="172" height="96" rx="8" fill="rgba(56,189,248,0.2)"/>'
        '<path d="M660 735 H940 L915 765 H685 Z" fill="#94a3b8"/>'
    )
    s.group("laptop", laptop)
    s.text("orders", 800, 668, "ORDERS", 28, WHITE, 800)
    s.enter("laptop", {"x": 80}, at=0.3, dur=0.5)
    s.enter("orders", {"opacity": 0}, at=0.5, dur=0.3)

    # Delivery scooter on bottom right
    scooter = (
        '<circle cx="715" cy="1210" r="34" fill="none" stroke="#fff" stroke-width="10"/>'
        '<circle cx="885" cy="1210" r="34" fill="none" stroke="#fff" stroke-width="10"/>'
        '<path d="M715 1210 L765 1135 H845 L885 1210" fill="none" stroke="#34d399" stroke-width="12" stroke-linejoin="round" stroke-linecap="round"/>'
        '<rect x="695" y="1065" width="76" height="62" rx="10" fill="#fbbf24" stroke="#fff" stroke-width="4"/>'
        '<line x1="845" y1="1135" x2="862" y2="1065" stroke="#fff" stroke-width="10" stroke-linecap="round"/>'
    )
    s.group("scooter", scooter)
    s.enter("scooter", {"x": 140}, at=0.6, dur=0.6, ease="back.out(1.6)")

    # Glowing order arcs connecting apartments <-> laptop <-> scooter
    s.add(
        f'<path id="{s.id("arc1")}" d="M480 760 Q580 560 690 660" fill="none" stroke="{HEX_BLUE}" '
        f'stroke-width="8" stroke-linecap="round" stroke-dasharray="320" stroke-dashoffset="320" {s.glow}/>'
        f'<path id="{s.id("arc2")}" d="M695 1120 Q570 1080 480 960" fill="none" stroke="{HEX_GREEN}" '
        f'stroke-width="8" stroke-linecap="round" stroke-dasharray="300" stroke-dashoffset="300" {s.glow}/>'
    )
    s.draw("arc1", 320, at=0.9, dur=0.7)
    s.draw("arc2", 300, at=1.4, dur=0.7)

    # Ongoing delivery pulse
    s.loop("scooter", {"x": -36}, cycle=0.8, at=1.8)
    s.loop("arc1", {"opacity": 0.45}, cycle=0.6, at=1.7)
    s.loop("arc2", {"opacity": 0.45}, cycle=0.6, at=2.1)
    return s.build()


def scene_3(p, d, a, sc):
    """9-14s CURIOSITY_BUILD_UP
    VO: So what actually works in India's startup capital without burning through your savings?
    Direction: A city map grid of Bengaluru zooms into a single neighborhood block while a coin meter hovers steady without dropping.
    """
    s = Scene(p, d, a)

    # City map grid inside a clipped rounded frame
    s.define(f'<clipPath id="{s.id("mapclip")}"><rect x="160" y="480" width="760" height="620" rx="36"/></clipPath>')
    grid_lines = []
    for gx in range(200, 900, 110):
        grid_lines.append(f'<line x1="{gx}" y1="480" x2="{gx}" y2="1100" stroke="rgba(148,163,184,0.32)" stroke-width="5"/>')
    for gy in range(520, 1080, 110):
        grid_lines.append(f'<line x1="160" y1="{gy}" x2="920" y2="{gy}" stroke="rgba(148,163,184,0.32)" stroke-width="5"/>')
    # Diagonal arterial road
    grid_lines.append('<line x1="160" y1="980" x2="920" y2="580" stroke="rgba(56,189,248,0.45)" stroke-width="10"/>')
    # Highlighted single neighborhood block
    grid_lines.append(
        f'<rect id="{s.id("block")}" x="420" y="740" width="110" height="110" rx="12" '
        f'fill="rgba(52,211,153,0.35)" stroke="{HEX_GREEN}" stroke-width="8" {s.glow}/>'
    )
    # Map pin at center of block
    grid_lines.append(
        f'<g id="{s.id("pin")}">'
        f'<path d="M475 795 C475 750 515 720 515 690 A40 40 0 1 0 435 690 C435 720 475 750 475 795 Z" fill="{HEX_GOLD}" stroke="#fff" stroke-width="5"/>'
        f'<circle cx="475" cy="690" r="14" fill="{HEX_DARK}"/>'
        f'</g>'
    )
    s.add(f'<rect x="160" y="480" width="760" height="620" rx="36" fill="rgba(15,23,42,0.85)" stroke="rgba(255,255,255,0.5)" stroke-width="6"/>')
    s.add(f'<g clip-path="url(#{s.id("mapclip")})"><g id="{s.id("map")}">{"".join(grid_lines)}</g></g>')

    s.enter("map", {"opacity": 0}, at=0.1, dur=0.4)
    # Zoom into the single neighborhood block
    s.to("map", {"scale": 1.65, "x": 65, "y": -20, "svgOrigin": "475 790"}, at=0.6, dur=1.4, ease="power2.inOut")
    s.loop("pin", {"y": -14}, cycle=0.65, at=1.8)

    # Coin meter hovering steady without dropping
    s.add(
        '<rect x="240" y="1215" width="620" height="58" rx="29" fill="rgba(255,255,255,0.1)" stroke="rgba(255,255,255,0.45)" stroke-width="4"/>'
        f'<rect id="{s.id("meter")}" x="252" y="1227" width="460" height="34" rx="17" fill="{HEX_GREEN}" {s.glow}/>'
        f'<circle cx="205" cy="1244" r="42" fill="{HEX_GOLD}" stroke="#fef08a" stroke-width="5"/>'
    )
    s.text("rupee", 205, 1260, "₹", 48, (15, 23, 42), 900)
    s.text("steady", 550, 1335, "SAVINGS STEADY", 32, GREEN, 800)
    s.enter("meter", {"scaleX": 0.2, "transformOrigin": "0% 50%"}, at=0.4, dur=0.7)
    s.enter("steady", {"y": 15}, at=0.8, dur=0.4)
    s.loop("meter", {"opacity": 0.72}, cycle=0.7, at=1.2)
    return s.build()


def scene_4(p, d, a, sc):
    """14-23s CORE_EXPLANATION
    VO: Bengaluru draws nearly 47% of India's venture funding across 3,800 funded startups. Yet smaller budgets thrive by serving one neighborhood well.
    Direction: A funding pie ring fills to `47%` alongside `3,800+` startup nodes, then spotlights a single glowing neighborhood pin pulsing outward.
    """
    s = Scene(p, d, a)

    # Funding pie ring on top-left (fills to 47%)
    cx, cy, r = 320, 690, 155
    circ = 2 * math.pi * r
    target_offset = circ * (1.0 - 0.47)
    ring_svg = (
        f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="rgba(255,255,255,0.14)" stroke-width="34"/>'
        f'<circle id="{s.id("ring")}" cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{HEX_GOLD}" stroke-width="34" '
        f'stroke-linecap="round" stroke-dasharray="{circ:.1f}" stroke-dashoffset="{circ:.1f}" '
        f'transform="rotate(-90 {cx} {cy})" {s.glow}/>'
    )
    s.group("macro_ring", ring_svg)
    s.counter("pct", cx, cy + 24, 47, at=0.35, dur=max(1.2, d * 0.28), suffix="%", size=80, color=YEL)
    s.text("fund_lbl", cx, cy + 215, "INDIA VC", 30, WHITE, 800)
    s.from_to("ring", {"attr": {"stroke-dashoffset": circ}}, {"attr": {"stroke-dashoffset": target_offset}},
              at=0.35, dur=max(1.2, d * 0.28), ease="power2.out")
    s.enter("fund_lbl", {"y": 15}, at=0.5, dur=0.4)

    # 3,800+ startup nodes on top-right
    nodes = []
    offsets = [
        (-85, -75), (0, -95), (85, -70),
        (-110, 0), (-30, -15), (45, 10), (115, -5),
        (-75, 75), (15, 85), (95, 70),
    ]
    nx, ny = 760, 670
    for ox, oy in offsets:
        nodes.append(f'<line x1="{nx}" y1="{ny}" x2="{nx + ox}" y2="{ny + oy}" stroke="rgba(56,189,248,0.38)" stroke-width="3"/>')
        nodes.append(f'<circle cx="{nx + ox}" cy="{ny + oy}" r="14" fill="{HEX_BLUE}"/>')
    nodes.append(f'<circle cx="{nx}" cy="{ny}" r="24" fill="#fff" stroke="{HEX_BLUE}" stroke-width="6"/>')
    s.group("nodes", "".join(nodes))
    s.enter("nodes", {"scale": 0.3, "svgOrigin": f"{nx} {ny}"}, at=0.6, dur=0.7, ease="back.out(1.7)")
    s.counter("startups", nx, 845, 3800, at=0.8, dur=max(1.2, d * 0.28), suffix="+", size=68, color=BLUE)
    s.text("st_lbl", nx, 905, "STARTUPS", 30, WHITE, 800)
    s.enter("st_lbl", {"y": 15}, at=0.9, dur=0.4)

    # Second half: spotlight a single glowing neighborhood pin pulsing outward
    spot_at = d * 0.52
    for key in ("macro_ring", "pct", "fund_lbl", "nodes", "startups", "st_lbl"):
        s.to(key, {"opacity": 0.28}, at=spot_at, dur=0.5)

    px, py = 540, 1170
    s.add(f'<circle id="{s.id("pulse1")}" cx="{px}" cy="{py}" r="70" fill="none" stroke="{HEX_GREEN}" stroke-width="6" opacity="0"/>')
    s.add(f'<circle id="{s.id("pulse2")}" cx="{px}" cy="{py}" r="70" fill="none" stroke="{HEX_GREEN}" stroke-width="4" opacity="0"/>')
    pin_svg = (
        f'<path d="M{px} {py + 35} C{px} {py - 25} {px + 55} {py - 65} {px + 55} {py - 105} '
        f'A55 55 0 1 0 {px - 55} {py - 105} C{px - 55} {py - 65} {px} {py - 25} {px} {py + 35} Z" '
        f'fill="{HEX_GREEN}" stroke="#fff" stroke-width="7" {s.glow}/>'
        f'<circle cx="{px}" cy="{py - 105}" r="20" fill="{HEX_DARK}"/>'
    )
    s.group("spot_pin", pin_svg)
    s.text("hood", 540, 1310, "1 NEIGHBORHOOD", 40, GREEN, 900)

    s.enter("spot_pin", {"scale": 0.2, "svgOrigin": f"{px} {py}"}, at=spot_at, dur=0.55, ease="back.out(2.2)")
    s.enter("hood", {"y": 20}, at=spot_at + 0.25, dur=0.45)
    s.from_to("pulse1", {"scale": 0.6, "opacity": 0.9, "svgOrigin": f"{px} {py}"},
              {"scale": 2.4, "opacity": 0, "svgOrigin": f"{px} {py}", "repeat": 3}, at=spot_at + 0.3, dur=1.1, ease="power2.out")
    s.from_to("pulse2", {"scale": 0.6, "opacity": 0.7, "svgOrigin": f"{px} {py}"},
              {"scale": 2.0, "opacity": 0, "svgOrigin": f"{px} {py}", "repeat": 3}, at=spot_at + 0.75, dur=1.1, ease="power2.out")
    return s.build()


def scene_5(p, d, a, sc):
    """23-29s THE_BIG_REVEAL
    VO: Here's the twist: skip the costly storefront. Under ₹2,00,000, cloud kitchens and tiffin subscriptions win.
    Direction: A pricey high-street shopfront slides away and transforms into a compact cloud-kitchen icon and stacked tiffin boxes under `₹2,00,000`.
    """
    s = Scene(p, d, a)

    # Pricey high-street shopfront
    shop = (
        '<rect x="310" y="640" width="460" height="360" rx="18" fill="rgba(30,41,59,0.9)" stroke="rgba(255,255,255,0.75)" stroke-width="8"/>'
        '<path d="M290 640 L330 560 H750 L790 640 Z" fill="#ef4444" stroke="#fff" stroke-width="6"/>'
        '<rect x="355" y="700" width="230" height="190" rx="10" fill="rgba(239,68,68,0.18)" stroke="#fca5a5" stroke-width="5"/>'
        '<rect x="625" y="740" width="100" height="260" rx="8" fill="rgba(255,255,255,0.15)" stroke="#fff" stroke-width="5"/>'
    )
    s.group("shop", shop)
    s.text("rent", 470, 808, "HIGH RENT", 34, RED, 900)
    s.add(f'<g id="{s.id("cross")}">'
          f'<line x1="270" y1="540" x2="810" y2="1020" stroke="{HEX_RED}" stroke-width="18" stroke-linecap="round"/>'
          f'<line x1="810" y1="540" x2="270" y2="1020" stroke="{HEX_RED}" stroke-width="18" stroke-linecap="round"/>'
          f'</g>')

    s.enter("shop", {"y": 30}, at=0.1, dur=0.4)
    s.enter("rent", {"opacity": 0}, at=0.25, dur=0.25)
    s.enter("cross", {"scale": 0.3, "svgOrigin": "540 780"}, at=0.75, dur=0.35, ease="back.out(2.5)")

    swap_at = max(1.4, d * 0.36)
    for key in ("shop", "rent", "cross"):
        s.to(key, {"x": -720, "opacity": 0}, at=swap_at, dur=0.55, ease="power2.in")

    # Compact cloud-kitchen icon (left)
    cloud = (
        f'<path d="M250 860 H470 A62 62 0 0 0 460 738 A90 90 0 0 0 288 725 A68 68 0 0 0 250 860 Z" '
        f'fill="rgba(56,189,248,0.22)" stroke="{HEX_BLUE}" stroke-width="10" {s.glow}/>'
        f'<path d="M320 795 Q310 770 322 745 M360 795 Q350 770 362 745 M400 795 Q390 770 402 745" '
        f'fill="none" stroke="{HEX_GOLD}" stroke-width="7" stroke-linecap="round"/>'
    )
    s.group("cloud", cloud)

    # Stacked 3-tier tiffin boxes (right)
    tiffin = (
        f'<path d="M645 690 V645 H795 V690" fill="none" stroke="#e2e8f0" stroke-width="8" stroke-linecap="round"/>'
        f'<rect x="655" y="690" width="130" height="62" rx="12" fill="#34d399" stroke="#fff" stroke-width="5"/>'
        f'<rect x="655" y="762" width="130" height="62" rx="12" fill="#fbbf24" stroke="#fff" stroke-width="5"/>'
        f'<rect x="655" y="834" width="130" height="62" rx="12" fill="#38bdf8" stroke="#fff" stroke-width="5"/>'
    )
    s.group("tiffin", tiffin)

    # Budget badge under ₹2,00,000
    s.add(f'<rect id="{s.id("pill")}" x="290" y="1030" width="500" height="106" rx="53" fill="rgba(52,211,153,0.18)" stroke="{HEX_GREEN}" stroke-width="6" {s.glow}/>')
    s.text("cap", 540, 1100, "UNDER ₹2,00,000", 46, WHITE, 900)

    in_at = swap_at + 0.35
    s.enter("cloud", {"scale": 0.3, "svgOrigin": "360 780"}, at=in_at, dur=0.5, ease="back.out(2)")
    s.enter("tiffin", {"scale": 0.3, "svgOrigin": "720 780"}, at=in_at + 0.15, dur=0.5, ease="back.out(2)")
    s.enter("pill", {"scaleX": 0.2, "svgOrigin": "540 1083"}, at=in_at + 0.3, dur=0.45)
    s.enter("cap", {"opacity": 0}, at=in_at + 0.4, dur=0.35)
    s.loop("cloud", {"y": -14}, cycle=0.8, at=in_at + 0.6)
    s.loop("tiffin", {"y": 10}, cycle=0.75, at=in_at + 0.7)
    return s.build()


def scene_6(p, d, a, sc):
    """29-34s REAL_WORLD_APPLICATION
    VO: Start with two apartment clusters, test demand on WhatsApp, then scale from your profits.
    Direction: Two apartment cluster pins link via chat bubbles into a growing upward profit bar chart.
    """
    s = Scene(p, d, a)

    # Two apartment cluster pins on the left
    for idx, (cx, cy, lbl) in enumerate(((210, 670, "CLUSTER 1"), (210, 1020, "CLUSTER 2"))):
        pin = (
            f'<circle cx="{cx}" cy="{cy}" r="78" fill="rgba(56,189,248,0.18)" stroke="{HEX_BLUE}" stroke-width="7"/>'
            f'<rect x="{cx - 32}" y="{cy - 34}" width="28" height="62" rx="4" fill="#fff"/>'
            f'<rect x="{cx + 4}" y="{cy - 18}" width="28" height="46" rx="4" fill="{HEX_BLUE}"/>'
        )
        s.group(f"cl{idx}", pin)
        s.text(f"clt{idx}", cx, cy + 118, lbl, 26, WHITE, 800)
        s.enter(f"cl{idx}", {"scale": 0.2, "svgOrigin": f"{cx} {cy}"}, at=0.1 + idx * 0.2, dur=0.45, ease="back.out(2)")
        s.enter(f"clt{idx}", {"y": 12}, at=0.25 + idx * 0.2, dur=0.35)

    # Links from clusters to WhatsApp-style chat bubble
    s.add(
        f'<path id="{s.id("l1")}" d="M288 670 Q370 730 415 805" fill="none" stroke="{HEX_GREEN}" stroke-width="7" stroke-dasharray="200" stroke-dashoffset="200"/>'
        f'<path id="{s.id("l2")}" d="M288 1020 Q370 960 415 885" fill="none" stroke="{HEX_GREEN}" stroke-width="7" stroke-dasharray="200" stroke-dashoffset="200"/>'
    )
    s.draw("l1", 200, at=0.55, dur=0.5)
    s.draw("l2", 200, at=0.65, dur=0.5)

    # Chat bubble in the middle
    chat = (
        f'<path d="M415 785 H565 A24 24 0 0 1 589 809 V885 A24 24 0 0 1 565 909 H465 L425 940 V909 H415 A24 24 0 0 1 391 885 V809 A24 24 0 0 1 415 785 Z" '
        f'fill="rgba(52,211,153,0.22)" stroke="{HEX_GREEN}" stroke-width="7" {s.glow}/>'
        f'<circle cx="452" cy="847" r="10" fill="#fff"/>'
        f'<circle cx="490" cy="847" r="10" fill="#fff"/>'
        f'<circle cx="528" cy="847" r="10" fill="#fff"/>'
    )
    s.group("chat", chat)
    s.enter("chat", {"scale": 0.2, "svgOrigin": "490 847"}, at=0.9, dur=0.45, ease="back.out(2.2)")
    s.loop("chat", {"scale": 1.07, "svgOrigin": "490 847"}, cycle=0.65, at=1.5)

    # Link from chat bubble to profit bar chart
    s.add(f'<path id="{s.id("l3")}" d="M589 847 H655" fill="none" stroke="{HEX_GOLD}" stroke-width="8" stroke-dasharray="90" stroke-dashoffset="90"/>')
    s.draw("l3", 90, at=1.25, dur=0.35)

    # Growing upward profit bar chart on the right
    s.add('<line x1="655" y1="1080" x2="965" y2="1080" stroke="rgba(255,255,255,0.6)" stroke-width="6" stroke-linecap="round"/>')
    bars = [(675, 960, 120, HEX_BLUE), (745, 880, 200, HEX_GREEN), (815, 770, 310, HEX_GREEN), (885, 650, 430, HEX_GOLD)]
    for i, (bx, by, bh, col) in enumerate(bars):
        s.add(f'<rect id="{s.id(f"b{i}")}" x="{bx}" y="{by}" width="52" height="{bh}" rx="10" fill="{col}"/>')
        s.enter(f"b{i}", {"scaleY": 0, "transformOrigin": "50% 100%"}, at=1.45 + i * 0.22, dur=0.45, ease="power3.out")

    s.arrow("up", 675, 890, 920, 585, color=YEL, width=10)
    s.enter("up", {"scale": 0.2, "svgOrigin": "795 735"}, at=2.1, dur=0.45)
    s.text("profit", 810, 1140, "PROFIT SCALE", 30, YEL, 900)
    s.enter("profit", {"y": 15}, at=2.2, dur=0.35)
    s.loop("up", {"y": -10}, cycle=0.6, at=2.6)
    return s.build()
