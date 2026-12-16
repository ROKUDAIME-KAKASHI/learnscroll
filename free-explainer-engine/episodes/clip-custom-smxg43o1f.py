"""Bespoke animations for clip-custom-smxg43o1f: Best 50,000-Rupee Businesses in Bengaluru

One function per scene, written from that scene's visual direction. Kit and rules: engine/visuals/kit.py
"""
from engine.visuals.kit import BLUE, GREEN, ORANGE, RED, WHITE, YEL, Scene, math  # noqa: F401

HEX_YEL = "#facc15"
HEX_RED = "#ef4444"
HEX_BLUE = "#60a5fa"
HEX_GREEN = "#34d399"
HEX_ORANGE = "#fb923c"
HEX_DARK = "#0f172a"


def _coin_stack(s: Scene, key: str, cx: float, cy: float, count: int = 5, color: str = HEX_YEL):
    """Draw a neat stack of gold rupee coins centered horizontally at cx, base at cy."""
    inner = []
    for i in range(count):
        yy = cy - i * 24
        inner.append(
            f'<ellipse cx="{cx}" cy="{yy}" rx="68" ry="20" fill="#b45309" stroke="#fde047" stroke-width="3"/>'
            f'<ellipse cx="{cx}" cy="{yy - 7}" rx="68" ry="18" fill="{color}" stroke="#fef08a" stroke-width="2"/>'
        )
    inner.append(
        f'<text x="{cx}" y="{cy - (count - 1) * 24 - 2}" text-anchor="middle" '
        f'font-size="26" font-weight="900" fill="#78350f">₹</text>'
    )
    s.group(key, "".join(inner))


