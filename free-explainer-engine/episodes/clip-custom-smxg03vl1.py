"""Bespoke animations for clip-custom-smxg03vl1: How to Invest 50 Lakhs for Cash Flow in Bengaluru

One function per scene, written from that scene's visual direction. Kit and rules: engine/visuals/kit.py
"""
from engine.visuals.kit import BLUE, GREEN, ORANGE, RED, WHITE, YEL, Scene, math  # noqa: F401

HEX_GREEN = "#34d399"
HEX_RED = "#ef4444"
HEX_ORANGE = "#f97316"
HEX_GOLD = "#fbbf24"
HEX_BLUE = "#60a5fa"


def _coin_stack(s: Scene, key: str, cx: float, bottom_y: float, count: int = 7, w: float = 150, h: float = 26, gap: float = 20):
    """Draw a stack of gold coins with individual ids `key-c0`..`key-c{count-1}`."""
    parts = []
    for i in range(count):
        cy = bottom_y - i * gap
        parts.append(
            f'<g id="{s.id(f"{key}-c{i}")}">'
            f'<ellipse cx="{cx}" cy="{cy + 6:.0f}" rx="{w / 2:.0f}" ry="{h / 2:.0f}" fill="#b45309"/>'
            f'<ellipse cx="{cx}" cy="{cy:.0f}" rx="{w / 2:.0f}" ry="{h / 2:.0f}" fill="{HEX_GOLD}" stroke="#fef3c7" stroke-width="3"/>'
            f'</g>'
        )
    s.add(f'<g id="{s.id(key)}">{"".join(parts)}</g>')


def scene_1(p, d, a, sc):
    """0-4s HOOK
    VO: 50 lakhs in Bengaluru will not buy cash flow if you burn it on rent.
    Direction: A stack of coins labeled `50 lakhs` slides toward a glowing storefront, then drains downward through a rent slot.
    """
    s = Scene(p, d, a)
    # Glowing storefront on the right
    s.add(
        f'<g id="{s.id("shop")}">'
        f'<rect x="610" y="560" width="320" height="330" rx="18" fill="rgba(251,191,36,0.12)" stroke="{HEX_GOLD}" stroke-width="6" {s.glow}/>'
        f'<path d="M590 560 L950 560 L925 635 L615 635 Z" fill="{HEX_RED}" stroke="#fff" stroke-width="4"/>'
        f'<rect x="650" y="670" width="120" height="120" rx="10" fill="rgba(254,243,199,0.28)" stroke="#fef3c7" stroke-width="4"/>'
        f'<rect x="800" y="670" width="90" height="220" rx="8" fill="rgba(254,243,199,0.2)" stroke="#fef3c7" stroke-width="4"/>'
        f'</g>'
    )
    # Rent slot below storefront
    s.add(
        f'<g id="{s.id("slot")}">'
        f'<rect x="590" y="960" width="360" height="36" rx="18" fill="#0f172a" stroke="{HEX_RED}" stroke-width="6"/>'
        f'<rect x="620" y="972" width="300" height="12" rx="6" fill="#020617"/>'
        f'</g>'
    )
    s.text("rent-lbl", 770, 1055, "RENT", 42, RED, 900)

    # Coin stack on the left
    _coin_stack(s, "coins", 220, 910, count=7, w=150, h=28, gap=24)
    s.text("lbl50", 220, 640, "50 LAKHS", 44, YEL, 900)

    s.enter("shop", {"scale": 0.85, "svgOrigin": "770 725"}, at=0.05, dur=0.4)
    s.enter("slot", {"scaleX": 0.2, "svgOrigin": "770 978"}, at=0.15, dur=0.35)
    s.enter("rent-lbl", {"opacity": 0}, at=0.25, dur=0.3)
    s.enter("coins", {"x": -120}, at=0.1, dur=0.4)
    s.enter("lbl50", {"y": 30}, at=0.15, dur=0.35)

    # Slide stack toward storefront & rent slot
    slide_at = 0.55
    s.to("coins", {"x": 510}, at=slide_at, dur=0.75, ease="power2.inOut")
    s.to("lbl50", {"x": 510, "fill": HEX_RED}, at=slide_at, dur=0.75, ease="power2.inOut")

    # Drain coins one by one down through the rent slot
    drain_start = 1.4
    step = max(0.16, (d - drain_start - 0.5) / 7)
    for i in range(7):
        t = drain_start + (6 - i) * step
        s.to(f"coins-c{i}", {"y": 280, "opacity": 0}, at=t, dur=0.45, ease="power2.in")
    s.to("lbl50", {"y": 90, "opacity": 0.2}, at=drain_start + 0.4, dur=0.9)
    s.loop("shop", {"opacity": 0.72}, cycle=0.45, at=1.2)
    return s.build()


