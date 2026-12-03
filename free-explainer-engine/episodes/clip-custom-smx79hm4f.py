"""Bespoke animations for clip-custom-smx79hm4f: KYC vs. Customer Understanding

One function per scene, written from that scene's visual direction. Kit and rules: engine/visuals/kit.py
"""
from engine.visuals.kit import BLUE, GREEN, ORANGE, RED, WHITE, YEL, Scene, math  # noqa: F401

HEX_BLUE = "#38bdf8"
HEX_GREEN = "#34d399"
HEX_ORANGE = "#fb923c"
HEX_RED = "#ef4444"
HEX_YEL = "#facc15"
HEX_SLATE = "#94a3b8"


def scene_1(p, d, a, sc):
    """0-4s HOOK
    VO: Banks verify your face in 30 seconds—yet still know nothing about you.
    Direction: A smartphone camera scans a glowing face outline with a `30 s` countdown ring that snaps to a green check, while a question-mark thought bubble stays dark and empty.
    """
    s = Scene(p, d, a)
    # Left: Smartphone scanning a face outline
    s.add(
        f'<g id="{s.id("phone")}">'
        f'<rect x="150" y="590" width="380" height="660" rx="44" fill="rgba(15,23,42,0.88)" stroke="{HEX_BLUE}" stroke-width="8" {s.glow}/>'
        f'<rect x="285" y="618" width="110" height="14" rx="7" fill="rgba(255,255,255,0.28)"/>'
        f'</g>'
    )
    s.icon("person", "face", 340, 880, 175, BLUE)
    s.add(f'<line id="{s.id("beam")}" x1="195" y1="740" x2="485" y2="740" stroke="{HEX_BLUE}" stroke-width="6" stroke-linecap="round" {s.glow}/>')

    # 30s countdown ring around the face
    r = 128
    circ = 2 * math.pi * r
    s.add(
        f'<circle cx="340" cy="880" r="{r}" fill="none" stroke="rgba(255,255,255,0.12)" stroke-width="10"/>'
        f'<circle id="{s.id("ring")}" cx="340" cy="880" r="{r}" fill="none" stroke="{HEX_BLUE}" stroke-width="10" '
        f'stroke-linecap="round" stroke-dasharray="{circ:.1f}" stroke-dashoffset="0" transform="rotate(-90 340 880)"/>'
    )
    s.counter("t30", 340, 1140, 0, at=0.25, dur=max(1.2, d * 0.45), suffix=" s", size=54, color=BLUE, start=30)
    s.icon("check", "ok", 340, 880, 130, GREEN)
    s.set("ok", {"opacity": 0, "scale": 0.2, "svgOrigin": "340 880"}, 0)

    s.enter("phone", {"y": 40, "scale": 0.9, "svgOrigin": "340 920"}, at=0.05, dur=0.45)
    s.enter("face", {"scale": 0.6, "svgOrigin": "340 880"}, at=0.15, dur=0.4)
    s.loop("beam", {"y": 270}, cycle=0.65, at=0.2, until=d * 0.58)
    s.to("ring", {"attr": {"stroke-dashoffset": circ * 0.95}}, at=0.25, dur=max(1.2, d * 0.45), ease="power1.inOut")
    snap_at = d * 0.55
    s.to("ring", {"stroke": HEX_GREEN, "attr": {"stroke-dashoffset": 0}}, at=snap_at, dur=0.3)
    s.to("beam", {"opacity": 0}, at=snap_at, dur=0.2)
    s.to("face", {"opacity": 0.25}, at=snap_at, dur=0.25)
    s.to("ok", {"opacity": 1, "scale": 1, "svgOrigin": "340 880"}, at=snap_at + 0.05, dur=0.4, ease="back.out(2.5)")

    # Right: dark, empty thought bubble with ?
    s.add(
        f'<g id="{s.id("bub")}">'
        f'<path d="M620 680 C620 580 950 580 950 720 C950 840 810 880 710 860 L640 920 L660 845 C625 815 620 755 620 680 Z" '
        f'fill="rgba(15,23,42,0.75)" stroke="rgba(148,163,184,0.45)" stroke-width="6" stroke-dasharray="14 10"/>'
        f'</g>'
    )
    s.text("qmk", 785, 765, "?", 110, (148, 163, 184), 900)
    s.text("unk", 785, 1005, "NO INSIGHT", 34, (148, 163, 184), 800)
    s.enter("bub", {"scale": 0.5, "svgOrigin": "785 750"}, at=0.4, dur=0.5, ease="back.out(1.8)")
    s.enter("qmk", {"scale": 0.4, "svgOrigin": "785 730"}, at=0.55, dur=0.4)
    s.enter("unk", {"y": 18}, at=0.65, dur=0.35)
    s.loop("qmk", {"opacity": 0.35, "scale": 0.92, "svgOrigin": "785 730"}, cycle=0.75, at=0.95, until=d)
    return s.build()


