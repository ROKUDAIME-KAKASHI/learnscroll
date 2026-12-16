"""Bespoke animations for clip-biz-smx8x2ms5: Why South Asia's AI Startups Bet on Voice

One function per scene, written from that scene's visual direction. Kit and rules: engine/visuals/kit.py
"""
from engine.visuals.kit import BLUE, GREEN, ORANGE, RED, WHITE, YEL, Scene, math  # noqa: F401

HEX_BLUE = "#60a5fa"
HEX_ORANGE = "#f97316"
HEX_GREEN = "#34d399"
HEX_RED = "#ef4444"
HEX_YEL = "#facc15"


def scene_1(p, d, a, sc):
    """0-4s HOOK
    VO: Nearly 2 billion South Asians speak—yet English AI never truly understood them.
    Direction: A glowing globe with `2B` counter surrounded by speech bubbles that shatter when hitting a rigid English-only AI chip.
    """
    s = Scene(p, d, a)
    # Glowing globe on the left
    s.add(f'<circle id="{s.id("halo")}" cx="320" cy="880" r="185" fill="{s.rgba(BLUE, 0.12)}" stroke="{HEX_BLUE}" stroke-width="4" {s.glow}/>')
    s.icon("globe", "globe", 320, 880, 240, BLUE)
    s.counter("pop", 320, 560, 2.0, at=0.15, dur=max(1.0, d * 0.45), suffix="B", decimals=1, size=88, color=YEL, start=0.4)
    s.text("spk", 320, 625, "SPEAKERS", 34, WHITE, 700)

    # Rigid English-only AI chip on the right
    s.add(f'<rect id="{s.id("wall")}" x="680" y="740" width="230" height="280" rx="28" fill="rgba(239,68,68,0.12)" stroke="{HEX_RED}" stroke-width="8"/>')
    s.icon("chip", "chip", 795, 865, 160, RED)
    s.text("en", 795, 1085, "ENGLISH ONLY", 32, RED, 900)

    s.enter("halo", {"scale": 0.4, "svgOrigin": "320 880"}, at=0.0, dur=0.5)
    s.enter("globe", {"scale": 0.4, "svgOrigin": "320 880"}, at=0.05, dur=0.5)
    s.enter("spk", {"y": 20}, at=0.2, dur=0.4)
    s.enter("wall", {"x": 80}, at=0.25, dur=0.45)
    s.enter("chip", {"scale": 0.5, "svgOrigin": "795 865"}, at=0.3, dur=0.4)
    s.enter("en", {"opacity": 0}, at=0.4, dur=0.35)

    # Speech bubbles fly from globe toward chip, then shatter/recoil on impact
    for i, (by, col) in enumerate([(740, YEL), (880, ORANGE), (1020, GREEN)]):
        key = f"bub{i}"
        s.icon("chat", key, 440, by, 90, col)
        t0 = 0.45 + i * 0.25
        hit_t = t0 + 0.65
        s.enter(key, {"scale": 0.2, "svgOrigin": f"440 {by}"}, at=t0, dur=0.25)
        s.to(key, {"x": 200}, at=t0 + 0.15, dur=0.5, ease="power2.in")
        # Shatter / recoil
        s.to(key, {"x": 140, "y": (i - 1) * 65, "rotation": (i - 1) * 28, "scale": 0.55, "opacity": 0.25, "svgOrigin": f"640 {by}"},
             at=hit_t, dur=0.35, ease="power2.out")
        s.from_to("wall", {"x": 0}, {"x": 10, "repeat": 3, "yoyo": True}, at=hit_t, dur=0.06, ease="none")

    s.loop("halo", {"scale": 1.07, "svgOrigin": "320 880"}, cycle=0.9, at=0.8)
    return s.build()