def scene_2(p, d, a, sc):
    """4-9s RELATABLE_CONNECTION
    VO: Prime streets demand huge deposits—locking up your money before your first customer walks in.
    Direction: A heavy padlock snaps shut on a vault of coins as a calendar flips past empty days outside a shop door.
    """
    s = Scene(p, d, a)
    # Left: Vault of coins + heavy padlock
    s.add(
        f'<g id="{s.id("vault")}">'
        f'<rect x="120" y="640" width="380" height="440" rx="28" fill="rgba(30,41,59,0.9)" stroke="#94a3b8" stroke-width="10"/>'
        f'<rect x="155" y="680" width="310" height="360" rx="16" fill="rgba(15,23,42,0.95)" stroke="#475569" stroke-width="4"/>'
        f'</g>'
    )
    _coin_stack(s, "vcoins", 310, 990, count=6, w=170, h=28, gap=24)
    s.text("locked-lbl", 310, 1150, "DEPOSIT LOCKED", 38, RED, 900)

    # Padlock (shackle + body) centered over vault
    s.add(
        f'<path id="{s.id("shackle")}" d="M250 830 V755 A60 60 0 0 1 370 755 V830" '
        f'fill="none" stroke="#e2e8f0" stroke-width="22" stroke-linecap="round"/>'
    )
    s.add(
        f'<g id="{s.id("lockbody")}">'
        f'<rect x="225" y="820" width="170" height="145" rx="22" fill="{HEX_RED}" stroke="#fff" stroke-width="6"/>'
        f'<circle cx="310" cy="882" r="18" fill="#0f172a"/>'
        f'<rect x="302" y="892" width="16" height="38" rx="6" fill="#0f172a"/>'
        f'</g>'
    )
    s.add(f'<circle id="{s.id("snap-ring")}" cx="310" cy="890" r="90" fill="none" stroke="{HEX_GOLD}" stroke-width="8" opacity="0"/>')

    # Right: Calendar + empty shop door
    s.add(
        f'<g id="{s.id("cal")}">'
        f'<rect x="640" y="540" width="280" height="240" rx="20" fill="#1e293b" stroke="#e2e8f0" stroke-width="6"/>'
        f'<rect x="640" y="540" width="280" height="62" rx="18" fill="{HEX_RED}"/>'
        f'</g>'
    )
    s.text("cal-hdr", 780, 584, "EMPTY DAYS", 30, WHITE, 900)
    s.text("day1", 780, 715, "DAY 1", 56, WHITE, 900)
    s.text("day15", 780, 715, "DAY 15", 56, YEL, 900)
    s.text("day30", 780, 715, "DAY 30", 56, RED, 900)
    s.set("day15", {"opacity": 0}, 0).set("day30", {"opacity": 0}, 0)

    # Empty shop door below calendar
    s.add(
        f'<g id="{s.id("door")}">'
        f'<rect x="675" y="860" width="210" height="290" rx="14" fill="rgba(15,23,42,0.85)" stroke="#64748b" stroke-width="6"/>'
        f'<circle cx="850" cy="1010" r="10" fill="#94a3b8"/>'
        f'<ellipse id="{s.id("mat")}" cx="780" cy="1185" rx="115" ry="18" fill="rgba(148,163,184,0.25)"/>'
        f'</g>'
    )
    s.text("zero-cust", 780, 1255, "0 CUSTOMERS", 36, WHITE, 800)

    s.enter("vault", {"x": -60}, at=0.1, dur=0.45)
    s.enter("vcoins", {"y": 30}, at=0.15, dur=0.4)
    s.enter("lockbody", {"scale": 0.6, "svgOrigin": "310 890"}, at=0.25, dur=0.35)
    s.enter("shackle", {"y": -55}, at=0.25, dur=0.35)
    s.enter("cal", {"x": 60}, at=0.2, dur=0.4)
    s.enter("cal-hdr", {"opacity": 0}, at=0.25, dur=0.3)
    s.enter("day1", {"opacity": 0}, at=0.3, dur=0.3)
    s.enter("door", {"y": 40}, at=0.3, dur=0.45)
    s.enter("zero-cust", {"opacity": 0}, at=0.45, dur=0.35)
    s.enter("locked-lbl", {"opacity": 0}, at=0.85, dur=0.35)

    # Padlock snaps shut
    snap_at = 0.85
    s.to("shackle", {"y": 46}, at=snap_at, dur=0.22, ease="power3.in")
    s.from_to("snap-ring", {"scale": 0.4, "opacity": 1, "svgOrigin": "310 890"},
              {"scale": 1.8, "opacity": 0, "svgOrigin": "310 890"}, at=snap_at + 0.18, dur=0.45)
    s.to("vcoins", {"opacity": 0.35}, at=snap_at + 0.2, dur=0.4)

    # Calendar flips past empty days
    s.to("day1", {"opacity": 0, "y": -20}, at=1.6, dur=0.2)
    s.from_to("day15", {"opacity": 0, "y": 25}, {"opacity": 1, "y": 0}, at=1.75, dur=0.25)
    s.to("day15", {"opacity": 0, "y": -20}, at=2.8, dur=0.2)
    s.from_to("day30", {"opacity": 0, "y": 25}, {"opacity": 1, "y": 0}, at=2.95, dur=0.25)
    s.loop("zero-cust", {"opacity": 0.35}, cycle=0.55, at=2.2)
    return s.build()


