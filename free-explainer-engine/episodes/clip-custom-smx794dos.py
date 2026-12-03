"""Bespoke animations for clip-custom-smx794dos: How the F-22 Raptor Hides in Plain Sight

One function per scene, written from that scene's visual direction. Kit and rules: engine/visuals/kit.py
"""
from engine.visuals.kit import BLUE, GREEN, ORANGE, RED, WHITE, YEL, Scene, math  # noqa: F401

CYAN = "#38bdf8"
SLATE = "#94a3b8"
DARK_SLATE = "#334155"


def _f22_top_path(cx: float, cy: float, s: float = 1.0) -> str:
    """Top-down F-22 Raptor silhouette centered at (cx, cy)."""
    pts = [
        (0, -135), (16, -90), (26, -45), (125, 22), (125, 50),
        (45, 58), (68, 108), (68, 125), (26, 112), (20, 128),
        (10, 128), (10, 108), (-10, 108), (-10, 128), (-20, 128),
        (-26, 112), (-68, 125), (-68, 108), (-45, 58), (-125, 50),
        (-125, 22), (-26, -45), (-16, -90),
    ]
    d = " ".join(
        f"{'M' if i == 0 else 'L'}{cx + x * s:.1f} {cy + y * s:.1f}"
        for i, (x, y) in enumerate(pts)
    )
    return d + " Z"


def scene_1(p, d, a, sc):
    """0-4s HOOK
    VO: A 19-ton F-22 Raptor looks like a tiny marble on radar—yet outruns jets without afterburners.
    Direction: Radar sweep hits a `19 ton` F-22 silhouette and shrinks its blip down to a tiny `marble` dot while a Mach needle climbs past `1.5`.
    """
    s = Scene(p, d, a)
    cx, cy = 540, 740
    # Radar scope rings & crosshairs
    for r in (90, 180, 260):
        s.add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="rgba(52,211,153,0.28)" stroke-width="3"/>')
    s.add(f'<line x1="{cx - 270}" y1="{cy}" x2="{cx + 270}" y2="{cy}" stroke="rgba(52,211,153,0.2)" stroke-width="2"/>'
          f'<line x1="{cx}" y1="{cy - 270}" x2="{cx}" y2="{cy + 270}" stroke="rgba(52,211,153,0.2)" stroke-width="2"/>')

    # Rotating radar sweep wedge
    s.add(f'<g id="{s.id("sweep")}">'
          f'<path d="M{cx} {cy} L{cx} {cy - 260} A260 260 0 0 1 {cx + 165} {cy - 201} Z" '
          f'fill="rgba(52,211,153,0.25)" stroke="#34d399" stroke-width="3"/>'
          f'</g>')

    # 19-ton F-22 silhouette that shrinks into a tiny marble dot
    s.add(f'<path id="{s.id("jet")}" d="{_f22_top_path(cx, cy, 1.35)}" fill="{SLATE}" stroke="#e2e8f0" stroke-width="4"/>')
    s.text("ton", cx, cy + 215, "19 TON", 42, WHITE, 800)

    s.add(f'<circle id="{s.id("marble")}" cx="{cx}" cy="{cy}" r="11" fill="#34d399" {s.glow}/>')
    s.text("mbl", cx, cy - 35, "MARBLE", 38, GREEN, 800)
    s.set("marble", {"opacity": 0, "scale": 0.2, "svgOrigin": f"{cx} {cy}"}, 0)
    s.set("mbl", {"opacity": 0}, 0)

    s.enter("jet", {"scale": 0.6, "svgOrigin": f"{cx} {cy}"}, at=0.05, dur=0.4)
    s.enter("ton", {"y": 20}, at=0.1, dur=0.35)
    s.to("sweep", {"rotation": 360, "svgOrigin": f"{cx} {cy}"}, at=0.0, dur=max(1.8, d * 0.7), ease="none")
    s.loop("sweep", {"rotation": 720, "svgOrigin": f"{cx} {cy}"}, cycle=max(1.2, d * 0.5), at=max(1.8, d * 0.7), ease="none")

    # Shrink jet to marble when radar sweep passes
    t_hit = d * 0.35
    s.to("jet", {"scale": 0.06, "opacity": 0, "svgOrigin": f"{cx} {cy}"}, at=t_hit, dur=0.55, ease="power2.in")
    s.to("ton", {"opacity": 0}, at=t_hit, dur=0.3)
    s.to("marble", {"opacity": 1, "scale": 1, "svgOrigin": f"{cx} {cy}"}, at=t_hit + 0.35, dur=0.35, ease="back.out(2)")
    s.to("mbl", {"opacity": 1}, at=t_hit + 0.45, dur=0.35)
    s.loop("marble", {"scale": 1.35, "svgOrigin": f"{cx} {cy}"}, cycle=0.5, at=t_hit + 0.75)

    # Bottom Mach gauge climbing past 1.5
    gx, gy, gr = 540, 1340, 170
    s.add(f'<path d="M{gx - gr} {gy} A{gr} {gr} 0 0 1 {gx + gr} {gy}" fill="none" stroke="rgba(255,255,255,0.2)" stroke-width="18" stroke-linecap="round"/>')
    s.add(f'<path id="{s.id("marc")}" d="M{gx - gr} {gy} A{gr} {gr} 0 0 1 {gx + gr} {gy}" fill="none" stroke="{CYAN}" '
          f'stroke-width="18" stroke-linecap="round" stroke-dasharray="534" stroke-dashoffset="534"/>')
    s.add(f'<g id="{s.id("needle")}">'
          f'<line x1="{gx}" y1="{gy}" x2="{gx - 135}" y2="{gy}" stroke="#facc15" stroke-width="10" stroke-linecap="round"/>'
          f'<circle cx="{gx}" cy="{gy}" r="16" fill="#facc15"/>'
          f'</g>')
    s.set("needle", {"rotation": 15, "svgOrigin": f"{gx} {gy}"}, 0)
    s.to("needle", {"rotation": 145, "svgOrigin": f"{gx} {gy}"}, at=d * 0.2, dur=d * 0.65, ease="power2.out")
    s.draw("marc", 534, at=d * 0.2, dur=d * 0.65)
    s.counter("mach", gx, gy - 55, 1.5, at=d * 0.2, dur=d * 0.65, prefix="MACH ", size=52, color=YEL, decimals=1, start=0.8)
    return s.build()


