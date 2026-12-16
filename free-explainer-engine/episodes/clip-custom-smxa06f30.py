"""Bespoke animations for clip-custom-smxa06f30: How an 1889 Card Shop Became Nintendo

One function per scene, written from that scene's visual direction. Kit and rules: engine/visuals/kit.py
"""
from engine.visuals.kit import BLUE, GREEN, ORANGE, RED, WHITE, YEL, Scene, math  # noqa: F401


def _hanafuda_card(s: Scene, key: str, x: float, y: float, w: float, h: float,
                   accent: str, motif: str) -> None:
    """Draw a wooden Hanafuda-style flower card centered at (x, y)."""
    lx, ty = x - w / 2, y - h / 2
    inner = (
        f'<rect x="{lx:.1f}" y="{ty:.1f}" width="{w:.1f}" height="{h:.1f}" rx="18" '
        f'fill="#fef3c7" stroke="#78350f" stroke-width="8"/>'
        f'<rect x="{lx + 12:.1f}" y="{ty + 12:.1f}" width="{w - 24:.1f}" height="{h - 24:.1f}" rx="10" '
        f'fill="none" stroke="{accent}" stroke-width="4" opacity="0.85"/>'
        f'{motif}'
    )
    s.add(f'<g id="{s.id(key)}">{inner}</g>')


def scene_1(p, d, a, sc):
    """0-4s HOOK
    VO: Nintendo did not start with video games—it started in 1889 selling handmade cards.
    Direction: A glowing game controller morphs backward into a stack of painted `1889` wooden flower cards fanning out across the frame.
    """
    s = Scene(p, d, a)

    # Modern glowing game controller (centered at 540, 880)
    ctrl = (
        f'<g id="{s.id("ctrl")}" {s.glow}>'
        '<path d="M290 830 C250 830 220 920 245 1010 C265 1070 330 1065 365 995 '
        'L420 950 L660 950 L715 995 C750 1065 815 1070 835 1010 '
        'C860 920 830 830 790 830 C740 800 660 805 540 805 C420 805 340 800 290 830 Z" '
        'fill="#1e293b" stroke="#38bdf8" stroke-width="8"/>'
        # D-pad
        '<rect x="335" y="860" width="24" height="72" rx="6" fill="#e2e8f0"/>'
        '<rect x="311" y="884" width="72" height="24" rx="6" fill="#e2e8f0"/>'
        # ABXY buttons
        '<circle cx="715" cy="862" r="14" fill="#ef4444"/>'
        '<circle cx="752" cy="896" r="14" fill="#facc15"/>'
        '<circle cx="715" cy="930" r="14" fill="#34d399"/>'
        '<circle cx="678" cy="896" r="14" fill="#60a5fa"/>'
        # Center sticks
        '<circle cx="445" cy="915" r="24" fill="#334155" stroke="#94a3b8" stroke-width="4"/>'
        '<circle cx="635" cy="915" r="24" fill="#334155" stroke="#94a3b8" stroke-width="4"/>'
        '</g>'
    )
    s.add(ctrl)

    # Fan of 5 painted 1889 wooden flower cards
    card_specs = [
        ("c1", -28, "#dc2626", '<circle cx="540" cy="840" r="46" fill="#ef4444"/><path d="M470 960 Q540 900 610 960" stroke="#15803d" stroke-width="10" fill="none"/>'),
        ("c2", -14, "#15803d", '<path d="M540 770 L500 880 L580 880 Z" fill="#16a34a"/><path d="M540 840 L490 950 L590 950 Z" fill="#15803d"/>'),
        ("c3", 0, "#b45309", '<circle cx="540" cy="850" r="44" fill="#f59e0b"/><circle cx="540" cy="850" r="20" fill="#dc2626"/>'),
        ("c4", 14, "#be185d", '<circle cx="515" cy="835" r="22" fill="#f472b6"/><circle cx="565" cy="835" r="22" fill="#f472b6"/><circle cx="540" cy="875" r="22" fill="#f472b6"/><circle cx="540" cy="850" r="14" fill="#facc15"/>'),
        ("c5", 28, "#1d4ed8", '<path d="M480 930 Q540 800 600 930" fill="#3b82f6" opacity="0.85"/><circle cx="540" cy="810" r="24" fill="#fde047"/>'),
    ]
    cards_group_start = f'<g id="{s.id("fan")}">'
    s.add(cards_group_start)
    for key, _ang, col, motif in card_specs:
        _hanafuda_card(s, key, 540, 880, 210, 320, col, motif)
    s.add("</g>")

    s.text("yr", 540, 560, "1889", 84, YEL, 900)

    # Initial states
    s.set("fan", {"opacity": 0, "scale": 0.4, "svgOrigin": "540 880"}, 0)
    s.set("yr", {"opacity": 0, "y": 30}, 0)

    # Controller enters & glows, then morphs backward into cards
    t_morph = d * 0.40
    s.enter("ctrl", {"scale": 0.75, "svgOrigin": "540 880"}, at=0.05, dur=0.45)
    s.to("ctrl", {"scale": 1.06, "svgOrigin": "540 880"}, at=0.55, dur=max(0.3, t_morph - 0.6))
    s.to("ctrl", {"scale": 0.25, "opacity": 0, "rotation": -18, "svgOrigin": "540 880"}, at=t_morph, dur=0.35, ease="power2.in")

    # Cards emerge and fan out across the frame
    s.to("fan", {"opacity": 1, "scale": 1, "svgOrigin": "540 880"}, at=t_morph + 0.12, dur=0.45, ease="back.out(1.4)")
    for key, ang, _col, _motif in card_specs:
        s.to(key, {"rotation": ang, "x": ang * 4.2, "y": abs(ang) * 0.9, "svgOrigin": "540 1080"},
             at=t_morph + 0.35, dur=0.65, ease="power3.out")
    s.to("yr", {"opacity": 1, "y": 0}, at=t_morph + 0.45, dur=0.45, ease="power2.out")
    s.loop("fan", {"y": -10}, cycle=0.9, at=t_morph + 1.0)
    return s.build()