def scene_1(p, d, a, sc):
    """0-4s HOOK
    VO: 50,000 rupees won't even cover shop rent in Bengaluru—yet three businesses thrive on it.
    Direction: A stack of coins labeled `₹50,000` bounces off a tall commercial shopfront gate that locks shut, then splits into three glowing zero-rent service icons.
    """
    s = Scene(p, d, a)

    # Tall commercial shopfront on the right
    shop = (
        '<rect x="570" y="540" width="360" height="440" rx="18" fill="rgba(255,255,255,0.06)" '
        'stroke="rgba(255,255,255,0.85)" stroke-width="8"/>'
        '<path d="M550 540 L590 470 L910 470 L950 540 Z" fill="#ef4444" stroke="#fff" stroke-width="6"/>'
    )
    for k in range(6):
        yy = 590 + k * 56
        shop += f'<line x1="595" y1="{yy}" x2="905" y2="{yy}" stroke="rgba(148,163,184,0.65)" stroke-width="10" stroke-linecap="round"/>'
    s.group("shop", shop)
    s.enter("shop", {"y": -40}, at=0.05, dur=0.4)

    # Padlock slamming shut onto the shopfront
    lock = (
        '<path d="M715 735 V700 A35 35 0 0 1 785 700 V735" fill="none" stroke="#facc15" stroke-width="12" stroke-linecap="round"/>'
        '<rect x="695" y="735" width="110" height="90" rx="16" fill="#ef4444" stroke="#fff" stroke-width="6"/>'
        '<circle cx="750" cy="775" r="12" fill="#fff"/>'
    )
    s.group("lock", lock)
    s.set("lock", {"opacity": 0, "scale": 1.6, "svgOrigin": "750 760"}, 0)
    s.to("lock", {"opacity": 1, "scale": 1, "svgOrigin": "750 760"}, at=d * 0.25, dur=0.25, ease="back.out(2)")
    s.text("rent_lbl", 750, 910, "RENT LOCKED", 34, RED, 900)
    s.set("rent_lbl", {"opacity": 0}, 0)
    s.to("rent_lbl", {"opacity": 1}, at=d * 0.3, dur=0.2)

    # Stack of ₹50,000 coins on the left bouncing off the locked gate
    _coin_stack(s, "coins", 250, 880, count=5)
    s.text("c_lbl", 250, 690, "₹50,000", 52, YEL, 900)
    s.enter("coins", {"y": 60}, at=0.1, dur=0.35)
    s.enter("c_lbl", {"y": 30}, at=0.1, dur=0.35)

    hit_t = d * 0.36
    s.to("coins", {"x": 230}, at=0.35, dur=max(0.4, hit_t - 0.35), ease="power2.in")
    s.to("coins", {"x": 0}, at=hit_t, dur=0.45, ease="back.out(2)")

    # Splits into 3 glowing zero-rent service icons below (Tiffin, Digital, Events)
    split_t = d * 0.45
    badges = [
        ("b1", 230, 1200, HEX_GREEN, "TIFFIN",
         f'<rect x="{230 - 34}" y="{1200 - 26}" width="68" height="22" rx="6" fill="#34d399" stroke="#fff" stroke-width="4"/>'
         f'<rect x="{230 - 34}" y="{1200}" width="68" height="22" rx="6" fill="#34d399" stroke="#fff" stroke-width="4"/>'
         f'<path d="M{230 - 20} {1200 - 26} V{1200 - 38} H{230 + 20} V{1200 - 26}" fill="none" stroke="#fff" stroke-width="4"/>'),
        ("b2", 540, 1200, HEX_BLUE, "DIGITAL",
         f'<rect x="{540 - 38}" y="{1200 - 28}" width="76" height="48" rx="6" fill="none" stroke="#60a5fa" stroke-width="6"/>'
         f'<line x1="{540 - 48}" y1="{1200 + 28}" x2="{540 + 48}" y2="{1200 + 28}" stroke="#fff" stroke-width="6" stroke-linecap="round"/>'),
        ("b3", 850, 1200, HEX_ORANGE, "EVENTS",
         f'<path d="M{850 - 36} {1200 + 26} V{1200 - 6} A36 36 0 0 1 {850 + 36} {1200 - 6} V{1200 + 26}" fill="none" stroke="#fb923c" stroke-width="7" stroke-linecap="round"/>'
         f'<circle cx="850" cy="{1200 - 26}" r="10" fill="#facc15"/>'),
    ]
    for idx, (bk, bx, by, col, lbl, icon_svg) in enumerate(badges):
        s.add(f'<g id="{s.id(bk)}" {s.glow}>'
              f'<circle cx="{bx}" cy="{by}" r="76" fill="rgba(15,23,42,0.9)" stroke="{col}" stroke-width="6"/>'
              f'{icon_svg}</g>')
        s.text(f"{bk}_t", bx, by + 115, lbl, 30, WHITE, 800)
        s.enter(bk, {"scale": 0.2, "svgOrigin": f"{bx} {by}"}, at=split_t + idx * 0.08, dur=0.4, ease="back.out(2)")
        s.enter(f"{bk}_t", {"y": 20}, at=split_t + idx * 0.12, dur=0.3)
        s.loop(bk, {"scale": 1.08, "svgOrigin": f"{bx} {by}"}, cycle=0.75, at=split_t + 0.5 + idx * 0.08)

    return s.build()