def scene_2(p, d, a, sc):
    """4-9s RELATABLE_CONNECTION
    VO: If you shine a flashlight at a mirror, the beam bounces straight back to you.
    Direction: Flashlight beam strikes a flat mirror and reflects straight back to the source, then hits a tilted mirror and deflects away.
    """
    s = Scene(p, d, a)
    # Divider
    s.add('<line x1="120" y1="930" x2="960" y2="930" stroke="rgba(255,255,255,0.16)" stroke-width="4" stroke-dasharray="14 12"/>')

    # Top: Flat mirror (beam bounces straight back)
    y1 = 680
    s.add(f'<g id="{s.id("fl1")}">'
          f'<rect x="130" y="{y1 - 30}" width="110" height="60" rx="12" fill="{SLATE}"/>'
          f'<polygon points="240,{y1 - 30} 285,{y1 - 48} 285,{y1 + 48} 240,{y1 + 30}" fill="#e2e8f0"/>'
          f'</g>')
    s.add(f'<rect id="{s.id("m1")}" x="830" y="{y1 - 140}" width="24" height="280" rx="8" fill="{CYAN}" {s.glow}/>')
    s.add(f'<line id="{s.id("b1in")}" x1="290" y1="{y1 - 14}" x2="825" y2="{y1 - 14}" stroke="#facc15" stroke-width="14" stroke-linecap="round" stroke-dasharray="540" stroke-dashoffset="540"/>')
    s.add(f'<line id="{s.id("b1out")}" x1="825" y1="{y1 + 16}" x2="290" y2="{y1 + 16}" stroke="#ef4444" stroke-width="14" stroke-linecap="round" stroke-dasharray="540" stroke-dashoffset="540"/>')
    s.text("det", 210, y1 - 90, "DETECTED", 38, RED, 900)
    s.set("det", {"opacity": 0}, 0)

    s.enter("fl1", {"x": -40}, at=0.05, dur=0.4)
    s.enter("m1", {"scaleY": 0, "transformOrigin": "50% 50%"}, at=0.1, dur=0.4)
    s.draw("b1in", 540, at=0.35, dur=d * 0.2)
    s.draw("b1out", 540, at=0.35 + d * 0.2, dur=d * 0.2)
    s.to("det", {"opacity": 1}, at=0.35 + d * 0.36, dur=0.25)

    # Bottom: Tilted stealth mirror (beam deflects away)
    y2 = 1200
    s.add(f'<g id="{s.id("fl2")}">'
          f'<rect x="130" y="{y2 - 30}" width="110" height="60" rx="12" fill="{SLATE}"/>'
          f'<polygon points="240,{y2 - 30} 285,{y2 - 48} 285,{y2 + 48} 240,{y2 + 30}" fill="#e2e8f0"/>'
          f'</g>')
    s.add(f'<rect id="{s.id("m2")}" x="820" y="{y2 - 140}" width="24" height="280" rx="8" fill="{CYAN}" transform="rotate(-32 832 {y2})" {s.glow}/>')
    s.add(f'<line id="{s.id("b2in")}" x1="290" y1="{y2}" x2="820" y2="{y2}" stroke="#facc15" stroke-width="14" stroke-linecap="round" stroke-dasharray="535" stroke-dashoffset="535"/>')
    s.add(f'<line id="{s.id("b2out")}" x1="820" y1="{y2}" x2="510" y2="{y2 - 225}" stroke="#34d399" stroke-width="14" stroke-linecap="round" stroke-dasharray="390" stroke-dashoffset="390"/>')
    s.text("miss", 210, y2 - 90, "MISSED", 38, GREEN, 900)
    s.set("miss", {"opacity": 0}, 0)

    t2 = d * 0.48
    s.enter("fl2", {"x": -40}, at=t2 - 0.3, dur=0.4)
    s.enter("m2", {"opacity": 0}, at=t2 - 0.2, dur=0.4)
    s.draw("b2in", 535, at=t2, dur=d * 0.2)
    s.draw("b2out", 390, at=t2 + d * 0.2, dur=d * 0.2)
    s.to("miss", {"opacity": 1}, at=t2 + d * 0.34, dur=0.25)
    s.loop("b2out", {"opacity": 0.4}, cycle=0.45, at=t2 + d * 0.42)
    return s.build()


