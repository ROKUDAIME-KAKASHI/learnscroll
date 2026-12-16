"""Bespoke animations for clip-custom-smx8ln0px: How a Drone Flies

One function per scene, written from that scene's visual direction. Kit and rules: engine/visuals/kit.py
"""
from engine.visuals.kit import BLUE, GREEN, ORANGE, RED, WHITE, YEL, Scene, math  # noqa: F401

HEX_BLUE = "#60a5fa"
HEX_GREEN = "#34d399"
HEX_ORANGE = "#f97316"
HEX_RED = "#ef4444"
HEX_YEL = "#facc15"
HEX_SLATE = "#94a3b8"


def _spin_rotor(s: Scene, key: str, cx: float, cy: float, rx: float, color: str,
                cw: bool = True, speed: float = 0.28, at: float = 0.0):
    """Top-down or tilted rotor disc with a spinning blade bar."""
    ry = rx * 0.28
    s.add(
        f'<g id="{s.id(key)}">'
        f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry:.1f}" fill="{color}" fill-opacity="0.14" '
        f'stroke="{color}" stroke-width="5"/>'
        f'<g id="{s.id(key + "-b")}">'
        f'<line x1="{cx - rx + 6}" y1="{cy}" x2="{cx + rx - 6}" y2="{cy}" stroke="#fff" stroke-width="8" stroke-linecap="round"/>'
        f'<circle cx="{cx}" cy="{cy}" r="9" fill="{color}"/>'
        f'</g></g>'
    )
    rot = 360 if cw else -360
    reps = max(2, int((s.d - at) / speed))
    s.js.append(
        f'tl.to("#{s.id(key + "-b")}",{{"rotation":{rot},"svgOrigin":"{cx} {cy}","duration":{speed:.3f},"ease":"none","repeat":{reps}}},{at:.3f});'
    )


def scene_1(p, d, a, sc):
    """0-4s HOOK
    VO: A drone has no wings—yet 4 spinning blades keep it locked in midair.
    Direction: Quadcopter hovering steady in midair with `4` spinning rotors and downward airflow streaks.
    """
    s = Scene(p, d, a)
    # 4 downward airflow streaks
    for i, rx in enumerate((230, 410, 670, 850)):
        for j in range(2):
            yy = 870 + j * 130
            s.add(
                f'<line id="{s.id(f"air{i}_{j}")}" x1="{rx}" y1="{yy}" x2="{rx}" y2="{yy + 85}" '
                f'stroke="{HEX_BLUE}" stroke-width="6" stroke-linecap="round" opacity="0"/>'
            )
            s.from_to(f"air{i}_{j}", {"y": -30, "opacity": 0.85}, {"y": 140, "opacity": 0},
                      at=0.15 + (i * 0.08 + j * 0.35) % 0.7, dur=0.75, ease="power1.in")
            s.loop(f"air{i}_{j}", {"y": 120, "opacity": 0.1}, 0.55, at=0.8 + j * 0.25)

    # Drone body group
    body = (
        '<line x1="230" y1="800" x2="850" y2="800" stroke="#cbd5e1" stroke-width="18" stroke-linecap="round"/>'
        '<line x1="410" y1="775" x2="670" y2="775" stroke="#94a3b8" stroke-width="14" stroke-linecap="round"/>'
        '<rect x="440" y="745" width="200" height="72" rx="24" fill="#1e293b" stroke="#fff" stroke-width="7"/>'
        f'<circle cx="540" cy="781" r="16" fill="{HEX_GREEN}" {s.glow}/>'
        '<path d="M440 817 L415 885 M640 817 L665 885" stroke="#94a3b8" stroke-width="10" stroke-linecap="round"/>'
    )
    s.group("drone", body)
    for i, (cx, cy, cw) in enumerate(((230, 770, True), (410, 745, False), (670, 745, True), (850, 770, False))):
        _spin_rotor(s, f"r{i}", cx, cy, 92, HEX_BLUE if cw else HEX_GREEN, cw=cw, speed=0.22, at=0.05)

    s.enter("drone", {"scale": 0.75, "svgOrigin": "540 800"}, at=0.0, dur=0.5, ease="back.out(1.6)")
    s.loop("drone", {"y": -18}, 0.9, at=0.5)
    for i in range(4):
        s.loop(f"r{i}", {"y": -18}, 0.9, at=0.5)

    s.counter("cnt", 540, 560, 4, at=0.2, dur=0.7, suffix=" ROTORS", size=64, color=YEL, start=0)
    s.text("nowing", 540, 1280, "0 WINGS", 54, WHITE, 800)
    s.enter("nowing", {"y": 30}, at=0.6, dur=0.45)
    return s.build()


