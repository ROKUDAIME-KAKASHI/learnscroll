"""Bespoke animations for clip-tech-7: Why Lithium-Ion Batteries Hate 100% and 0%

One function per scene, written from that scene's visual direction. Kit and rules: engine/visuals/kit.py
"""
from engine.visuals.kit import BLUE, GREEN, ORANGE, RED, WHITE, YEL, Scene, math  # noqa: F401

HEX_RED, HEX_ORANGE, HEX_GREEN = "#ef4444", "#f97316", "#34d399"


def _battery(s: Scene, key: str, x: float, y: float, w: float, h: float, fill_color: str, level: float = 0.0):
    """Battery outline + a fill rect (id key-fill) that grows from the bottom."""
    s.add(f'<rect x="{x + w * 0.32:.0f}" y="{y - 34:.0f}" width="{w * 0.36:.0f}" height="40" rx="10" fill="rgba(255,255,255,0.85)"/>'
          f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" rx="44" fill="rgba(255,255,255,0.06)" '
          f'stroke="rgba(255,255,255,0.9)" stroke-width="12"/>'
          f'<rect id="{s.id(key + "-fill")}" x="{x + 22:.0f}" y="{y + 22:.0f}" width="{w - 44:.0f}" height="{h - 44:.0f}" rx="26" '
          f'style="fill:{fill_color}" transform="translate(0,0)"/>')
    s.set(key + "-fill", {"scaleY": level, "transformOrigin": "50% 100%"}, 0)


def scene_1(p, d, a, sc):
    """0-5s HOOK
    VO: Your phone battery loses capacity every year—and both 100% and 0% speed up that aging.
    Direction: Battery icon oscillating between red `0%` and stressed `100%`, with a health bar ticking down.
    """
    s = Scene(p, d, a)
    _battery(s, "bat", 380, 540, 320, 560, HEX_ORANGE, 0.05)
    s.text("full", 540, 840, "100%", 96, YEL, 900)
    s.text("empty", 540, 840, "0%", 96, RED, 900)
    s.set("full", {"opacity": 0}, 0).set("empty", {"opacity": 0}, 0)
    # health bar that only ever goes down
    s.add('<rect x="230" y="1230" width="620" height="44" rx="22" fill="rgba(255,255,255,0.12)"/>'
          f'<rect id="{s.id("hp")}" x="230" y="1230" width="620" height="44" rx="22" style="fill:{HEX_GREEN}"/>')
    s.icon("battery", "hpi", 175, 1252, 70, GREEN)
    s.set("hp", {"scaleX": 1, "transformOrigin": "0% 50%"}, 0)
    s.enter("bat-fill", {"scaleY": 0.05, "transformOrigin": "50% 100%"}, at=0.0, dur=0.3)
    cyc = max(1.4, (d - 0.4) / 2)
    health = 1.0
    for k in range(2):
        t = 0.2 + k * cyc
        half = cyc / 2
        # charge to a stressed 100%: fill rises and overheats red-orange, battery trembles
        s.to("bat-fill", {"scaleY": 1, "fill": HEX_RED if k else HEX_ORANGE, "transformOrigin": "50% 100%"}, at=t, dur=half * 0.8, ease="power2.in")
        s.to("full", {"opacity": 1}, at=t + half * 0.7, dur=0.12)
        s.from_to("bat-fill", {"x": -6}, {"x": 6, "repeat": 5, "yoyo": True}, at=t + half * 0.8, dur=0.05, ease="none")
        s.to("full", {"opacity": 0}, at=t + half - 0.05, dur=0.12)
        # drain to 0%: fill drops to a red sliver
        s.to("bat-fill", {"scaleY": 0.03, "fill": HEX_RED, "transformOrigin": "50% 100%"}, at=t + half, dur=half * 0.75, ease="power2.in")
        s.to("empty", {"opacity": 1}, at=t + half * 1.65, dur=0.12)
        s.to("empty", {"opacity": 0}, at=t + cyc - 0.08, dur=0.12)
        # every extreme takes a bite out of the health bar
        for frac in (0.8, 1.7):
            health -= 0.08
            s.to("hp", {"scaleX": round(health, 3), "fill": HEX_ORANGE if health < 0.75 else HEX_GREEN, "transformOrigin": "0% 50%"},
                 at=t + half * frac, dur=0.25, ease="power2.out")
    return s.build()


