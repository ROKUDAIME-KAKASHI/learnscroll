"""Bespoke animations for clip-custom-smxa0b8eo: Why Discipline Beats Motivation

One function per scene, written from that scene's visual direction. Kit and rules: engine/visuals/kit.py
"""
from engine.visuals.kit import BLUE, GREEN, ORANGE, RED, WHITE, YEL, Scene, math  # noqa: F401

HEX_YEL = "#facc15"
HEX_ORANGE = "#f97316"
HEX_RED = "#ef4444"
HEX_GREEN = "#34d399"
HEX_BLUE = "#60a5fa"
HEX_SLATE = "#475569"


def scene_1(p, d, a, sc):
    """0-4s HOOK
    VO: Motivation never finishes what you start—it vanishes the moment effort feels uncomfortable.
    Direction: A bright spark ignites a meter to `100%`, then flickers and drops to `0%` as a steep hill appears.
    """
    s = Scene(p, d, a)
    mx, my, mw, mh = 180, 580, 140, 660
    s.add(
        f'<rect x="{mx}" y="{my}" width="{mw}" height="{mh}" rx="36" fill="rgba(255,255,255,0.06)" '
        f'stroke="rgba(255,255,255,0.85)" stroke-width="10"/>'
        f'<rect id="{s.id("fill")}" x="{mx + 18}" y="{my + 18}" width="{mw - 36}" height="{mh - 36}" '
        f'rx="22" style="fill:{HEX_YEL}" {s.glow}/>'
    )
    s.set("fill", {"scaleY": 0.02, "transformOrigin": "50% 100%"}, 0)
    s.icon("bolt", "spark", mx + mw / 2, my - 85, 110, YEL)
    s.counter("pct", mx + mw / 2, my + mh + 85, 100, at=0.12, dur=max(0.65, d * 0.28), suffix="%", size=64, color=YEL)

    s.enter("spark", {"scale": 0.2, "svgOrigin": f"{mx + mw / 2} {my - 85}"}, at=0.05, dur=0.28, ease="back.out(3)")
    s.to("fill", {"scaleY": 1.0, "transformOrigin": "50% 100%"}, at=0.12, dur=max(0.65, d * 0.28), ease="power2.out")

    # Right: steep hill rises as effort becomes uncomfortable
    s.add(
        f'<path id="{s.id("hill")}" d="M400 1240 L520 1240 L790 620 L950 620 L950 1240 Z" '
        f'fill="rgba(148,163,184,0.18)" stroke="rgba(255,255,255,0.85)" stroke-width="10" stroke-linejoin="round"/>'
        f'<path id="{s.id("slope")}" d="M520 1240 L790 620" fill="none" stroke="{HEX_RED}" '
        f'stroke-width="12" stroke-linecap="round" stroke-dasharray="680" stroke-dashoffset="680" {s.glow}/>'
    )
    s.icon("mountain", "peak", 790, 525, 105, WHITE)

    t_hill = d * 0.40
    s.enter("hill", {"scaleY": 0, "transformOrigin": "50% 100%"}, at=t_hill, dur=0.5, ease="power3.out")
    s.draw("slope", 680, at=t_hill + 0.12, dur=0.45)
    s.enter("peak", {"y": 30}, at=t_hill + 0.25, dur=0.35)

    # Spark flickers and meter drops to 0%
    t_drop = d * 0.56
    drop_dur = max(0.5, d * 0.28)
    s.to("spark", {"opacity": 0.2, "scale": 0.45, "svgOrigin": f"{mx + mw / 2} {my - 85}"}, at=t_drop, dur=0.2)
    s.loop("spark", {"opacity": 0.55}, 0.15, at=t_drop + 0.2, ease="none")
    s.to("fill", {"scaleY": 0.02, "fill": HEX_RED, "transformOrigin": "50% 100%"}, at=t_drop, dur=drop_dur, ease="power2.in")
    s.to("pct", {"fill": HEX_RED}, at=t_drop, dur=0.2)
    s.raw_js(
        f'(function(){{var el=document.querySelector("#{s.id("pct")}"),o={{v:100}};'
        f'tl.to(o,{{v:0,duration:{drop_dur:.2f},ease:"power2.in",onUpdate:function(){{'
        f'el.textContent=Math.round(o.v)+"%";}}}},{t_drop:.2f});}})();'
    )
    return s.build()


