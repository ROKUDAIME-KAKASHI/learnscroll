"""Bespoke animations for clip-custom-smx7fax37: How LearnScroll Turns Scrolling Into Learning

One function per scene, written from that scene's visual direction. Kit and rules: engine/visuals/kit.py
"""
from engine.visuals.kit import BLUE, GREEN, ORANGE, RED, WHITE, YEL, Scene, math  # noqa: F401

HEX_BLUE = "#38bdf8"
HEX_GREEN = "#34d399"
HEX_ORANGE = "#f97316"
HEX_RED = "#ef4444"
HEX_YEL = "#facc15"
HEX_DARK = "#0f172a"
HEX_CARD = "#334155"


def scene_1(p, d, a, sc):
    """0-4s HOOK
    VO: You scroll for hours every day—yet most apps leave you with nothing you remember.
    Direction: A smartphone screen scrolls upward through gray empty cards while a memory meter ticks down toward `0%`.
    """
    s = Scene(p, d, a)
    s.define(
        f'<clipPath id="{s.id("scr")}">'
        '<rect x="210" y="510" width="420" height="800" rx="28"/>'
        "</clipPath>"
    )
    # Smartphone body
    s.add(
        f'<rect id="{s.id("phone")}" x="186" y="470" width="468" height="880" rx="48" '
        f'fill="{HEX_DARK}" stroke="rgba(255,255,255,0.85)" stroke-width="10"/>'
        f'<rect x="355" y="488" width="130" height="12" rx="6" fill="rgba(255,255,255,0.28)"/>'
    )
    # Clipped scrolling gray empty feed cards
    cards = []
    for i in range(6):
        cy = 530 + i * 210
        cards.append(
            f'<rect x="234" y="{cy}" width="372" height="180" rx="22" fill="{HEX_CARD}" opacity="0.85"/>'
            f'<rect x="262" y="{cy + 28}" width="180" height="18" rx="9" fill="rgba(255,255,255,0.16)"/>'
            f'<rect x="262" y="{cy + 62}" width="290" height="14" rx="7" fill="rgba(255,255,255,0.10)"/>'
            f'<rect x="262" y="{cy + 90}" width="230" height="14" rx="7" fill="rgba(255,255,255,0.10)"/>'
        )
    s.add(f'<g clip-path="url(#{s.id("scr")})"><g id="{s.id("cards")}">{"".join(cards)}</g></g>')

    # Memory meter on the right
    s.text("mem_lbl", 830, 505, "MEMORY", 34, WHITE, 800)
    s.add(
        '<rect x="785" y="545" width="90" height="660" rx="45" fill="rgba(255,255,255,0.10)" '
        'stroke="rgba(255,255,255,0.35)" stroke-width="4"/>'
        f'<rect id="{s.id("mbar")}" x="797" y="557" width="66" height="636" rx="33" style="fill:{HEX_ORANGE}"/>'
    )
    s.set("mbar", {"scaleY": 0.8, "transformOrigin": "50% 100%"}, 0)

    s.enter("phone", {"y": 40}, at=0.05, dur=0.45)
    s.from_to("cards", {"y": 0}, {"y": -540}, at=0.2, dur=max(1.0, d - 0.25), ease="none")
    s.to("mbar", {"scaleY": 0.04, "fill": HEX_RED, "transformOrigin": "50% 100%"}, at=0.35, dur=d * 0.72, ease="power2.in")
    s.counter("pct", 830, 1285, 0, at=0.35, dur=d * 0.72, suffix="%", size=64, color=RED, start=80)
    s.loop("mbar", {"opacity": 0.35}, cycle=0.35, at=d * 0.78, ease="none")
    return s.build()