def scene_2(p, d, a, sc):
    """4-9s RELATABLE_CONNECTION
    VO: Every time you sign up, you scan an ID—then answer what you like.
    Direction: Two onboarding steps appear side by side: on the left an ID card slides under a scanner beam; on the right three preference chips pop in as a finger taps one.
    """
    s = Scene(p, d, a)
    s.add('<line x1="540" y1="470" x2="540" y2="1370" stroke="rgba(255,255,255,0.22)" stroke-width="4" stroke-dasharray="14 12"/>')

    # Left: Step 1 - ID card sliding under scanner beam
    s.text("lstep", 275, 540, "1. SCAN ID", 38, BLUE, 900)
    s.add(f'<rect x="115" y="640" width="320" height="480" rx="28" fill="rgba(15,23,42,0.65)" stroke="rgba(56,189,248,0.45)" stroke-width="5"/>')
    s.add(
        f'<g id="{s.id("idcard")}">'
        f'<rect x="145" y="720" width="260" height="175" rx="18" fill="rgba(30,41,59,0.95)" stroke="{HEX_BLUE}" stroke-width="5"/>'
        f'<circle cx="205" cy="795" r="28" fill="rgba(56,189,248,0.35)"/>'
        f'<rect x="255" y="772" width="120" height="16" rx="8" fill="rgba(255,255,255,0.6)"/>'
        f'<rect x="255" y="806" width="90" height="14" rx="7" fill="rgba(255,255,255,0.32)"/>'
        f'</g>'
    )
    s.add(f'<line id="{s.id("sbeam")}" x1="130" y1="705" x2="420" y2="705" stroke="{HEX_GREEN}" stroke-width="8" stroke-linecap="round" {s.glow}/>')
    s.icon("check", "idok", 275, 1020, 88, GREEN)
    s.set("idok", {"opacity": 0, "scale": 0.2, "svgOrigin": "275 1020"}, 0)

    s.enter("lstep", {"y": -20}, at=0.1, dur=0.35)
    s.enter("idcard", {"y": 140}, at=0.2, dur=0.55, ease="power2.out")
    s.loop("sbeam", {"y": 210}, cycle=0.7, at=0.45, until=d)
    s.to("idok", {"opacity": 1, "scale": 1, "svgOrigin": "275 1020"}, at=d * 0.48, dur=0.35, ease="back.out(2.5)")

    # Right: Step 2 - Three preference chips + tap cursor
    s.text("rstep", 805, 540, "2. YOUR LIKES", 38, YEL, 900)
    chips = [("ch1", 700, "SAVE"), ("ch2", 830, "INVEST"), ("ch3", 960, "SPEND")]
    for i, (k, cy, lbl) in enumerate(chips):
        s.add(f'<rect id="{s.id(k)}" x="645" y="{cy - 44}" width="320" height="88" rx="44" fill="rgba(255,255,255,0.08)" stroke="rgba(255,255,255,0.4)" stroke-width="5"/>')
        s.text(k + "t", 805, cy + 12, lbl, 34, WHITE, 800)
        t_in = d * 0.35 + i * 0.14
        s.enter(k, {"scale": 0.4, "svgOrigin": f"805 {cy}"}, at=t_in, dur=0.38, ease="back.out(2)")
        s.enter(k + "t", {"scale": 0.4, "svgOrigin": f"805 {cy}"}, at=t_in, dur=0.38, ease="back.out(2)")

    # Tap cursor dot lands on the right edge of middle chip ("INVEST")
    s.add(f'<circle id="{s.id("tap")}" cx="940" cy="960" r="22" fill="{HEX_YEL}" stroke="#fff" stroke-width="5" {s.glow}/>')
    s.enter("tap", {"scale": 0.2, "svgOrigin": "940 960"}, at=d * 0.55, dur=0.3)
    s.to("tap", {"x": -18, "y": -130}, at=d * 0.62, dur=0.45, ease="power2.out")
    s.to("ch2", {"fill": "rgba(52,211,153,0.28)", "stroke": HEX_GREEN}, at=d * 0.74, dur=0.3)
    s.loop("ch2", {"scale": 1.05, "svgOrigin": "805 830"}, cycle=0.65, at=d * 0.78, until=d)
    return s.build()


