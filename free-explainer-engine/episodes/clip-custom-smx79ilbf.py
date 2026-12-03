"""Bespoke animations for clip-custom-smx79ilbf: Why an Explainer-Video Feed Works

One function per scene, written from that scene's visual direction. Kit and rules: engine/visuals/kit.py
"""
from engine.visuals.kit import BLUE, GREEN, ORANGE, RED, WHITE, YEL, Scene, math  # noqa: F401

HEX_RED, HEX_GREEN, HEX_BLUE, HEX_YEL = "#ef4444", "#34d399", "#38bdf8", "#facc15"


def scene_1(p, d, a, sc):
    """0-4s HOOK
    VO: You spend 60 minutes scrolling reels—yet walk away knowing nothing new.
    Direction: A smartphone screen scrolls through dim empty feed cards while a `60 min` clock hand spins fast and a brain outline stays hollow.
    """
    s = Scene(p, d, a)
    # Left: smartphone frame with dim empty feed cards scrolling upward
    s.define(f'<clipPath id="{s.id("scr")}"><rect x="155" y="545" width="350" height="690" rx="26"/></clipPath>')
    s.add(f'<rect id="{s.id("ph")}" x="130" y="500" width="400" height="780" rx="44" fill="rgba(15,23,42,0.9)" stroke="#e2e8f0" stroke-width="10"/>')
    s.add(f'<g clip-path="url(#{s.id("scr")})">')
    for i in range(4):
        cy = 570 + i * 240
        s.add(
            f'<g id="{s.id(f"c{i}")}">'
            f'<rect x="180" y="{cy}" width="300" height="205" rx="22" fill="rgba(148,163,184,0.14)" stroke="rgba(148,163,184,0.35)" stroke-width="3"/>'
            f'<rect x="205" y="{cy + 32}" width="180" height="18" rx="9" fill="rgba(148,163,184,0.25)"/>'
            f'<rect x="205" y="{cy + 68}" width="240" height="14" rx="7" fill="rgba(148,163,184,0.16)"/>'
            f'<circle cx="430" cy="{cy + 150}" r="20" fill="none" stroke="rgba(148,163,184,0.3)" stroke-width="4"/>'
            f'</g>'
        )
    s.add('</g>')
    s.enter("ph", {"y": 50}, at=0.05, dur=0.4)
    for i in range(4):
        s.from_to(f"c{i}", {"y": 0}, {"y": -260}, at=0.15, dur=max(1.2, d - 0.3), ease="none")

    # Top-right: 60 min clock spinning fast
    cx, cy = 790, 680
    s.add(f'<circle cx="{cx}" cy="{cy}" r="125" fill="rgba(239,68,68,0.10)" stroke="{HEX_RED}" stroke-width="10"/>')
    s.add(f'<line id="{s.id("hand")}" x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy - 88}" stroke="#fff" stroke-width="10" stroke-linecap="round"/>')
    s.add(f'<circle cx="{cx}" cy="{cy}" r="12" fill="{HEX_RED}"/>')
    s.to("hand", {"rotation": 720, "svgOrigin": f"{cx} {cy}"}, at=0.15, dur=max(1.2, d - 0.25), ease="power1.inOut")
    s.counter("min", cx, 870, 60, at=0.15, dur=max(1.2, d * 0.7), suffix=" min", size=56, color=RED)

    # Bottom-right: hollow brain outline staying empty
    s.icon("brain", "br", 790, 1100, 190, (148, 163, 184))
    s.set("br", {"opacity": 0.35}, 0)
    s.text("zero", 790, 1250, "0 NEW", 44, (148, 163, 184), 800)
    s.loop("br", {"opacity": 0.55}, 0.7, at=0.4)
    return s.build()