def scene_2(p, d, a, sc):
    """4-9s RELATABLE_CONNECTION
    VO: Between classes or late at night, your thumb keeps swiping through endless empty clips.
    Direction: A glowing thumb swipes upward on a dark phone frame as a late-night clock ticks past `11:30` and empty feed tiles blur by.
    """
    s = Scene(p, d, a)
    s.define(
        f'<clipPath id="{s.id("scr2")}">'
        '<rect x="190" y="520" width="380" height="770" rx="28"/>'
        "</clipPath>"
    )
    # Dark tilted phone frame
    tiles = []
    for i in range(7):
        ty = 540 + i * 200
        tiles.append(
            f'<rect x="212" y="{ty}" width="336" height="170" rx="20" fill="rgba(148,163,184,0.22)"/>'
            f'<rect x="236" y="{ty + 28}" width="160" height="16" rx="8" fill="rgba(255,255,255,0.14)"/>'
            f'<rect x="236" y="{ty + 58}" width="260" height="12" rx="6" fill="rgba(255,255,255,0.08)"/>'
        )
    s.add(
        f'<g id="{s.id("pwrap")}">'
        f'<rect x="170" y="485" width="420" height="840" rx="44" fill="{HEX_DARK}" '
        'stroke="rgba(255,255,255,0.75)" stroke-width="9"/>'
        f'<g clip-path="url(#{s.id("scr2")})"><g id="{s.id("tiles")}">{"".join(tiles)}</g></g>'
        "</g>"
    )
    # Glowing thumb + swipe trail
    s.add(
        f'<g id="{s.id("thumb")}" {s.glow}>'
        f'<circle cx="430" cy="1160" r="46" fill="{s.rgba(BLUE, 0.35)}" stroke="{HEX_BLUE}" stroke-width="6"/>'
        f'<circle cx="430" cy="1160" r="18" fill="{HEX_BLUE}"/>'
        "</g>"
    )
    s.arrow("swipe_arr", 430, 1080, 430, 910, color=BLUE, width=8)

    # Late-night clock on top right
    s.add(
        f'<g id="{s.id("clock")}">'
        f'<circle cx="805" cy="640" r="125" fill="rgba(15,23,42,0.85)" stroke="rgba(255,255,255,0.8)" stroke-width="8"/>'
        '<circle cx="805" cy="640" r="9" fill="#ffffff"/>'
        '<line x1="805" y1="640" x2="770" y2="570" stroke="#ffffff" stroke-width="9" stroke-linecap="round"/>'
        f'<line id="{s.id("minhand")}" x1="805" y1="640" x2="805" y2="735" stroke="{HEX_YEL}" stroke-width="7" stroke-linecap="round"/>'
        "</g>"
    )
    s.text("time_txt", 805, 825, "11:30 PM", 40, YEL, 800)

    s.enter("pwrap", {"y": 50}, at=0.05, dur=0.45)
    s.enter("clock", {"scale": 0.6, "svgOrigin": "805 640"}, at=0.15, dur=0.5, ease="back.out(2)")
    s.from_to("tiles", {"y": 0}, {"y": -720}, at=0.25, dur=max(1.2, d - 0.3), ease="none")
    s.to("minhand", {"rotation": 150, "svgOrigin": "805 640"}, at=0.3, dur=d * 0.85, ease="none")
    s.loop("thumb", {"y": -150}, cycle=0.65, at=0.25)
    s.loop("swipe_arr", {"y": -30, "opacity": 0.35}, cycle=0.65, at=0.25)
    return s.build()


def scene_3(p, d, a, sc):
    """9-14s CURIOSITY_BUILD_UP
    VO: What if every single swipe taught you one clear idea in just thirty-eight seconds?
    Direction: A single vertical reel frame locks into focus with a bright `38 s` countdown arc and a glowing lightbulb pulsing in the center.
    """
    s = Scene(p, d, a)
    # Focused vertical reel frame
    s.add(
        f'<g id="{s.id("reel")}" {s.glow}>'
        f'<rect x="300" y="480" width="480" height="860" rx="44" fill="rgba(15,23,42,0.9)" '
        f'stroke="{HEX_BLUE}" stroke-width="10"/>'
        "</g>"
    )
    # 38s countdown arc
    circ = 2 * math.pi * 155
    s.add(
        f'<circle cx="540" cy="925" r="155" fill="none" stroke="rgba(255,255,255,0.12)" stroke-width="16"/>'
        f'<circle id="{s.id("arc")}" cx="540" cy="925" r="155" fill="none" stroke="{HEX_YEL}" '
        f'stroke-width="16" stroke-linecap="round" stroke-dasharray="{circ:.1f}" '
        f'stroke-dashoffset="{circ:.1f}" transform="rotate(-90 540 925)"/>'
    )
    # Glowing lightbulb icon in center-top
    s.add(
        f'<g id="{s.id("bulb")}" {s.glow}>'
        f'<path d="M540 520 C495 520 465 554 465 595 C465 626 485 646 502 665 L502 692 L578 692 L578 665 '
        f'C595 646 615 626 615 595 C615 554 585 520 540 520 Z" fill="{s.rgba(YEL, 0.28)}" '
        f'stroke="{HEX_YEL}" stroke-width="8" stroke-linejoin="round"/>'
        '<line x1="512" y1="714" x2="568" y2="714" stroke="#ffffff" stroke-width="8" stroke-linecap="round"/>'
        "</g>"
    )
    s.counter("sec", 540, 947, 38, at=0.35, dur=1.4, suffix=" s", size=74, color=YEL, start=0)
    s.text("idea_lbl", 540, 1175, "ONE CLEAR IDEA", 40, WHITE, 800)

    s.enter("reel", {"scale": 0.7, "svgOrigin": "540 910"}, at=0.1, dur=0.55, ease="back.out(2)")
    s.draw("arc", circ, at=0.35, dur=1.4, ease="power2.out")
    s.enter("bulb", {"scale": 0.4, "svgOrigin": "540 610"}, at=0.25, dur=0.5, ease="back.out(2.5)")
    s.loop("bulb", {"scale": 1.1, "svgOrigin": "540 610"}, cycle=0.7, at=0.9)
    s.enter("idea_lbl", {"y": 30}, at=0.8, dur=0.45)
    return s.build()