def scene_2(p, d, a, sc):
    """4-9s RELATABLE_CONNECTION
    VO: You nudge a thumbstick on the ground, and it darts forward without flipping over.
    Direction: Thumbstick tilting forward on a controller while the drone pitches and darts ahead cleanly.
    """
    s = Scene(p, d, a)
    # Controller base at bottom-left
    s.add(
        '<rect x="130" y="1120" width="320" height="190" rx="44" fill="#1e293b" stroke="#cbd5e1" stroke-width="8"/>'
        '<circle cx="290" cy="1215" r="56" fill="rgba(255,255,255,0.08)" stroke="#64748b" stroke-width="5"/>'
        f'<g id="{s.id("stick")}">'
        '<line x1="290" y1="1215" x2="290" y2="1175" stroke="#e2e8f0" stroke-width="14" stroke-linecap="round"/>'
        f'<circle cx="290" cy="1165" r="28" fill="{HEX_YEL}" stroke="#fff" stroke-width="5"/>'
        '</g>'
    )
    # Radio arcs
    for k, rad in enumerate((70, 115, 160)):
        s.add(
            f'<path id="{s.id(f"sig{k}")}" d="M{290 - rad * 0.6:.0f} {1060 - k * 35} '
            f'Q290 {1020 - k * 35} {290 + rad * 0.6:.0f} {1060 - k * 35}" '
            f'fill="none" stroke="{HEX_BLUE}" stroke-width="6" stroke-linecap="round" opacity="0"/>'
        )
        s.from_to(f"sig{k}", {"opacity": 0, "y": 15}, {"opacity": 0.9, "y": -15}, at=0.6 + k * 0.16, dur=0.45)
        s.loop(f"sig{k}", {"opacity": 0.15}, 0.5, at=1.1 + k * 0.12)

    # Side-view drone upper-left -> darts right cleanly
    drone_svg = (
        '<line x1="130" y1="690" x2="390" y2="690" stroke="#cbd5e1" stroke-width="16" stroke-linecap="round"/>'
        '<rect x="195" y="668" width="130" height="44" rx="16" fill="#1e293b" stroke="#fff" stroke-width="7"/>'
        f'<ellipse cx="150" cy="662" rx="68" ry="14" fill="{HEX_ORANGE}" fill-opacity="0.3" stroke="{HEX_ORANGE}" stroke-width="5"/>'
        f'<ellipse cx="370" cy="662" rx="68" ry="14" fill="{HEX_BLUE}" fill-opacity="0.3" stroke="{HEX_BLUE}" stroke-width="5"/>'
        '<path d="M215 712 L195 755 M305 712 L325 755" stroke="#94a3b8" stroke-width="8" stroke-linecap="round"/>'
    )
    s.group("flyer", drone_svg)
    s.add(f'<path id="{s.id("trail")}" d="M260 690 Q540 660 800 690" fill="none" stroke="{HEX_GREEN}" '
          f'stroke-width="6" stroke-dasharray="600" stroke-dashoffset="600" opacity="0.6"/>')

    # Nudge stick forward (right) -> drone pitches +18 deg and darts right
    s.to("stick", {"x": 26, "y": -10, "rotation": 18, "svgOrigin": "290 1215"}, at=0.45, dur=0.45)
    s.draw("trail", 600, at=0.95, dur=max(1.4, d * 0.45), ease="power2.out")
    s.to("flyer", {"rotation": 18, "svgOrigin": "260 690"}, at=0.8, dur=0.35)
    s.to("flyer", {"x": 540, "y": -20}, at=0.95, dur=max(1.5, d * 0.45), ease="power2.inOut")
    s.to("flyer", {"rotation": 0, "svgOrigin": "260 690"}, at=0.95 + max(1.5, d * 0.45), dur=0.4)
    s.loop("flyer", {"y": -34}, 0.7, at=1.2 + max(1.5, d * 0.45))
    return s.build()


