"""Bespoke animations for clip-custom-smx8ya6xo: Why Use Rust Instead of Python?

One function per scene, written from that scene's visual direction. Kit and rules: engine/visuals/kit.py
"""
from engine.visuals.kit import BLUE, GREEN, ORANGE, RED, WHITE, YEL, Scene, math  # noqa: F401

HEX_BLUE = "#60a5fa"
HEX_ORANGE = "#f97316"
HEX_RED = "#ef4444"
HEX_GREEN = "#34d399"
HEX_YEL = "#facc15"
HEX_SLATE = "#334155"


def _gear_path(cx: float, cy: float, r_out: float, r_in: float, teeth: int = 8) -> str:
    """Deterministic SVG path for a metallic gear centered at (cx, cy)."""
    pts = []
    step = 2 * math.pi / teeth
    for i in range(teeth):
        a0 = i * step
        a1 = a0 + step * 0.18
        a2 = a0 + step * 0.32
        a3 = a0 + step * 0.68
        a4 = a0 + step * 0.82
        for ang, r in ((a0, r_in), (a1, r_in), (a2, r_out), (a3, r_out), (a4, r_in)):
            pts.append(f"{cx + r * math.cos(ang):.1f} {cy + r * math.sin(ang):.1f}")
    return "M" + " L".join(pts) + " Z"


def scene_1(p, d, a, sc):
    """0-4s HOOK
    VO: Your Python script works great, yet rewriting it in Rust makes it way faster.
    Direction: Two parallel progress bars race across the screen, with the Rust bar snapping to the finish line while the Python bar glides steadily behind.
    """
    s = Scene(p, d, a)
    track_x, track_w = 150, 760
    finish_x = track_x + track_w

    # Finish line & flag
    s.add(f'<line id="{s.id("fin")}" x1="{finish_x}" y1="580" x2="{finish_x}" y2="1220" '
          f'stroke="rgba(255,255,255,0.45)" stroke-width="6" stroke-dasharray="16 14"/>')
    s.text("finlbl", finish_x, 545, "FINISH", 34, WHITE, 800)
    s.enter("fin", {"scaleY": 0, "transformOrigin": "50% 0%"}, at=0.05, dur=0.4)
    s.enter("finlbl", {"y": -20}, at=0.1, dur=0.35)

    # Python track (top)
    py_y = 700
    s.text("pylbl", track_x + 95, py_y - 36, "PYTHON", 42, BLUE, 900)
    s.add(f'<rect x="{track_x}" y="{py_y}" width="{track_w}" height="64" rx="32" fill="rgba(255,255,255,0.10)" '
          f'stroke="rgba(96,165,250,0.45)" stroke-width="4"/>')
    s.add(f'<rect id="{s.id("pybar")}" x="{track_x + 6}" y="{py_y + 6}" width="{track_w - 12}" height="52" rx="26" '
          f'fill="{HEX_BLUE}"/>')
    s.set("pybar", {"scaleX": 0.06, "transformOrigin": "0% 50%"}, 0)
    s.enter("pylbl", {"x": -30}, at=0.1, dur=0.35)
    s.to("pybar", {"scaleX": 0.58, "transformOrigin": "0% 50%"}, at=0.25, dur=max(1.5, d - 0.35), ease="none")

    # Rust track (bottom)
    rs_y = 1020
    s.text("rslbl", track_x + 70, rs_y - 36, "RUST", 42, ORANGE, 900)
    s.add(f'<rect x="{track_x}" y="{rs_y}" width="{track_w}" height="64" rx="32" fill="rgba(255,255,255,0.10)" '
          f'stroke="rgba(249,115,22,0.55)" stroke-width="4"/>')
    s.add(f'<rect id="{s.id("rsbar")}" x="{track_x + 6}" y="{rs_y + 6}" width="{track_w - 12}" height="52" rx="26" '
          f'fill="{HEX_ORANGE}" {s.glow}/>')
    s.set("rsbar", {"scaleX": 0.06, "transformOrigin": "0% 50%"}, 0)
    s.enter("rslbl", {"x": -30}, at=0.15, dur=0.35)

    snap_at = max(0.8, d * 0.44)
    s.to("rsbar", {"scaleX": 1.0, "transformOrigin": "0% 50%"}, at=snap_at, dur=0.32, ease="power4.out")

    # Finish burst ring + DONE check on Rust track
    burst_at = snap_at + 0.30
    s.add(f'<circle id="{s.id("ring")}" cx="{finish_x}" cy="{rs_y + 32}" r="42" fill="none" '
          f'stroke="{HEX_YEL}" stroke-width="8" opacity="0"/>')
    s.from_to("ring", {"scale": 0.3, "opacity": 1, "svgOrigin": f"{finish_x} {rs_y + 32}"},
              {"scale": 2.2, "opacity": 0, "svgOrigin": f"{finish_x} {rs_y + 32}"}, at=burst_at, dur=0.55, ease="power2.out")
    s.text("done", finish_x - 85, rs_y + 125, "FAST", 44, YEL, 900)
    s.enter("done", {"scale": 0.4, "svgOrigin": f"{finish_x - 85} {rs_y + 125}"}, at=burst_at, dur=0.35, ease="back.out(2.5)")
    s.loop("done", {"scale": 1.08, "svgOrigin": f"{finish_x - 85} {rs_y + 125}"}, cycle=0.45, at=burst_at + 0.4)
    return s.build()