def scene_2(p, d, a, sc):
    """4-9s RELATABLE_CONNECTION
    VO: You probably know Mario, Zelda, or a Switch sitting in your living room.
    Direction: A handheld console slides into a living-room silhouette as pixel coins and hearts bounce out of its screen.
    """
    s = Scene(p, d, a)

    # Living-room silhouette at bottom (sofa + floor lamp + coffee table)
    room = (
        f'<g id="{s.id("room")}">'
        # Floor line
        '<rect x="90" y="1350" width="900" height="8" rx="4" fill="rgba(255,255,255,0.22)"/>'
        # Lamp
        '<rect x="850" y="1020" width="12" height="330" fill="rgba(148,163,184,0.45)"/>'
        '<polygon points="805,1020 907,1020 880,945 832,945" fill="rgba(250,204,21,0.75)"/>'
        '<polygon points="805,1020 907,1020 960,1350 752,1350" fill="rgba(250,204,21,0.08)"/>'
        # Sofa silhouette
        '<rect x="130" y="1160" width="440" height="145" rx="28" fill="rgba(51,65,85,0.7)"/>'
        '<rect x="110" y="1215" width="60" height="115" rx="18" fill="rgba(71,85,105,0.85)"/>'
        '<rect x="530" y="1215" width="60" height="115" rx="18" fill="rgba(71,85,105,0.85)"/>'
        '<rect x="165" y="1305" width="24" height="45" fill="rgba(148,163,184,0.5)"/>'
        '<rect x="510" y="1305" width="24" height="45" fill="rgba(148,163,184,0.5)"/>'
        # Coffee table
        '<rect x="330" y="1115" width="420" height="22" rx="8" fill="rgba(148,163,184,0.55)"/>'
        '<rect x="370" y="1137" width="18" height="213" fill="rgba(148,163,184,0.35)"/>'
        '<rect x="692" y="1137" width="18" height="213" fill="rgba(148,163,184,0.35)"/>'
        '</g>'
    )
    s.add(room)

    # Handheld Switch-style console
    handheld = (
        f'<g id="{s.id("switch")}" {s.glow}>'
        # Left Joy-Con (blue)
        '<path d="M270 860 C235 860 220 880 220 915 L220 1030 C220 1065 235 1085 270 1085 L315 1085 L315 860 Z" fill="#0ea5e9"/>'
        # Right Joy-Con (red)
        '<path d="M765 860 L810 860 C845 860 860 880 860 915 L860 1030 C860 1065 845 1085 810 1085 L765 1085 Z" fill="#ef4444"/>'
        # Body & screen
        '<rect x="315" y="860" width="450" height="225" fill="#0f172a" stroke="#334155" stroke-width="6"/>'
        f'<rect id="{s.id("scr")}" x="338" y="882" width="404" height="181" rx="8" fill="#1e293b"/>'
        # Sticks & buttons
        '<circle cx="268" cy="928" r="18" fill="#0f172a"/>'
        '<circle cx="812" cy="1005" r="18" fill="#0f172a"/>'
        '<circle cx="812" cy="925" r="9" fill="#0f172a"/>'
        '<circle cx="832" cy="945" r="9" fill="#0f172a"/>'
        '<circle cx="792" cy="945" r="9" fill="#0f172a"/>'
        '<circle cx="812" cy="965" r="9" fill="#0f172a"/>'
        '</g>'
    )
    s.add(handheld)

    # Pixel coins and pixel hearts bouncing out of the screen (using s.group centered at 0,0)
    items = [
        ("coin1", "coin", 390, 620, 0.75),
        ("heart1", "heart", 495, 540, 0.95),
        ("coin2", "coin", 600, 590, 1.15),
        ("heart2", "heart", 700, 650, 1.35),
        ("coin3", "coin", 540, 700, 1.55),
    ]
    for key, kind, tx, ty, _at in items:
        if kind == "coin":
            inner = (
                f'<g {s.glow}>'
                '<rect x="-26" y="-34" width="52" height="68" rx="14" fill="#facc15" stroke="#ca8a04" stroke-width="6"/>'
                '<rect x="-8" y="-16" width="16" height="32" rx="4" fill="#fef08a"/>'
                '</g>'
            )
        else:
            inner = (
                f'<g {s.glow}>'
                '<path d="M0 24 L-30 -6 C-44 -24 -22 -44 0 -20 '
                'C22 -44 44 -24 30 -6 Z" fill="#f43f5e" stroke="#ffe4e6" stroke-width="4"/>'
                '</g>'
            )
        s.group(key, inner, x=tx, y=ty)
        s.set(key, {"opacity": 0, "y": 880, "scale": 0.2}, 0)

    s.enter("room", {"y": 60}, at=0.05, dur=0.55)
    s.enter("switch", {"x": -480}, at=0.18, dur=0.65, ease="power3.out")
    s.to("scr", {"fill": "#38bdf8"}, at=0.7, dur=0.3)

    for idx, (key, kind, tx, ty, delay) in enumerate(items):
        t_start = min(d * 0.65, delay)
        s.to(key, {"opacity": 1, "y": ty, "scale": 1},
             at=t_start, dur=0.55, ease="back.out(1.7)")
        if kind == "coin":
            s.loop(key, {"y": ty - 22, "scaleX": 0.35}, cycle=0.75 + idx * 0.08, at=t_start + 0.55)
        else:
            s.loop(key, {"y": ty - 18, "scale": 1.15}, cycle=0.85 + idx * 0.08, at=t_start + 0.55)
    return s.build()