def scene_2(p, d, a, sc):
    """5-10s RELATABLE_CONNECTION
    VO: Most of us plug in overnight to hit 100% or run the battery completely dry before reaching a charger.
    Direction: Nightstand phone plugged in at 100% vs. frantic low-battery warning at 1%.
    """
    s = Scene(p, d, a)
    s.add('<line x1="540" y1="470" x2="540" y2="1380" stroke="rgba(255,255,255,0.2)" stroke-width="4" stroke-dasharray="14 12"/>')
    # left: night, nightstand, phone on a cable charging to 100%
    s.icon("moon", "moon", 270, 560, 120, (226, 232, 240))
    s.add('<rect x="90" y="1130" width="380" height="34" rx="10" fill="rgba(180,140,100,0.55)"/>'
          '<rect x="120" y="1164" width="30" height="200" fill="rgba(180,140,100,0.4)"/><rect x="410" y="1164" width="30" height="200" fill="rgba(180,140,100,0.4)"/>')
    s.add(f'<rect id="{s.id("ph")}" x="190" y="760" width="170" height="350" rx="28" fill="rgba(15,23,42,0.9)" stroke="#fff" stroke-width="8"/>')
    s.add(f'<rect id="{s.id("lv")}" x="215" y="800" width="120" height="280" rx="12" style="fill:{HEX_GREEN}"/>')
    s.add(f'<path id="{s.id("cab")}" d="M275 1110 C275 1240 60 1200 60 1360" fill="none" stroke="#e2e8f0" stroke-width="10" '
          'stroke-linecap="round" stroke-dasharray="420" stroke-dashoffset="420"/>')
    s.counter("pct", 275, 720, 100, at=0.5, dur=max(1.2, d * 0.45), suffix="%", size=60, color=GREEN)
    s.enter("moon", {"y": 60}, at=0.1, dur=0.8)
    s.enter("ph", {"y": 40}, at=0.15, dur=0.5)
    s.draw("cab", 420, at=0.3, dur=0.6)
    s.from_to("lv", {"scaleY": 0.1, "transformOrigin": "50% 100%"}, {"scaleY": 1, "transformOrigin": "50% 100%"}, at=0.5, dur=max(1.2, d * 0.45), ease="power1.inOut")
    s.loop("moon", {"y": -14}, 1.4, at=1.0)
    # right: phone at 1%, red sliver blinking, warning shaking, person rushing
    s.add(f'<rect id="{s.id("ph2")}" x="720" y="760" width="170" height="350" rx="28" fill="rgba(15,23,42,0.9)" stroke="#fff" stroke-width="8"/>')
    s.add(f'<rect id="{s.id("lv2")}" x="745" y="1062" width="120" height="18" rx="6" style="fill:{HEX_RED}"/>')
    s.icon("warning", "warn", 805, 900, 120, RED)
    s.text("one", 805, 720, "1%", 60, RED, 900)
    s.icon("person", "run", 660, 1290, 120, WHITE)
    s.enter("ph2", {"y": 40}, at=0.35, dur=0.5)
    s.enter("one", {"scale": 0.5, "svgOrigin": "805 720"}, at=0.6, dur=0.4, ease="back.out(3)")
    s.enter("warn", {"scale": 0.3, "svgOrigin": "805 900"}, at=0.7, dur=0.4, ease="back.out(3)")
    s.loop("lv2", {"opacity": 0.15}, 0.35, at=0.9, ease="none")
    s.loop("warn", {"rotation": 8, "svgOrigin": "805 900"}, 0.12, at=1.1, ease="none")
    s.enter("run", {"x": 200}, at=0.8, dur=0.4)
    s.loop("run", {"x": 60}, 0.5, at=1.2)
    return s.build()