def scene_2(p, d, a, sc):
    """4-9s RELATABLE_CONNECTION
    VO: When your app lags or your laptop fan spins, you feel that hidden cost.
    Direction: A laptop icon heats up with pulsing orange waves and a spinning cooling fan as a loading spinner stutters.
    """
    s = Scene(p, d, a)

    # Laptop body
    s.add(f'<g id="{s.id("laptop")}">'
          f'<rect id="{s.id("scr")}" x="240" y="760" width="600" height="360" rx="28" fill="#1e293b" stroke="#e2e8f0" stroke-width="10"/>'
          f'<rect x="160" y="1132" width="760" height="42" rx="18" fill="#cbd5e1"/>'
          f'<rect x="460" y="1132" width="160" height="14" rx="7" fill="#64748b"/>'
          f'</g>')
    s.enter("laptop", {"y": 50}, at=0.1, dur=0.5)
    # Screen heats up orange-red
    s.to("scr", {"fill": "#7c2d12", "stroke": HEX_ORANGE}, at=0.8, dur=max(1.2, d * 0.5))

    # Stuttering loading spinner inside laptop screen
    cx, cy = 540, 940
    s.add(f'<circle cx="{cx}" cy="{cy}" r="74" fill="none" stroke="rgba(255,255,255,0.16)" stroke-width="14"/>')
    s.add(f'<path id="{s.id("spin")}" d="M{cx} {cy - 74} A74 74 0 1 1 {cx - 74} {cy}" fill="none" '
          f'stroke="{HEX_YEL}" stroke-width="14" stroke-linecap="round"/>')
    s.enter("spin", {"scale": 0.4, "svgOrigin": f"{cx} {cy}"}, at=0.25, dur=0.35)
    # Stutter rotation in jerky steps
    stutter_steps = [95, 130, 240, 270, 390, 425, 540]
    step_dt = max(0.35, (d - 0.8) / len(stutter_steps))
    for i, ang in enumerate(stutter_steps):
        t0 = 0.6 + i * step_dt
        if t0 < d - 0.15:
            s.to("spin", {"rotation": ang, "svgOrigin": f"{cx} {cy}"}, at=t0, dur=step_dt * 0.45, ease="power2.out")

    # Pulsing orange heat waves rising above laptop
    for k, wx in enumerate((340, 540, 740)):
        wy = 710
        s.add(f'<path id="{s.id(f"hw{k}")}" d="M{wx} {wy} Q{wx - 24} {wy - 36} {wx} {wy - 72} '
              f'T{wx} {wy - 144}" fill="none" stroke="{HEX_ORANGE}" stroke-width="10" stroke-linecap="round" opacity="0"/>')
        s.from_to(f"hw{k}", {"y": 24, "opacity": 0}, {"y": -36, "opacity": 0.9}, at=0.7 + k * 0.25, dur=0.7)
        s.loop(f"hw{k}", {"y": -62, "opacity": 0.25}, cycle=0.55, at=1.4 + k * 0.2)

    # Spinning cooling fan in upper right
    fx, fy = 820, 560
    s.add(f'<g id="{s.id("fancase")}">'
          f'<circle cx="{fx}" cy="{fy}" r="92" fill="rgba(15,23,42,0.85)" stroke="rgba(255,255,255,0.7)" stroke-width="7"/>'
          f'</g>')
    blades = "".join(
        f'<ellipse cx="{fx}" cy="{fy - 40}" rx="20" ry="38" fill="{HEX_BLUE}" transform="rotate({deg} {fx} {fy})"/>'
        for deg in (0, 90, 180, 270)
    )
    s.add(f'<g id="{s.id("fan")}">{blades}<circle cx="{fx}" cy="{fy}" r="18" fill="#fff"/></g>')
    s.enter("fancase", {"scale": 0.3, "svgOrigin": f"{fx} {fy}"}, at=0.35, dur=0.4)
    s.enter("fan", {"scale": 0.3, "svgOrigin": f"{fx} {fy}"}, at=0.35, dur=0.4)
    s.to("fan", {"rotation": 1440, "svgOrigin": f"{fx} {fy}"}, at=0.6, dur=max(1.5, d - 0.6), ease="power1.in")
    return s.build()


