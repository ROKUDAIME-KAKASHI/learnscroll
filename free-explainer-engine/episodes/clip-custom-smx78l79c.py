"""Bespoke animations for clip-custom-smx78l79c: Why 15-Second Reels Hook Students Faster Than Long Videos

One function per scene, written from that scene's visual direction. Kit and rules: engine/visuals/kit.py
"""
from engine.visuals.kit import BLUE, GREEN, ORANGE, RED, WHITE, YEL, Scene, math  # noqa: F401

HEX_YEL = "#facc15"
HEX_BLUE = "#38bdf8"
HEX_GREEN = "#34d399"
HEX_RED = "#ef4444"
HEX_ORANGE = "#fb923c"
HEX_SLATE = "#334155"


def scene_1(p, d, a, sc):
    """0-4s HOOK
    VO: A 15-second reel doesn't just feel faster—it hijacks your brain's reward clock.
    Direction: A glowing `15s` reel card snaps into a spinning brain clock whose hand races faster with each pulse.
    """
    s = Scene(p, d, a)
    # 15s reel card centered at (540, 720) — use explicit coords so GSAP y:0 stays centered
    s.add(f'<g id="{s.id("reel")}">'
          f'<rect x="420" y="550" width="240" height="340" rx="30" fill="rgba(56,189,248,0.16)" stroke="#38bdf8" stroke-width="8"/>'
          f'<polygon points="512,675 592,720 512,765" fill="#facc15"/>'
          f'</g>')
    s.text("t15", 540, 835, "15s", 56, YEL, 900)

    # Reward clock at center (540, 920)
    cx, cy, r = 540, 920, 240
    ticks = "".join(
        f'<line x1="{cx + (r - 22) * math.cos(math.radians(deg)):.1f}" y1="{cy + (r - 22) * math.sin(math.radians(deg)):.1f}" '
        f'x2="{cx + r * math.cos(math.radians(deg)):.1f}" y2="{cy + r * math.sin(math.radians(deg)):.1f}" '
        f'stroke="rgba(255,255,255,0.65)" stroke-width="6" stroke-linecap="round"/>'
        for deg in range(0, 360, 30)
    )
    s.add(f'<g id="{s.id("clock")}">'
          f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="rgba(15,23,42,0.75)" stroke="{HEX_YEL}" stroke-width="10" {s.glow}/>'
          f'{ticks}'
          f'<circle cx="{cx}" cy="{cy}" r="18" fill="{HEX_YEL}"/>'
          f'</g>')
    # Pulse ring behind clock
    s.add(f'<circle id="{s.id("pulse")}" cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{HEX_ORANGE}" stroke-width="8"/>')
    # Racing clock hand (tapered polygon so it has non-zero bbox for GSAP svgOrigin)
    s.add(f'<g id="{s.id("hand")}">'
          f'<polygon points="{cx - 9},{cy} {cx + 9},{cy} {cx + 3},{cy - 185} {cx - 3},{cy - 185}" fill="{HEX_RED}" {s.glow}/>'
          f'</g>')
    s.text("lbl", 540, 1265, "REWARD CLOCK", 50, WHITE, 900)

    # Initial states
    s.set("clock", {"opacity": 0, "scale": 0.4, "svgOrigin": f"{cx} {cy}"}, 0)
    s.set("hand", {"opacity": 0, "rotation": 0, "svgOrigin": f"{cx} {cy}"}, 0)
    s.set("pulse", {"opacity": 0, "scale": 1, "svgOrigin": f"{cx} {cy}"}, 0)
    s.set("lbl", {"opacity": 0}, 0)

    # Reel card enters, then snaps into the reward clock
    s.enter("reel", {"scale": 0.5, "y": 60, "svgOrigin": "540 720"}, at=0.0, dur=0.45, ease="back.out(2)")
    s.enter("t15", {"scale": 0.5, "y": 60, "svgOrigin": "540 835"}, at=0.05, dur=0.4)
    snap_t = min(1.0, d * 0.28)
    s.to("reel", {"scale": 0.2, "opacity": 0, "y": 140, "svgOrigin": "540 720"}, at=snap_t, dur=0.3, ease="power2.in")
    s.to("t15", {"opacity": 0, "y": 80}, at=snap_t, dur=0.25)

    s.to("clock", {"opacity": 1, "scale": 1, "svgOrigin": f"{cx} {cy}"}, at=snap_t + 0.1, dur=0.45, ease="back.out(1.8)")
    s.to("hand", {"opacity": 1}, at=snap_t + 0.15, dur=0.2)
    s.to("lbl", {"opacity": 1}, at=snap_t + 0.25, dur=0.35)

    # Hand races faster in 3 accelerating segments
    t1 = snap_t + 0.2
    rem = max(1.2, d - t1)
    s.to("hand", {"rotation": 360, "svgOrigin": f"{cx} {cy}"}, at=t1, dur=rem * 0.42, ease="power1.in")
    s.to("hand", {"rotation": 1440, "svgOrigin": f"{cx} {cy}"}, at=t1 + rem * 0.42, dur=rem * 0.58, ease="power2.in")
    s.from_to("pulse", {"opacity": 0.85, "scale": 1, "svgOrigin": f"{cx} {cy}"},
              {"opacity": 0, "scale": 1.38, "repeat": 3, "svgOrigin": f"{cx} {cy}"},
              at=t1 + 0.1, dur=max(0.45, rem / 3.5), ease="power1.out")
    return s.build()