def scene_3(p, d, a, sc):
    """9-14s CURIOSITY_BUILD_UP
    VO: Wait—why doesn't the whole drone spin wildly when its motors rev up?
    Direction: Single spinning rotor causing a drone frame to twist in the opposite direction with a red warning spin arrow.
    """
    s = Scene(p, d, a)
    # Drone frame seen from top-down, spinning uncontrollably counter-clockwise
    frame = (
        '<line x1="370" y1="710" x2="710" y2="1050" stroke="#94a3b8" stroke-width="18" stroke-linecap="round"/>'
        '<line x1="710" y1="710" x2="370" y2="1050" stroke="#94a3b8" stroke-width="18" stroke-linecap="round"/>'
        '<rect x="485" y="825" width="110" height="110" rx="26" fill="#1e293b" stroke="#fff" stroke-width="7"/>'
        f'<circle cx="540" cy="880" r="85" fill="{HEX_BLUE}" fill-opacity="0.16" stroke="{HEX_BLUE}" stroke-width="6"/>'
        '<line x1="465" y1="880" x2="615" y2="880" stroke="#fff" stroke-width="10" stroke-linecap="round"/>'
    )
    s.group("frame", frame)
    # Red curved warning torque arrow around the frame
    s.add(
        f'<g id="{s.id("warnarc")}">'
        f'<path d="M540 600 A280 280 0 1 0 815 840" fill="none" stroke="{HEX_RED}" stroke-width="14" stroke-linecap="round" {s.glow}/>'
        f'<polygon points="815,875 785,820 845,825" fill="{HEX_RED}"/>'
        '</g>'
    )
    s.text("qmark", 540, 1270, "UNCONTROLLED SPIN?", 52, RED, 900)
    s.enter("frame", {"scale": 0.4, "svgOrigin": "540 880"}, at=0.1, dur=0.45)
    s.enter("warnarc", {"scale": 0.7, "svgOrigin": "540 880"}, at=0.35, dur=0.45)
    s.enter("qmark", {"y": 30}, at=0.5, dur=0.4)

    # Frame spins wildly CCW while warning arc pulses
    reps = max(2, int((d - 0.5) / 0.9))
    s.js.append(
        f'tl.to("#{s.id("frame")}",{{"rotation":-360,"svgOrigin":"540 880","duration":0.9,"ease":"none","repeat":{reps}}},0.45);'
    )
    s.loop("warnarc", {"scale": 1.07, "svgOrigin": "540 880"}, 0.45, at=0.7)
    return s.build()


