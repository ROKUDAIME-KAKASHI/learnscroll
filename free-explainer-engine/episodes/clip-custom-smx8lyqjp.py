"""Bespoke animations for clip-custom-smx8lyqjp: Why Random Videos Beat Explainers

One function per scene, written from that scene's visual direction. Kit and rules: engine/visuals/kit.py
"""
from engine.visuals.kit import BLUE, GREEN, ORANGE, RED, WHITE, YEL, Scene, math  # noqa: F401

HEX_BG_CARD = "rgba(15,23,42,0.88)"
HEX_YEL = "#facc15"
HEX_BLUE = "#60a5fa"
HEX_GREEN = "#34d399"
HEX_RED = "#ef4444"
HEX_ORANGE = "#f97316"


def scene_1(p, d, a, sc):
    """0-4s HOOK
    VO: You skip a 60-second science video—yet watch 12 random clips in a row.
    Direction: Split comparison where a `60s` explainer card is swiped away while `12` bright random clip cards pop and stack rapidly.
    """
    s = Scene(p, d, a)
    # Center divider
    s.add('<line x1="540" y1="480" x2="540" y2="1360" stroke="rgba(255,255,255,0.18)" stroke-width="4" stroke-dasharray="14 12"/>')

    # Left: 60s explainer card that gets swiped away
    exp_inner = (
        f'<rect x="90" y="640" width="360" height="520" rx="32" fill="{HEX_BG_CARD}" stroke="{HEX_BLUE}" stroke-width="8"/>'
        f'<rect x="135" y="960" width="270" height="22" rx="11" fill="rgba(255,255,255,0.28)"/>'
        f'<rect x="135" y="1005" width="190" height="22" rx="11" fill="rgba(255,255,255,0.18)"/>'
    )
    s.group("exp", exp_inner)
    s.icon("bulb", "exp_i", 270, 820, 130, BLUE)
    s.text("t60", 270, 580, "60s", 64, BLUE, 900)
    s.enter("exp", {"y": 40}, at=0.05, dur=0.35)
    s.enter("exp_i", {"scale": 0.4, "svgOrigin": "270 820"}, at=0.1, dur=0.35)
    s.enter("t60", {"y": 20}, at=0.1, dur=0.3)

    # Swipe away explainer card & icon
    swipe_at = min(1.1, d * 0.32)
    for k in ("exp", "exp_i", "t60"):
        s.to(k, {"x": -520, "rotation": -16, "opacity": 0, "svgOrigin": "270 900"}, at=swipe_at, dur=0.55, ease="power2.in")

    # Right: 12 bright random clip cards popping & stacking rapidly
    colors = [HEX_YEL, HEX_ORANGE, HEX_RED, HEX_GREEN, HEX_BLUE]
    s.counter("cnt12", 780, 540, 12, at=0.45, dur=max(1.4, d * 0.55), size=84, color=YEL)
    s.text("lbl_clips", 780, 600, "CLIPS", 34, WHITE, 700)
    s.enter("lbl_clips", {"y": 15}, at=0.45, dur=0.3)

    for i in range(12):
        col = colors[i % len(colors)]
        dx = ((i % 3) - 1) * 18
        dy = -i * 12
        rot = ((i % 5) - 2) * 3
        cx, cy = 780 + dx, 940 + dy
        card_id = f"rc{i}"
        s.add(
            f'<g id="{s.id(card_id)}" opacity="0">'
            f'<rect x="{cx - 140}" y="{cy - 190}" width="280" height="380" rx="28" fill="{HEX_BG_CARD}" stroke="{col}" stroke-width="8"/>'
            f'<polygon points="{cx - 32},{cy - 44} {cx - 32},{cy + 44} {cx + 46},{cy}" fill="{col}"/>'
            f'</g>'
        )
        pop_t = 0.45 + i * min(0.18, (d - 0.8) / 12)
        s.from_to(
            card_id,
            {"scale": 0.4, "opacity": 0, "rotation": rot - 10, "svgOrigin": f"{cx} {cy}"},
            {"scale": 1, "opacity": 1, "rotation": rot, "svgOrigin": f"{cx} {cy}"},
            at=pop_t,
            dur=0.25,
            ease="back.out(2.2)",
        )
    s.loop("rc11", {"y": -14}, cycle=0.55, at=max(1.5, d * 0.65))
    return s.build()