def scene_2(p, d, a, sc):
    """4-9s RELATABLE_CONNECTION
    VO: You open your phone to watch one study clip, and twenty reels vanish instantly.
    Direction: A phone screen shows one study card before rapid upward swipes blur past `20` stacked reel cards.
    """
    s = Scene(p, d, a)
    # Clip path for phone screen
    s.define(f'<clipPath id="{s.id("scr")}"><rect x="215" y="545" width="350" height="670" rx="26"/></clipPath>')

    # Phone chassis on left-center
    s.add('<rect x="190" y="500" width="400" height="760" rx="46" fill="rgba(15,23,42,0.92)" stroke="#e2e8f0" stroke-width="10"/>'
          '<rect x="330" y="518" width="120" height="12" rx="6" fill="rgba(255,255,255,0.3)"/>')

    # Cards inside phone screen
    cards_svg = []
    # Study card (initial)
    cards_svg.append(
        f'<g id="{s.id("study")}">'
        f'<rect x="235" y="575" width="310" height="610" rx="22" fill="rgba(56,189,248,0.22)" stroke="{HEX_BLUE}" stroke-width="6"/>'
        f'<rect x="285" y="710" width="210" height="160" rx="16" fill="rgba(255,255,255,0.12)" stroke="#fff" stroke-width="5"/>'
        f'<line x1="315" y1="760" x2="465" y2="760" stroke="#fff" stroke-width="8" stroke-linecap="round"/>'
        f'<line x1="315" y1="805" x2="430" y2="805" stroke="#fff" stroke-width="8" stroke-linecap="round"/>'
        f'</g>'
    )
    # 5 rapid reel cards that fly upward through the viewport
    reel_cols = [HEX_YEL, HEX_ORANGE, HEX_RED, HEX_GREEN, HEX_BLUE]
    for i, col in enumerate(reel_cols):
        cards_svg.append(
            f'<g id="{s.id(f"rc{i}")}">'
            f'<rect x="235" y="1230" width="310" height="610" rx="22" fill="rgba(30,41,59,0.95)" stroke="{col}" stroke-width="8"/>'
            f'<polygon points="365,1495 435,1535 365,1575" fill="{col}"/>'
            f'</g>'
        )
    s.add(f'<g clip-path="url(#{s.id("scr")})">{"".join(cards_svg)}</g>')
    s.text("studylbl", 390, 960, "STUDY CLIP", 40, BLUE, 900)

    # Swipe up arrow next to phone
    s.arrow("swp", 640, 1020, 640, 760, YEL, 12)
    # Counter on right
    s.counter("cnt", 830, 860, 20, at=d * 0.28, dur=d * 0.62, size=120, color=YEL, start=1)
    s.text("rlbl", 830, 945, "REELS", 46, WHITE, 900)

    s.enter("study", {"scale": 0.9, "svgOrigin": "390 880"}, at=0.05, dur=0.4)
    s.enter("studylbl", {"opacity": 0}, at=0.1, dur=0.3)
    s.enter("rlbl", {"y": 30}, at=0.2, dur=0.4)
    s.enter("swp", {"y": 80}, at=d * 0.22, dur=0.35)

    # Study card swipes up and vanishes
    t0 = d * 0.28
    s.to("study", {"y": -700}, at=t0, dur=0.4, ease="power2.in")
    s.to("studylbl", {"opacity": 0, "y": -120}, at=t0, dur=0.25)

    # Rapid upward reel cards
    step = (d - t0 - 0.3) / 5
    for i in range(5):
        ti = t0 + 0.15 + i * step
        s.from_to(f"rc{i}", {"y": 0}, {"y": -1320}, at=ti, dur=max(0.38, step * 1.4), ease="power2.inOut")

    s.loop("swp", {"y": -45}, cycle=0.45, at=t0 + 0.2)
    return s.build()