def scene_3(p, d, a, sc):
    """9-14s CURIOSITY_BUILD_UP
    VO: So how did a tiny Kyoto card shop survive over a century to rule gaming?
    Direction: A timeline ribbon stretches from `1889` to `2026`, with a question mark pulsing over a Kyoto workshop roof.
    """
    s = Scene(p, d, a)

    # Kyoto wooden workshop (centered at 540, 880)
    shop = (
        f'<g id="{s.id("shop")}">'
        # Main wooden wall
        '<rect x="320" y="830" width="440" height="230" fill="#78350f" stroke="#451a03" stroke-width="6"/>'
        # Shoji sliding doors
        '<rect x="370" y="885" width="160" height="175" fill="#fef3c7" stroke="#451a03" stroke-width="5"/>'
        '<line x1="450" y1="885" x2="450" y2="1060" stroke="#78350f" stroke-width="4"/>'
        '<line x1="370" y1="940" x2="530" y2="940" stroke="#78350f" stroke-width="4"/>'
        '<line x1="370" y1="1000" x2="530" y2="1000" stroke="#78350f" stroke-width="4"/>'
        # Wooden sign
        '<rect x="575" y="885" width="140" height="80" rx="8" fill="#fef3c7" stroke="#92400e" stroke-width="5"/>'
        '<line x1="600" y1="912" x2="690" y2="912" stroke="#dc2626" stroke-width="8" stroke-linecap="round"/>'
        '<line x1="600" y1="938" x2="670" y2="938" stroke="#78350f" stroke-width="6" stroke-linecap="round"/>'
        # Traditional tiled gable roof
        '<polygon points="240,835 540,680 840,835" fill="#1e293b" stroke="#94a3b8" stroke-width="6"/>'
        '<path d="M230 835 Q540 805 850 835" fill="none" stroke="#cbd5e1" stroke-width="10" stroke-linecap="round"/>'
        # Hanging lantern
        f'<g id="{s.id("lantern")}">'
        '<line x1="345" y1="835" x2="345" y2="875" stroke="#e2e8f0" stroke-width="4"/>'
        '<ellipse cx="345" cy="905" rx="22" ry="30" fill="#ef4444" stroke="#fde047" stroke-width="4"/>'
        '</g>'
        '</g>'
    )
    s.add(shop)

    # Pulsing question mark over the Kyoto roof
    s.text("qmark", 540, 585, "?", 170, YEL, 900)
    s.set("qmark", {"opacity": 0, "scale": 0.3, "svgOrigin": "540 530"}, 0)

    # Timeline ribbon from 1889 to 2026
    s.add('<line x1="200" y1="1240" x2="880" y2="1240" stroke="rgba(255,255,255,0.18)" stroke-width="14" stroke-linecap="round"/>')
    s.add(f'<path id="{s.id("ribbon")}" d="M200 1240 L880 1240" fill="none" stroke="#38bdf8" stroke-width="14" '
          f'stroke-linecap="round" stroke-dasharray="680" stroke-dashoffset="680" {s.glow}/>')
    s.add(f'<circle id="{s.id("n1")}" cx="200" cy="1240" r="22" fill="#facc15" stroke="#fff" stroke-width="6"/>')
    s.add(f'<circle id="{s.id("n2")}" cx="880" cy="1240" r="22" fill="#38bdf8" stroke="#fff" stroke-width="6"/>')
    s.text("y1", 200, 1320, "1889", 48, YEL, 900)
    s.text("y2", 880, 1320, "2026", 48, BLUE, 900)

    s.set("n2", {"scale": 0, "svgOrigin": "880 1240"}, 0)
    s.set("y2", {"opacity": 0, "y": 20}, 0)

    s.enter("shop", {"y": 50, "scale": 0.9, "svgOrigin": "540 900"}, at=0.05, dur=0.55)
    s.enter("n1", {"scale": 0, "svgOrigin": "200 1240"}, at=0.2, dur=0.35)
    s.enter("y1", {"y": 20}, at=0.25, dur=0.35)
    s.draw("ribbon", 680, at=d * 0.22, dur=d * 0.45, ease="power2.inOut")
    s.to("n2", {"scale": 1, "svgOrigin": "880 1240"}, at=d * 0.65, dur=0.35, ease="back.out(1.8)")
    s.to("y2", {"opacity": 1, "y": 0}, at=d * 0.68, dur=0.35)

    s.to("qmark", {"opacity": 1, "scale": 1, "svgOrigin": "540 530"}, at=d * 0.32, dur=0.45, ease="back.out(1.6)")
    s.loop("qmark", {"scale": 1.18, "y": -14, "svgOrigin": "540 530"}, cycle=0.7, at=d * 0.55)
    s.loop("lantern", {"rotation": 8, "svgOrigin": "345 835"}, cycle=0.9, at=0.3)
    return s.build()