def scene_2(p, d, a, sc):
    """4-9s RELATABLE_CONNECTION
    VO: You open your phone to learn one thing, and twenty minutes vanish on random feeds.
    Direction: Smartphone screen scrolling upward continuously as a clock hand spins past `20` minutes.
    """
    s = Scene(p, d, a)
    # Clip path for phone screen
    s.define(f'<clipPath id="{s.id("scr_clip")}"><rect x="145" y="545" width="370" height="750" rx="28"/></clipPath>')

    # Smartphone body (left)
    s.add(
        f'<rect id="{s.id("phone")}" x="120" y="510" width="420" height="820" rx="48" fill="{HEX_BG_CARD}" stroke="#e2e8f0" stroke-width="10"/>'
        f'<rect x="275" y="528" width="110" height="12" rx="6" fill="rgba(255,255,255,0.35)"/>'
    )
    # Scrolling feed items inside clipped screen
    feed_cols = [HEX_YEL, HEX_BLUE, HEX_ORANGE, HEX_GREEN, HEX_RED, HEX_YEL, HEX_BLUE, HEX_ORANGE]
    cards = []
    for i, col in enumerate(feed_cols):
        cy = 580 + i * 240
        cards.append(
            f'<rect x="175" y="{cy}" width="310" height="205" rx="22" fill="rgba(30,41,59,0.95)" stroke="{col}" stroke-width="6"/>'
            f'<circle cx="235" cy="{cy + 65}" r="26" fill="{col}" opacity="0.85"/>'
            f'<rect x="280" y="{cy + 48}" width="160" height="16" rx="8" fill="rgba(255,255,255,0.5)"/>'
            f'<rect x="280" y="{cy + 78}" width="110" height="14" rx="7" fill="rgba(255,255,255,0.25)"/>'
            f'<polygon points="320,{cy + 125} 320,{cy + 170} 360,{cy + 148}" fill="{col}"/>'
        )
    s.add(f'<g clip-path="url(#{s.id("scr_clip")})"><g id="{s.id("feed")}">{"".join(cards)}</g></g>')
    s.enter("phone", {"y": 50}, at=0.05, dur=0.45)
    s.to("feed", {"y": -1150}, at=0.2, dur=max(1.5, d - 0.3), ease="none")

    # Right: Clock face + spinning minute hand + 20 min counter
    cx, cy, r = 790, 820, 165
    ticks = []
    for k in range(12):
        ang = math.radians(k * 30 - 90)
        x1, y1 = cx + (r - 22) * math.cos(ang), cy + (r - 22) * math.sin(ang)
        x2, y2 = cx + (r - 6) * math.cos(ang), cy + (r - 6) * math.sin(ang)
        ticks.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="rgba(255,255,255,0.45)" stroke-width="5" stroke-linecap="round"/>')
    s.add(
        f'<g id="{s.id("clk")}">'
        f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="rgba(15,23,42,0.85)" stroke="{HEX_ORANGE}" stroke-width="10"/>'
        + "".join(ticks)
        + f'<circle cx="{cx}" cy="{cy}" r="14" fill="{HEX_YEL}"/>'
        f'</g>'
    )
    # 20-minute wedge arc
    s.add(f'<path id="{s.id("wedge")}" d="M{cx} {cy} L{cx} {cy - r + 24} A{r - 24} {r - 24} 0 0 1 {cx + (r - 24) * math.sin(math.radians(120)):.1f} {cy - (r - 24) * math.cos(math.radians(120)):.1f} Z" fill="{s.rgba(ORANGE, 0.28)}" opacity="0"/>')
    s.add(f'<line id="{s.id("hand")}" x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy - r + 32}" stroke="{HEX_YEL}" stroke-width="12" stroke-linecap="round"/>')

    s.enter("clk", {"scale": 0.4, "svgOrigin": f"{cx} {cy}"}, at=0.25, dur=0.45, ease="back.out(2)")
    s.enter("hand", {"opacity": 0}, at=0.35, dur=0.25)
    s.to("wedge", {"opacity": 1}, at=0.45, dur=max(1.2, d * 0.65))
    s.to("hand", {"rotation": 120, "svgOrigin": f"{cx} {cy}"}, at=0.4, dur=max(1.4, d * 0.7), ease="power1.inOut")
    s.counter("mins", cx, 1085, 20, at=0.4, dur=max(1.4, d * 0.7), suffix=" min", size=72, color=ORANGE)
    s.loop("hand", {"rotation": 126, "svgOrigin": f"{cx} {cy}"}, cycle=0.45, at=max(1.8, d * 0.75))
    return s.build()


