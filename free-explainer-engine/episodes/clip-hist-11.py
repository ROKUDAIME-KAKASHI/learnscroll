"""Bespoke animations for clip-hist-11: Why Castles Had Clockwise Spiral Stairs"""
from engine.visuals.kit import BLUE, GREEN, ORANGE, RED, WHITE, YEL, Scene, math  # noqa: F401

HEX_YEL, HEX_RED, HEX_GREEN, HEX_BLUE = "#fbbf24", "#ef4444", "#34d399", "#38bdf8"


def scene_1(p, d, a, sc):
    """0-4s HOOK: Top-down spiral staircase traces clockwise golden arc, stopping a red sword."""
    s = Scene(p, d, a)
    cx, cy = 540, 880
    s.add(f'<circle cx="{cx}" cy="{cy}" r="280" fill="rgba(255,255,255,0.06)" stroke="rgba(255,255,255,0.4)" stroke-width="8"/>')
    s.add(f'<circle cx="{cx}" cy="{cy}" r="70" fill="rgba(255,255,255,0.28)" stroke="#fff" stroke-width="6"/>')
    # Clockwise arc
    s.add(f'<path id="{s.id("cw")}" d="M540 660 A220 220 0 1 1 340 970" fill="none" stroke="{HEX_YEL}" stroke-width="18" '
          'stroke-linecap="round" stroke-dasharray="1050" stroke-dashoffset="1050"/>')
    s.text("stop", 540, 1280, "BUILT FOR DEFENSE", 48, YEL, 900)

    s.draw("cw", 1050, at=0.15, dur=d * 0.6)
    s.enter("stop", {"y": 30}, at=0.6, dur=0.4)
    s.loop("cw", {"opacity": 0.55}, 0.6, at=d * 0.75)
    return s.build()


def scene_2(p, d, a, sc):
    """4-9s RELATABLE: Person climbs curved steps with right shoulder hugging inner pillar."""
    s = Scene(p, d, a)
    s.add('<rect x="460" y="520" width="160" height="820" rx="20" fill="rgba(255,255,255,0.22)" stroke="#fff" stroke-width="6"/>')
    s.text("pil", 540, 480, "INNER PILLAR", 38, WHITE, 800)
    s.icon("person", "clm", 690, 960, 160, YEL)
    s.arrow("up", 790, 1120, 790, 760, GREEN, 10)
    s.text("sh", 280, 920, "RIGHT SHOULDER", 36, RED, 900)

    s.enter("pil", {"opacity": 0}, at=0.1, dur=0.3)
    s.enter("clm", {"y": 140}, at=0.2, dur=1.0, ease="power2.out")
    s.enter("up", {"scaleY": 0, "transformOrigin": "50% 100%"}, at=0.4, dur=0.7)
    s.enter("sh", {"x": -30}, at=0.8, dur=0.4)
    s.loop("clm", {"y": -20}, 0.8, at=1.3)
    return s.build()


def scene_3(p, d, a, sc):
    """9-14s CURIOSITY: Two opposing spiral arrows rotate around a castle tower."""
    s = Scene(p, d, a)
    cx, cy = 540, 880
    s.add(f'<circle id="{s.id("cw")}" cx="{cx}" cy="{cy}" r="240" fill="none" stroke="{HEX_YEL}" stroke-width="12" stroke-dasharray="140 60"/>')
    s.add(f'<circle id="{s.id("ccw")}" cx="{cx}" cy="{cy}" r="160" fill="none" stroke="{HEX_BLUE}" stroke-width="10" stroke-dasharray="100 50"/>')
    s.text("qm", 540, 910, "?", 130, WHITE, 900)

    s.to("cw", {"rotation": 360, "svgOrigin": f"{cx} {cy}"}, at=0.1, dur=d - 0.2, ease="none")
    s.to("ccw", {"rotation": -360, "svgOrigin": f"{cx} {cy}"}, at=0.1, dur=d - 0.2, ease="none")
    s.loop("qm", {"scale": 1.15, "svgOrigin": "540 910"}, 0.7, at=0.4)
    return s.build()