def scene_4(p, d, a, sc):
    """14-23s CORE_EXPLANATION
    VO: Fusajiro Yamauchi founded it in 1889 to paint Hanafuda flower cards. Decades later, cards stalled, so Nintendo tested taxis and even instant rice.
    Direction: Hand-painted Hanafuda cards stack up, then morph into a tiny yellow taxi driving past a steaming bowl of instant rice before both fade out.
    """
    s = Scene(p, d, a)

    # Part 1: Stack of hand-painted Hanafuda cards
    s.add(f'<g id="{s.id("stack")}">')
    for idx, (col, dx, dy) in enumerate([("#dc2626", -18, 18), ("#15803d", 14, -10), ("#d97706", -4, -36)]):
        _hanafuda_card(
            s, f"sc{idx}", 540 + dx, 840 + dy, 220, 310, col,
            f'<circle cx="{540 + dx}" cy="{820 + dy}" r="36" fill="{col}" opacity="0.85"/>'
            f'<circle cx="{540 + dx}" cy="{820 + dy}" r="14" fill="#fde047"/>'
        )
        s.set(f"sc{idx}", {"opacity": 0, "y": -80}, 0)
    s.add("</g>")

    # Part 2: Road, steaming bowl of instant rice, and yellow taxi
    s.add(f'<g id="{s.id("ventures")}">')
    s.add('<line x1="90" y1="1140" x2="990" y2="1140" stroke="rgba(255,255,255,0.28)" stroke-width="8" stroke-linecap="round"/>')

    # Steaming bowl of instant rice at (740, 1020)
    rice = (
        f'<g id="{s.id("rice")}">'
        '<path d="M635 1010 C650 935 830 935 845 1010 Z" fill="#f8fafc"/>'
        '<path d="M620 1010 L860 1010 C850 1095 795 1135 740 1135 C685 1135 630 1095 620 1010 Z" fill="#ef4444" stroke="#fff" stroke-width="6"/>'
        '<rect x="660" y="1040" width="160" height="16" rx="8" fill="#fde047"/>'
        # Chopsticks
        '<line x1="775" y1="955" x2="880" y2="885" stroke="#d97706" stroke-width="8" stroke-linecap="round"/>'
        '<line x1="790" y1="970" x2="895" y2="912" stroke="#b45309" stroke-width="8" stroke-linecap="round"/>'
        # Steam waves
        f'<g id="{s.id("steam")}">'
        '<path d="M695 925 Q680 885 700 845 Q720 805 700 770" fill="none" stroke="rgba(255,255,255,0.75)" stroke-width="6" stroke-linecap="round"/>'
        '<path d="M745 920 Q730 880 750 840 Q770 800 750 765" fill="none" stroke="rgba(255,255,255,0.75)" stroke-width="6" stroke-linecap="round"/>'
        '<path d="M795 925 Q780 885 800 845 Q820 805 800 770" fill="none" stroke="rgba(255,255,255,0.75)" stroke-width="6" stroke-linecap="round"/>'
        '</g>'
        '</g>'
    )
    s.add(rice)

    # Tiny yellow taxi (drawn centered near x=0, y=1040 so we can drive it across)
    taxi = (
        f'<g id="{s.id("taxi")}">'
        '<rect x="-120" y="1020" width="240" height="72" rx="18" fill="#facc15" stroke="#eab308" stroke-width="5"/>'
        '<path d="M-75 1020 L-45 965 L55 965 L85 1020 Z" fill="#fde047" stroke="#eab308" stroke-width="5"/>'
        '<rect x="-38" y="975" width="38" height="34" rx="4" fill="#1e293b"/>'
        '<rect x="10" y="975" width="38" height="34" rx="4" fill="#1e293b"/>'
        '<rect x="-25" y="944" width="50" height="22" rx="6" fill="#fef08a" stroke="#78350f" stroke-width="3"/>'
        '<rect x="-105" y="1052" width="210" height="12" fill="#1e293b" stroke-dasharray="16 12"/>'
        '<circle cx="-68" cy="1096" r="26" fill="#0f172a" stroke="#cbd5e1" stroke-width="6"/>'
        '<circle cx="68" cy="1096" r="26" fill="#0f172a" stroke="#cbd5e1" stroke-width="6"/>'
        '</g>'
    )
    s.add(taxi)
    s.add("</g>")

    s.set("ventures", {"opacity": 0}, 0)
    s.set("rice", {"opacity": 0, "scale": 0.5, "svgOrigin": "740 1040"}, 0)
    s.set("taxi", {"x": -220}, 0)

    # Timeline: cards stack up (0 .. d*0.42) -> morph/fade -> rice & taxi (d*0.44 .. d*0.86) -> both fade out
    t_switch = d * 0.43
    for idx in range(3):
        s.to(f"sc{idx}", {"opacity": 1, "y": 0}, at=0.15 + idx * 0.55, dur=0.45, ease="back.out(1.4)")
    s.to("stack", {"scale": 0.4, "opacity": 0, "rotation": -12, "svgOrigin": "540 840"},
         at=t_switch - 0.35, dur=0.45, ease="power2.in")

    s.to("ventures", {"opacity": 1}, at=t_switch, dur=0.25)
    s.to("rice", {"opacity": 1, "scale": 1, "svgOrigin": "740 1040"}, at=t_switch + 0.1, dur=0.5, ease="back.out(1.5)")
    s.loop("steam", {"y": -18, "opacity": 0.4}, cycle=0.75, at=t_switch + 0.4, until=d * 0.88)

    s.to("taxi", {"x": 1220}, at=t_switch + 0.35, dur=d * 0.42, ease="power1.inOut")
    s.to("ventures", {"opacity": 0, "y": 25}, at=d * 0.86, dur=max(0.4, d * 0.12), ease="power2.in")
    return s.build()