def scene_2(p, d, a, sc):
    """4-9s RELATABLE_CONNECTION
    VO: Think about how you switch between English and your home language mid-sentence.
    Direction: A smartphone screen showing a chat waveform morphing smoothly between two colored language streams in mid-sentence.
    """
    s = Scene(p, d, a)
    # Top badges for two languages
    s.icon("chat", "c1", 340, 520, 100, BLUE)
    s.text("l1", 340, 600, "ENGLISH", 30, BLUE, 800)
    s.icon("chat", "c2", 740, 520, 100, ORANGE)
    s.text("l2", 740, 600, "HOME TONGUE", 30, ORANGE, 800)
    s.arrow("sw", 430, 520, 650, 520, YEL, 7)

    # Smartphone body
    s.add(f'<rect id="{s.id("ph")}" x="310" y="650" width="460" height="740" rx="48" fill="rgba(15,23,42,0.92)" stroke="rgba(255,255,255,0.88)" stroke-width="10"/>')
    s.add('<rect x="470" y="678" width="140" height="14" rx="7" fill="rgba(255,255,255,0.35)"/>')

    # Chat bubbles inside phone
    s.add(f'<rect id="{s.id("b1")}" x="355" y="745" width="310" height="84" rx="22" fill="{s.rgba(BLUE, 0.25)}" stroke="{HEX_BLUE}" stroke-width="4"/>')
    s.add(f'<rect id="{s.id("b2")}" x="415" y="860" width="310" height="84" rx="22" fill="{s.rgba(ORANGE, 0.25)}" stroke="{HEX_ORANGE}" stroke-width="4"/>')

    # Morphing waveform bars inside phone
    bar_x0 = 368
    for i in range(12):
        bx = bar_x0 + i * 29
        bh = 50 + (i % 4) * 38
        by = 1130 - bh / 2
        col = HEX_BLUE if i < 6 else HEX_ORANGE
        s.add(f'<rect id="{s.id(f"w{i}")}" x="{bx}" y="{by:.0f}" width="16" height="{bh}" rx="8" style="fill:{col}"/>')

    s.text("mid", 540, 1300, "MID-SENTENCE", 32, WHITE, 800)

    s.enter("ph", {"y": 60}, at=0.05, dur=0.5)
    s.enter("c1", {"scale": 0.4, "svgOrigin": "340 520"}, at=0.1, dur=0.4)
    s.enter("c2", {"scale": 0.4, "svgOrigin": "740 520"}, at=0.25, dur=0.4)
    s.enter("sw", {"scaleX": 0, "transformOrigin": "0% 50%"}, at=0.35, dur=0.4)
    s.enter("b1", {"x": -40}, at=0.4, dur=0.4)
    s.enter("b2", {"x": 40}, at=0.65, dur=0.4)
    s.enter("mid", {"opacity": 0}, at=0.8, dur=0.4)

    # Waveforms animate and smoothly switch colors across the stream
    for i in range(12):
        s.enter(f"w{i}", {"scaleY": 0.1, "transformOrigin": "50% 50%"}, at=0.5 + i * 0.04, dur=0.3)
        s.loop(f"w{i}", {"scaleY": 0.35 + (i % 3) * 0.45, "transformOrigin": "50% 50%"}, cycle=0.35 + (i % 4) * 0.08, at=0.85)
        if i < 6:
            s.to(f"w{i}", {"fill": HEX_ORANGE}, at=d * 0.55 + i * 0.05, dur=0.35)
        else:
            s.to(f"w{i}", {"fill": HEX_BLUE}, at=d * 0.72 + (i - 6) * 0.05, dur=0.35)

    return s.build()


def scene_3(p, d, a, sc):
    """9-14s CURIOSITY_BUILD_UP
    VO: So how are South Asian AI startups beating global giants on their home turf?
    Direction: A small agile rocket with a local flag-colored exhaust overtaking a giant slow-moving robot on an upward growth curve.
    """
    s = Scene(p, d, a)
    # Upward growth curve
    s.add(f'<path id="{s.id("curve")}" d="M150 1320 Q520 1240 900 520" fill="none" stroke="rgba(255,255,255,0.28)" '
          'stroke-width="10" stroke-linecap="round" stroke-dasharray="1150" stroke-dashoffset="1150"/>')
    s.draw("curve", 1150, at=0.1, dur=max(1.2, d * 0.45))

    # Giant slow-moving robot
    s.icon("robot", "bot", 320, 1140, 240, RED)
    s.text("giant", 320, 1300, "GLOBAL GIANTS", 30, RED, 800)
    s.enter("bot", {"scale": 0.6, "svgOrigin": "320 1140"}, at=0.2, dur=0.5)
    s.enter("giant", {"opacity": 0}, at=0.3, dur=0.4)
    s.to("bot", {"x": 140, "y": -110}, at=0.7, dur=max(2.0, d - 0.8), ease="power1.inOut")

    # Small agile rocket with tri-color exhaust streaks
    s.add(f'<g id="{s.id("trail")}">'
          f'<line x1="160" y1="1270" x2="220" y2="1210" stroke="{HEX_ORANGE}" stroke-width="14" stroke-linecap="round"/>'
          f'<line x1="175" y1="1285" x2="235" y2="1225" stroke="#ffffff" stroke-width="12" stroke-linecap="round"/>'
          f'<line x1="190" y1="1300" x2="250" y2="1240" stroke="{HEX_GREEN}" stroke-width="14" stroke-linecap="round"/>'
          '</g>')
    s.icon("rocket", "rkt", 250, 1180, 130, GREEN)
    s.text("loc", 820, 480, "LOCAL STARTUPS", 32, GREEN, 900)

    s.enter("rkt", {"scale": 0.3, "svgOrigin": "250 1180"}, at=0.45, dur=0.35, ease="back.out(2)")
    s.enter("trail", {"opacity": 0}, at=0.5, dur=0.3)
    # Rocket overtakes along the curve
    s.to("rkt", {"x": 580, "y": -620}, at=0.8, dur=max(1.8, d * 0.55), ease="power2.inOut")
    s.to("trail", {"x": 580, "y": -620, "opacity": 0.85}, at=0.8, dur=max(1.8, d * 0.55), ease="power2.inOut")
    s.enter("loc", {"y": 30}, at=max(1.4, d * 0.55), dur=0.4)
    s.loop("rkt", {"y": -636}, cycle=0.5, at=max(2.2, d * 0.65))
    return s.build()