def scene_4(p, d, a, sc):
    """14-23s CORE_EXPLANATION
    VO: LearnScroll replaces mindless feeds with animated seven-scene explainers. Each reel pairs spoken narration and timed captions with custom visuals that move.
    Direction: Seven numbered scene tiles (`1` to `7`) fan out into a vertical reel, synced with a speaking waveform and animated caption bars.
    """
    s = Scene(p, d, a)
    colors = [HEX_BLUE, HEX_GREEN, HEX_YEL, HEX_ORANGE, "#a78bfa", "#f472b6", HEX_BLUE]
    # Vertical reel container
    s.add(
        f'<rect id="{s.id("frame4")}" x="240" y="450" width="600" height="720" rx="38" '
        f'fill="rgba(15,23,42,0.88)" stroke="rgba(255,255,255,0.65)" stroke-width="8"/>'
    )
    s.enter("frame4", {"scale": 0.85, "svgOrigin": "540 810"}, at=0.05, dur=0.45)

    # 7 numbered scene tiles fanning out into the reel
    for i in range(7):
        col = colors[i]
        ty = 485 + i * 94
        s.add(
            f'<g id="{s.id(f"t{i}")}">'
            f'<rect x="275" y="{ty}" width="530" height="78" rx="18" fill="rgba(255,255,255,0.08)" '
            f'stroke="{col}" stroke-width="4"/>'
            f'<circle cx="325" cy="{ty + 39}" r="22" fill="{col}"/>'
            f'<text x="325" y="{ty + 49}" text-anchor="middle" fill="{HEX_DARK}" '
            f'font-size="28" font-weight="900" font-family="system-ui,sans-serif">{i + 1}</text>'
            f'<rect x="370" y="{ty + 22}" width="240" height="14" rx="7" fill="rgba(255,255,255,0.7)"/>'
            f'<rect x="370" y="{ty + 46}" width="360" height="10" rx="5" fill="rgba(255,255,255,0.32)"/>'
            "</g>"
        )
        s.enter(f"t{i}", {"x": -120 if i % 2 == 0 else 120, "scale": 0.85, "svgOrigin": f"540 {ty + 39}"},
                at=0.25 + i * 0.22, dur=0.45, ease="back.out(1.6)")

    # Speaking waveform below reel
    heights = [36, 72, 110, 84, 128, 96, 120, 74, 102, 64, 38]
    for j, bh in enumerate(heights):
        bx = 270 + j * 52
        by = 1260 - bh / 2
        s.add(f'<rect id="{s.id(f"w{j}")}" x="{bx}" y="{by:.0f}" width="22" height="{bh}" rx="11" fill="{HEX_BLUE}"/>')
        s.set(f"w{j}", {"scaleY": 0.35, "transformOrigin": "50% 50%"}, 0)
        s.loop(f"w{j}", {"scaleY": 1.0, "transformOrigin": "50% 50%"}, cycle=0.35 + (j % 4) * 0.09, at=1.2 + (j % 3) * 0.08)

    # Animated caption bars at bottom of stage
    s.add(
        f'<rect id="{s.id("cap1")}" x="240" y="1355" width="600" height="22" rx="11" fill="{HEX_YEL}"/>'
        f'<rect id="{s.id("cap2")}" x="310" y="1392" width="460" height="18" rx="9" fill="rgba(255,255,255,0.75)"/>'
    )
    s.set("cap1", {"scaleX": 0, "transformOrigin": "0% 50%"}, 0)
    s.set("cap2", {"scaleX": 0, "transformOrigin": "0% 50%"}, 0)
    s.to("cap1", {"scaleX": 1, "transformOrigin": "0% 50%"}, at=d * 0.45, dur=0.8, ease="power2.out")
    s.to("cap2", {"scaleX": 1, "transformOrigin": "0% 50%"}, at=d * 0.58, dur=0.8, ease="power2.out")
    return s.build()