def scene_2(p, d, a, sc):
    """4-9s RELATABLE_CONNECTION
    VO: You feel unstoppable at midnight, then hit snooze when your alarm rings.
    Direction: A bedside clock ticks to `12:00 AM` beside a glowing checklist, then snaps to `6:00 AM` as a hand slams the snooze button.
    """
    s = Scene(p, d, a)
    # Bedside table line
    s.add('<rect x="80" y="1140" width="920" height="22" rx="11" fill="rgba(148,163,184,0.35)"/>')

    # Left: Digital bedside clock + snooze button on top
    s.add(
        f'<g id="{s.id("clock")}">'
        f'<rect id="{s.id("snooze")}" x="200" y="790" width="240" height="44" rx="14" fill="{HEX_ORANGE}"/>'
        f'<rect x="120" y="830" width="400" height="260" rx="34" fill="rgba(15,23,42,0.92)" stroke="rgba(255,255,255,0.88)" stroke-width="10"/>'
        f'<rect x="152" y="864" width="336" height="192" rx="20" fill="rgba(255,255,255,0.05)"/>'
        f'</g>'
    )
    s.text("t12", 320, 982, "12:00 AM", 64, YEL, 900)
    s.text("t6", 320, 982, "6:00 AM", 68, RED, 900)
    s.set("t6", {"opacity": 0}, 0)
    s.icon("moon", "moon", 320, 620, 110, (226, 232, 240))

    # Right: Glowing midnight checklist
    s.add(
        f'<g id="{s.id("list")}">'
        f'<rect x="610" y="560" width="350" height="470" rx="28" fill="rgba(52,211,153,0.08)" stroke="{HEX_GREEN}" stroke-width="6" {s.glow}/>'
        f'<rect x="720" y="645" width="190" height="20" rx="10" fill="rgba(255,255,255,0.65)"/>'
        f'<rect x="720" y="775" width="170" height="20" rx="10" fill="rgba(255,255,255,0.65)"/>'
        f'<rect x="720" y="905" width="185" height="20" rx="10" fill="rgba(255,255,255,0.65)"/>'
        f'</g>'
    )
    for k, cy in enumerate((655, 785, 915)):
        s.icon("check", f"ck{k}", 670, cy, 56, GREEN)
        s.enter(f"ck{k}", {"scale": 0.2, "svgOrigin": f"670 {cy}"}, at=0.25 + k * 0.28, dur=0.35, ease="back.out(3)")

    s.enter("clock", {"y": 30}, at=0.05, dur=0.4)
    s.enter("moon", {"y": -25}, at=0.1, dur=0.5)
    s.enter("list", {"x": 40}, at=0.15, dur=0.45)

    # Snap to 6:00 AM and alarm rings
    t_snap = d * 0.48
    s.set("t12", {"opacity": 0}, t_snap)
    s.set("t6", {"opacity": 1}, t_snap)
    s.to("moon", {"opacity": 0.15, "scale": 0.7, "svgOrigin": "320 620"}, at=t_snap, dur=0.3)
    s.to("list", {"opacity": 0.2}, at=t_snap, dur=0.35)
    s.from_to("clock", {"rotation": -4, "svgOrigin": "320 960"}, {"rotation": 4, "repeat": 7, "yoyo": True}, at=t_snap, dur=0.08, ease="none")

    # Hand slams snooze button
    t_slam = d * 0.70
    s.add(
        f'<g id="{s.id("hand")}" opacity="0">'
        f'<rect x="235" y="540" width="170" height="110" rx="34" fill="#f8fafc" stroke="rgba(15,23,42,0.5)" stroke-width="6"/>'
        f'<rect x="275" y="450" width="90" height="110" rx="22" fill="#e2e8f0"/>'
        f'</g>'
    )
    s.set("hand", {"opacity": 1, "y": -80}, t_slam - 0.12)
    s.to("hand", {"y": 145}, at=t_slam, dur=0.18, ease="power4.in")
    s.to("snooze", {"scaleY": 0.35, "transformOrigin": "50% 100%"}, at=t_slam + 0.14, dur=0.12)
    s.to("t6", {"opacity": 0.35}, at=t_slam + 0.16, dur=0.25)
    s.loop("t6", {"opacity": 0.65}, 0.4, at=t_slam + 0.45, ease="none")
    return s.build()