def scene_3(p, d, a, sc):
    """9-14s CURIOSITY_BUILD_UP
    VO: So how does a massive metal jet stay invisible while flying faster than sound?
    Direction: Top-down F-22 fuselage breaking a `Mach 1` sound cone while radar rings search and miss it.
    """
    s = Scene(p, d, a)
    # Searching radar rings from corners
    for i, (rx, ry, at) in enumerate(((160, 560, 0.1), (920, 1280, d * 0.28), (180, 1320, d * 0.5))):
        s.add(f'<circle id="{s.id(f"rr{i}")}" cx="{rx}" cy="{ry}" r="60" fill="none" stroke="rgba(239,68,68,0.55)" stroke-width="6"/>')
        s.from_to(f"rr{i}", {"scale": 0.4, "opacity": 0.9, "svgOrigin": f"{rx} {ry}"},
                  {"scale": 7.5, "opacity": 0, "svgOrigin": f"{rx} {ry}"}, at=at, dur=d * 0.45, ease="power1.out")

    # Mach 1 sound cone
    s.add(f'<path id="{s.id("cone")}" d="M220 1240 L540 620 L860 1240" fill="none" stroke="{CYAN}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="1400" stroke-dashoffset="1400" {s.glow}/>')
    s.text("m1", 540, 520, "MACH 1", 56, BLUE, 900)
    s.set("m1", {"opacity": 0}, 0)

    # Top-down F-22 flying upward through the cone
    s.add(f'<g id="{s.id("f22")}">'
          f'<path d="{_f22_top_path(540, 1140, 1.25)}" fill="{SLATE}" stroke="#f8fafc" stroke-width="5"/>'
          f'<ellipse cx="526" cy="1315" rx="10" ry="26" fill="{CYAN}" opacity="0.85"/>'
          f'<ellipse cx="554" cy="1315" rx="10" ry="26" fill="{CYAN}" opacity="0.85"/>'
          f'</g>')

    s.enter("f22", {"y": 120}, at=0.05, dur=0.45)
    s.to("f22", {"y": -320}, at=0.35, dur=d * 0.72, ease="power1.inOut")
    s.draw("cone", 1400, at=d * 0.3, dur=d * 0.4)
    s.to("m1", {"opacity": 1}, at=d * 0.38, dur=0.3)
    s.loop("cone", {"opacity": 0.45}, cycle=0.4, at=d * 0.72)
    return s.build()


