"""Bespoke animations for clip-custom-smx79gfr1: Why Explainer Videos Feel So Personal

One function per scene, written from that scene's visual direction. Kit and rules: engine/visuals/kit.py
"""
from engine.visuals.kit import BLUE, GREEN, ORANGE, RED, WHITE, YEL, Scene, math  # noqa: F401

HEX_BLUE = "#38bdf8"
HEX_GREEN = "#34d399"
HEX_ORANGE = "#fb923c"
HEX_RED = "#ef4444"
HEX_YEL = "#facc15"


def scene_1(p, d, a, sc):
    """0-4s HOOK
    VO: You watch endless clips—yet few actually make you feel understood.
    Direction: A fast vertical stream of generic video cards scrolls past while one glowing explainer card locks center and pulses.
    """
    s = Scene(p, d, a)
    s.define(f'<clipPath id="{s.id("vp")}"><rect x="250" y="450" width="580" height="940" rx="44"/></clipPath>')
    # Outer phone-like viewport frame
    s.add(f'<rect x="250" y="450" width="580" height="940" rx="44" fill="rgba(15,23,42,0.7)" stroke="rgba(255,255,255,0.28)" stroke-width="6"/>')

    # Fast vertical stream of generic cards clipped inside viewport
    cards = []
    for i in range(6):
        cy = 300 + i * 260
        cards.append(
            f'<rect x="300" y="{cy}" width="480" height="210" rx="24" fill="rgba(148,163,184,0.16)" stroke="rgba(148,163,184,0.35)" stroke-width="3"/>'
            f'<polygon points="515,{cy + 75} 515,{cy + 135} 565,{cy + 105}" fill="rgba(255,255,255,0.25)"/>'
        )
    s.add(f'<g clip-path="url(#{s.id("vp")})"><g id="{s.id("feed")}">{"".join(cards)}</g></g>')
    s.from_to("feed", {"y": 150}, {"y": -750}, at=0.0, dur=max(1.2, d * 0.55), ease="power1.inOut")
    s.to("feed", {"opacity": 0.18}, at=d * 0.45, dur=0.4)

    # One glowing explainer card locks center and pulses
    s.add(
        f'<g id="{s.id("hero")}">'
        f'<rect x="285" y="730" width="510" height="380" rx="34" fill="rgba(15,23,42,0.94)" stroke="{HEX_GREEN}" stroke-width="8" {s.glow}/>'
        f'</g>'
    )
    s.icon("bulb", "hicon", 540, 880, 140, GREEN)
    s.text("hlbl", 540, 1040, "EXPLAINER", 44, GREEN, 900)
    s.enter("hero", {"scale": 0.4, "svgOrigin": "540 920"}, at=d * 0.35, dur=0.5, ease="back.out(2)")
    s.enter("hicon", {"scale": 0.2, "svgOrigin": "540 880"}, at=d * 0.42, dur=0.45, ease="back.out(2.5)")
    s.enter("hlbl", {"y": 24}, at=d * 0.48, dur=0.35)
    s.loop("hero", {"scale": 1.04, "svgOrigin": "540 920"}, cycle=0.75, at=d * 0.65, until=d)
    return s.build()