def scene_2(p, d, a, sc):
    """4-9s RELATABLE_CONNECTION
    VO: Your thumb already knows the swipe—but most feeds only serve distraction.
    Direction: A thumb swipes upward on a vertical phone frame, flicking away hollow heart cards while a learning progress bar stays flat at zero.
    """
    s = Scene(p, d, a)
    # Phone frame
    s.define(f'<clipPath id="{s.id("scr")}"><rect x="330" y="490" width="420" height="680" rx="30"/></clipPath>')
    s.add(f'<rect id="{s.id("ph")}" x="310" y="465" width="460" height="730" rx="48" fill="rgba(15,23,42,0.9)" stroke="#fff" stroke-width="10"/>')
    s.enter("ph", {"scale": 0.92, "svgOrigin": "540 830"}, at=0.05, dur=0.4)

    # Hollow heart cards inside phone
    s.add(f'<g clip-path="url(#{s.id("scr")})">')
    for i in range(3):
        yy = 560 + i * 260
        s.add(
            f'<g id="{s.id(f"hc{i}")}">'
            f'<rect x="365" y="{yy}" width="350" height="220" rx="26" fill="rgba(239,68,68,0.12)" stroke="rgba(239,68,68,0.55)" stroke-width="4"/>'
            f'<path d="M540 {yy + 145} C505 {yy + 115} 480 {yy + 90} 480 {yy + 68} C480 {yy + 50} 495 {yy + 38} 512 {yy + 38} '
            f'C525 {yy + 38} 535 {yy + 46} 540 {yy + 56} C545 {yy + 46} 555 {yy + 38} 568 {yy + 38} '
            f'C585 {yy + 38} 600 {yy + 50} 600 {yy + 68} C600 {yy + 90} 575 {yy + 115} 540 {yy + 145} Z" '
            f'fill="none" stroke="{HEX_RED}" stroke-width="6"/>'
            f'</g>'
        )
    s.add('</g>')

    # Thumb + swipe trail flicking upward repeatedly
    s.add(
        f'<g id="{s.id("th")}">'
        f'<line x1="650" y1="1060" x2="650" y2="850" stroke="rgba(255,255,255,0.45)" stroke-width="8" stroke-linecap="round" stroke-dasharray="14 14"/>'
        f'<circle cx="650" cy="1060" r="42" fill="rgba(255,255,255,0.22)" stroke="#fff" stroke-width="6"/>'
        f'</g>'
    )
    cyc = max(1.0, (d - 0.5) / 2.2)
    s.loop("th", {"y": -210}, cyc * 0.55, at=0.35, ease="power2.out")
    for i in range(3):
        t = 0.4 + i * (d * 0.25)
        s.to(f"hc{i}", {"y": -320, "opacity": 0.15}, at=t, dur=0.75, ease="power2.in")

    # Bottom: learning progress bar flat at 0%
    s.text("lbl", 250, 1300, "LEARN", 40, WHITE, 800)
    s.add('<rect x="350" y="1268" width="440" height="36" rx="18" fill="rgba(255,255,255,0.12)" stroke="rgba(255,255,255,0.3)" stroke-width="3"/>')
    s.add(f'<rect id="{s.id("bar")}" x="354" y="1272" width="18" height="28" rx="14" fill="{HEX_RED}"/>')
    s.text("pct", 855, 1300, "0%", 44, RED, 900)
    s.loop("bar", {"opacity": 0.35}, 0.5, at=0.5)
    return s.build()


def scene_3(p, d, a, sc):
    """9-14s CURIOSITY_BUILD_UP
    VO: What if that exact Instagram habit taught you a new subject every minute?
    Direction: A vertical reel frame opens into four glowing topic badges—atom, rocket, gear, and book—orbiting a bright `?` pulse.
    """
    s = Scene(p, d, a)
    cx, cy = 540, 900
    # Center reel frame + bright ? pulse
    s.add(f'<rect id="{s.id("rf")}" x="405" y="690" width="270" height="420" rx="34" fill="rgba(56,189,248,0.10)" stroke="{HEX_BLUE}" stroke-width="8" {s.glow}/>')
    s.text("qm", cx, cy + 48, "?", 150, YEL, 900)
    s.enter("rf", {"scale": 0.5, "svgOrigin": f"{cx} {cy}"}, at=0.1, dur=0.5, ease="back.out(2)")
    s.enter("qm", {"scale": 0.2, "svgOrigin": f"{cx} {cy}"}, at=0.25, dur=0.4, ease="back.out(3)")
    s.loop("qm", {"scale": 1.16, "svgOrigin": f"{cx} {cy}"}, 0.6, at=0.7)

    # Orbit ring
    r = 320
    circ = 2 * math.pi * r
    s.add(f'<circle id="{s.id("orb")}" cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="rgba(255,255,255,0.22)" stroke-width="4" stroke-dasharray="{circ:.0f}" stroke-dashoffset="{circ:.0f}"/>')
    s.draw("orb", circ, at=0.35, dur=0.9)

    # Four glowing topic badges orbiting
    badges = [
        ("b0", -135, "bulb", "SCIENCE", BLUE),
        ("b1", -45, "rocket", "SPACE", ORANGE),
        ("b2", 45, "gear", "TECH", GREEN),
        ("b3", 135, "doc", "HISTORY", YEL),
    ]
    s.add(f'<g id="{s.id("ring")}">')
    for idx, (key, deg, ic, lbl, col) in enumerate(badges):
        rad = math.radians(deg)
        bx = cx + r * math.cos(rad)
        by = cy + r * math.sin(rad)
        s.add(f'<g id="{s.id(key)}">')
        s.add(f'<circle cx="{bx:.1f}" cy="{by:.1f}" r="76" fill="rgba(15,23,42,0.92)" stroke="{s.rgb(col)}" stroke-width="6" {s.glow}/>')
        s.icon(ic, key + "i", bx, by, 86, col)
        lbl_y = by - 96 if deg < 0 else by + 118
        s.text(key + "t", bx, lbl_y, lbl, 30, col, 800)
        s.add('</g>')
        s.enter(key, {"scale": 0.2, "svgOrigin": f"{bx:.1f} {by:.1f}"}, at=0.45 + idx * 0.2, dur=0.45, ease="back.out(2.5)")
    s.add('</g>')
    s.to("ring", {"rotation": 24, "svgOrigin": f"{cx} {cy}"}, at=1.2, dur=max(1.0, d - 1.3), ease="sine.inOut")
    return s.build()


