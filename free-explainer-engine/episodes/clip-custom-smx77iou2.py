"""Bespoke animations for clip-custom-smx77iou2: How Vehicle Engine Types Differ

One function per scene, written from that scene's visual direction. Kit and rules: engine/visuals/kit.py
"""
from engine.visuals.kit import BLUE, GREEN, ORANGE, RED, WHITE, YEL, Scene, math  # noqa: F401

HEX_CYAN = "#38bdf8"
HEX_GREEN = "#34d399"
HEX_ORANGE = "#f97316"
HEX_RED = "#ef4444"
HEX_YEL = "#facc15"
HEX_SLATE = "#1e293b"


def scene_1(p, d, a, sc):
    """0-4s HOOK
    VO: You can't just shrink a Mercedes V8 into a Maruti 3-cylinder.
    Direction: A large glowing `V8` engine block on the left vs. a compact `I3` inline block on the right, with a scale bar showing `8` vs `3` cylinders.
    """
    s = Scene(p, d, a)
    # Left: Large glowing V8 engine block (two angled banks of 4 pistons)
    v8_inner = (
        f'<rect x="-150" y="-110" width="300" height="220" rx="28" fill="rgba(249,115,22,0.12)" stroke="{HEX_ORANGE}" stroke-width="6"/>'
        '<g transform="rotate(-28)"><rect x="-125" y="-95" width="95" height="170" rx="14" fill="rgba(239,68,68,0.22)" stroke="#fb923c" stroke-width="4"/></g>'
        '<g transform="rotate(28)"><rect x="30" y="-95" width="95" height="170" rx="14" fill="rgba(239,68,68,0.22)" stroke="#fb923c" stroke-width="4"/></g>'
    )
    for k in range(4):
        py = -70 + k * 38
        v8_inner += f'<circle id="{s.id(f"vpL{k}")}" cx="-82" cy="{py}" r="13" fill="{HEX_YEL}"/>'
        v8_inner += f'<circle id="{s.id(f"vpR{k}")}" cx="82" cy="{py}" r="13" fill="{HEX_YEL}"/>'
    s.group("v8blk", v8_inner, 275, 760)
    s.text("v8lbl", 275, 570, "MERCEDES V8", 42, ORANGE, 900)

    # Right: Compact I3 inline block (3 pistons in a row)
    i3_inner = (
        f'<rect x="-85" y="-115" width="170" height="230" rx="24" fill="rgba(56,189,248,0.12)" stroke="{HEX_CYAN}" stroke-width="6"/>'
    )
    for k in range(3):
        py = -64 + k * 64
        i3_inner += f'<rect id="{s.id(f"ip{k}")}" x="-36" y="{py - 18}" width="72" height="36" rx="10" fill="{HEX_GREEN}"/>'
    s.group("i3blk", i3_inner, 805, 760)
    s.text("i3lbl", 805, 570, "MARUTI I3", 42, BLUE, 900)

    # Center "VS / NO SHRINK" X mark
    s.add(
        f'<g id="{s.id("nox")}">'
        f'<circle cx="540" cy="760" r="52" fill="rgba(239,68,68,0.18)" stroke="{HEX_RED}" stroke-width="6"/>'
        f'<path d="M518 738 L562 782 M562 738 L518 782" stroke="{HEX_RED}" stroke-width="9" stroke-linecap="round"/>'
        '</g>'
    )

    # Bottom scale bars: 8 vs 3 cylinders
    s.add('<rect x="120" y="1120" width="360" height="36" rx="18" fill="rgba(255,255,255,0.1)"/>'
          f'<rect id="{s.id("bar8")}" x="120" y="1120" width="360" height="36" rx="18" fill="{HEX_ORANGE}"/>')
    s.add('<rect x="620" y="1120" width="360" height="36" rx="18" fill="rgba(255,255,255,0.1)"/>'
          f'<rect id="{s.id("bar3")}" x="620" y="1120" width="135" height="36" rx="18" fill="{HEX_GREEN}"/>')
    s.counter("c8", 300, 1240, 8, at=0.3, dur=max(0.9, d * 0.45), suffix=" CYL", size=58, color=ORANGE)
    s.counter("c3", 800, 1240, 3, at=0.45, dur=max(0.8, d * 0.4), suffix=" CYL", size=58, color=GREEN)

    # Animations
    s.enter("v8blk", {"scale": 0.6, "svgOrigin": "275 760"}, at=0.05, dur=0.5, ease="back.out(1.6)")
    s.enter("v8lbl", {"y": -20}, at=0.1, dur=0.4)
    s.enter("i3blk", {"scale": 0.6, "svgOrigin": "805 760"}, at=0.25, dur=0.5, ease="back.out(1.6)")
    s.enter("i3lbl", {"y": -20}, at=0.3, dur=0.4)
    s.enter("nox", {"scale": 0.2, "svgOrigin": "540 760"}, at=0.55, dur=0.4, ease="back.out(2.5)")
    s.enter("bar8", {"scaleX": 0, "transformOrigin": "0% 50%"}, at=0.35, dur=0.7)
    s.enter("bar3", {"scaleX": 0, "transformOrigin": "0% 50%"}, at=0.5, dur=0.6)

    for k in range(4):
        s.loop(f"vpL{k}", {"y": -10, "fill": HEX_RED}, 0.22, at=0.4 + k * 0.06, ease="sine.inOut")
        s.loop(f"vpR{k}", {"y": 10, "fill": HEX_RED}, 0.22, at=0.45 + k * 0.06, ease="sine.inOut")
    for k in range(3):
        s.loop(f"ip{k}", {"x": 8}, 0.35, at=0.5 + k * 0.1, ease="sine.inOut")
    s.loop("nox", {"scale": 1.12, "svgOrigin": "540 760"}, 0.5, at=1.0)
    return s.build()