def scene_2(p, d, a, sc):
    """4-9s RELATABLE_CONNECTION
    VO: Most people binge comedy, music, and gaming—but save explainer videos to rewatch.
    Direction: Four category bars—comedy, music, gaming, and explainers—rise up, then a bookmark ribbon pins the explainer card.
    """
    s = Scene(p, d, a)
    cats = [
        ("c1", 195, 420, "star", "COMEDY", HEX_BLUE, BLUE),
        ("c2", 425, 480, "headphones", "MUSIC", HEX_ORANGE, ORANGE),
        ("c3", 655, 450, "dice", "GAMING", HEX_RED, RED),
        ("c4", 885, 380, "bulb", "EXPLAINERS", HEX_GREEN, GREEN),
    ]
    base_y = 1240
    s.add(f'<line x1="90" y1="{base_y}" x2="990" y2="{base_y}" stroke="rgba(255,255,255,0.28)" stroke-width="5" stroke-linecap="round"/>')

    for i, (k, cx, h, ico, lbl, hex_c, rgb_c) in enumerate(cats):
        top_y = base_y - h
        glow = s.glow if k == "c4" else ""
        s.add(f'<rect id="{s.id(k + "b")}" x="{cx - 68}" y="{top_y}" width="136" height="{h}" rx="22" fill="{hex_c}" opacity="0.88" {glow}/>')
        s.icon(ico, k + "i", cx, top_y - 75, 84, rgb_c)
        s.text(k + "t", cx, base_y + 62, lbl, 30, WHITE, 800)
        s.enter(k + "b", {"scaleY": 0, "transformOrigin": "50% 100%"}, at=0.15 + i * 0.14, dur=0.55, ease="power3.out")
        s.enter(k + "i", {"y": 30, "scale": 0.4, "svgOrigin": f"{cx} {top_y - 75}"}, at=0.25 + i * 0.14, dur=0.4)
        s.enter(k + "t", {"y": 20}, at=0.2 + i * 0.14, dur=0.35)

    # Dim the first three bars and pin a gold bookmark ribbon on Explainers
    for k in ("c1", "c2", "c3"):
        s.to(k + "b", {"opacity": 0.32}, at=d * 0.55, dur=0.45)
        s.to(k + "i", {"opacity": 0.4}, at=d * 0.55, dur=0.45)

    # Bookmark ribbon above the Explainers bar
    bx, by = 885, base_y - 380 - 190
    s.add(f'<path id="{s.id("pin")}" d="M{bx - 36} {by} h72 v96 l-36 -26 l-36 26 z" fill="{HEX_YEL}" {s.glow}/>')
    s.enter("pin", {"y": -80, "scale": 0.5, "svgOrigin": f"{bx} {by + 48}"}, at=d * 0.58, dur=0.5, ease="back.out(2.5)")
    s.loop("pin", {"y": -10}, cycle=0.65, at=d * 0.72, until=d)
    s.loop("c4b", {"scaleY": 1.05, "transformOrigin": "50% 100%"}, cycle=0.7, at=d * 0.7, until=d)
    return s.build()


def scene_3(p, d, a, sc):
    """9-14s CURIOSITY_BUILD_UP
    VO: Why does a simple explainer feel closer than a loud viral clip?
    Direction: A noisy viral clip card shakes with jagged waves on the left while a calm, focused explainer beam shines on the right.
    """
    s = Scene(p, d, a)
    s.add('<line x1="540" y1="470" x2="540" y2="1370" stroke="rgba(255,255,255,0.22)" stroke-width="4" stroke-dasharray="14 12"/>')

    # Left: noisy viral clip card shaking with jagged waves
    s.add(
        f'<g id="{s.id("vcard")}">'
        f'<rect x="95" y="700" width="370" height="420" rx="30" fill="rgba(239,68,68,0.14)" stroke="{HEX_RED}" stroke-width="6"/>'
        f'</g>'
    )
    s.icon("bolt", "vico", 280, 860, 120, RED)
    s.text("vlbl", 280, 1045, "LOUD VIRAL", 34, RED, 900)
    s.add(
        f'<polyline id="{s.id("j1")}" points="110,610 155,560 200,640 245,545 290,645 335,555 380,635 425,570 460,610" '
        f'fill="none" stroke="{HEX_ORANGE}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'
    )
    s.enter("vcard", {"x": -40}, at=0.1, dur=0.4)
    s.enter("vico", {"scale": 0.4, "svgOrigin": "280 860"}, at=0.2, dur=0.4)
    s.enter("vlbl", {"y": 20}, at=0.25, dur=0.35)
    s.enter("j1", {"scaleY": 0.2, "svgOrigin": "285 600"}, at=0.3, dur=0.4)
    s.loop("vcard", {"x": 8, "rotation": 1.5, "svgOrigin": "280 910"}, cycle=0.09, at=0.5, until=d, ease="none")
    s.loop("j1", {"y": -14, "scaleY": 1.25, "svgOrigin": "285 600"}, cycle=0.14, at=0.5, until=d, ease="none")

    # Right: calm, focused explainer beam
    s.add(f'<polygon id="{s.id("beam")}" points="800,560 615,1260 985,1260" fill="{s.rgba(GREEN, 0.16)}"/>')
    s.add(f'<circle id="{s.id("ring1")}" cx="800" cy="880" r="150" fill="none" stroke="{HEX_GREEN}" stroke-width="5" opacity="0.45"/>')
    s.add(f'<circle id="{s.id("ring2")}" cx="800" cy="880" r="205" fill="none" stroke="{HEX_BLUE}" stroke-width="4" opacity="0.3"/>')
    s.add(f'<rect id="{s.id("ecard")}" x="625" y="700" width="350" height="380" rx="30" fill="rgba(15,23,42,0.9)" stroke="{HEX_GREEN}" stroke-width="7" {s.glow}/>')
    s.icon("bulb", "eico", 800, 860, 120, GREEN)
    s.text("elbl", 800, 1020, "EXPLAINER", 34, GREEN, 900)

    s.enter("beam", {"scaleY": 0, "transformOrigin": "50% 0%"}, at=0.35, dur=0.7)
    s.enter("ecard", {"scale": 0.6, "svgOrigin": "800 890"}, at=0.4, dur=0.5, ease="back.out(1.8)")
    s.enter("eico", {"scale": 0.3, "svgOrigin": "800 860"}, at=0.5, dur=0.4)
    s.enter("elbl", {"y": 20}, at=0.55, dur=0.35)
    s.enter("ring1", {"scale": 0.3, "svgOrigin": "800 880"}, at=0.6, dur=0.5)
    s.enter("ring2", {"scale": 0.3, "svgOrigin": "800 880"}, at=0.75, dur=0.5)
    s.loop("ring1", {"scale": 1.12, "svgOrigin": "800 880"}, cycle=1.1, at=1.1, until=d)
    s.loop("ring2", {"scale": 1.15, "svgOrigin": "800 880"}, cycle=1.3, at=1.2, until=d)
    return s.build()