def scene_3(p, d, a, sc):
    """9-14s CURIOSITY_BUILD_UP
    VO: So what separates legal KYC from truly understanding your customer?
    Direction: A balanced scale tilts between a shield badge labeled `KYC` on the left and a magnifying glass over a user profile on the right.
    """
    s = Scene(p, d, a)
    # Central fulcrum pillar
    s.add(
        f'<g id="{s.id("base")}">'
        f'<rect x="524" y="760" width="32" height="450" rx="12" fill="rgba(255,255,255,0.45)"/>'
        f'<rect x="380" y="1195" width="320" height="32" rx="16" fill="rgba(255,255,255,0.65)"/>'
        f'<circle cx="540" cy="760" r="24" fill="{HEX_YEL}"/>'
        f'</g>'
    )
    s.enter("base", {"scaleY": 0, "transformOrigin": "50% 100%"}, at=0.1, dur=0.45)

    # Tilting beam with left KYC pan and right Research pan
    s.add(
        f'<g id="{s.id("beam")}">'
        f'<line x1="230" y1="760" x2="850" y2="760" stroke="#fff" stroke-width="12" stroke-linecap="round"/>'
        f'<line x1="230" y1="760" x2="230" y2="870" stroke="rgba(255,255,255,0.5)" stroke-width="5"/>'
        f'<line x1="850" y1="760" x2="850" y2="870" stroke="rgba(255,255,255,0.5)" stroke-width="5"/>'
        f'<rect x="115" y="870" width="230" height="230" rx="30" fill="rgba(56,189,248,0.14)" stroke="{HEX_BLUE}" stroke-width="6"/>'
        f'<rect x="735" y="870" width="230" height="230" rx="30" fill="rgba(52,211,153,0.14)" stroke="{HEX_GREEN}" stroke-width="6"/>'
        f'</g>'
    )
    s.icon("shield", "sh", 230, 965, 110, BLUE)
    s.text("kycl", 230, 1068, "KYC", 38, BLUE, 900)
    s.icon("person", "usr", 830, 965, 100, WHITE)
    s.icon("search", "mag", 875, 985, 76, GREEN)
    s.text("insl", 850, 1068, "INSIGHT", 36, GREEN, 900)

    s.enter("beam", {"scaleX": 0.2, "svgOrigin": "540 760"}, at=0.25, dur=0.5)
    for k, cx, cy, t in (("sh", 230, 965, 0.4), ("kycl", 230, 1068, 0.45),
                         ("usr", 830, 965, 0.55), ("mag", 875, 985, 0.65), ("insl", 850, 1068, 0.6)):
        s.enter(k, {"scale": 0.3, "svgOrigin": f"{cx} {cy}"}, at=t, dur=0.35, ease="back.out(2)")

    # Tilt beam and rock back and forth
    s.to("beam", {"rotation": -9, "svgOrigin": "540 760"}, at=0.75, dur=0.7, ease="power2.inOut")
    s.to("sh", {"y": 32}, at=0.75, dur=0.7, ease="power2.inOut")
    s.to("kycl", {"y": 32}, at=0.75, dur=0.7, ease="power2.inOut")
    s.to("usr", {"y": -32}, at=0.75, dur=0.7, ease="power2.inOut")
    s.to("mag", {"y": -32}, at=0.75, dur=0.7, ease="power2.inOut")
    s.to("insl", {"y": -32}, at=0.75, dur=0.7, ease="power2.inOut")

    s.loop("beam", {"rotation": 9, "svgOrigin": "540 760"}, cycle=1.1, at=1.5, until=d)
    s.loop("mag", {"x": 14, "y": -44}, cycle=0.75, at=1.5, until=d)
    return s.build()