def scene_2(p, d, a, sc):
    """4-9s RELATABLE_CONNECTION
    VO: On city streets, your Maruti's compact 3- or 4-cylinder inline engine sips fuel.
    Direction: A city car silhouette cruising past street markers while a compact `3`-piston inline engine ticks cleanly and a fuel-efficiency gauge stays high.
    """
    s = Scene(p, d, a)
    # Top road & cruising city car
    s.add('<rect x="80" y="690" width="920" height="8" rx="4" fill="rgba(255,255,255,0.28)"/>')
    dashes = "".join(f'<rect x="{100 + i * 160}" y="725" width="80" height="10" rx="5" fill="rgba(255,255,255,0.35)"/>' for i in range(7))
    s.group("road", dashes, 0, 0)
    s.loop("road", {"x": -160}, 0.65, at=0.1, ease="none")

    car_svg = (
        f'<path d="M340 665 L370 595 L490 560 L645 560 L725 615 L750 665 Z" fill="rgba(56,189,248,0.22)" stroke="{HEX_CYAN}" stroke-width="7" stroke-linejoin="round"/>'
        '<path d="M405 600 L495 572 L620 572 L680 605 Z" fill="rgba(255,255,255,0.18)"/>'
        f'<circle id="{s.id("w1")}" cx="425" cy="672" r="36" fill="#0f172a" stroke="#e2e8f0" stroke-width="8"/>'
        f'<circle id="{s.id("w2")}" cx="665" cy="672" r="36" fill="#0f172a" stroke="#e2e8f0" stroke-width="8"/>'
    )
    s.group("car", car_svg, 0, 0)
    s.enter("car", {"x": -180}, at=0.05, dur=0.7)
    s.loop("car", {"y": -5}, 0.4, at=0.8)

    # Lower-left: 3-piston inline engine cutaway ticking cleanly
    s.add(f'<rect x="130" y="880" width="360" height="370" rx="28" fill="rgba(255,255,255,0.05)" stroke="rgba(255,255,255,0.4)" stroke-width="5"/>')
    s.text("i3t", 310, 845, "COMPACT I3", 38, BLUE, 800)
    for k in range(3):
        cx = 205 + k * 105
        s.add(f'<rect x="{cx - 34}" y="925" width="68" height="230" rx="14" fill="rgba(56,189,248,0.12)" stroke="rgba(255,255,255,0.25)" stroke-width="3"/>')
        s.add(f'<rect id="{s.id(f"pis{k}")}" x="{cx - 26}" y="1020" width="52" height="54" rx="10" fill="{HEX_CYAN}"/>')
        s.add(f'<line id="{s.id(f"rod{k}")}" x1="{cx}" y1="1074" x2="{cx}" y2="1175" stroke="#94a3b8" stroke-width="8" stroke-linecap="round"/>')
        s.loop(f"pis{k}", {"y": -68}, 0.42, at=0.2 + k * 0.14, ease="sine.inOut")
        s.loop(f"rod{k}", {"y": -34}, 0.42, at=0.2 + k * 0.14, ease="sine.inOut")

    # Lower-right: High fuel-efficiency ECO gauge
    s.text("ecot", 770, 845, "FUEL ECO", 38, GREEN, 800)
    s.add('<path d="M620 1120 A 150 150 0 1 1 920 1120" fill="none" stroke="rgba(255,255,255,0.14)" stroke-width="26" stroke-linecap="round"/>')
    s.add(f'<path id="{s.id("ecoarc")}" d="M620 1120 A 150 150 0 1 1 920 1120" fill="none" stroke="{HEX_GREEN}" stroke-width="26" stroke-linecap="round" '
          f'stroke-dasharray="600" stroke-dashoffset="600" {s.glow}/>')
    s.counter("ecopct", 770, 1110, 88, at=0.5, dur=max(1.2, d * 0.5), suffix="%", size=64, color=GREEN)
    s.draw("ecoarc", 600, at=0.4, dur=max(1.2, d * 0.5))
    s.loop("ecoarc", {"opacity": 0.72}, 0.7, at=1.8)
    return s.build()