def scene_2(p, d, a, sc):
    """4-9s RELATABLE_CONNECTION
    VO: Walk through Koramangala or Whitefield and you see why. Busy workers pay daily for convenience.
    Direction: An illustrated Bengaluru street skyline with metro pillars and PG buildings fills with commuters tapping phones as daily convenience icons float upward.
    """
    s = Scene(p, d, a)
    s.text("loc", 540, 490, "BENGALURU DEMAND", 40, YEL, 900)
    s.enter("loc", {"y": -20}, at=0.1, dur=0.4)

    # Metro elevated track + pillars
    metro = (
        '<rect x="60" y="650" width="960" height="28" rx="8" fill="rgba(148,163,184,0.45)" stroke="#94a3b8" stroke-width="4"/>'
        '<rect x="180" y="678" width="44" height="370" fill="rgba(148,163,184,0.35)"/>'
        '<rect x="518" y="678" width="44" height="370" fill="rgba(148,163,184,0.35)"/>'
        '<rect x="856" y="678" width="44" height="370" fill="rgba(148,163,184,0.35)"/>'
    )
    s.group("metro", metro)
    s.enter("metro", {"opacity": 0, "y": -20}, at=0.1, dur=0.45)

    # Metro train gliding across
    train = (
        '<rect x="100" y="592" width="280" height="54" rx="18" fill="#e2e8f0" stroke="#60a5fa" stroke-width="5"/>'
        '<rect x="120" y="608" width="50" height="22" rx="4" fill="#0f172a"/>'
        '<rect x="185" y="608" width="50" height="22" rx="4" fill="#0f172a"/>'
        '<rect x="250" y="608" width="50" height="22" rx="4" fill="#0f172a"/>'
        '<line x1="104" y1="636" x2="376" y2="636" stroke="#34d399" stroke-width="6"/>'
    )
    s.group("train", train)
    s.from_to("train", {"x": -220}, {"x": 580}, at=0.3, dur=max(2.5, d * 0.7), ease="power1.inOut")

    # PG buildings behind commuters
    pgs = ""
    for bx, bw, bh in ((90, 180, 290), (320, 170, 240), (600, 190, 310), (820, 170, 260)):
        by = 1048 - bh
        pgs += f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="10" fill="rgba(30,41,59,0.85)" stroke="rgba(255,255,255,0.35)" stroke-width="4"/>'
        for r in range(3):
            for c in range(2):
                pgs += f'<rect x="{bx + 28 + c * 68}" y="{by + 30 + r * 58}" width="38" height="32" rx="4" fill="rgba(250,204,21,0.45)"/>'
    pgs += '<line x1="50" y1="1048" x2="1030" y2="1048" stroke="rgba(255,255,255,0.5)" stroke-width="6"/>'
    s.group("pgs", pgs)
    s.enter("pgs", {"y": 40}, at=0.2, dur=0.5)

    # 3 Commuters tapping phones + floating convenience icons
    commuter_xs = [240, 540, 840]
    float_labels = [("TIFFIN", HEX_GREEN), ("COFFEE", HEX_ORANGE), ("SERVICES", HEX_BLUE)]
    for idx, cx in enumerate(commuter_xs):
        person = (
            f'<circle cx="{cx}" cy="1125" r="28" fill="#e2e8f0"/>'
            f'<path d="M{cx - 36} 1235 C{cx - 36} 1175 {cx + 36} 1175 {cx + 36} 1235 Z" fill="#60a5fa"/>'
            f'<rect x="{cx + 18}" y="1165" width="26" height="44" rx="5" fill="#0f172a" stroke="#facc15" stroke-width="4"/>'
        )
        pk = f"p{idx}"
        s.group(pk, person)
        s.enter(pk, {"y": 60}, at=0.4 + idx * 0.18, dur=0.45)

        # Floating convenience pill rising from each phone
        fk = f"fl{idx}"
        lbl, col = float_labels[idx]
        pill = (
            f'<rect x="{cx - 72}" y="1060" width="144" height="52" rx="26" fill="rgba(15,23,42,0.92)" stroke="{col}" stroke-width="4"/>'
            f'<text x="{cx}" y="1095" text-anchor="middle" font-size="24" font-weight="800" fill="{col}">{lbl}</text>'
        )
        s.group(fk, pill)
        s.set(fk, {"opacity": 0}, 0)
        t0 = 0.9 + idx * 0.25
        s.from_to(fk, {"y": 40, "opacity": 0}, {"y": -170, "opacity": 1}, at=t0, dur=1.1, ease="power2.out")
        s.loop(fk, {"y": -200}, cycle=0.8, at=t0 + 1.1)

    return s.build()