def scene_4(p, d, a, sc):
    """14-23s CORE_EXPLANATION
    VO: An explainer-video feed pairs vertical scrolling with 40-second lessons across science, history, and tech. Short visual stories match how working memory absorbs one clear idea.
    Direction: A `40 s` reel card expands as a timeline sweeps across it, feeding a visual icon and audio wave into a brain node that locks in one crisp puzzle piece.
    """
    s = Scene(p, d, a)
    # Left: 40 s reel card expanding
    s.add(f'<rect id="{s.id("card")}" x="110" y="560" width="430" height="580" rx="34" fill="rgba(56,189,248,0.12)" stroke="{HEX_BLUE}" stroke-width="8" {s.glow}/>')
    s.counter("sec", 325, 650, 40, at=0.25, dur=max(1.5, d * 0.5), suffix=" s", size=64, color=BLUE)
    s.icon("bulb", "vis", 325, 810, 150, YEL)
    # Audio wave bars inside card
    for i in range(7):
        bx = 195 + i * 42
        s.add(f'<rect id="{s.id(f"w{i}")}" x="{bx}" y="945" width="22" height="72" rx="11" fill="{HEX_BLUE}"/>')
        s.loop(f"w{i}", {"scaleY": 0.25 + (i % 3) * 0.22, "transformOrigin": "50% 50%"}, 0.28 + (i % 4) * 0.08, at=0.4 + i * 0.05)

    # Timeline sweeping across bottom of card
    s.add('<rect x="155" y="1068" width="340" height="18" rx="9" fill="rgba(255,255,255,0.16)"/>')
    s.add(f'<rect id="{s.id("tlb")}" x="155" y="1068" width="340" height="18" rx="9" fill="{HEX_YEL}"/>')
    s.set("tlb", {"scaleX": 0.02, "transformOrigin": "0% 50%"}, 0)
    s.enter("card", {"scale": 0.72, "svgOrigin": "325 850"}, at=0.1, dur=0.5, ease="back.out(1.8)")
    s.enter("vis", {"scale": 0.3, "svgOrigin": "325 810"}, at=0.35, dur=0.45, ease="back.out(2.5)")
    s.to("tlb", {"scaleX": 1, "transformOrigin": "0% 50%"}, at=0.4, dur=max(2.0, d * 0.65), ease="none")

    # Flow arrow into brain node
    s.arrow("arr", 565, 840, 685, 840, YEL, 10)
    s.enter("arr", {"x": -40}, at=d * 0.3, dur=0.45)

    # Right: brain node locking in one crisp puzzle piece / check
    s.add(f'<circle id="{s.id("halo")}" cx="835" cy="840" r="145" fill="rgba(52,211,153,0.12)" stroke="{HEX_GREEN}" stroke-width="6"/>')
    s.icon("brain", "br", 835, 840, 180, GREEN)
    s.icon("check", "chk", 835, 1065, 110, GREEN)
    s.text("idea", 835, 1170, "1 IDEA", 44, GREEN, 900)
    s.enter("halo", {"scale": 0.5, "svgOrigin": "835 840"}, at=d * 0.35, dur=0.5)
    s.enter("br", {"scale": 0.5, "svgOrigin": "835 840"}, at=d * 0.35, dur=0.5)
    s.enter("chk", {"scale": 0.1, "svgOrigin": "835 1065"}, at=d * 0.62, dur=0.45, ease="back.out(3)")
    s.enter("idea", {"y": 25}, at=d * 0.68, dur=0.4)
    s.loop("halo", {"scale": 1.08, "svgOrigin": "835 840"}, 0.7, at=d * 0.72)
    return s.build()