def scene_4(p, d, a, sc):
    """14-23s CORE_EXPLANATION
    VO: Every rotor pushes air down to create upward lift. Two blades spin clockwise, and two spin counter-clockwise, canceling out the twist.
    Direction: Top-down quadcopter with `2` clockwise blue rotors and `2` counter-clockwise green rotors canceling yaw torque while pushing air down.
    """
    s = Scene(p, d, a)
    # Part 1 (top): Side rotor pushing air down -> upward lift
    s.add(
        '<line x1="380" y1="560" x2="700" y2="560" stroke="#fff" stroke-width="12" stroke-linecap="round"/>'
        f'<ellipse cx="540" cy="560" rx="170" ry="28" fill="{HEX_BLUE}" fill-opacity="0.18" stroke="{HEX_BLUE}" stroke-width="5"/>'
    )
    s.arrow("lift", 540, 520, 540, 415, GREEN, 11)
    s.text("liftlbl", 650, 465, "LIFT", 44, GREEN, 900)
    for k, ax in enumerate((450, 540, 630)):
        s.arrow(f"dn{k}", ax, 600, ax, 705, BLUE, 8)
        s.enter(f"dn{k}", {"y": -30}, at=0.2 + k * 0.1, dur=0.4)
        s.loop(f"dn{k}", {"y": 24, "opacity": 0.35}, 0.5, at=0.7 + k * 0.1)
    s.enter("lift", {"y": 40}, at=0.3, dur=0.5)
    s.enter("liftlbl", {"x": -20}, at=0.45, dur=0.4)

    # Part 2 (lower): Top-down X-frame with 2 CW blue + 2 CCW green rotors canceling yaw torque
    s.add(
        '<line x1="330" y1="870" x2="750" y2="1290" stroke="#94a3b8" stroke-width="18" stroke-linecap="round"/>'
        '<line x1="750" y1="870" x2="330" y2="1290" stroke="#94a3b8" stroke-width="18" stroke-linecap="round"/>'
        f'<rect id="{s.id("hub")}" x="455" y="1020" width="170" height="120" rx="28" fill="#1e293b" stroke="#fff" stroke-width="8"/>'
    )
    rotors = (
        (330, 870, True, HEX_BLUE, "CW"),
        (750, 870, False, HEX_GREEN, "CCW"),
        (330, 1290, False, HEX_GREEN, "CCW"),
        (750, 1290, True, HEX_BLUE, "CW"),
    )
    for idx, (cx, cy, cw, col, lbl) in enumerate(rotors):
        s.add(
            f'<circle cx="{cx}" cy="{cy}" r="105" fill="{col}" fill-opacity="0.14" stroke="{col}" stroke-width="6"/>'
            f'<g id="{s.id(f"b{idx}")}">'
            f'<line x1="{cx - 88}" y1="{cy}" x2="{cx + 88}" y2="{cy}" stroke="#fff" stroke-width="10" stroke-linecap="round"/>'
            f'<circle cx="{cx}" cy="{cy}" r="12" fill="{col}"/></g>'
        )
        s.text(f"rl{idx}", cx, cy + 145 if cy > 1080 else cy - 125, lbl, 38, BLUE if cw else GREEN, 900)
        s.enter(f"rl{idx}", {"opacity": 0}, at=2.2 + idx * 0.15, dur=0.35)
        rot = 360 if cw else -360
        reps = max(3, int((d - 1.5) / 0.35))
        s.js.append(
            f'tl.to("#{s.id(f"b{idx}")}",{{"rotation":{rot},"svgOrigin":"{cx} {cy}","duration":0.35,"ease":"none","repeat":{reps}}},1.4);'
        )

    s.text("zero", 540, 1091, "0 TWIST", 28, YEL, 900)
    s.enter("zero", {"scale": 0.4, "svgOrigin": "540 1080"}, at=max(3.5, d * 0.55), dur=0.5, ease="back.out(2)")
    s.loop("hub", {"stroke": HEX_GREEN}, 0.8, at=max(4.0, d * 0.6))
    return s.build()


def scene_5(p, d, a, sc):
    """23-29s THE_BIG_REVEAL
    VO: But here's the twist: to fly forward, it just spins the back two rotors faster.
    Direction: Side-view drone where rear rotors glow orange and spin faster, tilting the frame forward so thrust angles ahead.
    """
    s = Scene(p, d, a)
    # Side-view drone centered at (470, 880)
    drone = (
        '<line x1="250" y1="880" x2="690" y2="880" stroke="#cbd5e1" stroke-width="18" stroke-linecap="round"/>'
        '<rect x="395" y="852" width="150" height="56" rx="18" fill="#1e293b" stroke="#fff" stroke-width="7"/>'
        '<path d="M415 908 L390 960 M525 908 L550 960" stroke="#94a3b8" stroke-width="9" stroke-linecap="round"/>'
        f'<ellipse id="{s.id("rear")}" cx="275" cy="846" rx="95" ry="20" fill="{HEX_BLUE}" fill-opacity="0.25" stroke="{HEX_BLUE}" stroke-width="6"/>'
        f'<ellipse id="{s.id("front")}" cx="665" cy="846" rx="95" ry="20" fill="{HEX_BLUE}" fill-opacity="0.25" stroke="{HEX_BLUE}" stroke-width="6"/>'
        f'<line id="{s.id("rb")}" x1="190" y1="846" x2="360" y2="846" stroke="#fff" stroke-width="9" stroke-linecap="round"/>'
        f'<line id="{s.id("fb")}" x1="580" y1="846" x2="750" y2="846" stroke="#fff" stroke-width="9" stroke-linecap="round"/>'
        # Thrust vector arrow attached to drone
        f'<g id="{s.id("tvec")}">'
        f'<line x1="470" y1="850" x2="470" y2="630" stroke="{HEX_GREEN}" stroke-width="11" stroke-linecap="round"/>'
        f'<polygon points="470,595 445,645 495,645" fill="{HEX_GREEN}"/></g>'
    )
    s.group("d5", drone)
    s.text("rearl", 275, 760, "FAST", 48, ORANGE, 900)
    s.set("rearl", {"opacity": 0}, 0)
    s.arrow("fwd", 550, 720, 840, 720, YEL, 12)
    s.set("fwd", {"opacity": 0}, 0)

    s.enter("d5", {"y": 40}, at=0.1, dur=0.45)
    # Rear rotor boosts orange and spins fast
    s.to("rear", {"fill": HEX_ORANGE, "stroke": HEX_ORANGE, "scale": 1.15, "svgOrigin": "275 846"}, at=0.9, dur=0.4)
    s.to("rearl", {"opacity": 1}, at=1.0, dur=0.3)
    # Tilt drone forward +20 deg and glide right
    s.to("d5", {"rotation": 20, "svgOrigin": "470 880"}, at=1.3, dur=0.6, ease="power2.inOut")
    s.to("d5", {"x": 160, "y": -30}, at=1.9, dur=max(1.8, d - 2.1), ease="power2.out")
    s.enter("fwd", {"x": -60}, at=1.8, dur=0.45)
    s.loop("fwd", {"x": 35}, 0.55, at=2.3)
    return s.build()