def scene_3(p, d, a, sc):
    """9-14s CURIOSITY_BUILD_UP
    VO: Why does that midnight fire vanish before your feet even touch the floor?
    Direction: A glowing flame above a silhouette shrinks into a tiny ember as two footprints pause at the edge of a dark floor.
    """
    s = Scene(p, d, a)
    # Upper: silhouette with glowing flame above
    s.icon("person", "sil", 540, 810, 180, (148, 163, 184))
    s.icon("fire", "flame", 540, 590, 210, ORANGE)
    s.add(f'<circle id="{s.id("ember")}" cx="540" cy="630" r="16" fill="{HEX_RED}" opacity="0" {s.glow}/>')

    s.enter("sil", {"y": 30}, at=0.05, dur=0.4)
    s.enter("flame", {"scale": 0.3, "svgOrigin": "540 650"}, at=0.1, dur=0.45, ease="back.out(2)")

    # Lower: dark floor edge & two footprints pausing before stepping onto it
    s.add(
        f'<rect id="{s.id("floor")}" x="140" y="1120" width="800" height="230" rx="24" '
        f'fill="rgba(15,23,42,0.85)" stroke="rgba(255,255,255,0.28)" stroke-width="4"/>'
        f'<line x1="140" y1="1120" x2="940" y2="1120" stroke="rgba(255,255,255,0.75)" stroke-width="6" stroke-dasharray="18 12"/>'
    )
    # Left & right footprints approaching the edge (y=1010..1095) and pausing
    s.add(
        f'<g id="{s.id("fp1")}">'
        f'<ellipse cx="455" cy="1025" rx="28" ry="44" fill="{s.rgb(WHITE)}" opacity="0.9"/>'
        f'<ellipse cx="455" cy="1082" rx="20" ry="18" fill="{s.rgb(WHITE)}" opacity="0.9"/>'
        f'</g>'
        f'<g id="{s.id("fp2")}">'
        f'<ellipse cx="625" cy="1025" rx="28" ry="44" fill="{s.rgb(WHITE)}" opacity="0.9"/>'
        f'<ellipse cx="625" cy="1082" rx="20" ry="18" fill="{s.rgb(WHITE)}" opacity="0.9"/>'
        f'</g>'
    )
    s.enter("floor", {"opacity": 0}, at=0.15, dur=0.4)
    s.enter("fp1", {"y": -60}, at=0.25, dur=0.45, ease="power2.out")
    s.enter("fp2", {"y": -60}, at=0.42, dur=0.45, ease="power2.out")

    # Flame shrinks into a tiny ember
    t_shrink = d * 0.32
    s.to("flame", {"scale": 0.15, "opacity": 0.1, "svgOrigin": "540 650"}, at=t_shrink, dur=max(1.0, d * 0.42), ease="power2.inOut")
    s.to("ember", {"opacity": 0.95}, at=t_shrink + d * 0.25, dur=0.4)
    s.loop("ember", {"scale": 0.6, "opacity": 0.4, "svgOrigin": "540 630"}, 0.45, at=t_shrink + d * 0.35)
    s.text("qmark", 780, 1050, "?", 84, YEL, 900)
    s.enter("qmark", {"scale": 0.2, "svgOrigin": "780 1050"}, at=d * 0.62, dur=0.35, ease="back.out(3)")
    s.loop("qmark", {"y": -10}, 0.6, at=d * 0.72)
    return s.build()