def scene_5(p, d, a, sc):
    """23-29s THE_BIG_REVEAL
    VO: Here's the twist: watching isn't enough. Each reel ends with a quick quiz right in your feed.
    Direction: A reel card flips to reveal three interactive quiz options (`A`, `B`, `C`), highlighting the green check on the winning answer.
    """
    s = Scene(p, d, a)
    s.add(
        f'<g id="{s.id("qcard")}">'
        f'<rect x="210" y="480" width="660" height="820" rx="40" fill="rgba(15,23,42,0.92)" '
        f'stroke="{HEX_YEL}" stroke-width="8"/>'
        "</g>"
    )
    s.text("qhead", 540, 565, "QUICK QUIZ", 44, YEL, 900)
    s.enter("qcard", {"scaleX": 0, "svgOrigin": "540 890"}, at=0.1, dur=0.55, ease="back.out(1.4)")
    s.enter("qhead", {"y": -20}, at=0.35, dur=0.4)

    opts = [("A", 650, False), ("B", 840, True), ("C", 1030, False)]
    for letter, oy, is_win in opts:
        key = f"opt_{letter}"
        s.add(
            f'<g id="{s.id(key)}">'
            f'<rect id="{s.id(key + "_bg")}" x="260" y="{oy}" width="560" height="140" rx="26" '
            'fill="rgba(255,255,255,0.08)" stroke="rgba(255,255,255,0.35)" stroke-width="5"/>'
            f'<circle cx="330" cy="{oy + 70}" r="34" fill="rgba(255,255,255,0.18)"/>'
            f'<text x="330" y="{oy + 82}" text-anchor="middle" fill="#ffffff" '
            f'font-size="36" font-weight="900" font-family="system-ui,sans-serif">{letter}</text>'
            f'<rect x="390" y="{oy + 45}" width="260" height="18" rx="9" fill="rgba(255,255,255,0.65)"/>'
            f'<rect x="390" y="{oy + 78}" width="180" height="14" rx="7" fill="rgba(255,255,255,0.30)"/>'
            "</g>"
        )
        s.enter(key, {"y": 30}, at=0.45 + (0.15 if letter == "B" else 0.3 if letter == "C" else 0.0), dur=0.4)

    # Winning check on B
    s.add(
        f'<path id="{s.id("chk")}" d="M720 910 L748 938 L792 882" fill="none" stroke="{HEX_GREEN}" '
        'stroke-width="12" stroke-linecap="round" stroke-linejoin="round" '
        'stroke-dasharray="120" stroke-dashoffset="120"/>'
    )
    hit = d * 0.48
    s.to("opt_B_bg", {"fill": s.rgba(GREEN, 0.25), "stroke": HEX_GREEN}, at=hit, dur=0.35)
    s.to("opt_B", {"scale": 1.04, "svgOrigin": "540 910"}, at=hit, dur=0.35, ease="back.out(2)")
    s.to("opt_A", {"opacity": 0.4}, at=hit, dur=0.35)
    s.to("opt_C", {"opacity": 0.4}, at=hit, dur=0.35)
    s.draw("chk", 120, at=hit + 0.15, dur=0.45)
    s.loop("opt_B", {"scale": 1.01, "svgOrigin": "540 910"}, cycle=0.7, at=hit + 0.65)
    return s.build()