def scene_3(p, d, a, sc):
    """9-14s CURIOSITY_BUILD_UP
    VO: So where should 50 lakhs actually go to build steady monthly cash flow?
    Direction: A `50 lakhs` coin stack pauses at a fork in the road, with arrows splitting toward a high-rent shop and a compact hub.
    """
    s = Scene(p, d, a)
    # Road stem + fork paths
    s.add(
        f'<path id="{s.id("road-stem")}" d="M540 1390 L540 1010" stroke="#334155" stroke-width="54" stroke-linecap="round"/>'
        f'<path id="{s.id("road-l")}" d="M540 1010 Q410 850 250 710" fill="none" stroke="#334155" stroke-width="42" stroke-linecap="round"/>'
        f'<path id="{s.id("road-r")}" d="M540 1010 Q670 850 830 710" fill="none" stroke="#334155" stroke-width="42" stroke-linecap="round"/>'
    )
    # Animated directional arrows on the fork
    s.add(
        f'<path id="{s.id("arr-l")}" d="M540 1010 Q410 850 265 722" fill="none" stroke="{HEX_RED}" stroke-width="10" '
        f'stroke-linecap="round" stroke-dasharray="420" stroke-dashoffset="420"/>'
        f'<path id="{s.id("arr-r")}" d="M540 1010 Q670 850 815 722" fill="none" stroke="{HEX_GREEN}" stroke-width="12" '
        f'stroke-linecap="round" stroke-dasharray="420" stroke-dashoffset="420" {s.glow}/>'
    )

    # Left destination: High-rent shop
    s.add(
        f'<g id="{s.id("high-shop")}">'
        f'<rect x="130" y="510" width="240" height="175" rx="18" fill="rgba(239,68,68,0.14)" stroke="{HEX_RED}" stroke-width="6"/>'
        f'<rect x="165" y="555" width="75" height="75" rx="8" fill="rgba(239,68,68,0.28)"/>'
        f'<rect x="260" y="555" width="75" height="130" rx="8" fill="rgba(239,68,68,0.28)"/>'
        f'</g>'
    )
    s.text("lbl-high", 250, 475, "HIGH-RENT SHOP", 34, RED, 900)

    # Right destination: Compact hub
    s.add(
        f'<g id="{s.id("hub")}">'
        f'<rect x="710" y="510" width="240" height="175" rx="18" fill="rgba(52,211,153,0.16)" stroke="{HEX_GREEN}" stroke-width="6" {s.glow}/>'
        f'<rect x="750" y="555" width="160" height="36" rx="8" fill="{HEX_GREEN}" opacity="0.65"/>'
        f'<rect x="750" y="610" width="100" height="36" rx="8" fill="{HEX_GREEN}" opacity="0.45"/>'
        f'</g>'
    )
    s.text("lbl-hub", 830, 475, "COMPACT HUB", 34, GREEN, 900)

    # 50 lakhs coin stack at the bottom of the road
    _coin_stack(s, "stack", 540, 1340, count=6, w=140, h=24, gap=20)
    s.text("lbl50", 540, 1410, "50 LAKHS", 44, YEL, 900)

    s.enter("road-stem", {"opacity": 0}, at=0.05, dur=0.35)
    s.enter("road-l", {"opacity": 0}, at=0.15, dur=0.35)
    s.enter("road-r", {"opacity": 0}, at=0.15, dur=0.35)
    s.enter("high-shop", {"scale": 0.7, "svgOrigin": "250 595"}, at=0.25, dur=0.4)
    s.enter("hub", {"scale": 0.7, "svgOrigin": "830 595"}, at=0.3, dur=0.4)
    s.enter("lbl-high", {"opacity": 0}, at=0.3, dur=0.3)
    s.enter("lbl-hub", {"opacity": 0}, at=0.35, dur=0.3)
    s.enter("stack", {"y": 60}, at=0.15, dur=0.4)
    s.enter("lbl50", {"opacity": 0}, at=0.2, dur=0.35)

    # Coin stack moves up to the fork and pauses
    s.to("stack", {"y": -200}, at=0.6, dur=0.85, ease="power2.out")
    s.to("lbl50", {"y": -200}, at=0.6, dur=0.85, ease="power2.out")

    # Arrows split toward both options
    s.draw("arr-l", 420, at=1.55, dur=0.9)
    s.draw("arr-r", 420, at=1.75, dur=0.9)

    # Question mark / hub pulse at the end
    s.to("high-shop", {"opacity": 0.45}, at=2.7, dur=0.5)
    s.loop("hub", {"scale": 1.07, "svgOrigin": "830 595"}, cycle=0.65, at=2.6)
    s.loop("stack", {"y": -212}, cycle=0.7, at=1.5)
    return s.build()