def scene_4(p, d, a, sc):
    """14-23s CORE_EXPLANATION
    VO: Instead of copying English apps, founders train voice-first models on local speech. They handle mixed languages, regional accents, and fast phone calls under 200 milliseconds.
    Direction: A microphone pulsing sound waves into a neural network node that routes three regional accent streams into a phone call under a `200 ms` latency gauge.
    """
    s = Scene(p, d, a)
    # Top latency gauge (< 200 ms)
    s.add('<rect x="270" y="470" width="540" height="32" rx="16" fill="rgba(255,255,255,0.12)"/>'
          f'<rect id="{s.id("bar")}" x="270" y="470" width="540" height="32" rx="16" style="fill:{HEX_GREEN}" {s.glow}/>')
    s.counter("ms", 540, 580, 180, at=d * 0.45, dur=max(1.4, d * 0.38), suffix=" ms", size=78, color=GREEN, start=920)
    s.text("lat", 540, 635, "CALL LATENCY", 30, WHITE, 700)

    # Left: Voice input node + concentric sound waves
    s.add(f'<circle id="{s.id("wv1")}" cx="200" cy="960" r="95" fill="none" stroke="{HEX_YEL}" stroke-width="6" opacity="0.7"/>')
    s.add(f'<circle id="{s.id("wv2")}" cx="200" cy="960" r="135" fill="none" stroke="{HEX_YEL}" stroke-width="4" opacity="0.4"/>')
    s.icon("headphones", "mic", 200, 960, 120, YEL)

    # Center: Neural network node (brain) + 3 regional accent streams
    s.icon("brain", "nn", 540, 960, 150, BLUE)
    stream_ys = [780, 960, 1140]
    stream_cols = [HEX_ORANGE, HEX_YEL, HEX_GREEN]
    for idx, (sy, col) in enumerate(zip(stream_ys, stream_cols)):
        s.add(f'<path id="{s.id(f"in{idx}")}" d="M270 960 Q400 {sy} 465 {sy}" fill="none" stroke="{col}" stroke-width="8" stroke-dasharray="280" stroke-dashoffset="280"/>')
        s.add(f'<circle id="{s.id(f"nd{idx}")}" cx="540" cy="{sy}" r="18" fill="{col}"/>')
        s.add(f'<path id="{s.id(f"out{idx}")}" d="M615 {sy} Q740 {sy} 825 960" fill="none" stroke="{col}" stroke-width="8" stroke-dasharray="280" stroke-dashoffset="280"/>')

    # Right: Phone call output
    s.icon("phone", "ph", 880, 960, 140, GREEN)
    s.text("vf", 540, 1300, "VOICE-FIRST AI", 36, YEL, 900)

    s.enter("mic", {"scale": 0.4, "svgOrigin": "200 960"}, at=0.1, dur=0.4)
    s.enter("nn", {"scale": 0.4, "svgOrigin": "540 960"}, at=0.35, dur=0.45)
    s.enter("ph", {"scale": 0.4, "svgOrigin": "880 960"}, at=0.6, dur=0.45)
    s.enter("vf", {"y": 25}, at=0.7, dur=0.4)

    for idx in range(3):
        t0 = 0.8 + idx * 0.45
        s.draw(f"in{idx}", 280, at=t0, dur=0.65)
        s.enter(f"nd{idx}", {"scale": 0, "svgOrigin": f"540 {stream_ys[idx]}"}, at=t0 + 0.45, dur=0.3)
        s.draw(f"out{idx}", 280, at=t0 + 0.65, dur=0.65)

    s.from_to("bar", {"scaleX": 1.0, "fill": HEX_RED, "transformOrigin": "0% 50%"},
              {"scaleX": 0.22, "fill": HEX_GREEN, "transformOrigin": "0% 50%"},
              at=d * 0.45, dur=max(1.4, d * 0.38), ease="power2.out")

    s.loop("wv1", {"scale": 1.25, "opacity": 0.15, "svgOrigin": "200 960"}, cycle=0.75, at=0.3)
    s.loop("wv2", {"scale": 1.25, "opacity": 0.05, "svgOrigin": "200 960"}, cycle=0.95, at=0.45)
    s.loop("ph", {"rotation": 7, "svgOrigin": "880 960"}, cycle=0.35, at=d * 0.55)
    return s.build()