def scene_5(p, d, a, sc):
    """23-29s THE_BIG_REVEAL
    VO: It turns out almost every side bet failed—until a 1981 arcade hit named Donkey Kong.
    Direction: Failed venture icons drop away as a `1981` arcade cabinet lights up and barrels roll down red steel girders.
    """
    s = Scene(p, d, a)

    # 3 failed venture badges that drop away
    badges = [("b1", 290, 680, "CARDS"), ("b2", 540, 620, "TAXIS"), ("b3", 790, 680, "RICE")]
    for key, bx, by, label in badges:
        s.add(
            f'<g id="{s.id(key)}">'
            f'<circle cx="{bx}" cy="{by}" r="78" fill="rgba(239,68,68,0.16)" stroke="#ef4444" stroke-width="6"/>'
            f'<text x="{bx}" y="{by + 12}" text-anchor="middle" font-family="Inter,Arial,sans-serif" '
            f'font-size="30" font-weight="900" fill="#fca5a5">{label}</text>'
            f'<line x1="{bx - 52}" y1="{by - 52}" x2="{bx + 52}" y2="{by + 52}" stroke="#ef4444" stroke-width="8" stroke-linecap="round"/>'
            '</g>'
        )
        s.enter(key, {"scale": 0.5, "svgOrigin": f"{bx} {by}"}, at=0.05 + badges.index((key, bx, by, label)) * 0.1, dur=0.35)
        s.to(key, {"y": 420, "opacity": 0, "rotation": 22, "svgOrigin": f"{bx} {by}"},
             at=d * 0.24 + badges.index((key, bx, by, label)) * 0.08, dur=0.45, ease="power2.in")

    # 1981 Arcade Cabinet + red steel girders + rolling barrels
    cab = (
        f'<g id="{s.id("cab")}" {s.glow}>'
        # Cabinet body
        '<path d="M270 500 L810 500 L840 600 L795 620 L795 1330 L285 1330 L285 620 L240 600 Z" '
        'fill="#1e293b" stroke="#38bdf8" stroke-width="8"/>'
        # Marquee
        f'<rect id="{s.id("marq")}" x="290" y="518" width="500" height="78" rx="10" fill="#0f172a" stroke="#facc15" stroke-width="4"/>'
        '<text x="540" y="574" text-anchor="middle" font-family="Inter,Arial,sans-serif" font-size="48" font-weight="900" fill="#facc15">1981</text>'
        # Screen bezel
        '<rect x="315" y="635" width="450" height="445" rx="20" fill="#020617" stroke="#475569" stroke-width="6"/>'
        # Control deck
        '<polygon points="275,1105 805,1105 835,1175 245,1175" fill="#334155" stroke="#64748b" stroke-width="4"/>'
        '<line x1="390" y1="1140" x2="390" y2="1085" stroke="#e2e8f0" stroke-width="8" stroke-linecap="round"/>'
        '<circle cx="390" cy="1080" r="16" fill="#ef4444"/>'
        '<circle cx="660" cy="1138" r="16" fill="#facc15"/>'
        '<circle cx="715" cy="1138" r="16" fill="#38bdf8"/>'
        # Red steel girders inside the screen
        '<line x1="340" y1="715" x2="735" y2="765" stroke="#ef4444" stroke-width="16" stroke-linecap="round"/>'
        '<line x1="740" y1="845" x2="345" y2="895" stroke="#ef4444" stroke-width="16" stroke-linecap="round"/>'
        '<line x1="340" y1="975" x2="735" y2="1025" stroke="#ef4444" stroke-width="16" stroke-linecap="round"/>'
        '</g>'
    )
    s.add(cab)

    # Two barrels rolling down the girders (centered at 0,0 inside group)
    for b_idx in range(2):
        bk = f"barrel{b_idx}"
        s.group(
            bk,
            '<circle cx="0" cy="0" r="22" fill="#b45309" stroke="#fde047" stroke-width="4"/>'
            '<line x1="-16" y1="0" x2="16" y2="0" stroke="#78350f" stroke-width="4"/>',
            x=365,
            y=692,
        )
        s.set(bk, {"opacity": 0}, 0)

    s.set("cab", {"opacity": 0, "scale": 0.7, "svgOrigin": "540 920"}, 0)
    t_cab = d * 0.34
    s.to("cab", {"opacity": 1, "scale": 1, "svgOrigin": "540 920"}, at=t_cab, dur=0.55, ease="back.out(1.4)")
    s.to("marq", {"fill": "#7c2d12"}, at=t_cab + 0.3, dur=0.25)

    # Animate barrels rolling across girders
    for b_idx in range(2):
        bk = f"barrel{b_idx}"
        t0 = t_cab + 0.45 + b_idx * 0.9
        if t0 < d - 0.5:
            s.set(bk, {"opacity": 1, "x": 365, "y": 692, "rotation": 0}, at=t0)
            s.to(bk, {"x": 710, "y": 738, "rotation": 360}, at=t0 + 0.05, dur=0.65, ease="none")
            s.to(bk, {"x": 710, "y": 822}, at=t0 + 0.70, dur=0.22, ease="power2.in")
            s.to(bk, {"x": 365, "y": 868, "rotation": 0}, at=t0 + 0.92, dur=0.65, ease="none")
            s.to(bk, {"x": 365, "y": 952}, at=t0 + 1.57, dur=0.22, ease="power2.in")
            s.to(bk, {"x": 710, "y": 1000, "rotation": 360}, at=t0 + 1.79, dur=0.65, ease="none")

    return s.build()