def scene_4(p, d, a, sc):
    """14-23s CORE_EXPLANATION
    VO: First, cap setup and deposits near 35 lakhs. Keep 15 lakhs as a six-month cash buffer so slow weeks never sink you.
    Direction: The stack splits into `35 lakhs` for setup gear and `15 lakhs` inside a shield-shaped `6 months` buffer meter that stays green.
    """
    s = Scene(p, d, a)
    # Initial 50 lakhs stack at top center
    _coin_stack(s, "main", 540, 620, count=6, w=150, h=24, gap=20)
    s.text("top50", 540, 465, "50 LAKHS", 48, YEL, 900)

    # Left: 35 lakhs setup & deposits
    s.add(
        f'<g id="{s.id("setup-box")}">'
        f'<rect x="110" y="760" width="370" height="390" rx="26" fill="rgba(96,165,250,0.12)" stroke="{HEX_BLUE}" stroke-width="6"/>'
        f'<circle cx="295" cy="915" r="58" fill="none" stroke="{HEX_BLUE}" stroke-width="14" stroke-dasharray="28 16"/>'
        f'<circle cx="295" cy="915" r="22" fill="{HEX_BLUE}"/>'
        f'</g>'
    )
    s.counter("c35", 295, 835, 35, at=1.1, dur=1.4, suffix=" LAKHS", size=48, color=BLUE)
    s.text("setup-lbl", 295, 1085, "SETUP + DEPOSITS", 32, WHITE, 800)
    s.set("c35", {"opacity": 0}, 0)

    # Right: Shield-shaped 6-month buffer meter (15 lakhs)
    shield_path = "M785 735 L955 795 V950 C955 1075 875 1160 785 1205 C695 1160 615 1075 615 950 V795 Z"
    s.define(f'<clipPath id="{s.id("shield-clip")}"><path d="{shield_path}"/></clipPath>')
    s.add(
        f'<g id="{s.id("shield-grp")}">'
        f'<path d="{shield_path}" fill="rgba(52,211,153,0.1)" stroke="{HEX_GREEN}" stroke-width="8" {s.glow}/>'
        f'<g clip-path="url(#{s.id("shield-clip")})">'
        f'<rect id="{s.id("buf-fill")}" x="615" y="735" width="340" height="470" fill="rgba(52,211,153,0.45)"/>'
        f'</g>'
        f'</g>'
    )
    s.counter("c15", 785, 920, 15, at=3.2, dur=1.4, suffix=" LAKHS", size=48, color=YEL)
    s.text("buf-lbl", 785, 985, "6 MONTHS", 38, GREEN, 900)
    s.text("buf-sub", 785, 1035, "CASH BUFFER", 28, WHITE, 800)
    s.set("c15", {"opacity": 0}, 0)

    # Slow-weeks wave at bottom
    s.add(
        f'<path id="{s.id("wave")}" d="M120 1320 Q330 1270 540 1320 T960 1320" '
        f'fill="none" stroke="{HEX_ORANGE}" stroke-width="10" stroke-linecap="round"/>'
    )
    s.text("slow-lbl", 540, 1385, "SLOW WEEKS", 30, ORANGE, 800)

    s.enter("main", {"scale": 0.7, "svgOrigin": "540 560"}, at=0.1, dur=0.45)
    s.enter("top50", {"opacity": 0}, at=0.15, dur=0.35)

    # Split into left & right
    s.to("main", {"opacity": 0.25, "scale": 0.75, "svgOrigin": "540 560"}, at=0.9, dur=0.5)
    s.enter("setup-box", {"x": -50}, at=0.9, dur=0.55)
    s.to("c35", {"opacity": 1}, at=1.0, dur=0.25)
    s.enter("setup-lbl", {"opacity": 0}, at=1.2, dur=0.4)

    s.enter("shield-grp", {"x": 50}, at=2.8, dur=0.6)
    s.to("c15", {"opacity": 1}, at=3.05, dur=0.25)
    s.from_to("buf-fill", {"scaleY": 0.05, "transformOrigin": "50% 100%"},
              {"scaleY": 0.85, "transformOrigin": "50% 100%"}, at=3.3, dur=1.8, ease="power2.out")
    s.enter("buf-lbl", {"opacity": 0}, at=3.6, dur=0.4)
    s.enter("buf-sub", {"opacity": 0}, at=3.8, dur=0.4)

    # Slow weeks wave enters and ripples while shield stays green
    s.enter("wave", {"opacity": 0, "y": 40}, at=5.0, dur=0.5)
    s.enter("slow-lbl", {"opacity": 0}, at=5.2, dur=0.4)
    s.loop("wave", {"y": -18}, cycle=0.75, at=5.4)
    s.loop("shield-grp", {"scale": 1.04, "svgOrigin": "785 970"}, cycle=0.8, at=5.2)
    return s.build()