def scene_3(p, d, a, sc):
    """9-14s CURIOSITY_BUILD_UP
    VO: Why does your brain pick mindless chaos over something actually useful?
    Direction: Glowing brain weighing a chaotic spinning star against a structured book with a rising question mark.
    """
    s = Scene(p, d, a)
    # Glowing brain at top center
    s.add(f'<circle id="{s.id("bglow")}" cx="540" cy="560" r="135" fill="{s.rgba(BLUE, 0.22)}" {s.glow}/>')
    s.icon("brain", "br", 540, 560, 175, BLUE)
    s.enter("bglow", {"scale": 0.4, "svgOrigin": "540 560"}, at=0.05, dur=0.45)
    s.enter("br", {"scale": 0.4, "svgOrigin": "540 560"}, at=0.1, dur=0.5, ease="back.out(2)")
    s.loop("bglow", {"scale": 1.15, "opacity": 0.5, "svgOrigin": "540 560"}, cycle=0.9, at=0.6)

    # Fulcrum & balance beam
    s.add('<polygon points="540,840 500,920 580,920" fill="rgba(255,255,255,0.55)"/>')
    beam_inner = (
        '<line x1="230" y1="840" x2="850" y2="840" stroke="#e2e8f0" stroke-width="12" stroke-linecap="round"/>'
        '<circle cx="540" cy="840" r="16" fill="#fff"/>'
    )
    s.group("beam", beam_inner)
    s.enter("beam", {"scaleX": 0, "svgOrigin": "540 840"}, at=0.3, dur=0.45)

    # Left: chaotic 8-point spinning star
    pts = []
    for i in range(16):
        ang = math.radians(i * 22.5)
        rad = 95 if i % 2 == 0 else 44
        pts.append(f"{260 + rad * math.cos(ang):.1f},{730 + rad * math.sin(ang):.1f}")
    s.add(f'<polygon id="{s.id("star")}" points="{" ".join(pts)}" fill="{HEX_YEL}" stroke="{HEX_ORANGE}" stroke-width="6"/>')
    s.enter("star", {"scale": 0.2, "svgOrigin": "260 730"}, at=0.45, dur=0.4, ease="back.out(2.5)")

    # Right: structured book / doc icon
    s.icon("doc", "book", 820, 730, 130, GREEN)
    s.enter("book", {"scale": 0.2, "svgOrigin": "820 730"}, at=0.55, dur=0.4, ease="back.out(2)")

    # Tilt beam toward chaos (left side drops, right side rises)
    tilt_at = min(1.2, d * 0.35)
    s.to("beam", {"rotation": -14, "svgOrigin": "540 840"}, at=tilt_at, dur=0.7, ease="back.out(1.7)")
    s.to("star", {"y": 75, "rotation": 360, "svgOrigin": "260 730"}, at=tilt_at, dur=1.2, ease="power2.out")
    s.to("book", {"y": -75}, at=tilt_at, dur=0.7, ease="back.out(1.7)")
    s.loop("star", {"rotation": 405, "svgOrigin": "260 730"}, cycle=0.7, at=tilt_at + 1.2)

    # Rising question mark at bottom
    s.text("qm", 540, 1260, "?", 190, YEL, 900)
    s.enter("qm", {"y": 80, "scale": 0.4, "svgOrigin": "540 1200"}, at=max(1.4, d * 0.45), dur=0.55, ease="back.out(2.5)")
    s.loop("qm", {"y": -16}, cycle=0.75, at=max(2.0, d * 0.6))
    return s.build()