def scene_4(p, d, a, sc):
    """14-23s CORE_EXPLANATION
    VO: KYC is mandatory compliance—verifying IDs and biometrics to stop fraud. Other methods, like surveys and analytics, study habits and needs.
    Direction: Left column lights up with a lock, ID document, and shield (`ID + Fraud` check); right column blooms with a survey chart, speech bubble, and rising trend line (`Habits + Needs`).
    """
    s = Scene(p, d, a)
    s.add('<line x1="540" y1="470" x2="540" y2="1380" stroke="rgba(255,255,255,0.22)" stroke-width="4" stroke-dasharray="14 12"/>')

    # Left column: KYC Compliance
    s.text("lh", 275, 520, "KYC COMPLIANCE", 34, BLUE, 900)
    s.enter("lh", {"y": -20}, at=0.1, dur=0.35)
    left_items = [
        ("l1", 650, "lock", "BIOMETRICS"),
        ("l2", 850, "doc", "ID CHECK"),
        ("l3", 1050, "shield", "STOP FRAUD"),
    ]
    for i, (k, cy, ico, lbl) in enumerate(left_items):
        s.add(f'<rect id="{s.id(k)}" x="95" y="{cy - 75}" width="360" height="150" rx="24" fill="rgba(56,189,248,0.12)" stroke="{HEX_BLUE}" stroke-width="5"/>')
        s.icon(ico, k + "i", 165, cy, 78, BLUE)
        s.text(k + "t", 325, cy + 12, lbl, 30, WHITE, 800)
        t_in = 0.25 + i * 0.45
        s.enter(k, {"x": -40}, at=t_in, dur=0.4)
        s.enter(k + "i", {"scale": 0.3, "svgOrigin": f"165 {cy}"}, at=t_in + 0.08, dur=0.35)
        s.enter(k + "t", {"x": 20}, at=t_in + 0.12, dur=0.3)

    s.text("ltag", 275, 1260, "ID + FRAUD", 36, BLUE, 900)
    s.enter("ltag", {"scale": 0.6, "svgOrigin": "275 1260"}, at=d * 0.38, dur=0.35)

    # Right column: Other Methods
    s.text("rh", 805, 520, "OTHER METHODS", 34, GREEN, 900)
    s.enter("rh", {"y": -20}, at=d * 0.42, dur=0.35)
    right_items = [
        ("r1", 650, "chart", "SURVEYS"),
        ("r2", 850, "chat", "INTERVIEWS"),
    ]
    for i, (k, cy, ico, lbl) in enumerate(right_items):
        s.add(f'<rect id="{s.id(k)}" x="625" y="{cy - 75}" width="360" height="150" rx="24" fill="rgba(52,211,153,0.12)" stroke="{HEX_GREEN}" stroke-width="5"/>')
        s.icon(ico, k + "i", 695, cy, 78, GREEN)
        s.text(k + "t", 855, cy + 12, lbl, 30, WHITE, 800)
        t_in = d * 0.48 + i * 0.45
        s.enter(k, {"x": 40}, at=t_in, dur=0.4)
        s.enter(k + "i", {"scale": 0.3, "svgOrigin": f"695 {cy}"}, at=t_in + 0.08, dur=0.35)
        s.enter(k + "t", {"x": -20}, at=t_in + 0.12, dur=0.3)

    # Third right card: rising trend line
    s.add(f'<rect id="{s.id("r3")}" x="625" y="975" width="360" height="150" rx="24" fill="rgba(52,211,153,0.12)" stroke="{HEX_GREEN}" stroke-width="5"/>')
    s.add(f'<path id="{s.id("trend")}" d="M665 1090 L730 1055 L780 1070 L840 1015" fill="none" stroke="{HEX_YEL}" stroke-width="9" '
          f'stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="260" stroke-dashoffset="260"/>')
    s.text("r3t", 905, 1062, "TRENDS", 28, WHITE, 800)
    t3 = d * 0.68
    s.enter("r3", {"x": 40}, at=t3, dur=0.4)
    s.draw("trend", 260, at=t3 + 0.15, dur=0.7)
    s.enter("r3t", {"opacity": 0}, at=t3 + 0.2, dur=0.3)

    s.text("rtag", 805, 1260, "HABITS + NEEDS", 36, GREEN, 900)
    s.enter("rtag", {"scale": 0.6, "svgOrigin": "805 1260"}, at=d * 0.78, dur=0.35)
    s.loop("rtag", {"scale": 1.05, "svgOrigin": "805 1260"}, cycle=0.7, at=d * 0.82, until=d)
    return s.build()