def scene_5(p, d, a, sc):
    """23-29s THE_BIG_REVEAL
    VO: Here's the secret: pick daily-repeat services like cloud kitchens or B2B laundry, where customers pay upfront.
    Direction: A cloud kitchen pan and a laundry drum spin together, sending a steady stream of coins into a wallet before bills leave.
    """
    s = Scene(p, d, a)
    # Top-left: Cloud kitchen pan
    s.add(
        f'<g id="{s.id("pan")}">'
        f'<ellipse cx="280" cy="680" rx="115" ry="42" fill="#334155" stroke="#e2e8f0" stroke-width="6"/>'
        f'<ellipse cx="280" cy="672" rx="90" ry="26" fill="#1e293b"/>'
        f'<rect x="385" y="668" width="105" height="22" rx="11" fill="#94a3b8"/>'
        f'<circle cx="255" cy="670" r="14" fill="{HEX_ORANGE}"/>'
        f'<circle cx="300" cy="675" r="11" fill="{HEX_GOLD}"/>'
        f'</g>'
    )
    s.text("kit-lbl", 280, 560, "CLOUD KITCHEN", 34, ORANGE, 900)

    # Top-right: B2B laundry drum
    s.add(
        f'<g id="{s.id("washer")}">'
        f'<rect x="650" y="585" width="230" height="230" rx="28" fill="rgba(96,165,250,0.14)" stroke="#e2e8f0" stroke-width="7"/>'
        f'<circle cx="765" cy="700" r="78" fill="#0f172a" stroke="{HEX_BLUE}" stroke-width="8"/>'
        f'</g>'
    )
    s.add(
        f'<g id="{s.id("drum")}">'
        f'<circle cx="765" cy="700" r="56" fill="none" stroke="{HEX_BLUE}" stroke-width="6" stroke-dasharray="30 22"/>'
        f'<path d="M765 650 L765 750 M715 700 L815 700" stroke="{HEX_BLUE}" stroke-width="6" stroke-linecap="round"/>'
        f'</g>'
    )
    s.text("lau-lbl", 765, 560, "B2B LAUNDRY", 34, BLUE, 900)

    # Bottom-center: Wallet receiving coins
    s.add(
        f'<g id="{s.id("wallet")}">'
        f'<rect x="365" y="1095" width="350" height="220" rx="28" fill="rgba(52,211,153,0.18)" stroke="{HEX_GREEN}" stroke-width="8" {s.glow}/>'
        f'<rect x="595" y="1175" width="135" height="62" rx="14" fill="#0f172a" stroke="{HEX_GREEN}" stroke-width="6"/>'
        f'<circle cx="635" cy="1206" r="12" fill="{HEX_GOLD}"/>'
        f'</g>'
    )
    s.text("wal-lbl", 540, 1375, "UPFRONT CASH", 38, GREEN, 900)

    # Stream of 6 coins flowing from pan & drum into wallet
    coin_ids = []
    for idx in range(6):
        cid = f"scoin-{idx}"
        coin_ids.append(cid)
        sx = 290 if idx % 2 == 0 else 765
        sy = 735 if idx % 2 == 0 else 790
        s.add(f'<circle id="{s.id(cid)}" cx="{sx}" cy="{sy}" r="22" fill="{HEX_GOLD}" stroke="#fef3c7" stroke-width="4" opacity="0"/>')

    # Small bills tag leaving wallet late in scene
    s.add(
        f'<g id="{s.id("bills")}">'
        f'<rect x="740" y="1165" width="150" height="64" rx="14" fill="rgba(239,68,68,0.22)" stroke="{HEX_RED}" stroke-width="5"/>'
        f'</g>'
    )
    s.text("bills-txt", 815, 1208, "BILLS", 30, RED, 900)
    s.set("bills", {"opacity": 0}, 0).set("bills-txt", {"opacity": 0}, 0)

    s.enter("pan", {"x": -60}, at=0.1, dur=0.4)
    s.enter("kit-lbl", {"opacity": 0}, at=0.15, dur=0.35)
    s.enter("washer", {"x": 60}, at=0.2, dur=0.4)
    s.enter("drum", {"scale": 0.4, "svgOrigin": "765 700"}, at=0.25, dur=0.4)
    s.enter("lau-lbl", {"opacity": 0}, at=0.25, dur=0.35)
    s.enter("wallet", {"y": 50}, at=0.3, dur=0.45)
    s.enter("wal-lbl", {"opacity": 0}, at=0.4, dur=0.35)

    # Spin drum & toss pan
    s.to("drum", {"rotation": 720, "svgOrigin": "765 700"}, at=0.5, dur=d - 0.6, ease="none")
    s.loop("pan", {"rotation": -8, "svgOrigin": "280 680"}, cycle=0.45, at=0.5)

    # Coins stream into wallet
    for idx, cid in enumerate(coin_ids):
        sx = 290 if idx % 2 == 0 else 765
        dx = 540 - sx
        dy = 1130 - (735 if idx % 2 == 0 else 790)
        t = 0.75 + idx * 0.55
        if t < d - 0.6:
            s.from_to(cid, {"x": 0, "y": 0, "opacity": 1, "scale": 1},
                      {"x": dx, "y": dy, "opacity": 0.15, "scale": 0.75}, at=t, dur=0.65, ease="power2.in")
            s.from_to("wallet", {"scale": 1, "svgOrigin": "540 1205"},
                      {"scale": 1.05, "svgOrigin": "540 1205"}, at=t + 0.55, dur=0.15)

    # Bills leave after cash arrives
    bill_t = max(2.8, d * 0.72)
    s.from_to("bills", {"x": -120, "opacity": 0}, {"x": 50, "opacity": 1}, at=bill_t, dur=0.8)
    s.from_to("bills-txt", {"x": -120, "opacity": 0}, {"x": 50, "opacity": 1}, at=bill_t, dur=0.8)
    return s.build()