def scene_4(p, d, a, sc):
    """14-23s CORE_EXPLANATION
    VO: Motivation is a temporary chemical spark driven by dopamine. It spikes when you imagine a reward, not when you do the work.
    Direction: A dopamine spark shoots up toward a floating trophy icon, then fizzles out before reaching a heavy dumbbell on the ground.
    """
    s = Scene(p, d, a)
    # Ground line
    s.add('<line x1="120" y1="1290" x2="960" y2="1290" stroke="rgba(255,255,255,0.25)" stroke-width="6" stroke-linecap="round"/>')

    # Dopamine origin node (bottom-left)
    s.add(f'<circle id="{s.id("origin")}" cx="210" cy="1180" r="54" fill="rgba(250,204,21,0.16)" stroke="{HEX_YEL}" stroke-width="6"/>')
    s.icon("bolt", "dbolt", 210, 1180, 72, YEL)
    s.text("dlbl", 210, 1345, "DOPAMINE", 34, YEL, 800)

    # Floating trophy (top-center)
    s.icon("trophy", "trophy", 540, 560, 170, YEL)
    s.add(f'<circle id="{s.id("burst")}" cx="540" cy="560" r="110" fill="none" stroke="{HEX_YEL}" stroke-width="8" opacity="0"/>')

    # Heavy dumbbell on the ground (bottom-right)
    s.add(
        f'<g id="{s.id("dumb")}">'
        f'<rect x="690" y="1210" width="210" height="22" rx="10" fill="#94a3b8"/>'
        f'<rect x="660" y="1145" width="44" height="145" rx="12" fill="#64748b" stroke="#cbd5e1" stroke-width="5"/>'
        f'<rect x="886" y="1145" width="44" height="145" rx="12" fill="#64748b" stroke="#cbd5e1" stroke-width="5"/>'
        f'</g>'
    )

    # Trajectory arc up to trophy, then arc down toward dumbbell
    s.add(
        f'<path id="{s.id("arc_up")}" d="M210 1120 Q300 660 470 590" fill="none" stroke="{HEX_YEL}" '
        f'stroke-width="8" stroke-dasharray="620" stroke-dashoffset="620" stroke-linecap="round"/>'
        f'<path id="{s.id("arc_dn")}" d="M610 590 Q760 720 795 960" fill="none" stroke="{HEX_ORANGE}" '
        f'stroke-width="8" stroke-dasharray="420" stroke-dashoffset="420" stroke-linecap="round" opacity="0.7"/>'
        f'<circle id="{s.id("orb")}" cx="210" cy="1120" r="24" fill="{HEX_YEL}" {s.glow}/>'
    )

    s.enter("origin", {"scale": 0.3, "svgOrigin": "210 1180"}, at=0.1, dur=0.35)
    s.enter("trophy", {"scale": 0.3, "svgOrigin": "540 560"}, at=0.15, dur=0.45, ease="back.out(2)")
    s.loop("trophy", {"y": -16}, 0.9, at=0.6)
    s.enter("dumb", {"y": 30}, at=0.25, dur=0.4)

    # Spark shoots up to trophy (reward spike)
    t_up = d * 0.18
    up_dur = d * 0.28
    s.draw("arc_up", 620, at=t_up, dur=up_dur)
    s.to("orb", {"x": 260, "y": -530}, at=t_up, dur=up_dur, ease="power2.out")
    s.from_to("burst", {"scale": 0.4, "opacity": 0.95, "svgOrigin": "540 560"}, {"scale": 1.6, "opacity": 0, "svgOrigin": "540 560"},
              at=t_up + up_dur * 0.85, dur=0.5, ease="power2.out")

    # Then heads toward heavy dumbbell and fizzles out before reaching it
    t_dn = d * 0.54
    dn_dur = d * 0.28
    s.draw("arc_dn", 420, at=t_dn, dur=dn_dur)
    s.to("orb", {"x": 585, "y": -160, "scale": 0.15, "fill": HEX_RED, "opacity": 0, "svgOrigin": "210 1120"},
         at=t_dn, dur=dn_dur, ease="power2.in")
    s.loop("dumb", {"opacity": 0.85}, 0.8, at=t_dn + dn_dur)
    return s.build()