def scene_3(p, d, a, sc):
    """9-14s CURIOSITY_BUILD_UP
    VO: So why do luxury Mercedes models pack 6 or 8 cylinders in a V?
    Direction: Two angled `V`-shaped cylinder banks open up around a spinning crankshaft, counting up from `6` to `8` pistons with a glowing question mark.
    """
    s = Scene(p, d, a)
    # Central spinning crankshaft hub
    crank = (
        f'<circle cx="540" cy="1060" r="68" fill="{HEX_SLATE}" stroke="{HEX_ORANGE}" stroke-width="10"/>'
        '<circle cx="540" cy="1060" r="22" fill="#e2e8f0"/>'
        f'<line x1="540" y1="1000" x2="540" y2="1120" stroke="{HEX_YEL}" stroke-width="8" stroke-linecap="round"/>'
        f'<line x1="480" y1="1060" x2="600" y2="1060" stroke="{HEX_YEL}" stroke-width="8" stroke-linecap="round"/>'
    )
    s.group("crank", crank, 0, 0)
    s.loop("crank", {"rotation": 360, "svgOrigin": "540 1060"}, 1.4, at=0.1, ease="none")

    # Left & Right V-banks that open outward from 0 deg to -36 / +36 deg
    left_bank = '<rect x="480" y="650" width="120" height="330" rx="22" fill="rgba(249,115,22,0.16)" stroke="#fb923c" stroke-width="6"/>'
    right_bank = '<rect x="480" y="650" width="120" height="330" rx="22" fill="rgba(249,115,22,0.16)" stroke="#fb923c" stroke-width="6"/>'
    for k in range(3):
        py = 900 - k * 66
        left_bank += f'<rect id="{s.id(f"lb{k}")}" x="502" y="{py}" width="76" height="40" rx="10" fill="{HEX_ORANGE}"/>'
        right_bank += f'<rect id="{s.id(f"rb{k}")}" x="502" y="{py}" width="76" height="40" rx="10" fill="{HEX_ORANGE}"/>'
    # 4th piston in each bank (for V8)
    left_bank += f'<rect id="{s.id("lb3")}" x="502" y="702" width="76" height="40" rx="10" fill="{HEX_YEL}"/>'
    right_bank += f'<rect id="{s.id("rb3")}" x="502" y="702" width="76" height="40" rx="10" fill="{HEX_YEL}"/>'

    s.group("lbank", left_bank, 0, 0)
    s.group("rbank", right_bank, 0, 0)

    s.set("lb3", {"opacity": 0, "y": -40}, 0)
    s.set("rb3", {"opacity": 0, "y": -40}, 0)
    s.from_to("lbank", {"rotation": -5, "svgOrigin": "540 1060"}, {"rotation": -36, "svgOrigin": "540 1060"}, at=0.2, dur=0.9, ease="back.out(1.4)")
    s.from_to("rbank", {"rotation": 5, "svgOrigin": "540 1060"}, {"rotation": 36, "svgOrigin": "540 1060"}, at=0.2, dur=0.9, ease="back.out(1.4)")

    # Count 6 -> 8 pistons
    s.counter("cylcnt", 540, 520, 8, at=0.5, dur=max(1.4, d * 0.5), start=6, suffix=" CYLINDERS", size=62, color=YEL)
    s.to("lb3", {"opacity": 1, "y": 0}, at=max(1.3, d * 0.42), dur=0.45, ease="back.out(2)")
    s.to("rb3", {"opacity": 1, "y": 0}, at=max(1.3, d * 0.42), dur=0.45, ease="back.out(2)")

    # Glowing question mark at bottom
    s.text("qmark", 540, 1340, "?", 150, YEL, 900)
    s.enter("qmark", {"scale": 0.2, "svgOrigin": "540 1300"}, at=max(1.8, d * 0.55), dur=0.5, ease="back.out(2.5)")
    s.loop("qmark", {"scale": 1.12, "svgOrigin": "540 1300"}, 0.6, at=max(2.4, d * 0.68))
    return s.build()