def scene_5(p, d, a, sc):
    """23-29s THE_BIG_REVEAL
    VO: Here's the twist: KYC proves who you are, while research uncovers why you buy.
    Direction: A passport card stamps `WHO` in crisp blue while a glowing lightbulb key unlocks a heart-shaped motive node labeled `WHY` in warm yellow.
    """
    s = Scene(p, d, a)
    # Left: Passport card stamped WHO
    s.add(
        f'<g id="{s.id("pass")}">'
        f'<rect x="130" y="640" width="320" height="440" rx="28" fill="rgba(30,58,138,0.55)" stroke="{HEX_BLUE}" stroke-width="7"/>'
        f'<circle cx="290" cy="790" r="56" fill="none" stroke="{HEX_BLUE}" stroke-width="5"/>'
        f'</g>'
    )
    s.icon("person", "pid", 290, 790, 80, BLUE)
    s.add(f'<rect id="{s.id("stamp")}" x="175" y="925" width="230" height="92" rx="16" fill="rgba(15,23,42,0.9)" stroke="{HEX_BLUE}" stroke-width="7"/>')
    s.text("who", 290, 990, "WHO", 56, BLUE, 900)

    s.enter("pass", {"y": 40}, at=0.1, dur=0.45)
    s.enter("pid", {"scale": 0.4, "svgOrigin": "290 790"}, at=0.2, dur=0.35)
    s.enter("stamp", {"scale": 1.8, "svgOrigin": "290 971"}, at=0.55, dur=0.35, ease="back.out(2)")
    s.enter("who", {"scale": 1.8, "svgOrigin": "290 971"}, at=0.55, dur=0.35, ease="back.out(2)")

    # Right: Heart-shaped motive node unlocked by lightbulb key -> WHY
    s.add(
        f'<path id="{s.id("heart")}" d="M790 1030 C640 930 610 780 705 715 C760 678 790 735 790 760 '
        f'C790 735 820 678 875 715 C970 780 940 930 790 1030 Z" '
        f'fill="rgba(250,204,21,0.14)" stroke="{HEX_SLATE}" stroke-width="8"/>'
    )
    s.icon("bulb", "bulb", 790, 560, 110, YEL)
    s.icon("key", "key", 620, 860, 92, YEL)
    s.text("why", 790, 875, "WHY", 56, YEL, 900)
    s.set("why", {"opacity": 0, "scale": 0.4, "svgOrigin": "790 855"}, 0)

    s.enter("heart", {"scale": 0.5, "svgOrigin": "790 860"}, at=d * 0.32, dur=0.45)
    s.enter("bulb", {"y": -30, "scale": 0.3, "svgOrigin": "790 560"}, at=d * 0.38, dur=0.4)
    s.enter("key", {"x": -60}, at=d * 0.45, dur=0.4)
    unlock = d * 0.58
    s.to("key", {"x": 85, "rotation": 35, "svgOrigin": "620 860"}, at=unlock, dur=0.35)
    s.to("key", {"opacity": 0}, at=unlock + 0.3, dur=0.25)
    s.to("heart", {"stroke": HEX_YEL, "fill": "rgba(250,204,21,0.32)"}, at=unlock + 0.1, dur=0.35)
    s.to("why", {"opacity": 1, "scale": 1, "svgOrigin": "790 855"}, at=unlock + 0.15, dur=0.4, ease="back.out(2.5)")
    s.loop("heart", {"scale": 1.05, "svgOrigin": "790 860"}, cycle=0.7, at=unlock + 0.45, until=d)
    return s.build()