def scene_4(p, d, a, sc):
    """14-23s CORE_EXPLANATION
    VO: Random clips deliver instant novelty with almost zero mental effort. Informative explainers force your working memory to connect ideas, which burns real energy.
    Direction: Two energy meters side by side: random clip coasts at `0` effort while the explainer builds connected gear blocks and drains a battery.
    """
    s = Scene(p, d, a)
    s.add('<line x1="540" y1="470" x2="540" y2="1380" stroke="rgba(255,255,255,0.18)" stroke-width="4" stroke-dasharray="14 12"/>')

    # Left: RANDOM — 0 effort, floating novelty bubbles
    s.text("lbl_r", 290, 530, "RANDOM", 44, YEL, 900)
    s.enter("lbl_r", {"y": 20}, at=0.1, dur=0.35)
    # Effort meter at 0
    s.add('<rect x="150" y="1060" width="280" height="44" rx="22" fill="rgba(255,255,255,0.12)" stroke="rgba(255,255,255,0.4)" stroke-width="4"/>')
    s.add(f'<rect id="{s.id("r_bar")}" x="158" y="1068" width="16" height="28" rx="14" fill="{HEX_GREEN}"/>')
    s.text("r_zero", 290, 1180, "0 EFFORT", 42, GREEN, 800)
    s.enter("r_zero", {"scale": 0.5, "svgOrigin": "290 1165"}, at=0.35, dur=0.4)

    for i, (bx, by, col) in enumerate([(210, 760, HEX_YEL), (340, 700, HEX_ORANGE), (280, 880, HEX_BLUE)]):
        s.add(f'<circle id="{s.id(f"bub{i}")}" cx="{bx}" cy="{by}" r="42" fill="{col}" opacity="0.85"/>')
        s.enter(f"bub{i}", {"scale": 0.2, "svgOrigin": f"{bx} {by}"}, at=0.25 + i * 0.2, dur=0.4, ease="back.out(2)")
        s.loop(f"bub{i}", {"y": -26}, cycle=0.9 + i * 0.2, at=0.7 + i * 0.2)

    # Right: EXPLAINER — connected gear blocks + draining energy battery
    s.text("lbl_e", 790, 530, "EXPLAINER", 44, BLUE, 900)
    s.enter("lbl_e", {"y": 20}, at=0.2, dur=0.35)

    # Connecting lines between 3 gears (drawn with stroke-dashoffset)
    s.add(f'<path id="{s.id("link1")}" d="M700 720 L880 780" fill="none" stroke="{HEX_BLUE}" stroke-width="8" stroke-linecap="round" stroke-dasharray="195" stroke-dashoffset="195"/>')
    s.add(f'<path id="{s.id("link2")}" d="M880 780 L760 930" fill="none" stroke="{HEX_BLUE}" stroke-width="8" stroke-linecap="round" stroke-dasharray="195" stroke-dashoffset="195"/>')
    s.icon("gear", "g1", 700, 720, 110, BLUE)
    s.icon("gear", "g2", 880, 780, 95, WHITE)
    s.icon("gear", "g3", 760, 930, 110, BLUE)

    g_at = max(1.8, d * 0.32)
    s.enter("g1", {"scale": 0.2, "svgOrigin": "700 720"}, at=g_at, dur=0.4, ease="back.out(2)")
    s.draw("link1", 195, at=g_at + 0.3, dur=0.5)
    s.enter("g2", {"scale": 0.2, "svgOrigin": "880 780"}, at=g_at + 0.5, dur=0.4, ease="back.out(2)")
    s.draw("link2", 195, at=g_at + 0.75, dur=0.5)
    s.enter("g3", {"scale": 0.2, "svgOrigin": "760 930"}, at=g_at + 0.95, dur=0.4, ease="back.out(2)")

    s.to("g1", {"rotation": 360, "svgOrigin": "700 720"}, at=g_at + 0.4, dur=max(2.0, d - g_at - 0.5), ease="none")
    s.to("g2", {"rotation": -360, "svgOrigin": "880 780"}, at=g_at + 0.7, dur=max(1.8, d - g_at - 0.8), ease="none")
    s.to("g3", {"rotation": 360, "svgOrigin": "760 930"}, at=g_at + 1.1, dur=max(1.6, d - g_at - 1.2), ease="none")

    # Draining energy battery bar on the right
    s.add('<rect x="650" y="1060" width="280" height="44" rx="22" fill="rgba(255,255,255,0.12)" stroke="rgba(255,255,255,0.5)" stroke-width="4"/>')
    s.add(f'<rect id="{s.id("ebat")}" x="658" y="1068" width="264" height="28" rx="14" style="fill:{HEX_GREEN}"/>')
    s.counter("epct", 790, 1180, 25, at=g_at + 0.3, dur=max(2.2, d * 0.52), suffix="%", size=58, color=ORANGE, start=100)
    s.to("ebat", {"scaleX": 0.25, "fill": HEX_RED, "transformOrigin": "0% 50%"}, at=g_at + 0.3, dur=max(2.2, d * 0.52), ease="power2.inOut")
    return s.build()