def scene_4(p, d, a, sc):
    """14-23s CORE_EXPLANATION
    VO: Inline engines line up 3 or 4 pistons in one row, keeping weight and friction low. V6 and V8 engines split pistons into two angled banks.
    Direction: Top-down split comparison: `I4` pistons arranged in a single straight line vs. `V6` and `V8` pistons arranged in two angled `V` banks.
    """
    s = Scene(p, d, a)
    s.add('<line x1="540" y1="450" x2="540" y2="1400" stroke="rgba(255,255,255,0.18)" stroke-width="4" stroke-dasharray="14 12"/>')

    # Left: Top-down I4 inline engine (1 straight row of 4 pistons)
    s.text("ilbl", 270, 520, "INLINE I4", 48, BLUE, 900)
    s.add(f'<rect id="{s.id("iblock")}" x="175" y="575" width="190" height="540" rx="30" fill="rgba(56,189,248,0.1)" stroke="{HEX_CYAN}" stroke-width="6"/>')
    s.enter("iblock", {"scaleY": 0, "transformOrigin": "50% 0%"}, at=0.15, dur=0.7)
    for k in range(4):
        cy = 655 + k * 126
        s.add(f'<circle id="{s.id(f"ipis{k}")}" cx="270" cy="{cy}" r="42" fill="rgba(52,211,153,0.28)" stroke="{HEX_GREEN}" stroke-width="7"/>')
        s.enter(f"ipis{k}", {"scale": 0.2, "svgOrigin": f"270 {cy}"}, at=0.35 + k * 0.18, dur=0.35, ease="back.out(2)")
        s.loop(f"ipis{k}", {"scale": 1.14, "svgOrigin": f"270 {cy}"}, 0.45, at=1.2 + k * 0.12)

    s.add(f'<rect id="{s.id("lowf")}" x="130" y="1180" width="280" height="72" rx="36" fill="rgba(52,211,153,0.18)" stroke="{HEX_GREEN}" stroke-width="4"/>')
    s.text("lowft", 270, 1230, "LOW FRICTION", 34, GREEN, 800)
    s.enter("lowf", {"y": 30}, at=max(1.5, d * 0.3), dur=0.45)
    s.enter("lowft", {"y": 30}, at=max(1.5, d * 0.3), dur=0.45)

    # Right: Top-down V6 -> V8 (two angled banks)
    s.text("vlbl", 810, 520, "V6 / V8", 48, ORANGE, 900)
    s.add(f'<rect id="{s.id("vblockL")}" x="645" y="575" width="130" height="540" rx="26" fill="rgba(249,115,22,0.12)" stroke="{HEX_ORANGE}" stroke-width="5"/>')
    s.add(f'<rect id="{s.id("vblockR")}" x="845" y="575" width="130" height="540" rx="26" fill="rgba(249,115,22,0.12)" stroke="{HEX_ORANGE}" stroke-width="5"/>')
    s.add('<line x1="810" y1="590" x2="810" y2="1100" stroke="rgba(255,255,255,0.35)" stroke-width="8" stroke-dasharray="10 10"/>')
    s.enter("vblockL", {"x": 40}, at=max(2.2, d * 0.42), dur=0.6)
    s.enter("vblockR", {"x": -40}, at=max(2.2, d * 0.42), dur=0.6)

    for k in range(4):
        cy = 655 + k * 126
        delay = (max(2.8, d * 0.48) + k * 0.14) if k < 3 else max(4.8, d * 0.68)
        col = HEX_ORANGE if k < 3 else HEX_YEL
        s.add(f'<circle id="{s.id(f"vlp{k}")}" cx="710" cy="{cy}" r="36" fill="rgba(249,115,22,0.28)" stroke="{col}" stroke-width="6"/>')
        s.add(f'<circle id="{s.id(f"vrp{k}")}" cx="910" cy="{cy}" r="36" fill="rgba(249,115,22,0.28)" stroke="{col}" stroke-width="6"/>')
        s.enter(f"vlp{k}", {"scale": 0.2, "svgOrigin": f"710 {cy}"}, at=delay, dur=0.35, ease="back.out(2)")
        s.enter(f"vrp{k}", {"scale": 0.2, "svgOrigin": f"910 {cy}"}, at=delay + 0.08, dur=0.35, ease="back.out(2)")
        s.loop(f"vlp{k}", {"scale": 1.12, "svgOrigin": f"710 {cy}"}, 0.35, at=delay + 0.5)
        s.loop(f"vrp{k}", {"scale": 1.12, "svgOrigin": f"910 {cy}"}, 0.35, at=delay + 0.55)

    s.add(f'<rect id="{s.id("twob")}" x="670" y="1180" width="280" height="72" rx="36" fill="rgba(249,115,22,0.18)" stroke="{HEX_ORANGE}" stroke-width="4"/>')
    s.text("twobt", 810, 1230, "TWO BANKS", 34, ORANGE, 800)
    s.enter("twob", {"y": 30}, at=max(3.6, d * 0.58), dur=0.45)
    s.enter("twobt", {"y": 30}, at=max(3.6, d * 0.58), dur=0.45)
    return s.build()