def scene_3(p, d, a, sc):
    """9-14s CURIOSITY_BUILD_UP
    VO: So why do engineers switch to Rust when Python already feels so simple?
    Direction: A clean Python-style code block balances on a scale against a metallic Rust gear with a glowing question mark above them.
    """
    s = Scene(p, d, a)

    # Scale base & pillar
    s.add('<polygon points="480,1320 600,1320 540,1210" fill="#94a3b8"/>'
          '<rect x="526" y="920" width="28" height="300" rx="10" fill="#cbd5e1"/>'
          '<circle cx="540" cy="920" r="24" fill="#fff"/>')

    # Pivoting balance beam + pans
    lx, rx, by = 260, 820, 920
    code_card = (
        f'<line x1="{lx}" y1="{by}" x2="{lx}" y2="{by + 110}" stroke="rgba(255,255,255,0.6)" stroke-width="6"/>'
        f'<rect x="{lx - 110}" y="{by + 110}" width="220" height="150" rx="20" fill="#1e293b" stroke="{HEX_BLUE}" stroke-width="7"/>'
        f'<rect x="{lx - 80}" y="{by + 142}" width="110" height="18" rx="9" fill="{HEX_BLUE}"/>'
        f'<rect x="{lx - 60}" y="{by + 178}" width="130" height="18" rx="9" fill="{HEX_YEL}"/>'
        f'<rect x="{lx - 60}" y="{by + 214}" width="85" height="18" rx="9" fill="rgba(255,255,255,0.7)"/>'
    )
    gear = (
        f'<line x1="{rx}" y1="{by}" x2="{rx}" y2="{by + 110}" stroke="rgba(255,255,255,0.6)" stroke-width="6"/>'
        f'<path d="{_gear_path(rx, by + 185, 86, 62, 10)}" fill="{HEX_ORANGE}" stroke="#fed7aa" stroke-width="5"/>'
        f'<circle cx="{rx}" cy="{by + 185}" r="30" fill="#0f172a" stroke="#fed7aa" stroke-width="6"/>'
    )
    s.add(f'<g id="{s.id("beam")}">'
          f'<rect x="220" y="{by - 12}" width="640" height="24" rx="12" fill="#e2e8f0"/>'
          f'{code_card}{gear}</g>')
    s.text("pyt", lx, by + 345, "SIMPLE", 36, BLUE, 800)
    s.text("rst", rx, by + 345, "FAST", 36, ORANGE, 800)
    s.enter("beam", {"scale": 0.7, "svgOrigin": f"540 {by}"}, at=0.1, dur=0.5, ease="back.out(1.6)")
    s.enter("pyt", {"y": 20}, at=0.35, dur=0.35)
    s.enter("rst", {"y": 20}, at=0.45, dur=0.35)

    # Tip left, then tip right toward Rust gear, then gentle balance loop
    s.to("beam", {"rotation": -7, "svgOrigin": f"540 {by}"}, at=0.7, dur=0.7, ease="sine.inOut")
    s.to("beam", {"rotation": 8, "svgOrigin": f"540 {by}"}, at=1.5, dur=0.9, ease="power2.inOut")
    s.loop("beam", {"rotation": 3, "svgOrigin": f"540 {by}"}, cycle=0.9, at=2.5)

    # Glowing question mark above
    s.add(f'<circle id="{s.id("qhalo")}" cx="540" cy="610" r="105" fill="rgba(250,204,21,0.14)" '
          f'stroke="{HEX_YEL}" stroke-width="5" {s.glow}/>')
    s.text("qm", 540, 650, "?", 132, YEL, 900)
    s.enter("qhalo", {"scale": 0.2, "svgOrigin": "540 610"}, at=0.4, dur=0.5, ease="back.out(2.5)")
    s.enter("qm", {"scale": 0.2, "svgOrigin": "540 610"}, at=0.45, dur=0.5, ease="back.out(2.5)")
    s.loop("qhalo", {"scale": 1.12, "opacity": 0.65, "svgOrigin": "540 610"}, cycle=0.7, at=1.0)
    s.loop("qm", {"y": -12}, cycle=0.7, at=1.0)
    return s.build()