def scene_3(p, d, a, sc):
    """9-14s CURIOSITY_BUILD_UP
    VO: So how do you launch under 50,000 rupees without paying a massive security deposit?
    Direction: A heavy padlock labeled `Deposit` drops onto a scale and tips it down, while a lighter `₹50,000` coin stack rises on the other side toward a question mark.
    """
    s = Scene(p, d, a)

    # Fulcrum base
    s.add('<polygon points="540,1040 470,1220 610,1220" fill="rgba(255,255,255,0.18)" stroke="#fff" stroke-width="6"/>'
          '<rect x="380" y="1220" width="320" height="22" rx="11" fill="rgba(255,255,255,0.6)"/>')

    # Beam
    s.add(f'<rect id="{s.id("beam")}" x="170" y="1026" width="740" height="20" rx="10" fill="#e2e8f0"/>')

    # Heavy padlock on left (starts high, drops onto left pan)
    padlock = (
        '<path d="M235 840 V795 A45 45 0 0 1 325 795 V840" fill="none" stroke="#94a3b8" stroke-width="14" stroke-linecap="round"/>'
        '<rect x="205" y="840" width="150" height="120" rx="20" fill="#ef4444" stroke="#fff" stroke-width="6"/>'
        '<text x="280" y="912" text-anchor="middle" font-size="28" font-weight="900" fill="#fff">DEPOSIT</text>'
    )
    s.group("dep", padlock)
    s.enter("dep", {"y": -260}, at=0.25, dur=0.55, ease="power2.in")

    # Right coin stack rising toward ?
    _coin_stack(s, "c50", 800, 960, count=4)
    s.text("c50_t", 800, 1020, "₹50,000", 42, YEL, 900)
    s.enter("c50", {"y": 40}, at=0.2, dur=0.4)
    s.enter("c50_t", {"y": 40}, at=0.2, dur=0.4)

    # Tip the scale when deposit lands
    tip_t = max(0.85, d * 0.35)
    s.to("beam", {"rotation": -16, "svgOrigin": "540 1036"}, at=tip_t, dur=0.6, ease="back.out(1.6)")
    s.to("dep", {"y": 95}, at=tip_t, dur=0.6, ease="back.out(1.6)")
    s.to("c50", {"y": -170}, at=tip_t, dur=0.6, ease="back.out(1.6)")
    s.to("c50_t", {"y": -170}, at=tip_t, dur=0.6, ease="back.out(1.6)")

    # Question mark at top right
    s.text("qmark", 800, 580, "?", 150, YEL, 900)
    s.enter("qmark", {"scale": 0.2, "svgOrigin": "800 540"}, at=d * 0.52, dur=0.45, ease="back.out(2.5)")
    s.loop("qmark", {"y": -18}, cycle=0.75, at=d * 0.65)

    return s.build()