def scene_4(p, d, a, sc):
    """14-23s CORE_EXPLANATION
    VO: Your brain processes sight and sound on two separate tracks. When visuals match clear speech, ideas click without effort.
    Direction: Two parallel tracks—an eye icon (`1` visual) and an ear icon (`2` audio)—merge into a glowing lightbulb brain node.
    """
    s = Scene(p, d, a)
    # Two parallel tracks curving down from below the labels into a central brain+bulb node
    p_vis = "M 270 735 C 270 900 540 860 540 1020"
    p_aud = "M 810 735 C 810 900 540 860 540 1020"
    s.add(f'<path id="{s.id("tvis")}" d="{p_vis}" fill="none" stroke="{HEX_BLUE}" stroke-width="14" stroke-linecap="round" stroke-dasharray="480" stroke-dashoffset="480"/>')
    s.add(f'<path id="{s.id("taud")}" d="{p_aud}" fill="none" stroke="{HEX_ORANGE}" stroke-width="14" stroke-linecap="round" stroke-dasharray="480" stroke-dashoffset="480"/>')

    # Track 1: Visual (Eye)
    s.add(f'<circle id="{s.id("cvis")}" cx="270" cy="560" r="105" fill="rgba(56,189,248,0.14)" stroke="{HEX_BLUE}" stroke-width="6"/>')
    s.icon("eye", "eye", 270, 560, 105, BLUE)
    s.text("lvis", 270, 710, "1. SIGHT", 32, BLUE, 900)

    # Track 2: Audio (Headphones / Ear)
    s.add(f'<circle id="{s.id("caud")}" cx="810" cy="560" r="105" fill="rgba(251,146,60,0.14)" stroke="{HEX_ORANGE}" stroke-width="6"/>')
    s.icon("headphones", "ear", 810, 560, 105, ORANGE)
    s.text("laud", 810, 710, "2. SOUND", 32, ORANGE, 900)

    # Merge node: Brain + glowing Bulb (non-overlapping)
    s.add(f'<circle id="{s.id("node")}" cx="540" cy="1175" r="155" fill="rgba(52,211,153,0.15)" stroke="{HEX_GREEN}" stroke-width="8" {s.glow}/>')
    s.icon("brain", "brain", 540, 1215, 130, GREEN)
    s.icon("bulb", "bulb", 540, 1075, 86, YEL)
    s.text("click", 540, 1390, "IDEAS CLICK", 44, YEL, 900)

    s.enter("cvis", {"scale": 0.3, "svgOrigin": "270 560"}, at=0.15, dur=0.45, ease="back.out(2)")
    s.enter("eye", {"scale": 0.3, "svgOrigin": "270 560"}, at=0.22, dur=0.4)
    s.enter("lvis", {"y": 18}, at=0.3, dur=0.35)

    s.enter("caud", {"scale": 0.3, "svgOrigin": "810 560"}, at=0.35, dur=0.45, ease="back.out(2)")
    s.enter("ear", {"scale": 0.3, "svgOrigin": "810 560"}, at=0.42, dur=0.4)
    s.enter("laud", {"y": 18}, at=0.5, dur=0.35)

    s.draw("tvis", 480, at=d * 0.28, dur=d * 0.3, ease="power2.inOut")
    s.draw("taud", 480, at=d * 0.32, dur=d * 0.3, ease="power2.inOut")

    merge_t = d * 0.58
    s.enter("node", {"scale": 0.3, "svgOrigin": "540 1175"}, at=merge_t, dur=0.5, ease="back.out(2.2)")
    s.enter("brain", {"scale": 0.4, "svgOrigin": "540 1215"}, at=merge_t + 0.08, dur=0.45)
    s.enter("bulb", {"y": 25, "scale": 0.3, "svgOrigin": "540 1075"}, at=merge_t + 0.2, dur=0.45, ease="back.out(3)")
    s.enter("click", {"scale": 0.5, "svgOrigin": "540 1390"}, at=merge_t + 0.35, dur=0.4, ease="back.out(2.5)")
    s.loop("node", {"scale": 1.07, "svgOrigin": "540 1175"}, cycle=0.85, at=merge_t + 0.6, until=d)
    s.loop("bulb", {"y": -10}, cycle=0.75, at=merge_t + 0.7, until=d)
    return s.build()