def scene_4(p, d, a, sc):
    """14-23s CORE_EXPLANATION
    VO: Its sharp, angled edges bounce radar waves away instead of back. Every missile hides inside internal bays, and twin engines supercruise past Mach 1.5 without afterburners.
    Direction: Radar waves deflecting off faceted stealth edges, internal weapons bay doors snapping shut, and twin engines cruising at `Mach 1.5` with clean blue exhaust.
    """
    s = Scene(p, d, a)
    # 1. Faceted stealth edge deflecting radar waves (top)
    s.add(f'<polygon id="{s.id("edge")}" points="540,480 810,650 540,720 270,650" fill="{DARK_SLATE}" stroke="#e2e8f0" stroke-width="6"/>')
    s.add(f'<line id="{s.id("w1")}" x1="160" y1="490" x2="395" y2="570" stroke="#ef4444" stroke-width="10" stroke-linecap="round" stroke-dasharray="280" stroke-dashoffset="280"/>')
    s.add(f'<line id="{s.id("w1d")}" x1="395" y1="570" x2="220" y2="750" stroke="#34d399" stroke-width="10" stroke-linecap="round" stroke-dasharray="280" stroke-dashoffset="280"/>')
    s.add(f'<line id="{s.id("w2")}" x1="920" y1="490" x2="685" y2="570" stroke="#ef4444" stroke-width="10" stroke-linecap="round" stroke-dasharray="280" stroke-dashoffset="280"/>')
    s.add(f'<line id="{s.id("w2d")}" x1="685" y1="570" x2="860" y2="750" stroke="#34d399" stroke-width="10" stroke-linecap="round" stroke-dasharray="280" stroke-dashoffset="280"/>')
    s.enter("edge", {"scale": 0.7, "svgOrigin": "540 600"}, at=0.05, dur=0.45)
    s.draw("w1", 280, at=0.35, dur=d * 0.12)
    s.draw("w2", 280, at=0.45, dur=d * 0.12)
    s.draw("w1d", 280, at=0.35 + d * 0.12, dur=d * 0.12)
    s.draw("w2d", 280, at=0.45 + d * 0.12, dur=d * 0.12)

    # 2. Internal weapons bay doors snapping shut (middle)
    t_bay = d * 0.34
    s.add(f'<rect x="330" y="830" width="420" height="190" rx="18" fill="#0f172a" stroke="rgba(255,255,255,0.45)" stroke-width="5"/>')
    for mx in (455, 625):
        s.add(f'<g id="{s.id(f"msl{mx}")}">'
              f'<rect x="{mx - 12}" y="860" width="24" height="130" rx="10" fill="#facc15"/>'
              f'<polygon points="{mx},845 {mx - 12},865 {mx + 12},865" fill="#ef4444"/>'
              f'</g>')
    s.add(f'<rect id="{s.id("dl")}" x="335" y="835" width="205" height="180" rx="10" fill="{SLATE}" stroke="#e2e8f0" stroke-width="4"/>')
    s.add(f'<rect id="{s.id("dr")}" x="540" y="835" width="205" height="180" rx="10" fill="{SLATE}" stroke="#e2e8f0" stroke-width="4"/>')
    s.set("dl", {"scaleX": 0.12, "transformOrigin": "0% 50%"}, 0)
    s.set("dr", {"scaleX": 0.12, "transformOrigin": "100% 50%"}, 0)
    s.enter("msl455", {"opacity": 0}, at=t_bay, dur=0.3)
    s.enter("msl625", {"opacity": 0}, at=t_bay + 0.08, dur=0.3)
    s.to("dl", {"scaleX": 1, "transformOrigin": "0% 50%"}, at=t_bay + d * 0.14, dur=0.35, ease="power3.in")
    s.to("dr", {"scaleX": 1, "transformOrigin": "100% 50%"}, at=t_bay + d * 0.14, dur=0.35, ease="power3.in")

    # 3. Twin engines supercruising at Mach 1.5 (bottom)
    t_eng = d * 0.62
    for idx, ex in enumerate((455, 625)):
        s.add(f'<rect id="{s.id(f"eng{idx}")}" x="{ex - 42}" y="1120" width="84" height="110" rx="14" fill="{DARK_SLATE}" stroke="#e2e8f0" stroke-width="5"/>')
        s.add(f'<polygon id="{s.id(f"plm{idx}")}" points="{ex - 30},1230 {ex + 30},1230 {ex},1385" fill="{CYAN}" {s.glow}/>')
        s.set(f"plm{idx}", {"scaleY": 0.1, "opacity": 0, "transformOrigin": "50% 0%"}, 0)
        s.enter(f"eng{idx}", {"y": 30}, at=t_eng, dur=0.4)
        s.to(f"plm{idx}", {"scaleY": 1, "opacity": 0.95, "transformOrigin": "50% 0%"}, at=t_eng + 0.25, dur=0.45)
        s.loop(f"plm{idx}", {"scaleY": 1.18, "transformOrigin": "50% 0%"}, cycle=0.28, at=t_eng + 0.75)

    s.counter("mach4", 540, 1435, 1.5, at=t_eng + 0.2, dur=d * 0.28, prefix="MACH ", size=50, color=BLUE, decimals=1, start=1.0)
    return s.build()