def scene_5(p, d, a, sc):
    """23-29s THE_BIG_REVEAL
    VO: Here's the twist: you don't need extra willpower when curiosity uses the same habit loop.
    Direction: A circular habit loop track (`Scroll`, `Spark`, `Learn`) switches its red distraction rail onto a green curiosity rail without stopping the wheel's spin.
    """
    s = Scene(p, d, a)
    cx, cy, r = 540, 860, 270
    # Circular track that switches color from red to green at the twist
    s.add(f'<circle id="{s.id("trk")}" cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{HEX_RED}" stroke-width="18"/>')

    # Spinning wheel marker that never stops
    s.add(f'<g id="{s.id("wheel")}">')
    s.add(f'<circle cx="{cx}" cy="{cy - r}" r="26" fill="{HEX_YEL}" {s.glow}/>')
    s.add(f'<circle cx="{cx + r * 0.866:.1f}" cy="{cy + r * 0.5:.1f}" r="18" fill="#fff"/>')
    s.add(f'<circle cx="{cx - r * 0.866:.1f}" cy="{cy + r * 0.5:.1f}" r="18" fill="#fff"/>')
    s.add('</g>')
    s.to("wheel", {"rotation": 720, "svgOrigin": f"{cx} {cy}"}, at=0.05, dur=max(1.5, d - 0.1), ease="none")

    # 3 habit loop labels around the circle
    nodes = [
        ("n0", cx, cy - r - 65, "SCROLL", WHITE),
        ("n1", cx + r + 65, cy + 195, "SPARK", YEL),
        ("n2", cx - r - 65, cy + 195, "LEARN", GREEN),
    ]
    for idx, (key, nx, ny, lbl, col) in enumerate(nodes):
        s.text(key, nx, ny, lbl, 40, col, 900)
        s.enter(key, {"scale": 0.4, "svgOrigin": f"{nx} {ny}"}, at=0.15 + idx * 0.15, dur=0.4)

    # Center status badge switching from DISTRACTION to CURIOSITY
    s.text("bad", cx, cy + 15, "DISTRACTION", 42, RED, 900)
    s.text("good", cx, cy + 15, "CURIOSITY", 46, GREEN, 900)
    s.set("good", {"opacity": 0}, 0)

    twist = max(1.2, d * 0.42)
    s.to("trk", {"stroke": HEX_GREEN}, at=twist, dur=0.45, ease="power2.out")
    s.to("bad", {"opacity": 0, "y": -20}, at=twist, dur=0.3)
    s.from_to("good", {"opacity": 0, "scale": 0.4, "svgOrigin": f"{cx} {cy}"}, {"opacity": 1, "scale": 1, "svgOrigin": f"{cx} {cy}"}, at=twist + 0.12, dur=0.45, ease="back.out(2.5)")
    return s.build()