def scene_5(p, d, a, sc):
    """23-29s THE_BIG_REVEAL
    VO: But here's the twist: unpredictability triggers dopamine spikes, turning every swipe into a tiny slot machine.
    Direction: Slot-machine reel inside a phone spinning three mismatched icons as yellow dopamine sparks burst upward.
    """
    s = Scene(p, d, a)
    # Phone frame
    s.add(f'<rect id="{s.id("slot_ph")}" x="250" y="540" width="580" height="820" rx="54" fill="{HEX_BG_CARD}" stroke="{HEX_YEL}" stroke-width="10"/>')
    s.text("dop_lbl", 540, 650, "DOPAMINE", 56, YEL, 900)
    s.enter("slot_ph", {"scale": 0.85, "svgOrigin": "540 950"}, at=0.05, dur=0.45)
    s.enter("dop_lbl", {"scale": 0.5, "svgOrigin": "540 635"}, at=0.2, dur=0.4)

    # 3 reel windows
    reel_xs = [365, 540, 715]
    win_y, win_h = 770, 220
    reel_icons = [
        ["coin", "star", "bolt"],
        ["rocket", "trophy", "crown"],
        ["bolt", "coin", "rocket"],
    ]
    reel_cols = [YEL, ORANGE, GREEN]
    for idx, rx in enumerate(reel_xs):
        cid = f"rc_{idx}"
        s.define(f'<clipPath id="{s.id(cid)}"><rect x="{rx - 68}" y="{win_y}" width="136" height="{win_h}" rx="20"/></clipPath>')
        s.add(f'<rect x="{rx - 68}" y="{win_y}" width="136" height="{win_h}" rx="20" fill="rgba(255,255,255,0.08)" stroke="rgba(255,255,255,0.45)" stroke-width="5"/>')

        # Build a vertical strip of 4 items that scrolls into the final icon
        strip_items = []
        items = reel_icons[idx] + [reel_icons[idx][0]]
        for j, name in enumerate(items):
            iy = win_y + 110 - j * 220
            col = reel_cols[(idx + j) % len(reel_cols)]
            if name == "star":
                strip_items.append(f'<circle cx="{rx}" cy="{iy}" r="38" fill="{HEX_YEL}"/>')
            else:
                from engine.visuals.hf_archetypes import icon as _icon
                strip_items.append(_icon(name, s.id(f"ri_{idx}_{j}"), rx, iy, 96, col))
        s.add(f'<g clip-path="url(#{s.id(cid)})"><g id="{s.id(f"strip_{idx}")}">{"".join(strip_items)}</g></g>')

        spin_dur = max(1.2, d * (0.42 + idx * 0.08))
        s.to(f"strip_{idx}", {"y": 660}, at=0.3, dur=spin_dur, ease="back.out(1.2)")

    # Dopamine sparks bursting upward when reels lock
    burst_at = max(1.6, d * 0.56)
    for k in range(10):
        ang = math.radians(-155 + k * (130 / 9))
        dist = 240 + (k % 3) * 75
        sx, sy = 540 + (k - 4.5) * 38, 740
        tx, ty = sx + dist * math.cos(ang), sy + dist * math.sin(ang)
        sp_id = f"sp_{k}"
        s.add(f'<circle id="{s.id(sp_id)}" cx="{sx:.0f}" cy="{sy:.0f}" r="{12 + (k % 3) * 4}" fill="{HEX_YEL if k % 2 == 0 else HEX_ORANGE}" opacity="0"/>')
        s.from_to(sp_id, {"x": 0, "y": 0, "opacity": 1, "scale": 1}, {"x": tx - sx, "y": ty - sy, "opacity": 0, "scale": 0.2}, at=burst_at + (k % 3) * 0.08, dur=0.9, ease="power2.out")

    s.loop("dop_lbl", {"scale": 1.08, "svgOrigin": "540 635"}, cycle=0.45, at=burst_at)
    return s.build()