def scene_5(p, d, a, sc):
    """23-29s THE_BIG_REVEAL
    VO: Here's the secret: speaking directly to you feels like a personal chat, not a broadcast.
    Direction: A wide broadcast tower fades out while two close speech bubbles connect face-to-face with a warm pulsing bridge.
    """
    s = Scene(p, d, a)
    # Top: Wide broadcast tower that fades out
    s.add(f'<g id="{s.id("bcast")}">')
    s.icon("wifi", "bico", 540, 560, 140, RED)
    s.text("blbl", 540, 695, "BROADCAST", 34, RED, 800)
    s.add('</g>')
    s.enter("bcast", {"y": -30}, at=0.1, dur=0.4)
    s.to("bcast", {"opacity": 0.2, "scale": 0.78, "svgOrigin": "540 600"}, at=d * 0.35, dur=0.6)

    # Bottom: Two close speech bubbles connecting face-to-face with a warm pulsing bridge
    s.add(f'<line id="{s.id("bridge")}" x1="380" y1="990" x2="700" y2="990" stroke="{HEX_YEL}" stroke-width="10" stroke-linecap="round" stroke-dasharray="320" stroke-dashoffset="320" {s.glow}/>')
    s.add(f'<circle id="{s.id("pulse")}" cx="380" cy="990" r="16" fill="{HEX_YEL}" opacity="0"/>')

    # Left speaker + bubble
    s.icon("person", "p1", 250, 1220, 130, BLUE)
    s.add(f'<g id="{s.id("sb1")}"><rect x="150" y="920" width="220" height="140" rx="34" fill="rgba(56,189,248,0.18)" stroke="{HEX_BLUE}" stroke-width="6"/></g>')
    s.icon("chat", "c1", 260, 990, 76, BLUE)

    # Right listener ("YOU") + bubble
    s.icon("person", "p2", 830, 1220, 130, GREEN)
    s.add(f'<g id="{s.id("sb2")}"><rect x="710" y="920" width="220" height="140" rx="34" fill="rgba(52,211,153,0.18)" stroke="{HEX_GREEN}" stroke-width="6"/></g>')
    s.icon("chat", "c2", 820, 990, 76, GREEN)

    s.text("chatlbl", 540, 1370, "ONE-ON-ONE CHAT", 40, YEL, 900)

    s.enter("p1", {"x": -40}, at=0.25, dur=0.45)
    s.enter("p2", {"x": 40}, at=0.25, dur=0.45)
    s.enter("sb1", {"scale": 0.3, "svgOrigin": "260 990"}, at=d * 0.3, dur=0.45, ease="back.out(2)")
    s.enter("c1", {"scale": 0.3, "svgOrigin": "260 990"}, at=d * 0.34, dur=0.4)
    s.enter("sb2", {"scale": 0.3, "svgOrigin": "820 990"}, at=d * 0.36, dur=0.45, ease="back.out(2)")
    s.enter("c2", {"scale": 0.3, "svgOrigin": "820 990"}, at=d * 0.4, dur=0.4)

    s.draw("bridge", 320, at=d * 0.42, dur=0.45)
    s.enter("chatlbl", {"y": 24}, at=d * 0.5, dur=0.4)
    s.set("pulse", {"opacity": 1}, at=d * 0.52)
    s.loop("pulse", {"x": 320}, cycle=0.75, at=d * 0.52, until=d)
    return s.build()