def scene_6(p, d, a, sc):
    """29-34s REAL_WORLD_APPLICATION
    VO: In five minutes between classes, you can grasp a battery, an orbit, or a theorem.
    Direction: A `5 min` timer ticks down while three mini reel cards slide up in sequence: a battery cell, an orbiting planet, and a right-triangle proof.
    """
    s = Scene(p, d, a)
    # Top 5 min timer ticking down
    s.add('<rect x="330" y="485" width="420" height="100" rx="50" fill="rgba(250,204,21,0.14)" stroke="#facc15" stroke-width="5"/>')
    s.icon("clock", "clk", 410, 535, 68, YEL)
    s.counter("tm", 585, 558, 0, start=5, at=0.2, dur=max(1.5, d * 0.8), suffix=" min", size=58, color=YEL)
    s.enter("clk", {"scale": 0.5, "svgOrigin": "410 535"}, at=0.1, dur=0.35)

    # Three mini reel cards sliding up in sequence
    xs = (120, 415, 710)
    # Card 1: Battery cell
    s.add(f'<g id="{s.id("m0")}">')
    s.add(f'<rect x="{xs[0]}" y="700" width="250" height="440" rx="28" fill="rgba(52,211,153,0.12)" stroke="{HEX_GREEN}" stroke-width="6"/>')
    s.icon("battery", "bat", xs[0] + 125, 890, 140, GREEN)
    s.text("t0", xs[0] + 125, 1075, "BATTERY", 36, GREEN, 800)
    s.add('</g>')

    # Card 2: Orbiting planet
    ocx, ocy = xs[1] + 125, 890
    s.add(f'<g id="{s.id("m1")}">')
    s.add(f'<rect x="{xs[1]}" y="700" width="250" height="440" rx="28" fill="rgba(56,189,248,0.12)" stroke="{HEX_BLUE}" stroke-width="6"/>')
    s.icon("globe", "pl", ocx, ocy, 110, BLUE)
    s.add(f'<ellipse cx="{ocx}" cy="{ocy}" rx="95" ry="38" fill="none" stroke="#fff" stroke-width="4" transform="rotate(-22 {ocx} {ocy})"/>')
    s.add(f'<circle id="{s.id("sat")}" cx="{ocx + 88}" cy="{ocy - 34}" r="14" fill="{HEX_YEL}"/>')
    s.text("t1", ocx, 1075, "ORBIT", 36, BLUE, 800)
    s.add('</g>')

    # Card 3: Right-triangle proof
    tcx = xs[2] + 125
    s.add(f'<g id="{s.id("m2")}">')
    s.add(f'<rect x="{xs[2]}" y="700" width="250" height="440" rx="28" fill="rgba(250,204,21,0.12)" stroke="{HEX_YEL}" stroke-width="6"/>')
    s.add(f'<path d="M{xs[2] + 55} 965 L{xs[2] + 55} 805 L{xs[2] + 195} 965 Z" fill="rgba(250,204,21,0.25)" stroke="{HEX_YEL}" stroke-width="8" stroke-linejoin="round"/>')
    s.add(f'<rect x="{xs[2] + 55}" y="941" width="24" height="24" fill="none" stroke="#fff" stroke-width="4"/>')
    s.text("t2", tcx, 1075, "THEOREM", 36, YEL, 800)
    s.add('</g>')

    for idx in range(3):
        s.enter(f"m{idx}", {"y": 140}, at=0.3 + idx * (d * 0.25), dur=0.55, ease="back.out(1.7)")
    s.loop("sat", {"x": -176, "y": 68}, 1.0, at=0.6)
    return s.build()


def scene_7(p, d, a, sc):
    """34-38s STRONG_CLOSING
    VO: Same effortless scroll—only now every minute leaves you sharper.
    Direction: Next-episode card.
    """
    s = Scene(p, d, a)
    s.add(f'<rect id="{s.id("card")}" x="150" y="570" width="780" height="620" rx="44" fill="rgba(15,23,42,0.9)" stroke="{s.rgb(a)}" stroke-width="8" {s.glow}/>')
    s.text("tag", 540, 675, "NEXT EPISODE", 38, a, 800)
    s.icon("brain", "br", 540, 845, 175, YEL)
    s.text("ttl", 540, 1025, "4 CHUNKS", 68, WHITE, 900)
    s.add('<rect x="290" y="1095" width="500" height="18" rx="9" fill="rgba(255,255,255,0.16)"/>')
    s.add(f'<rect id="{s.id("prog")}" x="290" y="1095" width="500" height="18" rx="9" fill="{s.rgb(a)}"/>')
    s.set("prog", {"scaleX": 0.05, "transformOrigin": "0% 50%"}, 0)
    s.enter("card", {"scale": 0.86, "svgOrigin": "540 880"}, at=0.05, dur=0.45, ease="back.out(1.6)")
    s.enter("br", {"scale": 0.3, "svgOrigin": "540 845"}, at=0.2, dur=0.45, ease="back.out(2.5)")
    s.to("prog", {"scaleX": 1, "transformOrigin": "0% 50%"}, at=0.3, dur=max(1.0, d - 0.4), ease="none")
    s.loop("br", {"y": -10}, 0.8, at=0.6)
    return s.build()