def scene_5(p, d, a, sc):
    """23-29s THE_BIG_REVEAL
    VO: Here's the secret—its exhaust nozzles tilt twenty degrees up or down, steering the jet in midair.
    Direction: Side-view twin exhaust nozzles tilting `+20°` and `-20°` to pitch the jet's nose sharply upward.
    """
    s = Scene(p, d, a)
    # Pivot center of jet around (540, 920)
    s.add(f'<g id="{s.id("jet5")}">'
          # Fuselage & canopy & tailfin (facing right)
          f'<path d="M290 925 L430 895 L530 855 L645 875 L845 918 L860 932 L630 950 L310 950 Z" fill="{SLATE}" stroke="#f8fafc" stroke-width="5"/>'
          f'<path d="M535 875 Q595 845 645 878 Z" fill="{CYAN}" opacity="0.75"/>'
          f'<polygon points="340,908 295,810 355,810 415,898" fill="{DARK_SLATE}" stroke="#e2e8f0" stroke-width="4"/>'
          # Pivoting nozzle + thrust plume at rear (x=295, y=932)
          f'<g id="{s.id("noz")}">'
          f'<polygon points="295,912 225,918 225,946 295,952" fill="#475569" stroke="#facc15" stroke-width="4"/>'
          f'<polygon id="{s.id("jetplm")}" points="225,920 95,932 225,944" fill="{CYAN}" {s.glow}/>'
          f'</g>'
          f'</g>')

    s.text("angp", 210, 770, "+20 DEG", 40, YEL, 800)
    s.text("angn", 210, 1110, "-20 DEG", 40, ORANGE, 800)
    s.set("angp", {"opacity": 0}, 0).set("angn", {"opacity": 0}, 0)

    s.enter("jet5", {"x": -80}, at=0.05, dur=0.45)
    # Nozzle tilts down +20 deg, pushing nose sharply up (-22 deg)
    s.to("noz", {"rotation": 20, "svgOrigin": "295 932"}, at=d * 0.22, dur=0.45, ease="power2.out")
    s.to("angp", {"opacity": 1}, at=d * 0.25, dur=0.25)
    s.to("jet5", {"rotation": -22, "svgOrigin": "540 920"}, at=d * 0.3, dur=0.7, ease="power2.out")
    # Nozzle tilts up -20 deg, pitching nose back down
    s.to("noz", {"rotation": -20, "svgOrigin": "295 932"}, at=d * 0.58, dur=0.5, ease="power2.inOut")
    s.to("angn", {"opacity": 1}, at=d * 0.62, dur=0.25)
    s.to("jet5", {"rotation": 8, "svgOrigin": "540 920"}, at=d * 0.66, dur=0.7, ease="power2.inOut")
    s.loop("jetplm", {"scaleX": 1.25, "svgOrigin": "225 932"}, cycle=0.25, at=0.3)
    return s.build()