def scene_5(p, d, a, sc):
    """23-29s THE_BIG_REVEAL
    VO: It turns out discipline works differently. It relies on habits, not feelings—acting even when energy drops.
    Direction: A steady gear train locks together and turns a flywheel forward even as a battery gauge beside it drains down.
    """
    s = Scene(p, d, a)
    # Gear 1 (driver, bottom-left)
    s.icon("gear", "g1", 250, 1020, 170, BLUE)
    # Gear 2 (idler, middle-top)
    s.icon("gear", "g2", 415, 845, 200, GREEN)
    # Flywheel (right-center of gear train)
    fx, fy, fr = 585, 1045, 145
    spokes = "".join(
        f'<line x1="{fx}" y1="{fy}" x2="{fx + fr * math.cos(k * math.pi / 3):.1f}" '
        f'y2="{fy + fr * math.sin(k * math.pi / 3):.1f}" stroke="{HEX_GREEN}" stroke-width="12" stroke-linecap="round"/>'
        for k in range(6)
    )
    s.add(
        f'<g id="{s.id("fly")}">'
        f'<circle cx="{fx}" cy="{fy}" r="{fr}" fill="rgba(52,211,153,0.10)" stroke="#fff" stroke-width="18"/>'
        f'{spokes}'
        f'<circle cx="{fx}" cy="{fy}" r="28" fill="{HEX_GREEN}"/>'
        f'</g>'
    )

    s.enter("g1", {"scale": 0.2, "svgOrigin": "250 1020"}, at=0.1, dur=0.4, ease="back.out(2)")
    s.enter("g2", {"scale": 0.2, "svgOrigin": "415 845"}, at=0.25, dur=0.4, ease="back.out(2)")
    s.enter("fly", {"scale": 0.2, "svgOrigin": f"{fx} {fy}"}, at=0.4, dur=0.45, ease="back.out(2)")

    # Steady continuous rotation for the rest of the scene
    spin_dur = max(2.0, d - 0.3)
    s.to("g1", {"rotation": 720, "svgOrigin": "250 1020"}, at=0.3, dur=spin_dur, ease="none")
    s.to("g2", {"rotation": -600, "svgOrigin": "415 845"}, at=0.3, dur=spin_dur, ease="none")
    s.to("fly", {"rotation": 540, "svgOrigin": f"{fx} {fy}"}, at=0.3, dur=spin_dur, ease="none")

    # Right: Energy battery gauge draining down
    bx, by, bw, bh = 800, 620, 150, 520
    s.add(
        f'<rect x="{bx + 42}" y="{by - 28}" width="66" height="32" rx="8" fill="rgba(255,255,255,0.85)"/>'
        f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="30" fill="rgba(255,255,255,0.06)" '
        f'stroke="rgba(255,255,255,0.85)" stroke-width="8"/>'
        f'<rect id="{s.id("bat")}" x="{bx + 16}" y="{by + 16}" width="{bw - 32}" height="{bh - 32}" '
        f'rx="18" style="fill:{HEX_YEL}"/>'
    )
    s.text("elbl", bx + bw / 2, by + bh + 65, "ENERGY", 34, WHITE, 800)
    s.set("bat", {"scaleY": 0.85, "transformOrigin": "50% 100%"}, 0)
    s.to("bat", {"scaleY": 0.12, "fill": HEX_RED, "transformOrigin": "50% 100%"}, at=d * 0.25, dur=d * 0.65, ease="power1.inOut")
    return s.build()


