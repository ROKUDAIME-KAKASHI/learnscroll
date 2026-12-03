"""Bespoke animations for clip-math-13: Why Any Map Needs Only 4 Colors"""
from engine.visuals.kit import BLUE, GREEN, ORANGE, RED, WHITE, YEL, Scene, math  # noqa: F401

HEX_YEL, HEX_BLUE, HEX_RED, HEX_GREEN = "#fbbf24", "#38bdf8", "#ef4444", "#34d399"


def scene_1(p, d, a, sc):
    s = Scene(p, d, a)
    rects = [
        ("r1", 240, 600, 300, 220, HEX_BLUE),
        ("r2", 540, 600, 300, 220, HEX_YEL),
        ("r3", 240, 820, 200, 240, HEX_RED),
        ("r4", 440, 820, 400, 240, HEX_GREEN),
    ]
    for k, x, y, w, h, col in rects:
        s.add(f'<rect id="{s.id(k)}" x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="{col}" opacity="0.82" stroke="#0f172a" stroke-width="8"/>')
        s.enter(k, {"scale": 0.2, "svgOrigin": f"{x + w // 2} {y + h // 2}"}, at=0.15, dur=0.45, ease="back.out(2)")
    s.counter("c4", 540, 1220, 4, at=0.3, dur=1.0, suffix=" COLORS MAX", size=60, color=YEL, start=1)
    s.loop("r2", {"opacity": 0.6}, 0.7, at=1.2)
    return s.build()


def scene_2(p, d, a, sc):
    s = Scene(p, d, a)
    s.add(f'<circle id="{s.id("c1")}" cx="440" cy="800" r="90" fill="#38bdf8" opacity="0.75"/>')
    s.add(f'<circle id="{s.id("c2")}" cx="640" cy="800" r="90" fill="#fbbf24" opacity="0.75"/>')
    s.add('<circle cx="440" cy="980" r="90" fill="#34d399" opacity="0.75"/>')
    s.add(f'<circle id="{s.id("c5")}" cx="640" cy="980" r="90" fill="{HEX_RED}" opacity="0.85"/>')
    s.text("out", 540, 1200, "BORDER CLASH", 48, RED, 900)
    s.enter("c1", {"scale": 0.4, "svgOrigin": "440 800"}, at=0.05, dur=0.35)
    s.enter("c2", {"scale": 0.4, "svgOrigin": "640 800"}, at=0.15, dur=0.35)
    s.loop("c5", {"scale": 1.15, "svgOrigin": "640 980"}, 0.55, at=0.3)
    return s.build()


def scene_3(p, d, a, sc):
    s = Scene(p, d, a)
    s.add(f'<g id="{s.id("orb")}">'
          f'<circle cx="540" cy="640" r="38" fill="{HEX_RED}"/>'
          f'<circle cx="760" cy="860" r="38" fill="{HEX_BLUE}"/>'
          f'<circle cx="540" cy="1080" r="38" fill="{HEX_GREEN}"/>'
          f'<circle cx="320" cy="860" r="38" fill="{HEX_YEL}"/>'
          '</g>')
    s.text("qm", 540, 895, "?", 110, WHITE, 900)
    s.enter("orb", {"scale": 0.4, "svgOrigin": "540 860"}, at=0.05, dur=0.35)
    s.to("orb", {"rotation": 180, "svgOrigin": "540 860"}, at=0.1, dur=d - 0.2, ease="none")
    s.loop("qm", {"scale": 1.1, "svgOrigin": "540 895"}, 0.6, at=0.3)
    return s.build()


def scene_4(p, d, a, sc):
    s = Scene(p, d, a)
    pts = [(540, 620), (340, 960), (740, 960), (540, 840)]
    for i in range(4):
        for j in range(i + 1, 4):
            s.add(f'<line x1="{pts[i][0]}" y1="{pts[i][1]}" x2="{pts[j][0]}" y2="{pts[j][1]}" stroke="#38bdf8" stroke-width="6"/>')
    for x, y in pts:
        s.add(f'<circle cx="{x}" cy="{y}" r="26" fill="{HEX_YEL}"/>')
    s.add(f'<circle id="{s.id("n5")}" cx="540" cy="1160" r="28" fill="{HEX_RED}"/>')
    s.text("no5", 540, 1280, "5TH CANNOT FIT", 48, RED, 900)
    s.enter("n5", {"scale": 0.2, "svgOrigin": "540 1160"}, at=0.1, dur=0.35)
    s.enter("no5", {"y": 20}, at=0.25, dur=0.35)
    s.loop("n5", {"scale": 1.25, "svgOrigin": "540 1160"}, 0.5, at=0.4)
    return s.build()


def scene_5(p, d, a, sc):
    s = Scene(p, d, a)
    s.icon("lock", "lk", 540, 820, 200, GREEN)
    s.text("pl", 540, 1120, "FLAT PLANE LIMIT", 52, GREEN, 900)
    s.enter("lk", {"scale": 0.3, "svgOrigin": "540 820"}, at=0.2, dur=0.45, ease="back.out(3)")
    s.enter("pl", {"y": 20}, at=0.4, dur=0.35)
    s.loop("lk", {"scale": 1.08, "svgOrigin": "540 820"}, 0.7, at=0.8)
    return s.build()


def scene_6(p, d, a, sc):
    s = Scene(p, d, a)
    s.text("yr", 540, 640, "1976 PROOF", 52, BLUE, 900)
    s.counter("cs", 540, 860, 1482, at=0.2, dur=d * 0.65, suffix=" CASES", size=72, color=GREEN)
    s.icon("check", "ok", 540, 1120, 130, GREEN)
    s.enter("ok", {"scale": 0.2, "svgOrigin": "540 1120"}, at=1.2, dur=0.4, ease="back.out(3)")
    s.loop("ok", {"scale": 1.1, "svgOrigin": "540 1120"}, 0.6, at=1.7)
    return s.build()