def scene_4(p, d, a, sc):
    """14-23s CORE_EXPLANATION
    VO: Python checks types and cleans up memory while your code runs. Rust compiles straight to machine code and checks memory rules before launch.
    Direction: Split-screen pipeline: on the left, a runtime interpreter inspects each block mid-flight with a sweeping garbage-collector broom; on the right, a compile-time gate checks ownership locks once and launches native binary packets straight to the CPU.
    """
    s = Scene(p, d, a)
    # Center divider
    s.add('<line x1="540" y1="450" x2="540" y2="1380" stroke="rgba(255,255,255,0.22)" stroke-width="4" stroke-dasharray="14 12"/>')

    # LEFT: Python Runtime Interpreter + GC broom
    lx = 290
    s.text("ltitle", lx, 500, "RUNTIME", 40, BLUE, 900)
    s.add(f'<line x1="{lx}" y1="560" x2="{lx}" y2="1280" stroke="rgba(96,165,250,0.35)" stroke-width="10" stroke-linecap="round"/>')
    # Inspector ring at y=830
    s.add(f'<g id="{s.id("insp")}">'
          f'<circle cx="{lx}" cy="830" r="68" fill="rgba(15,23,42,0.85)" stroke="{HEX_YEL}" stroke-width="8"/>'
          f'<line x1="{lx + 48}" y1="878" x2="{lx + 92}" y2="922" stroke="{HEX_YEL}" stroke-width="12" stroke-linecap="round"/>'
          f'</g>')
    s.text("chk", lx, 740, "CHECK", 28, YEL, 800)

    # 3 blocks inspected mid-flight
    for i in range(3):
        bid = f"pb{i}"
        s.add(f'<rect id="{s.id(bid)}" x="{lx - 38}" y="555" width="76" height="54" rx="12" fill="{HEX_BLUE}" opacity="0"/>')
        t0 = 0.4 + i * 1.25
        s.from_to(bid, {"y": 0, "opacity": 0}, {"y": 248, "opacity": 1}, at=t0, dur=0.55, ease="power2.out")
        s.to(bid, {"fill": HEX_YEL}, at=t0 + 0.55, dur=0.2)
        s.to(bid, {"y": 540, "opacity": 0.25}, at=t0 + 0.9, dur=0.75, ease="power1.in")

    # Sweeping GC broom at y=1110
    s.add(f'<g id="{s.id("broom")}">'
          f'<line x1="{lx}" y1="1010" x2="{lx}" y2="1120" stroke="#e2e8f0" stroke-width="10" stroke-linecap="round"/>'
          f'<polygon points="{lx - 48},1120 {lx + 48},1120 {lx + 62},1168 {lx - 62},1168" fill="{HEX_YEL}"/>'
          f'</g>')
    s.text("gc", lx, 1225, "GARBAGE", 30, WHITE, 800)
    s.loop("broom", {"rotation": 26, "svgOrigin": f"{lx} 1010"}, cycle=0.55, at=0.8)
    s.loop("insp", {"scale": 1.08, "svgOrigin": f"{lx} 830"}, cycle=0.6, at=0.5)

    # RIGHT: Rust Compile-time Gate + Native Binary Packets -> CPU
    rx = 790
    s.text("rtitle", rx, 500, "COMPILE", 40, ORANGE, 900)
    s.add(f'<line x1="{rx}" y1="560" x2="{rx}" y2="1220" stroke="rgba(249,115,22,0.35)" stroke-width="10" stroke-linecap="round"/>')

    # Ownership lock gate at y=690
    s.add(f'<rect id="{s.id("gate")}" x="{rx - 105}" y="665" width="210" height="58" rx="16" fill="#1e293b" stroke="{HEX_ORANGE}" stroke-width="7"/>')
    s.text("lock", rx, 705, "LOCKED", 30, ORANGE, 900)

    # CPU chip at bottom (y=1240)
    s.add(f'<g id="{s.id("cpu")}">'
          f'<rect x="{rx - 86}" y="1175" width="172" height="125" rx="22" fill="#0f172a" stroke="{HEX_GREEN}" stroke-width="8" {s.glow}/>'
          f'</g>')
    s.text("cpul", rx, 1252, "CPU", 44, GREEN, 900)

    gate_ok = max(2.2, d * 0.45)
    s.to("gate", {"stroke": HEX_GREEN, "fill": "#064e3b"}, at=gate_ok, dur=0.35)
    s.to("lock", {"opacity": 0.4}, at=gate_ok, dur=0.3)

    # Native binary packets launch straight to CPU after gate passes
    for i in range(4):
        kid = f"pk{i}"
        s.add(f'<rect id="{s.id(kid)}" x="{rx - 32}" y="555" width="64" height="44" rx="12" fill="{HEX_ORANGE}" opacity="0" {s.glow}/>')
        pt = gate_ok + 0.35 + i * 0.65
        if pt < d - 0.3:
            s.from_to(kid, {"y": 0, "opacity": 1}, {"y": 600, "opacity": 0.1}, at=pt, dur=0.55, ease="power3.in")
    s.loop("cpu", {"scale": 1.07, "svgOrigin": f"{rx} 1237"}, cycle=0.45, at=gate_ok + 0.5)
    return s.build()