def scene_6(p, d, a, sc):
    """29-34s REAL_WORLD_APPLICATION
    VO: Shrink the start to two minutes. Showing up daily trains your brain to run on autopilot.
    Direction: A `2 min` timer sweeps around a small circle, lighting up a chain of daily checkmarks that link into a smooth track.
    """
    s = Scene(p, d, a)
    cx, cy, r = 540, 660, 145
    circ = 2 * math.pi * r
    s.add(
        f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="rgba(96,165,250,0.08)" stroke="rgba(255,255,255,0.2)" stroke-width="16"/>'
        f'<circle id="{s.id("ring")}" cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{HEX_BLUE}" stroke-width="18" '
        f'stroke-linecap="round" stroke-dasharray="{circ:.1f}" stroke-dashoffset="{circ:.1f}" '
        f'transform="rotate(-90 {cx} {cy})" {s.glow}/>'
    )
    s.text("tmin", cx, cy + 20, "2 MIN", 62, WHITE, 900)
    s.enter("tmin", {"scale": 0.5, "svgOrigin": f"{cx} {cy}"}, at=0.05, dur=0.35)
    s.draw("ring", circ, at=0.15, dur=max(1.0, d * 0.42), ease="power2.inOut")

    # Chain of 5 daily checkmarks linked into a smooth track
    xs = [180, 360, 540, 720, 900]
    ty = 1100
    s.add(f'<line x1="{xs[0]}" y1="{ty}" x2="{xs[-1]}" y2="{ty}" stroke="rgba(255,255,255,0.18)" stroke-width="12" stroke-linecap="round"/>')
    s.add(
        f'<line id="{s.id("track")}" x1="{xs[0]}" y1="{ty}" x2="{xs[-1]}" y2="{ty}" stroke="{HEX_GREEN}" '
        f'stroke-width="14" stroke-linecap="round" stroke-dasharray="720" stroke-dashoffset="720" {s.glow}/>'
    )
    s.draw("track", 720, at=d * 0.35, dur=d * 0.45, ease="power2.out")

    for i, nx in enumerate(xs):
        s.add(f'<circle id="{s.id(f"nd{i}")}" cx="{nx}" cy="{ty}" r="48" fill="#0f172a" stroke="{HEX_GREEN}" stroke-width="8"/>')
        s.icon("check", f"ck{i}", nx, ty, 52, GREEN)
        t_node = d * 0.34 + i * (d * 0.10)
        s.enter(f"nd{i}", {"scale": 0.2, "svgOrigin": f"{nx} {ty}"}, at=t_node, dur=0.25, ease="back.out(2)")
        s.enter(f"ck{i}", {"scale": 0.2, "svgOrigin": f"{nx} {ty}"}, at=t_node + 0.08, dur=0.25, ease="back.out(3)")

    s.loop("track", {"opacity": 0.55}, 0.5, at=d * 0.80)
    return s.build()


def scene_7(p, d, a, sc):
    """34-38s STRONG_CLOSING
    VO: Motivation starts the engine, but discipline drives you to the finish line.
    Direction: Next-episode card.
    """
    s = Scene(p, d, a)
    # Track & checkered finish line
    s.add('<line x1="120" y1="1080" x2="960" y2="1080" stroke="rgba(255,255,255,0.28)" stroke-width="10" stroke-linecap="round"/>')
    s.add(
        f'<rect id="{s.id("fin")}" x="850" y="760" width="24" height="320" rx="8" fill="{HEX_GREEN}" {s.glow}/>'
    )
    s.icon("bolt", "ign", 210, 820, 100, YEL)
    s.icon("car", "car", 230, 990, 170, GREEN)
    s.enter("ign", {"scale": 0.2, "svgOrigin": "210 820"}, at=0.08, dur=0.3, ease="back.out(3)")
    s.to("ign", {"opacity": 0.2}, at=0.45, dur=0.25)
    s.enter("car", {"x": -60}, at=0.1, dur=0.35)
    s.to("car", {"x": 580}, at=0.4, dur=max(1.2, d * 0.65), ease="power2.inOut")
    s.loop("fin", {"opacity": 0.5}, 0.4, at=d * 0.7)
    return s.build()