def scene_6(p, d, a, sc):
    """29-34s REAL_WORLD_APPLICATION
    VO: Banks rely on KYC for safety, while product teams track clicks to fix friction.
    Direction: A bank vault door locks shut with a KYC shield on top, while below it a cursor clicks along a smooth journey path that clears a red friction bump.
    """
    s = Scene(p, d, a)
    # Top: Bank vault door locking shut with KYC shield
    s.add(f'<circle id="{s.id("vring")}" cx="540" cy="690" r="165" fill="rgba(15,23,42,0.85)" stroke="{HEX_BLUE}" stroke-width="10"/>')
    s.icon("bank", "bank", 540, 690, 120, WHITE)
    s.icon("shield", "vsh", 650, 565, 86, BLUE)
    s.icon("lock", "vlk", 430, 565, 80, GREEN)
    s.text("safe", 540, 905, "BANK SAFETY", 34, BLUE, 900)

    s.enter("vring", {"scale": 0.5, "svgOrigin": "540 690"}, at=0.1, dur=0.45)
    s.enter("bank", {"scale": 0.4, "svgOrigin": "540 690"}, at=0.2, dur=0.4)
    s.enter("vsh", {"y": -30}, at=0.35, dur=0.35)
    s.enter("vlk", {"y": -30}, at=0.42, dur=0.35)
    s.enter("safe", {"y": 15}, at=0.45, dur=0.3)
    s.to("vring", {"stroke": HEX_GREEN}, at=0.55, dur=0.4)

    # Bottom: Journey path with red friction bump smoothed out
    s.add(f'<path id="{s.id("path")}" d="M160 1190 L430 1190 Q540 1020 650 1190 L920 1190" fill="none" stroke="{HEX_RED}" stroke-width="12" stroke-linecap="round"/>')
    s.add(f'<circle id="{s.id("dot")}" cx="160" cy="1190" r="24" fill="{HEX_YEL}" stroke="#fff" stroke-width="6" {s.glow}/>')
    s.text("fix", 540, 1300, "FIX FRICTION", 36, GREEN, 900)
    s.set("fix", {"opacity": 0}, 0)

    s.enter("path", {"scaleX": 0.2, "svgOrigin": "540 1190"}, at=d * 0.35, dur=0.45)
    s.enter("dot", {"scale": 0.2, "svgOrigin": "160 1190"}, at=d * 0.42, dur=0.3)
    # Dot moves across, bump flattens to smooth green line
    s.to("path", {"attr": {"d": "M160 1190 L430 1190 Q540 1190 650 1190 L920 1190"}, "stroke": HEX_GREEN}, at=d * 0.58, dur=0.5, ease="power2.out")
    s.to("dot", {"x": 760}, at=d * 0.5, dur=max(0.9, d * 0.42), ease="power1.inOut")
    s.to("fix", {"opacity": 1}, at=d * 0.72, dur=0.35)
    s.loop("dot", {"scale": 1.25, "svgOrigin": "920 1190"}, cycle=0.5, at=d * 0.85, until=d)
    return s.build()


def scene_7(p, d, a, sc):
    """34-38s STRONG_CLOSING
    VO: Compliance confirms your name—true customer insight earns your trust.
    Direction: Next-episode card.
    """
    s = Scene(p, d, a)
    s.add(f'<rect id="{s.id("card")}" x="170" y="540" width="740" height="760" rx="44" fill="rgba(15,23,42,0.9)" stroke="{HEX_BLUE}" stroke-width="8" {s.glow}/>')
    s.text("up", 540, 650, "UP NEXT", 34, YEL, 900)
    s.icon("shield", "ico", 540, 840, 150, BLUE)
    s.text("nxt", 540, 1020, "HOW 2FA WORKS", 48, WHITE, 900)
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