def scene_3(p, d, a, sc):
    """9-14s CURIOSITY_BUILD_UP
    VO: Why does a 60-second video feel exhausting when 15-second clips never seem to stop?
    Direction: Side-by-side comparison: a `60s` progress bar drags heavily while three `15s` bars zip past effortlessly.
    """
    s = Scene(p, d, a)
    # Center dashed divider
    s.add('<line x1="540" y1="480" x2="540" y2="1320" stroke="rgba(255,255,255,0.2)" stroke-width="5" stroke-dasharray="16 14"/>')

    # Left: 60s heavy bar
    s.text("l60", 290, 560, "60s VIDEO", 48, RED, 900)
    s.add('<rect x="110" y="650" width="360" height="72" rx="20" fill="rgba(255,255,255,0.1)" stroke="rgba(255,255,255,0.35)" stroke-width="4"/>')
    s.add(f'<rect id="{s.id("b60")}" x="116" y="656" width="348" height="60" rx="16" style="fill:{HEX_RED}"/>')
    s.set("b60", {"scaleX": 0.04, "transformOrigin": "0% 50%"}, 0)
    s.counter("c60", 290, 830, 18, at=0.3, dur=d * 0.85, suffix="s", size=72, color=RED)
    # Heavy weight block pulling down under 60s bar
    s.add(f'<g id="{s.id("wt")}"><rect x="235" y="920" width="110" height="90" rx="14" fill="rgba(239,68,68,0.28)" stroke="{HEX_RED}" stroke-width="6"/>'
          f'<path d="M265 920 v-24 a25 25 0 0 1 50 0 v24" fill="none" stroke="{HEX_RED}" stroke-width="6"/></g>')
    s.text("slow", 290, 1085, "SLOW", 44, RED, 800)

    # Right: Three 15s bars zipping past
    s.text("r15", 790, 560, "15s REELS", 48, GREEN, 900)
    bar_ys = [650, 770, 890]
    bar_cols = [HEX_YEL, HEX_GREEN, HEX_BLUE]
    for i, (by, col) in enumerate(zip(bar_ys, bar_cols)):
        s.add(f'<rect x="610" y="{by}" width="360" height="58" rx="18" fill="rgba(255,255,255,0.1)"/>')
        s.add(f'<rect id="{s.id(f"b15_{i}")}" x="615" y="{by + 5}" width="350" height="48" rx="14" style="fill:{col}"/>')
        s.set(f"b15_{i}", {"scaleX": 0.02, "transformOrigin": "0% 50%"}, 0)
        s.text(f"t15_{i}", 925, by + 40, "15s", 32, WHITE, 900)
        s.set(f"t15_{i}", {"opacity": 0}, 0)

    s.text("fast", 790, 1085, "NON-STOP", 44, YEL, 900)

    # Animations
    s.enter("l60", {"y": -30}, at=0.05, dur=0.4)
    s.enter("r15", {"y": -30}, at=0.1, dur=0.4)
    s.enter("wt", {"y": -20}, at=0.25, dur=0.4)
    s.to("b60", {"scaleX": 0.34, "transformOrigin": "0% 50%"}, at=0.3, dur=d * 0.85, ease="power1.out")
    s.loop("wt", {"y": 18}, cycle=0.9, at=0.6)

    seg = (d - 0.5) / 3
    for i in range(3):
        ti = 0.35 + i * seg
        s.to(f"b15_{i}", {"scaleX": 1, "transformOrigin": "0% 50%"}, at=ti, dur=max(0.4, seg * 0.8), ease="power2.out")
        s.to(f"t15_{i}", {"opacity": 1}, at=ti + seg * 0.5, dur=0.2)

    s.enter("slow", {"opacity": 0}, at=0.5, dur=0.4)
    s.enter("fast", {"scale": 0.6}, at=d * 0.65, dur=0.4, ease="back.out(2)")
    s.loop("fast", {"scale": 1.08}, cycle=0.6, at=d * 0.75)
    return s.build()