def scene_5(p, d, a, sc):
    """23-29s THE_BIG_REVEAL
    VO: Here's the secret: more cylinders fire more often per turn, turning raw pulses into smooth power.
    Direction: Two spinning crankshafts side by side: `3` sparse firing sparks with a bumpy wave vs. `8` rapid overlapping sparks producing a smooth flat power wave.
    """
    s = Scene(p, d, a)
    # Left: 3-cylinder crankshaft + bumpy wave
    s.text("t3", 280, 520, "3 CYL", 46, RED, 900)
    cr3 = f'<circle cx="280" cy="710" r="115" fill="rgba(239,68,68,0.08)" stroke="rgba(255,255,255,0.45)" stroke-width="7"/>'
    for i in range(3):
        ang = math.radians(i * 120 - 90)
        sx, sy = 280 + 115 * math.cos(ang), 710 + 115 * math.sin(ang)
        cr3 += f'<circle cx="{sx:.1f}" cy="{sy:.1f}" r="16" fill="{HEX_RED}"/>'
    s.group("cr3", cr3, 0, 0)
    s.loop("cr3", {"rotation": 360, "svgOrigin": "280 710"}, 1.5, at=0.1, ease="none")

    # Bumpy wave path (3 peaks)
    s.add(f'<path id="{s.id("w3")}" d="M90 1100 Q155 960 215 1100 T340 1100 T465 1100" fill="none" stroke="{HEX_RED}" stroke-width="11" '
          'stroke-linecap="round" stroke-dasharray="700" stroke-dashoffset="700"/>')
    s.draw("w3", 700, at=0.4, dur=1.2)
    s.loop("w3", {"y": 14}, 0.45, at=1.6)
    s.text("bumpy", 280, 1260, "BUMPY PULSES", 34, RED, 800)

    # Right: 8-cylinder crankshaft + smooth power wave
    s.text("t8", 800, 520, "8 CYL", 46, GREEN, 900)
    cr8 = f'<circle cx="800" cy="710" r="115" fill="rgba(52,211,153,0.1)" stroke="rgba(255,255,255,0.6)" stroke-width="7"/>'
    for i in range(8):
        ang = math.radians(i * 45 - 90)
        sx, sy = 800 + 115 * math.cos(ang), 710 + 115 * math.sin(ang)
        cr8 += f'<circle cx="{sx:.1f}" cy="{sy:.1f}" r="12" fill="{HEX_YEL}"/>'
    s.group("cr8", cr8, 0, 0)
    s.loop("cr8", {"rotation": 360, "svgOrigin": "800 710"}, 1.0, at=0.1, ease="none")

    # Smooth high-frequency overlapping wave flattening into steady power
    s.add(f'<path id="{s.id("w8")}" d="M615 1030 C665 1015 715 1045 765 1030 C815 1015 865 1045 915 1030 L985 1030" fill="none" stroke="{HEX_GREEN}" stroke-width="12" '
          f'stroke-linecap="round" stroke-dasharray="500" stroke-dashoffset="500" {s.glow}/>')
    s.draw("w8", 500, at=max(0.9, d * 0.35), dur=1.1)
    s.loop("w8", {"opacity": 0.7}, 0.5, at=max(2.0, d * 0.55))
    s.text("smooth", 800, 1260, "SMOOTH POWER", 34, GREEN, 800)
    return s.build()