def scene_6(p, d, a, sc):
    """29-34s REAL_WORLD_APPLICATION
    VO: In dense Bengaluru tech hubs, low-rent delivery or subscription models turn inventory into cash fast.
    Direction: On a simplified Bengaluru grid of dense apartment and office blocks, delivery pins pulse outward and loop cash back to a central hub.
    """
    s = Scene(p, d, a)
    # Simplified Bengaluru street grid
    grid_lines = []
    for gx in (240, 440, 640, 840):
        grid_lines.append(f'<line x1="{gx}" y1="490" x2="{gx}" y2="1320" stroke="rgba(148,163,184,0.2)" stroke-width="4"/>')
    for gy in (560, 740, 920, 1100, 1280):
        grid_lines.append(f'<line x1="140" y1="{gy}" x2="940" y2="{gy}" stroke="rgba(148,163,184,0.2)" stroke-width="4"/>')
    s.add(f'<g id="{s.id("grid")}">{"".join(grid_lines)}</g>')

    # Dense apartment & office blocks around the grid
    blocks = [
        (170, 520, 130, 110), (770, 520, 140, 110),
        (170, 1130, 130, 120), (770, 1130, 140, 120),
        (485, 510, 110, 85), (485, 1210, 110, 85),
    ]
    b_svg = "".join(
        f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="12" fill="rgba(96,165,250,0.16)" stroke="#64748b" stroke-width="4"/>'
        for bx, by, bw, bh in blocks
    )
    s.add(f'<g id="{s.id("blocks")}">{b_svg}</g>')

    # Central compact hub
    s.add(
        f'<g id="{s.id("hub")}">'
        f'<circle cx="540" cy="920" r="78" fill="rgba(52,211,153,0.22)" stroke="{HEX_GREEN}" stroke-width="7" {s.glow}/>'
        f'</g>'
    )
    s.text("hub-lbl", 540, 932, "HUB", 40, GREEN, 900)

    # 4 routes from hub to outer blocks + delivery pins + returning cash dots
    targets = [(235, 575), (840, 575), (235, 1190), (840, 1190)]
    for i, (tx, ty) in enumerate(targets):
        s.add(
            f'<line id="{s.id(f"rt-{i}")}" x1="540" y1="920" x2="{tx}" y2="{ty}" '
            f'stroke="{HEX_BLUE}" stroke-width="6" stroke-dasharray="520" stroke-dashoffset="520" stroke-linecap="round"/>'
        )
        s.add(f'<circle id="{s.id(f"pin-{i}")}" cx="{tx}" cy="{ty}" r="22" fill="{HEX_ORANGE}" stroke="#fff" stroke-width="4"/>')
        s.add(f'<circle id="{s.id(f"cash-{i}")}" cx="{tx}" cy="{ty}" r="18" fill="{HEX_GREEN}" stroke="#fff" stroke-width="3" opacity="0"/>')

    s.enter("grid", {"opacity": 0}, at=0.05, dur=0.35)
    s.enter("blocks", {"scale": 0.9, "svgOrigin": "540 920"}, at=0.15, dur=0.45)
    s.enter("hub", {"scale": 0.3, "svgOrigin": "540 920"}, at=0.25, dur=0.45, ease="back.out(2)")
    s.enter("hub-lbl", {"opacity": 0}, at=0.35, dur=0.3)

    for i, (tx, ty) in enumerate(targets):
        s.draw(f"rt-{i}", 520, at=0.55 + i * 0.12, dur=0.6)
        s.enter(f"pin-{i}", {"scale": 0.2, "svgOrigin": f"{tx} {ty}"}, at=0.95 + i * 0.12, dur=0.35, ease="back.out(2)")
        s.loop(f"pin-{i}", {"scale": 1.35, "svgOrigin": f"{tx} {ty}"}, cycle=0.55, at=1.35 + i * 0.1)
        # Cash dot loops back from block to central hub
        dx, dy = 540 - tx, 920 - ty
        s.from_to(f"cash-{i}", {"x": 0, "y": 0, "opacity": 1},
                  {"x": dx, "y": dy, "opacity": 0.2}, at=1.5 + i * 0.22, dur=0.9, ease="power2.inOut")
        if 2.7 + i * 0.22 < d - 0.5:
            s.from_to(f"cash-{i}", {"x": 0, "y": 0, "opacity": 1},
                      {"x": dx, "y": dy, "opacity": 0.2}, at=2.7 + i * 0.22, dur=0.9, ease="power2.inOut")

    s.loop("hub", {"scale": 1.08, "svgOrigin": "540 920"}, cycle=0.6, at=1.6)
    return s.build()