def scene_4(p, d, a, sc):
    """14-23s CORE_EXPLANATION
    VO: Every swipe is a slot-machine pull. Unpredictable clips trigger dopamine spikes in anticipation, while longer videos demand sustained working memory before delivering a payoff.
    Direction: A phone swipe pulls a slot-machine lever, spiking a yellow dopamine wave while a long-video memory bar fills slowly.
    """
    s = Scene(p, d, a)
    # Top section: Slot-machine lever + Dopamine wave
    s.text("d_lbl", 680, 485, "DOPAMINE SPIKES", 44, YEL, 900)
    # Slot box
    s.add('<rect x="110" y="535" width="230" height="230" rx="28" fill="rgba(255,255,255,0.08)" stroke="#fff" stroke-width="8"/>'
          '<rect x="140" y="595" width="170" height="110" rx="16" fill="rgba(15,23,42,0.9)" stroke="#facc15" stroke-width="5"/>')
    s.text("slot_sym", 225, 672, "?", 72, YEL, 900)
    # Lever pivot + arm + knob
    s.add(f'<g id="{s.id("lever")}">'
          f'<line x1="345" y1="670" x2="395" y2="535" stroke="#e2e8f0" stroke-width="12" stroke-linecap="round"/>'
          f'<circle cx="395" cy="530" r="24" fill="{HEX_RED}"/>'
          f'</g>')
    s.set("lever", {"rotation": 0, "svgOrigin": "345 670"}, 0)

    # Dopamine wave path across x=430..960, y=750
    wave_d = "M430 750 L490 745 L535 565 L580 750 L645 735 L695 535 L745 750 L820 740 L875 550 L930 750 L970 745"
    s.add(f'<path id="{s.id("wave")}" d="{wave_d}" fill="none" stroke="{HEX_YEL}" stroke-width="11" '
          f'stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="1400" stroke-dashoffset="1400" {s.glow}/>')

    # Divider
    s.add('<line x1="110" y1="900" x2="970" y2="900" stroke="rgba(255,255,255,0.16)" stroke-width="4"/>')

    # Bottom section: Long-video working memory bar + delayed payoff
    s.text("m_lbl", 360, 1020, "WORKING MEMORY", 44, BLUE, 900)
    s.add('<rect x="120" y="1080" width="700" height="60" rx="20" fill="rgba(255,255,255,0.1)" stroke="rgba(255,255,255,0.3)" stroke-width="4"/>')
    s.add(f'<rect id="{s.id("mem")}" x="126" y="1086" width="688" height="48" rx="16" style="fill:{HEX_BLUE}"/>')
    s.set("mem", {"scaleX": 0.03, "transformOrigin": "0% 50%"}, 0)

    # Delayed payoff star at right end
    s.add(f'<g id="{s.id("payoff")}">'
          f'<circle cx="905" cy="1110" r="56" fill="rgba(52,211,153,0.22)" stroke="{HEX_GREEN}" stroke-width="7" {s.glow}/>'
          f'<polygon points="905,1072 917,1098 945,1102 924,1122 929,1150 905,1136 881,1150 886,1122 865,1102 893,1098" fill="{HEX_GREEN}"/>'
          f'</g>')
    s.text("pay_lbl", 905, 1215, "PAYOFF", 34, GREEN, 900)
    s.set("payoff", {"opacity": 0.25, "scale": 0.75, "svgOrigin": "905 1110"}, 0)
    s.set("pay_lbl", {"opacity": 0.3}, 0)

    # Animations timed to narration
    s.enter("d_lbl", {"y": -20}, at=0.1, dur=0.4)
    # Lever pulls down twice
    s.to("lever", {"rotation": 45, "svgOrigin": "345 670"}, at=0.3, dur=0.35, ease="power2.in")
    s.to("lever", {"rotation": 0, "svgOrigin": "345 670"}, at=0.7, dur=0.4, ease="back.out(2)")
    s.to("lever", {"rotation": 45, "svgOrigin": "345 670"}, at=d * 0.32, dur=0.35, ease="power2.in")
    s.to("lever", {"rotation": 0, "svgOrigin": "345 670"}, at=d * 0.32 + 0.4, dur=0.4, ease="back.out(2)")
    s.loop("slot_sym", {"scale": 1.25, "svgOrigin": "225 650"}, cycle=0.55, at=0.4)

    # Dopamine wave draws across
    s.draw("wave", 1400, at=0.55, dur=d * 0.45, ease="power1.out")

    # Working memory bar fills slowly in second half
    t_mem = d * 0.42
    s.enter("m_lbl", {"x": -40}, at=t_mem, dur=0.4)
    s.to("mem", {"scaleX": 1.0, "transformOrigin": "0% 50%"}, at=t_mem + 0.2, dur=d - t_mem - 0.8, ease="none")

    # Payoff lights up near end
    t_pay = d - 0.75
    s.to("payoff", {"opacity": 1, "scale": 1.12, "svgOrigin": "905 1110"}, at=t_pay, dur=0.45, ease="back.out(2.5)")
    s.to("pay_lbl", {"opacity": 1}, at=t_pay, dur=0.35)
    return s.build()