def scene_6(p, d, a, sc):
    """29-34s REAL_WORLD_APPLICATION
    VO: Onboard sensors tweak all 4 motors hundreds of times a second to stay level.
    Direction: Drone buffeted by a wind gust while an onboard sensor chip flashes and re-balances all `4` motor thrust bars.
    """
    s = Scene(p, d, a)
    # Wind gust lines from left
    for i, yy in enumerate((620, 680, 740)):
        s.add(f'<path id="{s.id(f"w{i}")}" d="M90 {yy} Q220 {yy - 24} 330 {yy}" fill="none" '
              f'stroke="{HEX_BLUE}" stroke-width="8" stroke-linecap="round" opacity="0"/>')
        s.from_to(f"w{i}", {"x": -80, "opacity": 0}, {"x": 70, "opacity": 0.9}, at=0.15 + i * 0.08, dur=0.55)
        s.to(f"w{i}", {"x": 150, "opacity": 0}, at=0.8 + i * 0.08, dur=0.4)

    # Drone + glowing sensor chip
    drone = (
        '<line x1="310" y1="710" x2="770" y2="710" stroke="#cbd5e1" stroke-width="18" stroke-linecap="round"/>'
        '<rect x="445" y="675" width="190" height="70" rx="22" fill="#1e293b" stroke="#fff" stroke-width="7"/>'
        f'<rect id="{s.id("chip")}" x="505" y="690" width="70" height="40" rx="8" fill="{HEX_YEL}" {s.glow}/>'
        f'<ellipse cx="330" cy="680" rx="80" ry="16" fill="{HEX_GREEN}" fill-opacity="0.25" stroke="{HEX_GREEN}" stroke-width="5"/>'
        f'<ellipse cx="750" cy="680" rx="80" ry="16" fill="{HEX_GREEN}" fill-opacity="0.25" stroke="{HEX_GREEN}" stroke-width="5"/>'
    )
    s.group("d6", drone)
    s.text("imu", 540, 610, "SENSOR CHIP", 42, YEL, 900)
    s.enter("imu", {"opacity": 0}, at=0.5, dur=0.3)

    # 4 motor thrust bars at bottom
    bar_x = (240, 440, 640, 840)
    for i, bx in enumerate(bar_x):
        s.add(f'<rect x="{bx - 36}" y="1020" width="72" height="240" rx="14" fill="rgba(255,255,255,0.08)" stroke="#475569" stroke-width="4"/>'
              f'<rect id="{s.id(f"m{i}")}" x="{bx - 26}" y="1032" width="52" height="216" rx="10" fill="{HEX_GREEN}"/>')
        s.text(f"ml{i}", bx, 1310, f"M{i + 1}", 38, WHITE, 800)
        s.set(f"m{i}", {"scaleY": 0.55, "transformOrigin": "50% 100%"}, 0)

    # Buffeted tilt -> sensor flashes -> bars adjust unevenly -> drone levels out
    s.to("d6", {"rotation": -14, "svgOrigin": "540 710"}, at=0.3, dur=0.35)
    s.loop("chip", {"opacity": 0.25}, 0.14, at=0.55, until=d - 0.3)
    s.to("m0", {"scaleY": 0.92, "fill": HEX_ORANGE, "transformOrigin": "50% 100%"}, at=0.6, dur=0.25)
    s.to("m1", {"scaleY": 0.85, "fill": HEX_ORANGE, "transformOrigin": "50% 100%"}, at=0.6, dur=0.25)
    s.to("m2", {"scaleY": 0.35, "fill": HEX_BLUE, "transformOrigin": "50% 100%"}, at=0.6, dur=0.25)
    s.to("m3", {"scaleY": 0.40, "fill": HEX_BLUE, "transformOrigin": "50% 100%"}, at=0.6, dur=0.25)
    # Re-balance level
    t_bal = max(1.3, d * 0.45)
    s.to("d6", {"rotation": 0, "svgOrigin": "540 710"}, at=t_bal, dur=0.55, ease="back.out(1.6)")
    for i in range(4):
        s.to(f"m{i}", {"scaleY": 0.62, "fill": HEX_GREEN, "transformOrigin": "50% 100%"}, at=t_bal, dur=0.45)
        s.loop(f"m{i}", {"scaleY": 0.66, "transformOrigin": "50% 100%"}, 0.22, at=t_bal + 0.5)
    return s.build()