def scene_6(p, d, a, sc):
    """29-34s REAL_WORLD_APPLICATION
    VO: Maruti tunes inline engines for daily mileage; Mercedes scales up for effortless highway power.
    Direction: Split road view: a compact car gliding past a fuel pump (`20+ km/l` style efficiency bar) vs. a performance sedan surging along a highway speedometer climbing to `200 km/h`.
    """
    s = Scene(p, d, a)
    s.add('<line x1="540" y1="450" x2="540" y2="1400" stroke="rgba(255,255,255,0.18)" stroke-width="4" stroke-dasharray="14 12"/>')

    # Left: Maruti daily mileage
    s.text("mlbl", 270, 520, "MARUTI MILEAGE", 38, GREEN, 900)
    s.icon("car", "mcar", 270, 720, 150, GREEN)
    s.enter("mcar", {"x": -100}, at=0.1, dur=0.6)
    s.loop("mcar", {"x": 18}, 0.7, at=0.8)
    s.add('<rect x="130" y="960" width="280" height="44" rx="22" fill="rgba(255,255,255,0.1)"/>'
          f'<rect id="{s.id("mbar")}" x="130" y="960" width="250" height="44" rx="22" fill="{HEX_GREEN}"/>')
    s.enter("mbar", {"scaleX": 0, "transformOrigin": "0% 50%"}, at=0.35, dur=0.9)
    s.counter("kml", 270, 1180, 22, at=0.4, dur=max(1.2, d * 0.55), suffix=" km/l", size=60, color=GREEN)

    # Right: Mercedes highway power
    s.text("hlbl", 810, 520, "MERCEDES POWER", 38, ORANGE, 900)
    s.icon("car", "hcar", 810, 720, 150, ORANGE)
    s.enter("hcar", {"x": -120}, at=0.3, dur=0.55)
    s.loop("hcar", {"x": 28}, 0.4, at=0.9)
    s.add('<path d="M680 1050 A 130 130 0 1 1 940 1050" fill="none" stroke="rgba(255,255,255,0.14)" stroke-width="22" stroke-linecap="round"/>')
    s.add(f'<path id="{s.id("sarc")}" d="M680 1050 A 130 130 0 1 1 940 1050" fill="none" stroke="{HEX_ORANGE}" stroke-width="22" stroke-linecap="round" '
          f'stroke-dasharray="520" stroke-dashoffset="520" {s.glow}/>')
    s.draw("sarc", 520, at=0.55, dur=max(1.2, d * 0.55))
    s.counter("kmh", 810, 1180, 200, at=0.55, dur=max(1.2, d * 0.55), start=60, suffix=" km/h", size=58, color=ORANGE)
    return s.build()