def scene_3(p, d, a, sc):
    """10-15s CURIOSITY_BUILD_UP
    VO: Why is the middle of the battery gauge so much healthier than either end?
    Direction: Green sweet-spot zone highlighted between `20%` and `80%`.
    """
    s = Scene(p, d, a)
    top, bot, x, w = 470, 1370, 420, 240
    h = bot - top
    y80, y20 = top + h * 0.2, top + h * 0.8
    s.add(f'<rect x="{x}" y="{top}" width="{w}" height="{h}" rx="40" fill="rgba(255,255,255,0.05)" stroke="rgba(255,255,255,0.8)" stroke-width="10"/>')
    s.add(f'<rect id="{s.id("hot")}" x="{x + 18}" y="{top + 18}" width="{w - 36}" height="{y80 - top - 18:.0f}" rx="24" style="fill:{HEX_RED}" opacity="0.75"/>')
    s.add(f'<rect id="{s.id("low")}" x="{x + 18}" y="{y20:.0f}" width="{w - 36}" height="{bot - y20 - 18:.0f}" rx="24" style="fill:{HEX_RED}" opacity="0.75"/>')
    s.add(f'<rect id="{s.id("ok")}" x="{x + 18}" y="{y80:.0f}" width="{w - 36}" height="{y20 - y80:.0f}" style="fill:{HEX_GREEN}" {s.glow}/>')
    for key, yy, lbl in (("t80", y80, "80%"), ("t20", y20, "20%")):
        s.add(f'<line id="{s.id(key + "l")}" x1="{x - 40}" y1="{yy:.0f}" x2="{x + w + 40}" y2="{yy:.0f}" stroke="#fff" stroke-width="6"/>')
        s.text(key, x + w + 120, yy + 18, lbl, 56, WHITE, 900)
    s.enter("hot", {"opacity": 0}, at=0.2, dur=0.4)
    s.enter("low", {"opacity": 0}, at=0.35, dur=0.4)
    s.enter("ok", {"scaleY": 0, "transformOrigin": "50% 50%"}, at=0.7, dur=0.9, ease="power3.out")
    for k, key in enumerate(("t80", "t20")):
        s.enter(key + "l", {"scaleX": 0, "transformOrigin": "50% 50%"}, at=0.9 + k * 0.15, dur=0.4)
        s.enter(key, {"x": 40}, at=1.0 + k * 0.15, dur=0.4)
    # a level marker bounces at the extremes, then settles into the green zone
    s.add(f'<g id="{s.id("mk")}"><path d="M{x - 90} {top + 40} l60 -30 v60 z" fill="{s.rgb(YEL)}"/></g>')
    s.enter("mk", {"x": -40}, at=0.4, dur=0.3)
    s.to("mk", {"y": h - 80}, at=0.7, dur=0.7, ease="power2.inOut")
    s.to("mk", {"y": 0}, at=1.4, dur=0.7, ease="power2.inOut")
    s.to("mk", {"y": h * 0.45}, at=2.1, dur=0.8, ease="back.out(1.6)")
    s.icon("search", "q", x + w + 130, (y80 + y20) / 2, 110, YEL)
    s.enter("q", {"scale": 0.3, "svgOrigin": f"{x + w + 130} {(y80 + y20) / 2:.0f}"}, at=2.4, dur=0.4, ease="back.out(3)")
    s.loop("ok", {"opacity": 0.65}, 0.7, at=1.8)
    return s.build()