def scene_5(p, d, a, sc):
    """23-29s THE_BIG_REVEAL
    VO: Here's the twist: your brain isn't getting lazy—it's adapting to zero-wait rewards.
    Direction: A brain icon shifts from a sluggish battery myth to a wired lightning loop locked onto a `0s` wait timer.
    """
    s = Scene(p, d, a)
    # Left/top myth: sluggish low battery with "LAZY?" + red X
    s.group("bat", (
        '<rect x="-70" y="-110" width="140" height="220" rx="24" fill="rgba(255,255,255,0.06)" stroke="#94a3b8" stroke-width="8"/>'
        '<rect x="-25" y="-130" width="50" height="22" rx="6" fill="#94a3b8"/>'
        '<rect x="-50" y="45" width="100" height="45" rx="10" fill="#ef4444"/>'
    ), x=540, y=760)
    s.text("lazy", 540, 940, "LAZY?", 52, RED, 900)
    s.add(f'<path id="{s.id("x1")}" d="M440 660 L640 860" stroke="{HEX_RED}" stroke-width="18" stroke-linecap="round" stroke-dasharray="300" stroke-dashoffset="300"/>'
          f'<path id="{s.id("x2")}" d="M640 660 L440 860" stroke="{HEX_RED}" stroke-width="18" stroke-linecap="round" stroke-dasharray="300" stroke-dashoffset="300"/>')

    # Reveal: Wired brain loop + lightning bolt at (540, 780)
    cx, cy = 540, 780
    s.add(f'<g id="{s.id("brain")}">'
          f'<circle cx="{cx}" cy="{cy}" r="185" fill="rgba(56,189,248,0.12)" stroke="{HEX_BLUE}" stroke-width="8" stroke-dasharray="28 16"/>'
          f'<path d="M{cx - 95} {cy} C{cx - 95} {cy - 105} {cx - 5} {cy - 115} {cx} {cy - 50} '
          f'C{cx + 5} {cy - 115} {cx + 95} {cy - 105} {cx + 95} {cy} '
          f'C{cx + 115} {cy + 75} {cx + 35} {cy + 115} {cx} {cy + 75} '
          f'C{cx - 35} {cy + 115} {cx - 115} {cy + 75} {cx - 95} {cy} Z" '
          f'fill="rgba(56,189,248,0.2)" stroke="{HEX_BLUE}" stroke-width="9" {s.glow}/>'
          f'<polygon points="{cx + 12},{cy - 55} {cx - 28},{cy + 6} {cx + 4},{cy + 6} {cx - 12},{cy + 62} {cx + 32},{cy - 4} {cx},{cy - 4}" fill="{HEX_YEL}" {s.glow}/>'
          f'</g>')

    # 0s WAIT timer below
    s.add(f'<rect id="{s.id("tbox")}" x="300" y="1100" width="480" height="130" rx="28" fill="rgba(250,204,21,0.14)" stroke="{HEX_YEL}" stroke-width="7"/>')
    s.counter("wait", 540, 1188, 0, at=d * 0.42, dur=d * 0.34, suffix="s WAIT", size=72, color=YEL, start=15)

    s.set("brain", {"opacity": 0, "scale": 0.4, "svgOrigin": f"{cx} {cy}"}, 0)
    s.set("tbox", {"opacity": 0, "scale": 0.8, "svgOrigin": "540 1165"}, 0)
    s.set("wait", {"opacity": 0}, 0)

    # Phase 1: Myth X
    s.enter("bat", {"scale": 0.8}, at=0.05, dur=0.35)
    s.enter("lazy", {"opacity": 0}, at=0.1, dur=0.3)
    s.draw("x1", 300, at=0.45, dur=0.25)
    s.draw("x2", 300, at=0.65, dur=0.25)

    # Phase 2: Fade myth, reveal wired brain + 0s wait
    t_rev = d * 0.34
    for k in ("bat", "lazy", "x1", "x2"):
        s.to(k, {"opacity": 0, "scale": 0.6}, at=t_rev, dur=0.25)

    s.to("brain", {"opacity": 1, "scale": 1, "svgOrigin": f"{cx} {cy}"}, at=t_rev + 0.15, dur=0.5, ease="back.out(1.8)")
    s.to("tbox", {"opacity": 1, "scale": 1, "svgOrigin": "540 1165"}, at=t_rev + 0.25, dur=0.4)
    s.to("wait", {"opacity": 1}, at=t_rev + 0.25, dur=0.3)
    s.loop("brain", {"scale": 1.06, "svgOrigin": f"{cx} {cy}"}, cycle=0.75, at=t_rev + 0.7)
    return s.build()