def scene_6(p, d, a, sc):
    """29-34s REAL_WORLD_APPLICATION
    VO: Explore topics from coding to space, track your streak, or pitch your own seven-scene script.
    Direction: Topic badges for Coding, Space, and Finance orbit a rising streak flame beside a Create-tab script card.
    """
    s = Scene(p, d, a)
    # Streak flame on left-center
    s.add(
        f'<g id="{s.id("flame")}" {s.glow}>'
        f'<path d="M350 740 C395 805 430 855 430 915 C430 970 392 1015 340 1015 C288 1015 250 970 250 915 '
        f'C250 865 280 825 305 795 C312 820 330 830 335 815 C340 795 338 765 350 740 Z" '
        f'fill="{HEX_ORANGE}" stroke="{HEX_YEL}" stroke-width="6"/>'
        f'<path d="M342 865 C365 895 378 920 378 948 C378 975 360 995 340 995 C320 995 302 975 302 948 '
        f'C302 920 318 892 342 865 Z" fill="{HEX_YEL}"/>'
        "</g>"
    )
    s.counter("streak", 340, 1140, 7, at=0.35, dur=1.0, suffix=" DAYS", size=46, color=ORANGE, start=1)
    s.enter("flame", {"scale": 0.4, "y": 40, "svgOrigin": "340 900"}, at=0.1, dur=0.5, ease="back.out(2)")
    s.loop("flame", {"scale": 1.08, "svgOrigin": "340 900"}, cycle=0.55, at=0.65)

    # Orbiting topic badges
    badges = [
        ("b_code", 220, 560, "CODING", HEX_BLUE),
        ("b_space", 470, 520, "SPACE", "#a78bfa"),
        ("b_fin", 180, 1260, "FINANCE", HEX_GREEN),
    ]
    for idx, (bk, bx, by, lbl, col) in enumerate(badges):
        s.add(
            f'<g id="{s.id(bk)}">'
            f'<rect x="{bx - 105}" y="{by - 38}" width="210" height="76" rx="38" fill="{HEX_DARK}" '
            f'stroke="{col}" stroke-width="5"/>'
            f'<text x="{bx}" y="{by + 12}" text-anchor="middle" fill="#ffffff" '
            f'font-size="30" font-weight="800" font-family="system-ui,sans-serif">{lbl}</text>'
            "</g>"
        )
        s.enter(bk, {"scale": 0.5, "svgOrigin": f"{bx} {by}"}, at=0.2 + idx * 0.18, dur=0.45, ease="back.out(2)")
        s.loop(bk, {"y": -14 if idx % 2 == 0 else 14}, cycle=0.9 + idx * 0.15, at=0.75)

    # Create-tab script card on right
    s.add(
        f'<g id="{s.id("ccard")}">'
        f'<rect x="570" y="650" width="380" height="510" rx="34" fill="rgba(15,23,42,0.92)" '
        f'stroke="{HEX_BLUE}" stroke-width="6"/>'
        '<circle cx="895" cy="705" r="28" fill="#38bdf8"/>'
        '<line x1="881" y1="705" x2="909" y2="705" stroke="#0f172a" stroke-width="6" stroke-linecap="round"/>'
        '<line x1="895" y1="691" x2="895" y2="719" stroke="#0f172a" stroke-width="6" stroke-linecap="round"/>'
        "</g>"
    )
    s.text("clbl", 730, 720, "CREATE", 38, BLUE, 900)
    s.enter("ccard", {"x": 80}, at=0.35, dur=0.5, ease="power3.out")
    s.enter("clbl", {"x": 80}, at=0.35, dur=0.5, ease="power3.out")
    for k in range(5):
        ly = 795 + k * 64
        w = 270 if k % 2 == 0 else 210
        s.add(
            f'<line id="{s.id(f"ln{k}")}" x1="620" y1="{ly}" x2="{620 + w}" y2="{ly}" '
            f'stroke="rgba(255,255,255,0.75)" stroke-width="12" stroke-linecap="round" '
            f'stroke-dasharray="{w}" stroke-dashoffset="{w}"/>'
        )
        s.draw(f"ln{k}", w, at=0.65 + k * 0.22, dur=0.4)
    return s.build()


def scene_7(p, d, a, sc):
    """34-38s STRONG_CLOSING
    VO: Stop scrolling to forget—open LearnScroll and make every thirty-eight-second swipe something you remember.
    Direction: The LearnScroll vertical reel glows bright against a dark background as the memory meter locks at `100%`, fading into a next-episode card.
    """
    s = Scene(p, d, a)
    # Glowing LearnScroll vertical reel
    s.add(
        f'<g id="{s.id("hero")}" {s.glow}>'
        f'<rect x="315" y="470" width="450" height="720" rx="46" fill="rgba(15,23,42,0.94)" '
        f'stroke="{HEX_BLUE}" stroke-width="10"/>'
        f'<circle cx="540" cy="830" r="95" fill="{s.rgba(BLUE, 0.22)}" stroke="{HEX_BLUE}" stroke-width="6"/>'
        '<polygon points="515,785 515,875 590,830" fill="#ffffff"/>'
        "</g>"
    )
    s.text("brand", 540, 1265, "LEARNSCROLL", 56, WHITE, 900)
    s.counter("mem100", 540, 1365, 100, at=0.35, dur=1.2, suffix="%", size=68, color=GREEN, start=38)

    s.enter("hero", {"scale": 0.72, "svgOrigin": "540 830"}, at=0.1, dur=0.55, ease="back.out(2)")
    s.enter("brand", {"y": 30}, at=0.3, dur=0.45)
    s.loop("hero", {"scale": 1.03, "svgOrigin": "540 830"}, cycle=0.75, at=0.7)
    return s.build()