def scene_7(p, d, a, sc):
    """34-38s STRONG_CLOSING
    VO: Protect your buffer, skip vanity rent, and let repeat customers fund your cash flow.
    Direction: Next-episode card.
    """
    s = Scene(p, d, a)
    s.add(
        f'<g id="{s.id("card")}">'
        f'<rect x="140" y="610" width="800" height="580" rx="34" fill="rgba(30,41,59,0.9)" stroke="{HEX_GREEN}" stroke-width="6" {s.glow}/>'
        f'<rect x="355" y="675" width="370" height="58" rx="29" fill="rgba(52,211,153,0.2)" stroke="{HEX_GREEN}" stroke-width="3"/>'
        f'</g>'
    )
    s.text("badge", 540, 716, "NEXT EPISODE", 32, GREEN, 900)
    s.text("title1", 540, 860, "WHY MOST CAFES", 52, WHITE, 900)
    s.text("title2", 540, 935, "FAIL BEFORE MONTH 6", 42, YEL, 900)
    s.add(
        f'<g id="{s.id("play")}">'
        f'<circle cx="540" cy="1075" r="56" fill="{HEX_GREEN}"/>'
        f'<polygon points="524,1048 572,1075 524,1102" fill="#0f172a"/>'
        f'</g>'
    )

    s.enter("card", {"y": 60, "scale": 0.92, "svgOrigin": "540 900"}, at=0.1, dur=0.5)
    s.enter("badge", {"opacity": 0}, at=0.25, dur=0.35)
    s.enter("title1", {"y": 25}, at=0.4, dur=0.4)
    s.enter("title2", {"y": 25}, at=0.55, dur=0.4)
    s.enter("play", {"scale": 0.4, "svgOrigin": "540 1075"}, at=0.7, dur=0.45, ease="back.out(2)")
    s.loop("play", {"scale": 1.1, "svgOrigin": "540 1075"}, cycle=0.65, at=1.2)
    return s.build()