def scene_4(p, d, a, sc):
    """15-23s CORE_EXPLANATION
    VO: Charging pushes lithium ions from one electrode to the other; at 100%, voltage stress inside the cell is at its peak.
    Direction: Animated lithium ions crowding tightly into the graphite anode at high voltage.
    """
    s = Scene(p, d, a)
    # cell: cathode (left), electrolyte, separator, graphite anode layers (right)
    s.add('<rect x="150" y="620" width="780" height="620" rx="30" fill="rgba(96,165,250,0.08)" stroke="rgba(255,255,255,0.7)" stroke-width="8"/>'
          '<rect x="170" y="640" width="150" height="580" rx="16" fill="rgba(148,163,184,0.35)"/>'
          '<line x1="540" y1="650" x2="540" y2="1210" stroke="rgba(255,255,255,0.35)" stroke-width="6" stroke-dasharray="16 12"/>')
    s.add(f'<g id="{s.id("an")}">' + "".join(
        f'<rect x="770" y="{660 + k * 72}" width="140" height="26" rx="8" fill="rgba(71,85,105,0.95)"/>' for k in range(8)) + "</g>")
    s.text("plus", 245, 600, "+", 70, WHITE, 900)
    s.text("minus", 840, 600, "−", 70, WHITE, 900)
    # voltage readout climbing to 4.2 V
    s.counter("v", 540, 520, 4.2, at=0.4, dur=max(2.0, d * 0.7), suffix=" V", size=70, color=YEL, decimals=1, start=3.0)
    n = 18
    span = max(2.2, d * 0.75)
    for i in range(n):
        sx, sy = 200 + (i % 3) * 45, 680 + (i // 3) * 92
        slot = i % 8
        tx = 780 + (i * 37) % 120
        ty = 660 + slot * 72 + 40 + (i // 8) * 6       # later ions squeeze into the same gaps: crowding
        s.add(f'<circle id="{s.id(f"ion{i}")}" cx="{sx}" cy="{sy}" r="17" fill="{s.rgb(YEL)}" {s.glow}/>')
        t0 = 0.3 + span * i / n
        s.enter(f"ion{i}", {"scale": 0, "svgOrigin": f"{sx} {sy}"}, at=0.1 + i * 0.03, dur=0.25)
        s.to(f"ion{i}", {"x": tx - sx, "y": ty - sy}, at=t0, dur=0.9, ease="power2.inOut")
    # anode under stress: glows red and trembles at the end
    stress_at = 0.3 + span
    s.to("an", {"fill": HEX_RED}, at=stress_at - 0.2, dur=0.4)
    s.add(f'<rect id="{s.id("hot")}" x="760" y="650" width="160" height="570" rx="20" fill="none" stroke="{HEX_RED}" stroke-width="10" opacity="0" {s.glow}/>')
    s.to("hot", {"opacity": 1}, at=stress_at - 0.2, dur=0.3)
    s.loop("hot", {"opacity": 0.3}, 0.25, at=stress_at + 0.1, ease="none")
    s.from_to("an", {"x": -4}, {"x": 4, "repeat": 9, "yoyo": True}, at=stress_at, dur=0.05, ease="none")
    return s.build()


def scene_5(p, d, a, sc):
    """23-29s THE_BIG_REVEAL
    VO: High voltage wears down the electrolyte, while hitting 0% triggers unstable chemical reactions that permanently cut capacity.
    Direction: Electrolyte wear at 100% and copper/electrode stress at 0% shown cleanly.
    """
    s = Scene(p, d, a)
    # top: 100% -> electrolyte clouds over and fizzes
    s.text("hi", 200, 520, "100%", 54, RED, 900)
    s.add('<rect x="300" y="470" width="580" height="300" rx="26" fill="none" stroke="#fff" stroke-width="7"/>')
    s.add(f'<rect id="{s.id("liq")}" x="318" y="560" width="544" height="192" rx="16" style="fill:#60a5fa" opacity="0.8"/>')
    for i in range(9):
        bx = 350 + i * 60
        s.add(f'<circle id="{s.id(f"b{i}")}" cx="{bx}" cy="740" r="{8 + (i % 3) * 4}" fill="rgba(255,255,255,0.7)"/>')
        s.from_to(f"b{i}", {"y": 0, "opacity": 0}, {"y": -170, "opacity": 0.9, "repeat": max(1, int(d / 1.1)), "repeatDelay": 0.1 * (i % 4)},
                  at=0.5 + 0.12 * i, dur=1.0, ease="power1.in")
    s.to("liq", {"fill": "#92400e", "opacity": 0.95}, at=0.6, dur=max(1.5, d * 0.45))
    # bottom: 0% -> copper electrode corrodes, bits dissolve away
    s.text("lo", 200, 1000, "0%", 54, RED, 900)
    s.add(f'<rect id="{s.id("cu")}" x="330" y="930" width="520" height="90" rx="14" style="fill:#d97706"/>')
    for i in range(10):
        cx, cy = 360 + i * 50, 950 + (i % 2) * 44
        s.add(f'<circle id="{s.id(f"c{i}")}" cx="{cx}" cy="{cy}" r="16" fill="#14532d" opacity="0"/>')
        s.to(f"c{i}", {"opacity": 1}, at=1.2 + 0.18 * i, dur=0.3)
        s.from_to(f"c{i}", {"y": 0}, {"y": 120 + 10 * (i % 3), "opacity": 0}, at=2.2 + 0.15 * i, dur=1.0, ease="power1.in")
    # capacity bar shrinks for good
    s.add('<rect x="240" y="1250" width="600" height="46" rx="23" fill="rgba(255,255,255,0.12)"/>'
          f'<rect id="{s.id("cap")}" x="240" y="1250" width="600" height="46" rx="23" style="fill:{HEX_GREEN}"/>')
    s.icon("battery", "capi", 180, 1273, 70, WHITE)
    s.set("cap", {"transformOrigin": "0% 50%"}, 0)
    s.to("cap", {"scaleX": 0.8, "fill": HEX_ORANGE, "transformOrigin": "0% 50%"}, at=1.0, dur=max(1.5, d * 0.6), ease="power1.inOut")
    s.counter("capn", 540, 1360, 80, at=1.0, dur=max(1.5, d * 0.6), suffix="%", size=56, color=ORANGE)
    s.enter("hi", {"x": -30}, at=0.2).enter("lo", {"x": -30}, at=0.9)
    return s.build()


def scene_6(p, d, a, sc):
    """29-34s REAL_WORLD_APPLICATION
    VO: That is why modern phones and EVs now offer an 80% charge limit—reducing wear without changing how you use them.
    Direction: Phone Settings toggle switching on `80% Charge Limit` next to an EV dashboard.
    """
    s = Scene(p, d, a)
    # phone settings row with a toggle
    s.add(f'<rect id="{s.id("ph")}" x="110" y="520" width="380" height="720" rx="44" fill="rgba(15,23,42,0.9)" stroke="#fff" stroke-width="9"/>')
    s.add('<rect x="150" y="600" width="300" height="20" rx="10" fill="rgba(255,255,255,0.18)"/>'
          '<rect x="150" y="650" width="220" height="20" rx="10" fill="rgba(255,255,255,0.12)"/>')
    s.text("lim", 300, 800, "80% limit", 40, WHITE, 800)
    s.add(f'<rect id="{s.id("tg")}" x="200" y="850" width="200" height="100" rx="50" style="fill:#475569"/>'
          f'<circle id="{s.id("kn")}" cx="250" cy="900" r="40" fill="#fff"/>')
    s.enter("ph", {"y": 50}, at=0.1, dur=0.5)
    s.enter("lim", {"y": 20}, at=0.4, dur=0.4)
    s.to("kn", {"x": 100}, at=0.9, dur=0.35, ease="back.out(2)")
    s.to("tg", {"fill": HEX_GREEN}, at=0.9, dur=0.35)
    # EV dashboard: charge arc sweeps up and stops exactly at the 80% cap
    cx, cy, r = 760, 1000, 200
    def pt(frac, rr=r):
        ang = math.radians(180 + 180 * frac)
        return cx + rr * math.cos(ang), cy + rr * math.sin(ang)
    x0, y0 = pt(0)
    x1, y1 = pt(1)
    arc_len = math.pi * r
    s.add(f'<path d="M{x0:.0f} {y0:.0f} A{r} {r} 0 0 1 {x1:.0f} {y1:.0f}" fill="none" stroke="rgba(255,255,255,0.15)" stroke-width="34" stroke-linecap="round"/>')
    s.add(f'<path id="{s.id("arc")}" d="M{x0:.0f} {y0:.0f} A{r} {r} 0 0 1 {x1:.0f} {y1:.0f}" fill="none" stroke="{HEX_GREEN}" stroke-width="34" '
          f'stroke-linecap="round" stroke-dasharray="{arc_len:.1f}" stroke-dashoffset="{arc_len:.1f}"/>')
    mx0, my0 = pt(0.8, r - 40)
    mx1, my1 = pt(0.8, r + 40)
    s.add(f'<line id="{s.id("cap")}" x1="{mx0:.0f}" y1="{my0:.0f}" x2="{mx1:.0f}" y2="{my1:.0f}" stroke="{s.rgb(YEL)}" stroke-width="12" stroke-linecap="round"/>')
    s.icon("car", "car", cx, cy + 130, 150, WHITE)
    s.counter("pct", cx, cy - 20, 80, at=1.2, dur=max(1.4, d * 0.45), suffix="%", size=70, color=GREEN)
    s.enter("car", {"y": 30}, at=0.3, dur=0.5)
    s.enter("cap", {"scale": 0, "svgOrigin": f"{(mx0 + mx1) / 2:.0f} {(my0 + my1) / 2:.0f}"}, at=1.0, dur=0.3, ease="back.out(3)")
    s.from_to("arc", {"attr": {"stroke-dashoffset": arc_len}}, {"attr": {"stroke-dashoffset": arc_len * 0.2}}, at=1.2, dur=max(1.4, d * 0.45), ease="power2.out")
    s.loop("cap", {"opacity": 0.4}, 0.45, at=1.2 + max(1.4, d * 0.45), ease="none")
    return s.build()


def scene_7(p, d, a, sc):
    """34-38s STRONG_CLOSING
    VO: Treat your battery like a rubber band: never stretch it to the extremes.
    Direction: Rubber band analogy stretching gently in the middle vs. snapping at extremes.
    """
    s = Scene(p, d, a)
    # top: band stretched gently, breathing in the comfortable middle (green)
    s.add('<circle cx="270" cy="700" r="22" fill="#fff"/><circle cx="810" cy="700" r="22" fill="#fff"/>')
    s.add(f'<path id="{s.id("ok")}" d="M270 700 Q540 700 810 700" fill="none" stroke="{HEX_GREEN}" stroke-width="18" stroke-linecap="round" {s.glow}/>')
    s.enter("ok", {"scaleX": 0.3, "svgOrigin": "540 700"}, at=0.1, dur=0.4)
    s.loop("ok", {"attr": {"d": "M270 700 Q540 800 810 700"}}, 0.7, at=0.4, until=d)
    s.icon("check", "okc", 540, 560, 100, GREEN)
    s.enter("okc", {"scale": 0.2, "svgOrigin": "540 560"}, at=0.6, dur=0.4, ease="back.out(3)")
    # bottom: band pulled to the extreme -> turns red -> snaps into two recoiling halves
    s.add('<circle cx="270" cy="1080" r="22" fill="#fff"/><circle cx="810" cy="1080" r="22" fill="#fff"/>')
    s.add(f'<path id="{s.id("bad")}" d="M270 1080 Q540 1080 810 1080" fill="none" style="stroke:{HEX_ORANGE}" stroke-width="18" stroke-linecap="round"/>')
    pull = max(0.9, d * 0.4)
    s.to("bad", {"attr": {"d": "M270 1080 Q540 1400 810 1080"}, "stroke": HEX_RED, "strokeWidth": 9}, at=0.5, dur=pull, ease="power2.in")
    snap = 0.5 + pull
    s.set("bad", {"opacity": 0}, snap)
    s.add(f'<path id="{s.id("hl")}" d="M270 1080 Q360 1200 520 1300" fill="none" stroke="{HEX_RED}" stroke-width="10" stroke-linecap="round" opacity="0"/>'
          f'<path id="{s.id("hr")}" d="M810 1080 Q720 1200 560 1300" fill="none" stroke="{HEX_RED}" stroke-width="10" stroke-linecap="round" opacity="0"/>')
    s.set("hl", {"opacity": 1}, snap).set("hr", {"opacity": 1}, snap)
    s.to("hl", {"attr": {"d": "M270 1080 Q250 1000 300 940"}}, at=snap, dur=0.35, ease="back.out(3)")
    s.to("hr", {"attr": {"d": "M810 1080 Q830 1000 780 940"}}, at=snap, dur=0.35, ease="back.out(3)")
    s.add(f'<circle id="{s.id("pop")}" cx="540" cy="1300" r="60" fill="none" stroke="{s.rgb(YEL)}" stroke-width="10" opacity="0"/>')
    s.from_to("pop", {"scale": 0.3, "opacity": 1, "svgOrigin": "540 1300"}, {"scale": 2.4, "opacity": 0, "svgOrigin": "540 1300"}, at=snap, dur=0.5, ease="power2.out")
    return s.build()