def scene_6(p, d, a, sc):
    """29-34s REAL_WORLD_APPLICATION
    VO: Rapid context-switching leaves attention residue, making textbooks and 10-minute lectures feel unusually slow.
    Direction: Rapidly switching app cards leave glowing residue fragments over an open book and a `10m` lecture bar.
    """
    s = Scene(p, d, a)
    # Top: 3 rapidly switching app/reel cards
    card_xs = [250, 540, 830]
    card_cols = [HEX_RED, HEX_YEL, HEX_BLUE]
    for i, (cx, col) in enumerate(zip(card_xs, card_cols)):
        s.add(f'<rect id="{s.id(f"app{i}")}" x="{cx - 95}" y="490" width="190" height="230" rx="24" '
              f'fill="rgba(30,41,59,0.9)" stroke="{col}" stroke-width="8"/>')
        s.set(f"app{i}", {"opacity": 0.25, "scale": 0.9, "svgOrigin": f"{cx} 605"}, 0)

    # Open textbook in middle-bottom (y=880..1130)
    s.add('<path d="M220 900 Q380 865 540 915 Q700 865 860 900 L860 1130 Q700 1095 540 1145 Q380 1095 220 1130 Z" '
          'fill="rgba(255,255,255,0.08)" stroke="#e2e8f0" stroke-width="8" stroke-linejoin="round"/>'
          '<line x1="540" y1="915" x2="540" y2="1145" stroke="#e2e8f0" stroke-width="6"/>')

    # Glowing residue fragments falling onto the book
    res_pts = [(310, 960), (430, 1020), (590, 950), (720, 1040), (370, 1080), (660, 1070)]
    for i, (rx, ry) in enumerate(res_pts):
        col = card_cols[i % 3]
        s.add(f'<circle id="{s.id(f"res{i}")}" cx="{rx}" cy="{ry - 320}" r="18" fill="{col}" {s.glow}/>')
        s.set(f"res{i}", {"opacity": 0}, 0)

    # 10m lecture bar at bottom
    s.text("lec_lbl", 540, 1235, "10m LECTURE", 42, WHITE, 800)
    s.add('<rect x="190" y="1275" width="700" height="44" rx="18" fill="rgba(255,255,255,0.1)"/>')
    s.add(f'<rect id="{s.id("lec")}" x="195" y="1280" width="690" height="34" rx="14" style="fill:{HEX_ORANGE}"/>')
    s.set("lec", {"scaleX": 0.04, "transformOrigin": "0% 50%"}, 0)

    # Rapid app switching flashes
    step = (d * 0.48) / 3
    for i in range(3):
        ti = 0.1 + i * step
        s.to(f"app{i}", {"opacity": 1, "scale": 1.08, "svgOrigin": f"{card_xs[i]} 605"}, at=ti, dur=step * 0.6, ease="back.out(2)")
        s.to(f"app{i}", {"opacity": 0.4, "scale": 0.92, "svgOrigin": f"{card_xs[i]} 605"}, at=ti + step * 0.7, dur=0.25)

    # Residue fragments drift down onto textbook
    for i in range(len(res_pts)):
        ti = 0.35 + i * 0.22
        s.from_to(f"res{i}", {"opacity": 0.9, "y": 0}, {"opacity": 0.85, "y": 320}, at=ti, dur=0.85, ease="power2.out")
        s.loop(f"res{i}", {"scale": 1.25}, cycle=0.7, at=ti + 0.9)

    # 10m lecture bar creeps slowly
    s.to("lec", {"scaleX": 0.22, "transformOrigin": "0% 50%"}, at=0.6, dur=d - 0.7, ease="none")
    return s.build()