def scene_5(p, d, a, sc):
    """23-29s THE_BIG_REVEAL
    VO: Here's the twist: Rust isn't just replacing Python—it now powers Python's fastest tools.
    Direction: A Python icon opens to reveal interlocking Rust gears spinning inside its core, shooting golden speed lines outward.
    """
    s = Scene(p, d, a)
    cx, cy = 540, 920

    # Inner interlocking Rust gears (behind the splitting Python shell)
    g1x, g1y = cx - 64, cy - 34
    g2x, g2y = cx + 76, cy + 44
    s.add(f'<g id="{s.id("g1")}" opacity="0">'
          f'<path d="{_gear_path(g1x, g1y, 92, 68, 10)}" fill="{HEX_ORANGE}" stroke="#fed7aa" stroke-width="5"/>'
          f'<circle cx="{g1x}" cy="{g1y}" r="30" fill="#0f172a"/></g>')
    s.add(f'<g id="{s.id("g2")}" opacity="0">'
          f'<path d="{_gear_path(g2x, g2y, 70, 50, 8)}" fill="{HEX_YEL}" stroke="#fff" stroke-width="4"/>'
          f'<circle cx="{g2x}" cy="{g2y}" r="22" fill="#0f172a"/></g>')

    # Golden speed lines shooting outward radially
    for i in range(8):
        ang = i * (2 * math.pi / 8) + 0.25
        x1, y1 = cx + 150 * math.cos(ang), cy + 150 * math.sin(ang)
        x2, y2 = cx + 310 * math.cos(ang), cy + 310 * math.sin(ang)
        s.add(f'<line id="{s.id(f"sp{i}")}" x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" '
              f'stroke="{HEX_YEL}" stroke-width="10" stroke-linecap="round" opacity="0" {s.glow}/>')
        s.from_to(f"sp{i}", {"scale": 0.65, "opacity": 0.35, "svgOrigin": f"{cx} {cy}"},
                  {"scale": 1.15, "opacity": 1.0, "svgOrigin": f"{cx} {cy}", "repeat": max(1, int(d / 1.1)), "yoyo": True},
                  at=1.1 + (i % 4) * 0.12, dur=0.45, ease="power2.out")

    # Python shell halves that slide open
    s.add(f'<g id="{s.id("shL")}">'
          f'<path d="M{cx - 10} {cy - 165} H{cx - 95} A75 75 0 0 0 {cx - 170} {cy - 90} V{cy + 90} '
          f'A75 75 0 0 0 {cx - 95} {cy + 165} H{cx - 10} Z" fill="{HEX_BLUE}" stroke="#fff" stroke-width="8"/>'
          f'<circle cx="{cx - 95}" cy="{cy - 95}" r="16" fill="#0f172a"/></g>')
    s.add(f'<g id="{s.id("shR")}">'
          f'<path d="M{cx + 10} {cy - 165} H{cx + 95} A75 75 0 0 1 {cx + 170} {cy - 90} V{cy + 90} '
          f'A75 75 0 0 1 {cx + 95} {cy + 165} H{cx + 10} Z" fill="{HEX_YEL}" stroke="#fff" stroke-width="8"/>'
          f'<circle cx="{cx + 95}" cy="{cy + 95}" r="16" fill="#0f172a"/></g>')

    s.enter("shL", {"scale": 0.6, "svgOrigin": f"{cx} {cy}"}, at=0.1, dur=0.4)
    s.enter("shR", {"scale": 0.6, "svgOrigin": f"{cx} {cy}"}, at=0.1, dur=0.4)

    open_at = 0.65
    s.to("shL", {"x": -185}, at=open_at, dur=0.65, ease="power3.out")
    s.to("shR", {"x": 185}, at=open_at, dur=0.65, ease="power3.out")
    s.to("g1", {"opacity": 1}, at=open_at + 0.15, dur=0.35)
    s.to("g2", {"opacity": 1}, at=open_at + 0.15, dur=0.35)
    s.to("g1", {"rotation": 420, "svgOrigin": f"{g1x} {g1y}"}, at=open_at + 0.2, dur=max(1.5, d - open_at - 0.2), ease="none")
    s.to("g2", {"rotation": -525, "svgOrigin": f"{g2x} {g2y}"}, at=open_at + 0.2, dur=max(1.5, d - open_at - 0.2), ease="none")

    s.text("core", cx, cy + 280, "RUST CORE", 46, ORANGE, 900)
    s.enter("core", {"y": 24}, at=1.1, dur=0.4)
    return s.build()