def scene_4(p, d, a, sc):
    """14-23s CORE_EXPLANATION
    VO: Skip commercial rent and sell repeat services from home. A home tiffin kitchen for PG residents or digital marketing for local shops needs minimal setup.
    Direction: A house outline opens to reveal two parallel tracks: tiffin boxes sliding into delivery bags on the left, and a laptop sending social posts to a local shopfront on the right.
    """
    s = Scene(p, d, a)

    # House outline that draws in
    house_path = "M120 680 L540 460 L960 680 V1340 H120 Z"
    s.add(f'<path id="{s.id("house")}" d="{house_path}" fill="rgba(255,255,255,0.04)" stroke="#fff" stroke-width="8" '
          'stroke-linejoin="round" stroke-dasharray="3200" stroke-dashoffset="3200"/>')
    s.draw("house", 3200, at=0.1, dur=1.0, ease="power2.out")

    s.text("zrent", 540, 620, "₹0 RENT", 46, GREEN, 900)
    s.enter("zrent", {"scale": 0.4, "svgOrigin": "540 600"}, at=0.6, dur=0.4, ease="back.out(2)")

    # Center divider
    s.add(f'<line id="{s.id("div")}" x1="540" y1="680" x2="540" y2="1290" stroke="rgba(255,255,255,0.25)" stroke-width="5" stroke-dasharray="14 12"/>')
    s.enter("div", {"scaleY": 0, "transformOrigin": "50% 0%"}, at=0.8, dur=0.5)

    # LEFT TRACK: Home Tiffin -> Delivery Bag
    s.text("t_lbl", 330, 725, "HOME TIFFIN", 32, GREEN, 800)
    s.enter("t_lbl", {"y": 20}, at=1.0, dur=0.35)
    s.add('<line x1="190" y1="920" x2="460" y2="920" stroke="rgba(52,211,153,0.4)" stroke-width="8" stroke-linecap="round"/>')

    # Delivery bag on left-bottom
    bag = (
        '<rect x="260" y="1060" width="140" height="140" rx="18" fill="#059669" stroke="#fff" stroke-width="6"/>'
        '<path d="M295 1060 V1030 A35 35 0 0 1 365 1030 V1060" fill="none" stroke="#fff" stroke-width="6"/>'
        '<text x="330" y="1145" text-anchor="middle" font-size="28" font-weight="900" fill="#fff">PG</text>'
    )
    s.group("bag", bag)
    s.enter("bag", {"scale": 0.5, "svgOrigin": "330 1130"}, at=1.2, dur=0.4)

    # Tiffin box sliding across and dropping into bag
    tiffin = (
        '<rect x="190" y="845" width="76" height="24" rx="6" fill="#34d399" stroke="#fff" stroke-width="4"/>'
        '<rect x="190" y="873" width="76" height="24" rx="6" fill="#34d399" stroke="#fff" stroke-width="4"/>'
    )
    s.group("tif", tiffin)
    s.set("tif", {"opacity": 0}, 0)
    s.from_to("tif", {"x": 0, "y": 0, "opacity": 1}, {"x": 100, "y": 0, "opacity": 1}, at=1.5, dur=0.8)
    s.to("tif", {"y": 175, "opacity": 0}, at=2.3, dur=0.5, ease="power2.in")
    s.loop("bag", {"scale": 1.07, "svgOrigin": "330 1130"}, cycle=0.7, at=2.8)

    # RIGHT TRACK: Laptop -> Social Posts -> Local Shopfront
    s.text("d_lbl", 750, 725, "SME DIGITAL", 32, BLUE, 800)
    s.enter("d_lbl", {"y": 20}, at=1.2, dur=0.35)

    laptop = (
        '<rect x="655" y="795" width="120" height="78" rx="8" fill="#1e293b" stroke="#60a5fa" stroke-width="6"/>'
        '<line x1="635" y1="885" x2="795" y2="885" stroke="#fff" stroke-width="7" stroke-linecap="round"/>'
    )
    s.group("lap", laptop)
    s.enter("lap", {"scale": 0.5, "svgOrigin": "715 840"}, at=1.5, dur=0.4)

    local_shop = (
        '<rect x="690" y="1095" width="140" height="105" rx="10" fill="rgba(96,165,250,0.22)" stroke="#fff" stroke-width="5"/>'
        '<path d="M680 1095 L705 1060 H815 L840 1095 Z" fill="#60a5fa"/>'
        '<text x="760" y="1160" text-anchor="middle" font-size="24" font-weight="800" fill="#fff">SHOP</text>'
    )
    s.group("lshop", local_shop)
    s.enter("lshop", {"y": 30}, at=1.7, dur=0.4)

    # Flying social post cards from laptop to local shop
    for k in range(3):
        pk = f"post{k}"
        s.add(f'<rect id="{s.id(pk)}" x="695" y="830" width="52" height="36" rx="6" fill="{HEX_YEL}" stroke="#fff" stroke-width="3"/>')
        s.set(pk, {"opacity": 0}, 0)
        st = 2.4 + k * 0.9
        if st < d - 0.5:
            s.from_to(pk, {"y": 0, "x": 0, "opacity": 1}, {"y": 210, "x": 40, "opacity": 0.9}, at=st, dur=0.75, ease="power1.inOut")
            s.to(pk, {"opacity": 0}, at=st + 0.75, dur=0.15)
    s.loop("lshop", {"scale": 1.06, "svgOrigin": "760 1140"}, cycle=0.75, at=3.2)

    return s.build()