def scene_6(p, d, a, sc):
    """29-34s REAL_WORLD_APPLICATION
    VO: Thrust vectoring lets pilots pull impossible turns while spotting enemies miles before being seen.
    Direction: F-22 executing a tight looping turn while its forward radar cone locks onto a distant target dot first.
    """
    s = Scene(p, d, a)
    # Tight looping turn path
    s.add(f'<path id="{s.id("trk")}" d="M230 1320 C160 1120 350 960 440 1090 C500 1180 350 1230 330 1110 C315 1010 420 930 510 850" '
          f'fill="none" stroke="rgba(56,189,248,0.45)" stroke-width="8" stroke-dasharray="860" stroke-dashoffset="860"/>')
    s.draw("trk", 860, at=0.1, dur=d * 0.52)

    # Distant enemy target dot
    tx, ty = 835, 575
    s.add(f'<circle id="{s.id("tgt")}" cx="{tx}" cy="{ty}" r="18" fill="#ef4444" {s.glow}/>')
    s.add(f'<circle id="{s.id("lock")}" cx="{tx}" cy="{ty}" r="48" fill="none" stroke="#facc15" stroke-width="6" stroke-dasharray="22 14"/>')
    s.text("lk", tx, ty - 80, "FIRST LOCK", 38, YEL, 900)
    s.set("lock", {"opacity": 0, "scale": 1.8, "svgOrigin": f"{tx} {ty}"}, 0)
    s.set("lk", {"opacity": 0}, 0)

    # Forward radar cone from F-22 at (510, 850) pointing toward (835, 575)
    s.add(f'<polygon id="{s.id("cone6")}" points="510,850 790,480 910,645" fill="rgba(56,189,248,0.22)" stroke="{CYAN}" stroke-width="4"/>')
    s.set("cone6", {"opacity": 0, "scale": 0.2, "svgOrigin": "510 850"}, 0)

    # F-22 executing the turn
    s.add(f'<path id="{s.id("f22_6")}" d="{_f22_top_path(0, 0, 0.72)}" fill="{SLATE}" stroke="#fff" stroke-width="4"/>')
    s.set("f22_6", {"x": 230, "y": 1320, "rotation": -15}, 0)
    s.to("f22_6", {"x": 440, "y": 1090, "rotation": 130}, at=0.15, dur=d * 0.22, ease="power1.inOut")
    s.to("f22_6", {"x": 330, "y": 1110, "rotation": -25}, at=0.15 + d * 0.22, dur=d * 0.18, ease="power1.inOut")
    s.to("f22_6", {"x": 510, "y": 850, "rotation": 40}, at=0.15 + d * 0.4, dur=d * 0.18, ease="power2.out")

    t_lock = d * 0.62
    s.to("cone6", {"opacity": 1, "scale": 1, "svgOrigin": "510 850"}, at=t_lock, dur=0.45, ease="power2.out")
    s.to("lock", {"opacity": 1, "scale": 1, "svgOrigin": f"{tx} {ty}"}, at=t_lock + 0.25, dur=0.35, ease="back.out(2)")
    s.to("lk", {"opacity": 1}, at=t_lock + 0.35, dur=0.25)
    s.loop("lock", {"rotation": 90, "svgOrigin": f"{tx} {ty}"}, cycle=0.9, at=t_lock + 0.6, ease="none")
    return s.build()


def scene_7(p, d, a, sc):
    """34-38s STRONG_CLOSING
    VO: You don't dodge radar with speed—you disappear before the fight starts.
    Direction: Next-episode card.
    """
    s = Scene(p, d, a)
    # Stealth ring & fading F-22
    s.add(f'<circle id="{s.id("ring7")}" cx="540" cy="700" r="185" fill="none" stroke="rgba(56,189,248,0.35)" stroke-width="5"/>')
    s.add(f'<path id="{s.id("jet7")}" d="{_f22_top_path(540, 700, 1.05)}" fill="{SLATE}" stroke="#e2e8f0" stroke-width="4"/>')
    s.enter("ring7", {"scale": 0.6, "svgOrigin": "540 700"}, at=0.05, dur=0.5)
    s.enter("jet7", {"y": 40}, at=0.08, dur=0.45)
    s.to("jet7", {"opacity": 0.18}, at=d * 0.35, dur=d * 0.45, ease="power2.inOut")

    # Next-episode card
    s.add(f'<rect id="{s.id("card")}" x="190" y="990" width="700" height="230" rx="28" fill="rgba(15,23,42,0.85)" stroke="{CYAN}" stroke-width="5" {s.glow}/>')
    s.text("nx", 540, 1075, "NEXT EPISODE", 34, BLUE, 800)
    s.text("nx2", 540, 1155, "STEALTH BOMBERS", 50, WHITE, 900)
    s.enter("card", {"y": 40, "scale": 0.92, "svgOrigin": "540 1105"}, at=0.25, dur=0.5)
    s.enter("nx", {"opacity": 0}, at=0.4, dur=0.35)
    s.enter("nx2", {"opacity": 0}, at=0.5, dur=0.35)
    s.loop("ring7", {"scale": 1.08, "svgOrigin": "540 700"}, cycle=1.1, at=0.6)
    return s.build()