def scene_6(p, d, a, sc):
    """29-34s REAL_WORLD_APPLICATION
    VO: Teams use Rust for browsers, operating systems, and engines that cannot crash.
    Direction: Three glowing icons—a web browser, an OS kernel chip, and a game engine—lock onto a reinforced shield grid without a single fault.
    """
    s = Scene(p, d, a)
    # Reinforced shield outline & grid
    shield_path = "M540 470 L910 600 V940 C910 1160 740 1310 540 1390 C340 1310 170 1160 170 940 V600 Z"
    s.add(f'<path id="{s.id("shd")}" d="{shield_path}" fill="rgba(52,211,153,0.06)" '
          f'stroke="{HEX_GREEN}" stroke-width="10" stroke-dasharray="2400" stroke-dashoffset="2400" {s.glow}/>')
    s.add('<line x1="230" y1="880" x2="850" y2="880" stroke="rgba(52,211,153,0.22)" stroke-width="4"/>'
          '<line x1="540" y1="530" x2="540" y2="1310" stroke="rgba(52,211,153,0.22)" stroke-width="4"/>')
    s.draw("shd", 2400, at=0.1, dur=0.9)

    # 1. Web Browser (top-left)
    bx, by = 345, 730
    s.add(f'<g id="{s.id("brw")}">'
          f'<rect x="{bx - 95}" y="{by - 68}" width="190" height="136" rx="18" fill="#0f172a" stroke="{HEX_BLUE}" stroke-width="7"/>'
          f'<line x1="{bx - 95}" y1="{by - 28}" x2="{bx + 95}" y2="{by - 28}" stroke="{HEX_BLUE}" stroke-width="5"/>'
          f'<circle cx="{bx}" cy="{by + 18}" r="28" fill="none" stroke="{HEX_BLUE}" stroke-width="6"/>'
          f'</g>')
    s.text("brwl", bx, by + 110, "BROWSERS", 30, WHITE, 800)

    # 2. OS Kernel Chip (top-right)
    ox, oy = 735, 730
    pins = "".join(
        f'<line x1="{ox - 40 + k * 40}" y1="{oy - 85}" x2="{ox - 40 + k * 40}" y2="{oy - 62}" stroke="{HEX_ORANGE}" stroke-width="8" stroke-linecap="round"/>'
        f'<line x1="{ox - 40 + k * 40}" y1="{oy + 62}" x2="{ox - 40 + k * 40}" y2="{oy + 85}" stroke="{HEX_ORANGE}" stroke-width="8" stroke-linecap="round"/>'
        for k in range(3)
    )
    s.add(f'<g id="{s.id("os")}">{pins}'
          f'<rect x="{ox - 72}" y="{oy - 62}" width="144" height="124" rx="18" fill="#0f172a" stroke="{HEX_ORANGE}" stroke-width="7"/>'
          f'<rect x="{ox - 34}" y="{oy - 28}" width="68" height="56" rx="10" fill="{HEX_ORANGE}"/>'
          f'</g>')
    s.text("osl", ox, oy + 110, "OS KERNELS", 30, WHITE, 800)

    # 3. Game / Compute Engine (bottom-center)
    ex, ey = 540, 1070
    s.add(f'<g id="{s.id("eng")}">'
          f'<circle cx="{ex}" cy="{ey}" r="74" fill="#0f172a" stroke="{HEX_YEL}" stroke-width="7"/>'
          f'<polygon points="{ex - 22},{ey - 34} {ex + 40},{ey} {ex - 22},{ey + 34}" fill="{HEX_YEL}"/>'
          f'</g>')
    s.text("engl", ex, ey + 114, "ENGINES", 30, WHITE, 800)

    for idx, (gid, lid, gx, gy) in enumerate((
        ("brw", "brwl", bx, by),
        ("os", "osl", ox, oy),
        ("eng", "engl", ex, ey),
    )):
        t0 = 0.45 + idx * 0.65
        s.enter(gid, {"scale": 0.2, "svgOrigin": f"{gx} {gy}"}, at=t0, dur=0.45, ease="back.out(2.2)")
        s.enter(lid, {"y": 18}, at=t0 + 0.15, dur=0.35)
        s.loop(gid, {"scale": 1.05, "svgOrigin": f"{gx} {gy}"}, cycle=0.7, at=t0 + 0.6)

    s.text("ok", 540, 1290, "ZERO FAULTS", 38, GREEN, 900)
    s.enter("ok", {"scale": 0.5, "svgOrigin": "540 1290"}, at=2.3, dur=0.4, ease="back.out(2)")
    return s.build()