def scene_5(p, d, a, sc):
    """23-29s THE_BIG_REVEAL
    VO: Here's the secret: repeat subscribers beat one-off sales. Just 15 daily tiffin clients can out-earn a pricey storefront.
    Direction: A single one-off coin drops once and fades, while `15` tiffin boxes loop into a repeating subscriber ring that steadily fills a revenue bar past a storefront bar.
    """
    s = Scene(p, d, a)

    # Left side: One-off coin dropping once and fading + short Storefront bar
    s.text("one_lbl", 260, 500, "ONE-OFF", 34, RED, 800)
    s.enter("one_lbl", {"y": 20}, at=0.1, dur=0.3)
    s.add(f'<g id="{s.id("ocoin")}"><circle cx="260" cy="610" r="42" fill="{HEX_YEL}" stroke="#fff" stroke-width="5"/>'
          '<text x="260" y="622" text-anchor="middle" font-size="36" font-weight="900" fill="#78350f">₹</text></g>')
    s.from_to("ocoin", {"y": 0, "opacity": 1}, {"y": 180, "opacity": 0.18}, at=0.3, dur=1.1, ease="power2.in")

    # Storefront revenue bar (short, capped)
    s.add('<rect x="190" y="920" width="140" height="340" rx="16" fill="rgba(255,255,255,0.08)"/>')
    s.add(f'<rect id="{s.id("sbar")}" x="190" y="1120" width="140" height="140" rx="16" fill="{HEX_RED}"/>')
    s.set("sbar", {"scaleY": 0, "transformOrigin": "50% 100%"}, 0)
    s.to("sbar", {"scaleY": 1, "transformOrigin": "50% 100%"}, at=0.8, dur=0.9)
    s.text("sbar_t", 260, 1320, "STOREFRONT", 28, WHITE, 800)

    # Right side: 15 Daily Subscribers ring + taller Revenue bar
    s.counter("cnt15", 740, 510, 15, at=0.4, dur=max(1.2, d * 0.4), suffix=" CLIENTS", size=48, color=GREEN)

    # Subscriber ring with 6 orbiting tiffin nodes
    ring_cx, ring_cy, ring_r = 740, 710, 110
    ring_svg = f'<circle cx="{ring_cx}" cy="{ring_cy}" r="{ring_r}" fill="none" stroke="rgba(52,211,153,0.45)" stroke-width="8" stroke-dasharray="16 10"/>'
    for k in range(6):
        ang = k * (math.pi / 3)
        nx = ring_cx + ring_r * math.cos(ang)
        ny = ring_cy + ring_r * math.sin(ang)
        ring_svg += f'<rect x="{nx - 16:.1f}" y="{ny - 12:.1f}" width="32" height="24" rx="5" fill="{HEX_GREEN}" stroke="#fff" stroke-width="3"/>'
    s.group("ring", ring_svg)
    s.enter("ring", {"scale": 0.3, "svgOrigin": f"{ring_cx} {ring_cy}"}, at=0.5, dur=0.5, ease="back.out(2)")
    s.to("ring", {"rotation": 360, "svgOrigin": f"{ring_cx} {ring_cy}"}, at=1.0, dur=max(2.0, d - 1.1), ease="none")

    # Revenue bar (grows tall past storefront bar)
    s.add('<rect x="670" y="920" width="140" height="340" rx="16" fill="rgba(255,255,255,0.08)"/>')
    s.add(f'<rect id="{s.id("rbar")}" x="670" y="920" width="140" height="340" rx="16" fill="{HEX_GREEN}" {s.glow}/>')
    s.set("rbar", {"scaleY": 0, "transformOrigin": "50% 100%"}, 0)
    s.to("rbar", {"scaleY": 1, "transformOrigin": "50% 100%"}, at=d * 0.35, dur=max(1.2, d * 0.45), ease="power2.out")
    s.text("rbar_t", 740, 1320, "REPEAT REVENUE", 28, GREEN, 800)
    s.loop("rbar", {"opacity": 0.8}, cycle=0.6, at=d * 0.8)

    return s.build()