def scene_6(p, d, a, sc):
    """29-34s REAL_WORLD_APPLICATION
    VO: Four years later, Super Mario Bros. sold over 40 million copies and saved home consoles.
    Direction: A home console cartridge clicks into place while a counter climbs past `40 million` copies sold.
    """
    s = Scene(p, d, a)

    # Counter at top
    s.counter("sold", 540, 520, 40, at=d * 0.35, dur=max(1.0, d * 0.48), suffix="M+", size=116, color=YEL)
    s.text("lbl", 540, 585, "COPIES SOLD", 36, WHITE, 800)
    s.set("sold", {"opacity": 0}, 0)
    s.set("lbl", {"opacity": 0}, 0)

    # Home console base (NES-inspired) at (540, 1140)
    console = (
        f'<g id="{s.id("console")}">'
        '<rect x="230" y="1020" width="620" height="220" rx="20" fill="#cbd5e1" stroke="#64748b" stroke-width="6"/>'
        '<rect x="230" y="1140" width="620" height="100" rx="14" fill="#64748b"/>'
        # Cartridge slot
        '<rect x="355" y="1038" width="370" height="36" rx="8" fill="#0f172a"/>'
        # Power LED
        f'<circle id="{s.id("led")}" cx="295" cy="1190" r="14" fill="#334155"/>'
        '<rect x="330" y="1178" width="60" height="24" rx="6" fill="#1e293b"/>'
        '<rect x="405" y="1178" width="60" height="24" rx="6" fill="#1e293b"/>'
        '</g>'
    )
    s.add(console)

    # Game cartridge dropping into the slot
    cart = (
        f'<g id="{s.id("cart")}" {s.glow}>'
        '<rect x="380" y="720" width="320" height="340" rx="16" fill="#94a3b8" stroke="#475569" stroke-width="6"/>'
        '<rect x="415" y="760" width="250" height="210" rx="10" fill="#dc2626"/>'
        '<rect x="440" y="795" width="200" height="55" rx="8" fill="#facc15"/>'
        '<circle cx="540" cy="910" r="28" fill="#fef08a"/>'
        # Bottom connector pins
        '<rect x="425" y="1048" width="230" height="18" fill="#334155"/>'
        '</g>'
    )
    s.add(cart)

    # Shockwave ring on click
    s.add(f'<circle id="{s.id("ring")}" cx="540" cy="1055" r="90" fill="none" stroke="#34d399" stroke-width="8"/>')
    s.set("ring", {"opacity": 0, "scale": 0.4, "svgOrigin": "540 1055"}, 0)

    s.enter("console", {"y": 60}, at=0.05, dur=0.45)
    s.set("cart", {"y": -180, "opacity": 0}, 0)
    s.to("cart", {"y": -140, "opacity": 1}, at=0.15, dur=0.35, ease="power2.out")
    # Click into place
    t_click = d * 0.30
    s.to("cart", {"y": 0}, at=t_click, dur=0.32, ease="power3.in")
    s.to("console", {"y": 10}, at=t_click + 0.30, dur=0.10, ease="power2.out")
    s.to("console", {"y": 0}, at=t_click + 0.40, dur=0.18, ease="back.out(2)")
    s.to("led", {"fill": "#34d399"}, at=t_click + 0.32, dur=0.15)
    s.from_to("ring", {"opacity": 0.9, "scale": 0.4, "svgOrigin": "540 1055"},
              {"opacity": 0, "scale": 2.4, "svgOrigin": "540 1055"}, at=t_click + 0.32, dur=0.6, ease="power2.out")

    s.to("sold", {"opacity": 1}, at=d * 0.34, dur=0.25)
    s.to("lbl", {"opacity": 1}, at=d * 0.42, dur=0.3)
    s.loop("sold", {"scale": 1.06, "svgOrigin": "540 500"}, cycle=0.75, at=d * 0.78)
    return s.build()