def scene_5(p, d, a, sc):
    """23-29s THE_BIG_REVEAL
    VO: Here's the twist: startups like Sarvam and Krutrim attracted hundreds of millions by owning local languages.
    Direction: Two rising startup towers labeled `Sarvam` and `Krutrim` pulling in golden coin streams as a funding meter climbs past `$100M+`.
    """
    s = Scene(p, d, a)
    # Funding counter at top
    s.counter("fund", 540, 540, 100, at=0.25, dur=max(1.6, d * 0.6), prefix="$", suffix="M+", size=92, color=YEL, start=10)
    s.text("cap", 540, 605, "LOCAL AI FUNDING", 32, WHITE, 700)

    # Two rising startup towers
    s.add(f'<rect id="{s.id("tw1")}" x="240" y="760" width="210" height="540" rx="22" fill="{s.rgba(BLUE, 0.3)}" stroke="{HEX_BLUE}" stroke-width="8"/>')
    s.add(f'<rect id="{s.id("tw2")}" x="630" y="720" width="210" height="580" rx="22" fill="{s.rgba(GREEN, 0.3)}" stroke="{HEX_GREEN}" stroke-width="8"/>')
    s.text("n1", 345, 1365, "SARVAM", 38, BLUE, 900)
    s.text("n2", 735, 1365, "KRUTRIM", 38, GREEN, 900)

    s.enter("tw1", {"scaleY": 0.05, "transformOrigin": "50% 100%"}, at=0.2, dur=max(1.2, d * 0.45), ease="power3.out")
    s.enter("tw2", {"scaleY": 0.05, "transformOrigin": "50% 100%"}, at=0.4, dur=max(1.2, d * 0.45), ease="power3.out")
    s.enter("n1", {"opacity": 0}, at=0.5, dur=0.35)
    s.enter("n2", {"opacity": 0}, at=0.65, dur=0.35)

    # Golden coin streams pulled into the two towers
    for i in range(6):
        tx = 345 if i % 2 == 0 else 735
        sx = 540 + (i - 2.5) * 45
        ck = f"cn{i}"
        s.icon("coin", ck, sx, 640, 64, YEL)
        t0 = 0.55 + i * 0.35
        s.enter(ck, {"scale": 0.2, "svgOrigin": f"{sx} 640"}, at=t0, dur=0.25)
        s.to(ck, {"x": tx - sx, "y": 240 + (i // 2) * 70}, at=t0 + 0.15, dur=0.75, ease="power2.in")
        s.to(ck, {"opacity": 0.2, "scale": 0.5, "svgOrigin": f"{tx} 880"}, at=t0 + 0.85, dur=0.25)

    s.loop("tw1", {"y": -8}, cycle=1.1, at=1.5)
    s.loop("tw2", {"y": -8}, cycle=1.1, at=1.7)
    return s.build()


def scene_6(p, d, a, sc):
    """29-34s REAL_WORLD_APPLICATION
    VO: Today, voice bots help farmers, clinics, and banks across India, Pakistan, and Bangladesh.
    Direction: Three connected service hubs—a farm sprout, a medical cross, and a bank—lighting up as voice waves link them across a regional arc.
    """
    s = Scene(p, d, a)
    # Regional arc linking the 3 hubs
    s.add(f'<path id="{s.id("arc")}" d="M220 980 Q540 720 860 980" fill="none" stroke="{HEX_YEL}" stroke-width="8" stroke-dasharray="900" stroke-dashoffset="900"/>')
    s.draw("arc", 900, at=0.2, dur=max(1.2, d * 0.45))

    # Central voice hub at bottom
    s.icon("wave", "vhub", 540, 1240, 130, BLUE)
    s.text("reg", 540, 1355, "SOUTH ASIA", 34, WHITE, 800)
    s.enter("vhub", {"scale": 0.3, "svgOrigin": "540 1240"}, at=0.1, dur=0.4)
    s.enter("reg", {"opacity": 0}, at=0.2, dur=0.4)

    # Hub 1: Farm sprout
    s.add(f'<g id="{s.id("h1")}">'
          f'<circle cx="220" cy="980" r="95" fill="{s.rgba(GREEN, 0.18)}" stroke="{HEX_GREEN}" stroke-width="6"/>'
          f'<path d="M220 1030 V955 M220 985 Q185 955 185 925 Q215 925 220 965 M220 970 Q255 940 255 910 Q225 910 220 950" '
          f'fill="none" stroke="{HEX_GREEN}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>'
          '</g>')
    s.text("t1", 220, 1125, "FARMERS", 30, GREEN, 800)

    # Hub 2: Medical cross
    s.add(f'<g id="{s.id("h2")}">'
          f'<circle cx="540" cy="800" r="95" fill="{s.rgba(RED, 0.18)}" stroke="{HEX_RED}" stroke-width="6"/>'
          f'<rect x="524" y="750" width="32" height="100" rx="6" fill="{HEX_RED}"/>'
          f'<rect x="490" y="784" width="100" height="32" rx="6" fill="{HEX_RED}"/>'
          '</g>')
    s.text("t2", 540, 945, "CLINICS", 30, RED, 800)

    # Hub 3: Bank
    s.add(f'<circle id="{s.id("h3c")}" cx="860" cy="980" r="95" fill="{s.rgba(YEL, 0.18)}" stroke="{HEX_YEL}" stroke-width="6"/>')
    s.icon("bank", "h3", 860, 980, 100, YEL)
    s.text("t3", 860, 1125, "BANKS", 30, YEL, 800)

    # Animate voice link pulses and hub activations in sequence
    for idx, (hx, hy, key, lbl, col) in enumerate([
        (220, 980, "h1", "t1", HEX_GREEN),
        (540, 800, "h2", "t2", HEX_RED),
        (860, 980, "h3", "t3", HEX_YEL),
    ]):
        t0 = 0.45 + idx * 0.6
        s.add(f'<line id="{s.id(f"ln{idx}")}" x1="540" y1="1180" x2="{hx}" y2="{hy + 70}" stroke="{col}" stroke-width="5" stroke-dasharray="10 10" opacity="0"/>')
        s.to(f"ln{idx}", {"opacity": 0.75}, at=t0, dur=0.3)
        s.enter(key, {"scale": 0.3, "svgOrigin": f"{hx} {hy}"}, at=t0 + 0.1, dur=0.45, ease="back.out(2)")
        if idx == 2:
            s.enter("h3c", {"scale": 0.3, "svgOrigin": "860 980"}, at=t0 + 0.1, dur=0.45)
        s.enter(lbl, {"opacity": 0}, at=t0 + 0.25, dur=0.3)

    s.loop("vhub", {"scale": 1.12, "svgOrigin": "540 1240"}, cycle=0.7, at=0.5)
    return s.build()


def scene_7(p, d, a, sc):
    """34-38s STRONG_CLOSING
    VO: In South Asia, AI doesn't just type—it speaks your language.
    Direction: Next-episode card.
    """
    s = Scene(p, d, a)
    s.add(f'<rect id="{s.id("card")}" x="160" y="640" width="760" height="560" rx="44" fill="rgba(255,255,255,0.06)" stroke="{HEX_YEL}" stroke-width="6" {s.glow}/>')
    s.text("badge", 540, 740, "NEXT EPISODE", 34, YEL, 900)
    s.text("title", 540, 855, "200MS VOICE AI", 58, WHITE, 900)
    s.icon("wave", "wv", 440, 1020, 120, BLUE)
    s.arrow("nxt", 540, 1020, 710, 1020, GREEN, 12)

    s.enter("card", {"scale": 0.85, "svgOrigin": "540 920"}, at=0.0, dur=0.5, ease="back.out(1.6)")
    s.enter("badge", {"y": -20}, at=0.2, dur=0.35)
    s.enter("title", {"y": 25}, at=0.3, dur=0.4)
    s.enter("wv", {"scale": 0.4, "svgOrigin": "440 1020"}, at=0.45, dur=0.4)
    s.enter("nxt", {"x": -40}, at=0.55, dur=0.4)
    s.loop("nxt", {"x": 18}, cycle=0.6, at=1.0)
    s.loop("wv", {"scale": 1.1, "svgOrigin": "440 1020"}, cycle=0.7, at=1.0)
    return s.build()