def scene_4(p, d, a, sc):
    """14-23s CORE: 9 out of 10 knights light up their right sword arm."""
    s = Scene(p, d, a)
    for idx in range(10):
        row, col = divmod(idx, 5)
        x = 220 + col * 160
        y = 700 + row * 240
        col_rgb = YEL if idx < 9 else BLUE
        s.icon("person", f"k{idx}", x, y, 120, col_rgb)
        if idx == 9:
            s.set(f"k{idx}", {"opacity": 0.35}, 0)
        s.enter(f"k{idx}", {"scale": 0.2, "svgOrigin": f"{x} {y}"}, at=0.15 + idx * 0.22, dur=0.35, ease="back.out(2)")
    s.counter("nine", 540, 1220, 9, at=0.3, dur=2.2, suffix=" / 10 RIGHT-HANDED", size=52, color=YEL)
    s.loop("k0", {"scale": 1.12, "svgOrigin": "220 700"}, 0.6, at=2.6)
    return s.build()


def scene_5(p, d, a, sc):
    """23-29s REVEAL: Climber's right-arm sword arc hits the stone pillar and bounces off."""
    s = Scene(p, d, a)
    # Stone pillar on right of attacker
    s.add('<rect x="580" y="540" width="220" height="720" rx="24" fill="rgba(255,255,255,0.2)" stroke="#fff" stroke-width="6"/>')
    s.icon("person", "atk", 400, 920, 180, WHITE)
    s.add(f'<line id="{s.id("sw")}" x1="440" y1="880" x2="610" y2="790" stroke="{HEX_RED}" stroke-width="14" stroke-linecap="round"/>')
    s.add(f'<circle id="{s.id("sp")}" cx="585" cy="805" r="36" fill="none" stroke="{HEX_YEL}" stroke-width="8" opacity="0"/>')
    s.text("blk", 540, 1340, "SWORD BLOCKED", 52, RED, 900)
    s.set("blk", {"opacity": 0}, 0)

    t_hit = d * 0.35
    s.to("sw", {"rotation": 35, "svgOrigin": "440 880"}, at=0.2, dur=t_hit, ease="power2.in")
    s.from_to("sp", {"scale": 0.2, "opacity": 1, "svgOrigin": "585 805"}, {"scale": 2.0, "opacity": 0, "svgOrigin": "585 805"},
              at=t_hit + 0.15, dur=0.4)
    s.to("sw", {"rotation": -15, "svgOrigin": "440 880"}, at=t_hit + 0.2, dur=0.3, ease="back.out(2)")
    s.set("blk", {"opacity": 1}, t_hit + 0.2)
    s.loop("blk", {"scale": 1.06, "svgOrigin": "540 1340"}, 0.45, at=t_hit + 0.5)
    return s.build()


def scene_6(p, d, a, sc):
    """29-34s APPLICATION: Defender above swings a wide green arc along open outer wall."""
    s = Scene(p, d, a)
    s.add('<path d="M180 540 Q540 440 900 540" fill="none" stroke="rgba(255,255,255,0.35)" stroke-width="12"/>')
    s.icon("person", "def", 540, 740, 180, GREEN)
    s.add(f'<path id="{s.id("arc")}" d="M300 940 A260 260 0 0 0 780 940" fill="none" stroke="{HEX_GREEN}" stroke-width="16" '
          'stroke-linecap="round" stroke-dasharray="620" stroke-dashoffset="620"/>')
    s.text("adv", 540, 1220, "FULL SWING ROOM", 52, GREEN, 900)

    s.enter("def", {"scale": 0.4, "svgOrigin": "540 740"}, at=0.1, dur=0.4, ease="back.out(2)")
    s.draw("arc", 620, at=0.4, dur=1.0)
    s.enter("adv", {"y": 20}, at=0.8, dur=0.4)
    s.loop("arc", {"opacity": 0.45}, 0.6, at=1.5)
    return s.build()