def scene_6(p, d, a, sc):
    """29-34s REAL_WORLD_APPLICATION
    VO: Keep 20 percent cash as buffer, register free on Udyam, and test five buyers first.
    Direction: A `₹50,000` wallet slides `20%` (`₹10,000`) into a safety vault, stamps a free Udyam badge, and lights up `5` buyer pins before launching.
    """
    s = Scene(p, d, a)

    # Top row: Wallet -> 20% (₹10,000) -> Vault
    wallet = (
        '<rect x="150" y="510" width="200" height="130" rx="18" fill="#1e293b" stroke="#facc15" stroke-width="6"/>'
        '<text x="250" y="588" text-anchor="middle" font-size="36" font-weight="900" fill="#facc15">₹50,000</text>'
    )
    s.group("wal", wallet)
    s.enter("wal", {"x": -40}, at=0.1, dur=0.35)

    vault = (
        '<rect x="730" y="500" width="190" height="150" rx="20" fill="#0f172a" stroke="#34d399" stroke-width="6"/>'
        '<circle cx="825" cy="565" r="32" fill="none" stroke="#34d399" stroke-width="6"/>'
        '<text x="825" y="632" text-anchor="middle" font-size="24" font-weight="800" fill="#34d399">20% BUFFER</text>'
    )
    s.group("vault", vault)
    s.enter("vault", {"x": 40}, at=0.15, dur=0.35)

    # Sliding ₹10,000 note from wallet to vault
    s.add(f'<g id="{s.id("note")}"><rect x="360" y="545" width="140" height="60" rx="10" fill="{HEX_GREEN}" stroke="#fff" stroke-width="4"/>'
          '<text x="430" y="585" text-anchor="middle" font-size="26" font-weight="900" fill="#0f172a">₹10,000</text></g>')
    s.from_to("note", {"x": -40, "opacity": 1}, {"x": 310, "opacity": 0}, at=0.35, dur=0.9, ease="power2.inOut")

    # Middle row: Free Udyam badge stamp
    udyam = (
        '<rect x="290" y="775" width="500" height="110" rx="22" fill="rgba(96,165,250,0.16)" stroke="#60a5fa" stroke-width="6"/>'
        '<text x="540" y="844" text-anchor="middle" font-size="40" font-weight="900" fill="#fff">UDYAM • FREE</text>'
    )
    s.group("udyam", udyam)
    s.set("udyam", {"opacity": 0, "scale": 1.6, "svgOrigin": "540 830"}, 0)
    s.to("udyam", {"opacity": 1, "scale": 1, "svgOrigin": "540 830"}, at=d * 0.35, dur=0.4, ease="back.out(2)")

    # Bottom row: 5 buyer pins lighting up sequentially
    s.text("b_lbl", 540, 1020, "TEST 5 BUYERS", 36, YEL, 800)
    s.enter("b_lbl", {"y": 20}, at=d * 0.45, dur=0.3)
    for k in range(5):
        px = 220 + k * 160
        py = 1150
        pk = f"pin{k}"
        pin = (
            f'<path d="M{px} {py + 55} C{px - 42} {py + 5} {px - 42} {py - 45} {px} {py - 45} '
            f'C{px + 42} {py - 45} {px + 42} {py + 5} {px} {py + 55} Z" fill="{HEX_YEL}" stroke="#fff" stroke-width="4"/>'
            f'<circle cx="{px}" cy="{py - 12}" r="14" fill="#0f172a"/>'
        )
        s.group(pk, pin)
        s.set(pk, {"opacity": 0.15, "scale": 0.7, "svgOrigin": f"{px} {py}"}, 0)
        pt = d * 0.52 + k * 0.16
        s.to(pk, {"opacity": 1, "scale": 1, "svgOrigin": f"{px} {py}"}, at=pt, dur=0.3, ease="back.out(2.5)")
    s.loop("pin4", {"y": -10}, cycle=0.6, at=d * 0.85)

    return s.build()


def scene_7(p, d, a, sc):
    """34-38s STRONG_CLOSING
    VO: In Bengaluru, your smartest 50,000-rupee business has zero rent.
    Direction: Next-episode card.
    """
    s = Scene(p, d, a)

    # Zero-rent glowing house badge
    home = (
        '<path d="M400 710 L540 590 L680 710 V840 H400 Z" fill="rgba(52,211,153,0.18)" stroke="#34d399" stroke-width="8" stroke-linejoin="round"/>'
        '<text x="540" y="785" text-anchor="middle" font-size="44" font-weight="900" fill="#34d399">₹0 RENT</text>'
    )
    s.group("home", home)
    s.enter("home", {"scale": 0.4, "svgOrigin": "540 720"}, at=0.1, dur=0.5, ease="back.out(2)")
    s.loop("home", {"y": -10}, cycle=0.9, at=0.6)

    # Next-episode card
    card = (
        '<rect x="140" y="960" width="800" height="230" rx="28" fill="rgba(15,23,42,0.9)" stroke="rgba(255,255,255,0.4)" stroke-width="5"/>'
        '<text x="540" y="1030" text-anchor="middle" font-size="28" font-weight="800" fill="#facc15">NEXT EPISODE</text>'
        '<text x="540" y="1095" text-anchor="middle" font-size="38" font-weight="900" fill="#fff">CLOUD KITCHEN PRICING</text>'
    )
    s.group("card", card)
    s.enter("card", {"y": 40}, at=0.35, dur=0.5)
    s.arrow("nxt", 490, 1145, 590, 1145, color=YEL, width=8)
    s.enter("nxt", {"x": -20}, at=0.6, dur=0.3)
    s.loop("nxt", {"x": 18}, cycle=0.55, at=0.9)

    return s.build()