def scene_7(p, d, a, sc):
    """34-38s STRONG_CLOSING
    VO: Four blades, zero wings—just balanced air and torque.
    Direction: Next-episode card.
    """
    s = Scene(p, d, a)
    # Clean balanced quadcopter emblem
    emblem = (
        '<line x1="390" y1="640" x2="690" y2="940" stroke="#cbd5e1" stroke-width="16" stroke-linecap="round"/>'
        '<line x1="690" y1="640" x2="390" y2="940" stroke="#cbd5e1" stroke-width="16" stroke-linecap="round"/>'
        '<rect x="485" y="735" width="110" height="110" rx="26" fill="#1e293b" stroke="#fff" stroke-width="7"/>'
        f'<circle cx="390" cy="640" r="68" fill="{HEX_BLUE}" fill-opacity="0.2" stroke="{HEX_BLUE}" stroke-width="6"/>'
        f'<circle cx="690" cy="640" r="68" fill="{HEX_GREEN}" fill-opacity="0.2" stroke="{HEX_GREEN}" stroke-width="6"/>'
        f'<circle cx="390" cy="940" r="68" fill="{HEX_GREEN}" fill-opacity="0.2" stroke="{HEX_GREEN}" stroke-width="6"/>'
        f'<circle cx="690" cy="940" r="68" fill="{HEX_BLUE}" fill-opacity="0.2" stroke="{HEX_BLUE}" stroke-width="6"/>'
    )
    s.group("emblem", emblem)
    s.enter("emblem", {"scale": 0.5, "svgOrigin": "540 790"}, at=0.1, dur=0.5, ease="back.out(1.7)")
    s.loop("emblem", {"y": -14}, 0.9, at=0.6)

    s.text("tag", 540, 1110, "BALANCED THRUST", 48, YEL, 900)
    s.enter("tag", {"y": 25}, at=0.35, dur=0.45)

    # Next-episode card
    s.add(f'<rect id="{s.id("card")}" x="210" y="1210" width="660" height="130" rx="28" '
          f'fill="rgba(255,255,255,0.08)" stroke="rgba(255,255,255,0.35)" stroke-width="4"/>')
    s.text("nxt", 540, 1290, "NEXT: GPS", 42, WHITE, 800)
    s.enter("card", {"y": 35}, at=0.6, dur=0.45)
    s.enter("nxt", {"y": 35}, at=0.7, dur=0.45)
    return s.build()