def scene_7(p, d, a, sc):
    """34-38s STRONG_CLOSING
    VO: To reclaim your focus, slow the reward clock before your next swipe.
    Direction: The racing reward clock slows to a steady beat as a focus ring locks in, transitioning into a next-episode card.
    """
    s = Scene(p, d, a)
    cx, cy, r = 540, 840, 200
    # Outer focus ring that locks in
    circ = 2 * math.pi * (r + 55)
    s.add(f'<circle id="{s.id("ring")}" cx="{cx}" cy="{cy}" r="{r + 55}" fill="none" stroke="{HEX_GREEN}" '
          f'stroke-width="14" stroke-linecap="round" stroke-dasharray="{circ:.1f}" stroke-dashoffset="{circ:.1f}" {s.glow}/>')
    # Clock dial
    s.add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="rgba(15,23,42,0.85)" stroke="rgba(255,255,255,0.75)" stroke-width="10"/>'
          f'<circle cx="{cx}" cy="{cy}" r="16" fill="{HEX_GREEN}"/>')
    s.add(f'<line id="{s.id("hand")}" x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy - 150}" stroke="{HEX_YEL}" stroke-width="14" stroke-linecap="round"/>')

    s.text("focus", 540, 1185, "FOCUS LOCKED", 52, GREEN, 900)
    s.text("next", 540, 1275, "NEXT: STUDY MYTHS", 38, WHITE, 700)

    s.set("hand", {"rotation": 0, "svgOrigin": f"{cx} {cy}"}, 0)
    s.set("focus", {"opacity": 0, "scale": 0.85, "svgOrigin": "540 1185"}, 0)
    s.set("next", {"opacity": 0}, 0)

    # Hand starts fast, then slows down to a calm steady beat
    s.to("hand", {"rotation": 540, "svgOrigin": f"{cx} {cy}"}, at=0.0, dur=d * 0.45, ease="power2.out")
    s.to("hand", {"rotation": 600, "svgOrigin": f"{cx} {cy}"}, at=d * 0.45, dur=d * 0.5, ease="sine.out")

    # Focus ring draws & locks around clock
    s.draw("ring", circ, at=d * 0.25, dur=d * 0.55, ease="power2.out")
    s.to("focus", {"opacity": 1, "scale": 1, "svgOrigin": "540 1185"}, at=d * 0.55, dur=0.4, ease="back.out(2)")
    s.to("next", {"opacity": 0.9}, at=d * 0.72, dur=0.4)
    s.loop("ring", {"scale": 1.03, "svgOrigin": f"{cx} {cy}"}, cycle=0.9, at=d * 0.8)
    return s.build()