def scene_7(p, d, a, sc):
    """34-38s STRONG_CLOSING
    VO: Great companies rarely start where they finish—they keep playing until a wild bet lands.
    Direction: Next-episode card.
    """
    s = Scene(p, d, a)
    s.add(
        f'<g id="{s.id("card")}" {s.glow}>'
        '<rect x="170" y="640" width="740" height="460" rx="34" fill="rgba(15,23,42,0.88)" stroke="#38bdf8" stroke-width="6"/>'
        '</g>'
    )
    s.text("next_lbl", 540, 745, "NEXT EPISODE", 40, BLUE, 900)
    # Teaser LEGO brick graphic
    s.add(
        f'<g id="{s.id("brick")}">'
        '<rect x="440" y="835" width="200" height="105" rx="12" fill="#ef4444" stroke="#fca5a5" stroke-width="5"/>'
        '<rect x="468" y="805" width="44" height="30" rx="6" fill="#ef4444" stroke="#fca5a5" stroke-width="5"/>'
        '<rect x="568" y="805" width="44" height="30" rx="6" fill="#ef4444" stroke="#fca5a5" stroke-width="5"/>'
        '</g>'
    )
    s.text("teaser", 540, 1025, "THE LEGO BRICK", 46, YEL, 900)

    s.enter("card", {"scale": 0.85, "svgOrigin": "540 870"}, at=0.05, dur=0.5)
    s.enter("next_lbl", {"y": -20}, at=0.2, dur=0.4)
    s.enter("brick", {"scale": 0.4, "svgOrigin": "540 870"}, at=0.35, dur=0.5, ease="back.out(1.6)")
    s.enter("teaser", {"y": 20}, at=0.5, dur=0.4)
    s.loop("brick", {"y": -14, "rotation": 4, "svgOrigin": "540 870"}, cycle=0.85, at=0.9)
    return s.build()