def scene_7(p, d, a, sc):
    """34-38s STRONG_CLOSING
    VO: Same fuel, different geometry—cylinders decide if an engine sips or surges.
    Direction: A single fuel drop splits into an `I3` efficiency icon and a `V8` surge icon, transitioning into a next-episode card.
    """
    s = Scene(p, d, a)
    # Single golden fuel drop at top center
    drop = f'<path d="M540 480 C540 480 610 580 610 625 A 70 70 0 1 1 470 625 C470 580 540 480 540 480 Z" fill="{HEX_YEL}" {s.glow}/>'
    s.group("drop", drop, 0, 0)
    s.enter("drop", {"scale": 0.2, "svgOrigin": "540 590"}, at=0.05, dur=0.45, ease="back.out(2)")

    # Two split paths
    s.add(f'<path id="{s.id("pL")}" d="M510 690 C440 780 310 800 290 910" fill="none" stroke="{HEX_GREEN}" stroke-width="10" stroke-linecap="round" stroke-dasharray="340" stroke-dashoffset="340"/>')
    s.add(f'<path id="{s.id("pR")}" d="M570 690 C640 780 770 800 790 910" fill="none" stroke="{HEX_ORANGE}" stroke-width="10" stroke-linecap="round" stroke-dasharray="340" stroke-dashoffset="340"/>')
    s.draw("pL", 340, at=0.35, dur=0.65)
    s.draw("pR", 340, at=0.35, dur=0.65)

    # Left I3 SIP badge
    s.add(f'<circle id="{s.id("cL")}" cx="290" cy="1020" r="120" fill="rgba(52,211,153,0.16)" stroke="{HEX_GREEN}" stroke-width="7"/>')
    s.text("tL", 290, 1034, "I3 SIP", 40, GREEN, 900)
    s.enter("cL", {"scale": 0.3, "svgOrigin": "290 1020"}, at=0.85, dur=0.45, ease="back.out(2)")
    s.enter("tL", {"opacity": 0}, at=0.95, dur=0.35)
    s.loop("cL", {"scale": 1.08, "svgOrigin": "290 1020"}, 0.7, at=1.4)

    # Right V8 SURGE badge
    s.add(f'<circle id="{s.id("cR")}" cx="790" cy="1020" r="120" fill="rgba(249,115,22,0.16)" stroke="{HEX_ORANGE}" stroke-width="7"/>')
    s.text("tR", 790, 1034, "V8 SURGE", 36, ORANGE, 900)
    s.enter("cR", {"scale": 0.3, "svgOrigin": "790 1020"}, at=0.85, dur=0.45, ease="back.out(2)")
    s.enter("tR", {"opacity": 0}, at=0.95, dur=0.35)
    s.loop("cR", {"scale": 1.08, "svgOrigin": "790 1020"}, 0.7, at=1.4)

    # Bottom takeaway / next-episode accent
    s.add(f'<rect id="{s.id("card")}" x="200" y="1240" width="680" height="90" rx="45" fill="rgba(255,255,255,0.08)" stroke="rgba(255,255,255,0.35)" stroke-width="4"/>')
    s.text("next", 540, 1300, "CYLINDER GEOMETRY", 40, WHITE, 800)
    s.enter("card", {"y": 40}, at=max(1.2, d * 0.45), dur=0.5)
    s.enter("next", {"y": 40}, at=max(1.25, d * 0.47), dur=0.5)
    return s.build()