def scene_6(p, d, a, sc):
    """29-34s REAL_WORLD_APPLICATION
    VO: Good explainers fight back by hooking you in 3 seconds and cutting wasted steps.
    Direction: Stopwatch snapping to `3s` while a cluttered timeline trims down into a fast, glowing explainer arrow.
    """
    s = Scene(p, d, a)
    # Top: Stopwatch snapping to 3s
    cx, cy, r = 540, 660, 145
    s.add(
        f'<g id="{s.id("sw")}">'
        f'<rect x="515" y="485" width="50" height="30" rx="8" fill="#e2e8f0"/>'
        f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{HEX_BG_CARD}" stroke="{HEX_GREEN}" stroke-width="10"/>'
        f'</g>'
    )
    s.add(f'<line id="{s.id("sw_h")}" x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy - r + 28}" stroke="{HEX_GREEN}" stroke-width="10" stroke-linecap="round"/>')
    s.counter("t3s", cx, cy + 28, 3, at=0.25, dur=0.9, suffix="s", size=78, color=GREEN)
    s.enter("sw", {"scale": 0.4, "svgOrigin": f"{cx} {cy}"}, at=0.05, dur=0.4, ease="back.out(2)")
    s.to("sw_h", {"rotation": 180, "svgOrigin": f"{cx} {cy}"}, at=0.25, dur=0.9, ease="back.out(1.8)")

    # Bottom: Cluttered timeline of 5 blocks trimming down into a fast, glowing arrow
    trim_at = max(1.4, d * 0.45)
    for i in range(5):
        bx = 160 + i * 165
        by = 1090 + (45 if i % 2 else -45)
        col = HEX_GREEN if i in (0, 4) else HEX_RED
        bid = f"blk_{i}"
        s.add(f'<rect id="{s.id(bid)}" x="{bx}" y="{by}" width="120" height="72" rx="16" fill="{col}" opacity="0.85"/>')
        s.enter(bid, {"scale": 0.3, "svgOrigin": f"{bx + 60} {by + 36}"}, at=0.2 + i * 0.08, dur=0.3)
        if i in (1, 2, 3):
            s.to(bid, {"scale": 0, "opacity": 0, "svgOrigin": f"{bx + 60} {by + 36}"}, at=trim_at, dur=0.45, ease="power2.in")
        else:
            s.to(bid, {"y": 1090 - by}, at=trim_at + 0.15, dur=0.45, ease="power2.out")

    # Fast glowing explainer arrow shooting across
    s.add(f'<path id="{s.id("fast_arr")}" d="M220 1126 L860 1126 M815 1086 L860 1126 L815 1166" fill="none" stroke="{HEX_GREEN}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="760" stroke-dashoffset="760" {s.glow}/>')
    s.draw("fast_arr", 760, at=trim_at + 0.45, dur=0.75, ease="power3.out")
    s.loop("fast_arr", {"opacity": 0.55}, cycle=0.5, at=trim_at + 1.25)
    return s.build()


def scene_7(p, d, a, sc):
    """34-38s STRONG_CLOSING
    VO: Random clips win on effortless surprise—until an explainer makes learning feel just as fast.
    Direction: Next-episode card.
    """
    s = Scene(p, d, a)
    s.add(f'<rect id="{s.id("card")}" x="140" y="620" width="800" height="540" rx="44" fill="{HEX_BG_CARD}" stroke="{HEX_YEL}" stroke-width="8" {s.glow}/>')
    s.text("up", 540, 725, "UP NEXT", 42, YEL, 900)
    s.icon("rocket", "rk", 540, 880, 150, BLUE)
    s.text("nxt", 540, 1055, "HOW ALGORITHMS GUESS", 46, WHITE, 800)
    s.add('<rect x="240" y="1105" width="600" height="16" rx="8" fill="rgba(255,255,255,0.15)"/>')
    s.add(f'<rect id="{s.id("prog")}" x="240" y="1105" width="600" height="16" rx="8" fill="{HEX_YEL}"/>')
    s.set("prog", {"scaleX": 0, "transformOrigin": "0% 50%"}, 0)

    s.enter("card", {"scale": 0.85, "svgOrigin": "540 890"}, at=0.05, dur=0.4)
    s.enter("up", {"y": 20}, at=0.15, dur=0.35)
    s.enter("rk", {"y": 40, "scale": 0.4, "svgOrigin": "540 880"}, at=0.25, dur=0.45, ease="back.out(2)")
    s.enter("nxt", {"y": 20}, at=0.35, dur=0.4)
    s.to("prog", {"scaleX": 1, "transformOrigin": "0% 50%"}, at=0.3, dur=max(1.0, d - 0.45), ease="none")
    s.loop("rk", {"y": -14}, cycle=0.7, at=0.75)
    return s.build()