def scene_7(p, d, a, sc):
    """34-38s STRONG_CLOSING
    VO: Write Python to move fast today; pick Rust when every millisecond counts.
    Direction: Next-episode card.
    """
    s = Scene(p, d, a)
    # Python + Rust side-by-side badges above a glowing Next Episode card
    s.add(f'<rect id="{s.id("pyb")}" x="190" y="540" width="310" height="140" rx="28" fill="#1e293b" stroke="{HEX_BLUE}" stroke-width="7"/>')
    s.text("pyt", 345, 625, "PYTHON", 44, BLUE, 900)

    s.add(f'<rect id="{s.id("rsb")}" x="580" y="540" width="310" height="140" rx="28" fill="#1e293b" stroke="{HEX_ORANGE}" stroke-width="7" {s.glow}/>')
    s.text("rst", 735, 625, "RUST", 44, ORANGE, 900)

    s.enter("pyb", {"x": -40}, at=0.1, dur=0.45)
    s.enter("pyt", {"x": -40}, at=0.1, dur=0.45)
    s.enter("rsb", {"x": 40}, at=0.25, dur=0.45)
    s.enter("rst", {"x": 40}, at=0.25, dur=0.45)

    # Next-episode card
    s.add(f'<rect id="{s.id("card")}" x="150" y="820" width="780" height="360" rx="34" fill="rgba(15,23,42,0.9)" '
          f'stroke="{HEX_YEL}" stroke-width="7" {s.glow}/>')
    s.text("nx", 540, 920, "NEXT EPISODE", 36, YEL, 900)
    s.text("sub", 540, 1025, "BORROW CHECKER", 54, WHITE, 900)
    s.arrow("ar", 475, 1110, 605, 1110, YEL, width=10)

    s.enter("card", {"y": 50}, at=0.4, dur=0.5, ease="power3.out")
    s.enter("nx", {"y": 20}, at=0.55, dur=0.4)
    s.enter("sub", {"scale": 0.85, "svgOrigin": "540 1025"}, at=0.7, dur=0.45, ease="back.out(1.8)")
    s.enter("ar", {"x": -20}, at=0.85, dur=0.4)
    s.loop("ar", {"x": 18}, cycle=0.55, at=1.25)
    s.loop("rsb", {"scale": 1.04, "svgOrigin": "735 610"}, cycle=0.7, at=0.9)
    return s.build()