def scene_6(p, d, a, sc):
    """29-34s REAL_WORLD_APPLICATION
    VO: That is why a sixty-second visual sticks longer than ten minutes of dense text.
    Direction: A `60 s` animated diagram locks solidly into a memory vault while a `10 min` wall of text bars crumbles away.
    """
    s = Scene(p, d, a)
    s.add('<line x1="540" y1="470" x2="540" y2="1370" stroke="rgba(255,255,255,0.2)" stroke-width="4" stroke-dasharray="14 12"/>')

    # Left: 10 min wall of text bars crumbling away
    s.text("t10", 280, 560, "10 MIN TEXT", 36, RED, 900)
    s.enter("t10", {"y": -20}, at=0.1, dur=0.4)
    for i in range(7):
        by = 650 + i * 74
        bw = 290 if i % 2 == 0 else 240
        s.add(f'<rect id="{s.id(f"tb{i}")}" x="{280 - bw // 2}" y="{by}" width="{bw}" height="38" rx="10" fill="rgba(148,163,184,0.45)"/>')
        s.enter(f"tb{i}", {"scaleX": 0, "transformOrigin": "0% 50%"}, at=0.15 + i * 0.06, dur=0.35)
        # Crumble down
        s.to(f"tb{i}", {"y": 140 + i * 18, "rotation": (-12 if i % 2 else 14), "opacity": 0.15, "svgOrigin": f"280 {by + 19}"},
             at=d * 0.48 + i * 0.04, dur=0.55, ease="power2.in")

    # Right: 60 s animated diagram locking solidly into a memory vault
    s.counter("t60", 800, 560, 60, at=0.2, dur=max(0.9, d * 0.35), suffix=" s", size=54, color=GREEN)
    s.add(f'<rect id="{s.id("vault")}" x="625" y="650" width="350" height="510" rx="34" fill="rgba(52,211,153,0.12)" stroke="{HEX_GREEN}" stroke-width="8" {s.glow}/>')
    s.icon("brain", "vbrain", 800, 860, 145, GREEN)
    s.icon("lock", "vlock", 800, 1055, 84, YEL)
    s.text("vlbl", 800, 1245, "STICKS IN MEMORY", 32, GREEN, 900)

    s.enter("vault", {"scale": 0.65, "svgOrigin": "800 905"}, at=0.25, dur=0.5, ease="back.out(1.8)")
    s.enter("vbrain", {"scale": 0.3, "svgOrigin": "800 860"}, at=0.4, dur=0.45)
    s.enter("vlock", {"y": -40, "scale": 0.3, "svgOrigin": "800 1055"}, at=d * 0.52, dur=0.45, ease="back.out(2.5)")
    s.enter("vlbl", {"y": 20}, at=d * 0.58, dur=0.35)
    s.loop("vault", {"scale": 1.03, "svgOrigin": "800 905"}, cycle=0.75, at=d * 0.68, until=d)
    return s.build()


def scene_7(p, d, a, sc):
    """34-38s STRONG_CLOSING
    VO: Great explainers don't just show facts—they make you feel understood.
    Direction: Next-episode card.
    """
    s = Scene(p, d, a)
    s.add(f'<rect id="{s.id("card")}" x="170" y="540" width="740" height="760" rx="44" fill="rgba(15,23,42,0.9)" stroke="{HEX_GREEN}" stroke-width="8" {s.glow}/>')
    s.text("up", 540, 650, "UP NEXT", 34, YEL, 900)
    s.icon("bulb", "ico", 540, 840, 150, GREEN)
    s.text("nxt", 540, 1020, "WHY LOOPS HOOK", 48, WHITE, 900)
    s.add(f'<rect id="{s.id("btn")}" x="330" y="1120" width="420" height="92" rx="46" fill="{HEX_GREEN}"/>')
    s.text("btnt", 540, 1180, "KEEP WATCHING", 34, (15, 23, 42), 900)

    s.enter("card", {"scale": 0.75, "svgOrigin": "540 920"}, at=0.1, dur=0.5, ease="back.out(1.6)")
    s.enter("up", {"y": -20}, at=0.25, dur=0.35)
    s.enter("ico", {"scale": 0.3, "svgOrigin": "540 840"}, at=0.35, dur=0.45, ease="back.out(2.5)")
    s.enter("nxt", {"y": 24}, at=0.45, dur=0.4)
    s.enter("btn", {"scale": 0.5, "svgOrigin": "540 1166"}, at=0.55, dur=0.45, ease="back.out(2)")
    s.enter("btnt", {"scale": 0.5, "svgOrigin": "540 1166"}, at=0.55, dur=0.45, ease="back.out(2)")
    s.loop("btn", {"scale": 1.05, "svgOrigin": "540 1166"}, cycle=0.7, at=0.95, until=d)
    s.loop("ico", {"y": -10}, cycle=0.8, at=0.95, until=d)
    return s.build()
