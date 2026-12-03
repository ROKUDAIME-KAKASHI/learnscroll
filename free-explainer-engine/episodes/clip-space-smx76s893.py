"""Bespoke animations for clip-space-smx76s893: What Are White Holes?

One function per scene, written from that scene's visual direction. Kit and rules: engine/visuals/kit.py
"""
from engine.visuals.kit import BLUE, GREEN, ORANGE, RED, WHITE, YEL, Scene, math  # noqa: F401

CYAN = (56, 189, 248)


def _starfield(s: Scene, count: int = 18, y_min: int = 440, y_max: int = 1400):
    """Deterministic twinkling background stars."""
    for i in range(count):
        sx = 80 + ((i * 193 + 47) % 920)
        sy = y_min + ((i * 271 + 83) % (y_max - y_min))
        sr = 2.5 + (i % 3) * 1.4
        s.add(f'<circle id="{s.id(f"st{i}")}" cx="{sx}" cy="{sy}" r="{sr:.1f}" fill="rgba(226,232,240,0.65)"/>')
        s.loop(f"st{i}", {"opacity": 0.2}, cycle=0.7 + (i % 4) * 0.25, at=0.1 * (i % 5))


def scene_1(p, d, a, sc):
    """0-4s HOOK
    VO: You can never enter a white hole—it's the exact opposite of a black hole.
    Direction: A dark black hole pulling light inward flips across a glowing divide into a bright white hole blasting rays outward.
    """
    s = Scene(p, d, a)
    cx, wy, by = 540, 650, 1210

    # Glowing mirror divide
    s.add(f'<line id="{s.id("div")}" x1="120" y1="935" x2="960" y2="935" stroke="{s.rgb(CYAN)}" stroke-width="4" stroke-dasharray="16 12" {s.glow}/>')
    s.enter("div", {"scaleX": 0, "transformOrigin": "50% 50%"}, at=0.05, dur=0.5)

    # Top: White hole blasting rays outward
    s.text("wl", cx, 485, "WHITE HOLE", 36, CYAN, 800)
    s.enter("wl", {"y": -20}, at=0.2, dur=0.4)
    s.add(f'<circle id="{s.id("wh-aura")}" cx="{cx}" cy="{wy}" r="145" fill="{s.rgba(CYAN, 0.22)}" {s.glow}/>')
    s.add(f'<circle id="{s.id("wh-core")}" cx="{cx}" cy="{wy}" r="74" fill="#ffffff" stroke="{s.rgb(CYAN)}" stroke-width="8" {s.glow}/>')
    s.enter("wh-aura", {"scale": 0.2, "svgOrigin": f"{cx} {wy}"}, at=0.1, dur=0.5, ease="back.out(1.6)")
    s.enter("wh-core", {"scale": 0.2, "svgOrigin": f"{cx} {wy}"}, at=0.1, dur=0.5, ease="back.out(1.8)")
    s.loop("wh-aura", {"scale": 1.18, "opacity": 0.45, "svgOrigin": f"{cx} {wy}"}, cycle=0.75, at=0.6)

    for i in range(8):
        ang = i * math.pi / 4
        x1, y1 = cx + 82 * math.cos(ang), wy + 82 * math.sin(ang)
        x2, y2 = cx + 215 * math.cos(ang), wy + 215 * math.sin(ang)
        s.add(f'<line id="{s.id(f"wray{i}")}" x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
              f'stroke="#ffffff" stroke-width="6" stroke-linecap="round" {s.glow}/>')
        dx, dy = 45 * math.cos(ang), 45 * math.sin(ang)
        s.from_to(f"wray{i}", {"x": -dx * 0.6, "y": -dy * 0.6, "opacity": 0},
                  {"x": dx, "y": dy, "opacity": 1, "repeat": 2, "yoyo": False},
                  at=0.25 + (i % 2) * 0.12, dur=max(0.9, (d - 0.3) / 2.2), ease="power2.out")

    # Bottom: Black hole pulling light inward
    s.text("bl", cx, 1425, "BLACK HOLE", 36, ORANGE, 800)
    s.enter("bl", {"y": 20}, at=0.15, dur=0.4)
    s.add(f'<circle id="{s.id("bh-ring")}" cx="{cx}" cy="{by}" r="128" fill="none" stroke="{s.rgb(ORANGE)}" stroke-width="10" stroke-dasharray="44 18" {s.glow}/>')
    s.add(f'<circle id="{s.id("bh-core")}" cx="{cx}" cy="{by}" r="82" fill="#020617" stroke="{s.rgb(RED)}" stroke-width="5"/>')
    s.enter("bh-ring", {"scale": 0.4, "svgOrigin": f"{cx} {by}"}, at=0.05, dur=0.45)
    s.enter("bh-core", {"scale": 0.4, "svgOrigin": f"{cx} {by}"}, at=0.05, dur=0.45)
    s.to("bh-ring", {"rotation": 360, "svgOrigin": f"{cx} {by}"}, at=0.1, dur=max(2.0, d), ease="none")

    for i in range(8):
        ang = i * math.pi / 4 + 0.2
        px, py = cx + 220 * math.cos(ang), by + 220 * math.sin(ang)
        s.add(f'<circle id="{s.id(f"bin{i}")}" cx="{px:.1f}" cy="{py:.1f}" r="9" fill="{s.rgb(YEL)}" {s.glow}/>')
        dx, dy = -150 * math.cos(ang), -150 * math.sin(ang)
        s.from_to(f"bin{i}", {"x": 0, "y": 0, "opacity": 0.9},
                  {"x": dx, "y": dy, "opacity": 0, "repeat": 2},
                  at=0.2 + (i % 3) * 0.15, dur=max(0.9, (d - 0.3) / 2.2), ease="power2.in")
    return s.build()


def scene_2(p, d, a, sc):
    """4-9s RELATABLE_CONNECTION
    VO: Picture a one-way exit door you can only burst out of, never walk back inside.
    Direction: A glowing one-way exit door pushes particles outward with green arrows while bouncing incoming particles back off a red barrier.
    """
    s = Scene(p, d, a)
    s.text("badge", 540, 495, "ONE-WAY EXIT", 46, GREEN, 900)
    s.enter("badge", {"scale": 0.6, "svgOrigin": "540 495"}, at=0.1, dur=0.4, ease="back.out(2)")

    # Door frame in center
    s.add('<rect x="508" y="570" width="64" height="720" rx="16" fill="rgba(255,255,255,0.08)" stroke="rgba(255,255,255,0.85)" stroke-width="7"/>')
    s.add(f'<rect id="{s.id("door-glow")}" x="518" y="590" width="44" height="680" rx="10" fill="{s.rgba(GREEN, 0.35)}" {s.glow}/>')
    s.add(f'<line id="{s.id("barrier")}" x1="588" y1="585" x2="588" y2="1275" stroke="{s.rgb(RED)}" stroke-width="10" stroke-linecap="round" opacity="0.35" {s.glow}/>')
    s.loop("door-glow", {"opacity": 0.8}, cycle=0.6, at=0.2)

    s.text("in-lbl", 290, 1365, "INSIDE", 34, WHITE, 700)
    s.text("out-lbl", 790, 1365, "OUTSIDE", 34, GREEN, 700)

    # Green outward arrows & bursting particles (left -> right)
    for k, yy in enumerate((690, 930, 1170)):
        s.arrow(f"ga{k}", 200, yy, 460, yy, color=GREEN, width=10)
        s.enter(f"ga{k}", {"x": -60}, at=0.2 + k * 0.1, dur=0.4)
        s.loop(f"ga{k}", {"x": 28}, cycle=0.55, at=0.6 + k * 0.1)

    for i in range(5):
        py = 650 + i * 140
        s.add(f'<circle id="{s.id(f"outp{i}")}" cx="190" cy="{py}" r="16" fill="{s.rgb(GREEN)}" {s.glow}/>')
        s.from_to(f"outp{i}", {"x": 0, "opacity": 0},
                  {"x": 690, "opacity": 1, "repeat": 2},
                  at=0.35 + i * 0.22, dur=max(1.1, d * 0.35), ease="power2.out")

    # Incoming particles bouncing off the red barrier (right -> barrier -> bounce back)
    for j, py in enumerate((760, 1000, 1210)):
        s.add(f'<circle id="{s.id(f"inp{j}")}" cx="900" cy="{py}" r="16" fill="{s.rgb(RED)}" {s.glow}/>')
        t0 = 0.8 + j * (d * 0.2)
        if t0 < d - 0.6:
            s.from_to(f"inp{j}", {"x": 0, "opacity": 1}, {"x": -290, "opacity": 1}, at=t0, dur=0.45, ease="power2.in")
            s.to(f"barrier", {"opacity": 1, "strokeWidth": 18}, at=t0 + 0.43, dur=0.12)
            s.to(f"barrier", {"opacity": 0.35, "strokeWidth": 10}, at=t0 + 0.58, dur=0.25)
            s.to(f"inp{j}", {"x": -60, "opacity": 0.4}, at=t0 + 0.46, dur=0.5, ease="power2.out")
    return s.build()


def scene_3(p, d, a, sc):
    """9-14s CURIOSITY_BUILD_UP
    VO: If Einstein's gravity equations predict white holes, why haven't astronomers spotted a single one yet?
    Direction: A telescope sweeps across a starfield as a `0` confirmed sightings counter holds steady beside a pulsing question mark.
    """
    s = Scene(p, d, a)
    _starfield(s, count=20, y_min=450, y_max=1350)

    # Telescope sweep beam + telescope body at bottom-left
    tx, ty = 270, 1140
    s.add(f'<g id="{s.id("beam")}">'
          f'<polygon points="{tx},{ty} {tx + 540},{ty - 420} {tx + 660},{ty - 160}" fill="{s.rgba(CYAN, 0.16)}"/>'
          f'</g>')
    s.add(f'<g id="{s.id("scope")}">'
          f'<rect x="{tx - 40}" y="{ty - 26}" width="170" height="52" rx="14" transform="rotate(-28 {tx} {ty})" fill="#e2e8f0" stroke="{s.rgb(CYAN)}" stroke-width="5"/>'
          f'<circle cx="{tx + 108}" cy="{ty - 58}" r="24" fill="{s.rgb(CYAN)}" opacity="0.8"/>'
          f'</g>')
    # Tripod
    s.add(f'<line x1="{tx}" y1="{ty + 18}" x2="{tx - 75}" y2="{ty + 190}" stroke="#94a3b8" stroke-width="10" stroke-linecap="round"/>'
          f'<line x1="{tx}" y1="{ty + 18}" x2="{tx + 75}" y2="{ty + 190}" stroke="#94a3b8" stroke-width="10" stroke-linecap="round"/>')

    s.enter("scope", {"scale": 0.6, "svgOrigin": f"{tx} {ty}"}, at=0.1, dur=0.5)
    s.enter("beam", {"opacity": 0}, at=0.25, dur=0.4)
    s.loop("scope", {"rotation": 18, "svgOrigin": f"{tx} {ty}"}, cycle=1.3, at=0.5)
    s.loop("beam", {"rotation": 18, "svgOrigin": f"{tx} {ty}"}, cycle=1.3, at=0.5)

    # 0 confirmed sightings box on upper-right
    s.add(f'<rect id="{s.id("box")}" x="610" y="510" width="340" height="220" rx="28" fill="rgba(15,23,42,0.75)" stroke="{s.rgb(CYAN)}" stroke-width="5" stroke-dasharray="14 10"/>')
    s.text("zero", 780, 625, "0", 112, WHITE, 900)
    s.text("conf", 780, 695, "CONFIRMED", 30, CYAN, 700)
    s.enter("box", {"scale": 0.7, "svgOrigin": "780 620"}, at=0.3, dur=0.5)
    s.enter("zero", {"opacity": 0}, at=0.5, dur=0.4)

    # Pulsing question mark
    s.text("qmark", 780, 960, "?", 190, YEL, 900)
    s.enter("qmark", {"scale": 0.2, "svgOrigin": "780 910"}, at=0.9, dur=0.5, ease="back.out(2.5)")
    s.loop("qmark", {"scale": 1.14, "svgOrigin": "780 910"}, cycle=0.65, at=1.5)
    return s.build()


def scene_4(p, d, a, sc):
    """14-23s CORE_EXPLANATION
    VO: Flip time backward on a black hole. Instead of pulling light and stars inward, its event horizon blasts matter outward—nothing can fall in.
    Direction: A time-reversal dial spins from `+t` to `-t`, reversing inward-spiraling stars and light into an outward-erupting white event horizon.
    """
    s = Scene(p, d, a)
    cx, cy = 540, 1020
    t_flip = d * 0.34

    # Time-reversal dial at top
    s.add('<circle cx="540" cy="560" r="95" fill="rgba(15,23,42,0.85)" stroke="rgba(255,255,255,0.7)" stroke-width="6"/>')
    s.text("pt", 405, 575, "+t", 48, ORANGE, 900)
    s.text("mt", 675, 575, "−t", 48, CYAN, 900)
    s.add(f'<line id="{s.id("needle")}" x1="540" y1="560" x2="480" y2="510" stroke="{s.rgb(YEL)}" stroke-width="10" stroke-linecap="round"/>')
    s.add('<circle cx="540" cy="560" r="12" fill="#fff"/>')
    s.to("needle", {"rotation": 100, "svgOrigin": "540 560"}, at=t_flip - 0.3, dur=0.7, ease="back.out(1.6)")

    # Central event horizon: starts dark black hole, flips to bright white hole
    s.add(f'<circle id="{s.id("eh-aura")}" cx="{cx}" cy="{cy}" r="185" fill="{s.rgba(ORANGE, 0.2)}" {s.glow}/>')
    s.add(f'<circle id="{s.id("eh")}" cx="{cx}" cy="{cy}" r="115" fill="#020617" stroke="{s.rgb(ORANGE)}" stroke-width="8"/>')
    s.to("eh", {"fill": "#ffffff", "stroke": s.rgb(CYAN), "scale": 1.12, "svgOrigin": f"{cx} {cy}"}, at=t_flip, dur=0.55, ease="power3.out")
    s.to("eh-aura", {"fill": s.rgba(CYAN, 0.38), "scale": 1.35, "svgOrigin": f"{cx} {cy}"}, at=t_flip, dur=0.6)
    s.loop("eh-aura", {"scale": 1.5, "opacity": 0.45, "svgOrigin": f"{cx} {cy}"}, cycle=0.8, at=t_flip + 0.65)

    # 10 stars/light packets: spiral inward before t_flip, then blast outward after t_flip
    for i in range(10):
        ang = i * (2 * math.pi / 10)
        ox, oy = cx + 340 * math.cos(ang), cy + 340 * math.sin(ang)
        ix, iy = cx + 125 * math.cos(ang + 0.6), cy + 125 * math.sin(ang + 0.6)
        s.add(f'<circle id="{s.id(f"star{i}")}" cx="{ox:.1f}" cy="{oy:.1f}" r="13" fill="{s.rgb(YEL)}" {s.glow}/>')
        # Inward pull
        s.to(f"star{i}", {"x": ix - ox, "y": iy - oy, "opacity": 0.7}, at=0.15 + (i % 3) * 0.1, dur=t_flip * 0.78, ease="power2.in")
        # Outward blast after time flip
        bx, by = cx + 410 * math.cos(ang), cy + 410 * math.sin(ang)
        s.to(f"star{i}", {"x": bx - ox, "y": by - oy, "fill": "#ffffff", "opacity": 1, "scale": 1.3},
             at=t_flip + 0.25 + (i % 3) * 0.12, dur=max(1.2, d * 0.35), ease="power2.out")

    # Stray test particle deflected at the end to show "nothing can fall in"
    s.add(f'<circle id="{s.id("testp")}" cx="150" cy="760" r="15" fill="{s.rgb(RED)}" {s.glow}/>')
    s.set("testp", {"opacity": 0}, 0)
    s.to("testp", {"opacity": 1}, at=d * 0.62, dur=0.15)
    s.to("testp", {"x": 220, "y": 140}, at=d * 0.65, dur=d * 0.16, ease="power2.in")
    s.to("testp", {"x": 30, "y": -40, "opacity": 0.3}, at=d * 0.82, dur=d * 0.16, ease="power2.out")
    return s.build()


def scene_5(p, d, a, sc):
    """23-29s THE_BIG_REVEAL
    VO: But here's the twist: even one stray particle falling toward a white hole collapses it instantly.
    Direction: A single stray blue particle drifts toward the glowing white horizon, triggering a shockwave that collapses it into a dark black hole.
    """
    s = Scene(p, d, a)
    cx, cy = 540, 940
    t_hit = d * 0.50

    # White hole glowing at center
    s.add(f'<circle id="{s.id("aura")}" cx="{cx}" cy="{cy}" r="220" fill="{s.rgba(CYAN, 0.24)}" {s.glow}/>')
    s.add(f'<circle id="{s.id("core")}" cx="{cx}" cy="{cy}" r="125" fill="#ffffff" stroke="{s.rgb(CYAN)}" stroke-width="10" {s.glow}/>')
    s.loop("aura", {"scale": 1.12, "svgOrigin": f"{cx} {cy}"}, cycle=0.55, at=0.0, until=t_hit)

    # Outward rays that snap off on collapse
    for i in range(8):
        ang = i * math.pi / 4
        x1, y1 = cx + 140 * math.cos(ang), cy + 140 * math.sin(ang)
        x2, y2 = cx + 260 * math.cos(ang), cy + 260 * math.sin(ang)
        s.add(f'<line id="{s.id(f"ray{i}")}" x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#fff" stroke-width="6" stroke-linecap="round"/>')
        s.to(f"ray{i}", {"opacity": 0, "scale": 0.3, "svgOrigin": f"{cx} {cy}"}, at=t_hit, dur=0.25)

    # Single stray blue particle drifting inward
    s.add(f'<circle id="{s.id("stray")}" cx="150" cy="540" r="18" fill="{s.rgb(BLUE)}" stroke="#fff" stroke-width="4" {s.glow}/>')
    s.text("plbl", 180, 490, "1 PARTICLE", 30, BLUE, 800)
    s.enter("stray", {"scale": 0.2, "svgOrigin": "150 540"}, at=0.1, dur=0.3)
    s.to("stray", {"x": cx - 150 - 70, "y": cy - 540 - 70}, at=0.3, dur=t_hit - 0.3, ease="power1.in")
    s.to("stray", {"x": cx - 150, "y": cy - 540, "opacity": 0, "scale": 0.2}, at=t_hit, dur=0.18)
    s.to("plbl", {"opacity": 0}, at=t_hit - 0.2, dur=0.25)

    # Shockwave + collapse into dark black hole
    s.add(f'<circle id="{s.id("shock")}" cx="{cx}" cy="{cy}" r="130" fill="none" stroke="{s.rgb(RED)}" stroke-width="14" opacity="0" {s.glow}/>')
    s.from_to("shock", {"scale": 0.9, "opacity": 1, "svgOrigin": f"{cx} {cy}"},
              {"scale": 2.9, "opacity": 0, "svgOrigin": f"{cx} {cy}"}, at=t_hit, dur=0.75, ease="power2.out")
    s.to("core", {"fill": "#020617", "stroke": s.rgb(RED), "scale": 0.72, "svgOrigin": f"{cx} {cy}"},
         at=t_hit, dur=0.35, ease="power3.in")
    s.to("aura", {"fill": s.rgba(RED, 0.22), "scale": 0.85, "svgOrigin": f"{cx} {cy}"}, at=t_hit, dur=0.4)
    s.loop("aura", {"scale": 0.72, "opacity": 0.5, "svgOrigin": f"{cx} {cy}"}, cycle=0.5, at=t_hit + 0.45)
    return s.build()


def scene_6(p, d, a, sc):
    """29-34s REAL_WORLD_APPLICATION
    VO: Still, some physicists think dying black holes might quantum-bounce into tiny white holes.
    Direction: A shrinking black hole compresses down to the Planck scale and rebounds in a bright quantum bounce, releasing trapped light outward.
    """
    s = Scene(p, d, a)
    cx, cy = 540, 910
    t_bounce = d * 0.48

    # Shrinking black hole -> tiny Planck dot -> quantum bounce into white hole
    s.add(f'<circle id="{s.id("ring")}" cx="{cx}" cy="{cy}" r="220" fill="none" stroke="{s.rgb(ORANGE)}" stroke-width="8" stroke-dasharray="28 16" opacity="0.6"/>')
    s.add(f'<circle id="{s.id("bh")}" cx="{cx}" cy="{cy}" r="180" fill="#020617" stroke="{s.rgb(ORANGE)}" stroke-width="8"/>')
    s.text("planck", cx, 1140, "PLANCK SCALE", 34, CYAN, 800)
    s.set("planck", {"opacity": 0}, 0)

    # Compress down
    s.to("ring", {"scale": 0.12, "opacity": 0.15, "svgOrigin": f"{cx} {cy}"}, at=0.15, dur=t_bounce - 0.2, ease="power2.in")
    s.to("bh", {"scale": 0.1, "fill": s.rgb(CYAN), "stroke": "#ffffff", "svgOrigin": f"{cx} {cy}"},
         at=0.15, dur=t_bounce - 0.15, ease="power2.in")
    s.to("planck", {"opacity": 1}, at=t_bounce - 0.25, dur=0.25)

    # Quantum bounce!
    s.add(f'<circle id="{s.id("qflash")}" cx="{cx}" cy="{cy}" r="90" fill="none" stroke="{s.rgb(CYAN)}" stroke-width="14" opacity="0" {s.glow}/>')
    s.from_to("qflash", {"scale": 0.2, "opacity": 1, "svgOrigin": f"{cx} {cy}"},
              {"scale": 3.4, "opacity": 0, "svgOrigin": f"{cx} {cy}"}, at=t_bounce, dur=0.8, ease="power2.out")
    s.to("bh", {"scale": 0.48, "fill": "#ffffff", "stroke": s.rgb(CYAN), "svgOrigin": f"{cx} {cy}"},
         at=t_bounce, dur=0.45, ease="back.out(2.2)")
    s.loop("bh", {"scale": 0.54, "svgOrigin": f"{cx} {cy}"}, cycle=0.5, at=t_bounce + 0.5)

    # Releasing trapped light outward
    for i in range(8):
        ang = i * math.pi / 4
        s.add(f'<circle id="{s.id(f"qp{i}")}" cx="{cx}" cy="{cy}" r="11" fill="{s.rgb(YEL)}" opacity="0" {s.glow}/>')
        dx, dy = 340 * math.cos(ang), 340 * math.sin(ang)
        s.from_to(f"qp{i}", {"x": 0, "y": 0, "opacity": 1},
                  {"x": dx, "y": dy, "opacity": 0.9, "scale": 1.3},
                  at=t_bounce + 0.1 + (i % 2) * 0.08, dur=max(1.0, d - t_bounce - 0.2), ease="power2.out")
    return s.build()


def scene_7(p, d, a, sc):
    """34-38s STRONG_CLOSING
    VO: White holes are gravity's mirror—where nothing enters, and everything bursts free.
    Direction: A black hole and white hole mirror each other across curved spacetime, fading into a next-episode card.
    """
    s = Scene(p, d, a)
    # Curved spacetime funnel bridging left (black hole) and right (white hole)
    s.add(f'<g id="{s.id("bridge")}">'
          f'<path d="M120 650 Q540 820 960 650" fill="none" stroke="rgba(148,163,184,0.45)" stroke-width="5"/>'
          f'<path d="M120 1050 Q540 880 960 1050" fill="none" stroke="rgba(148,163,184,0.45)" stroke-width="5"/>'
          f'<line x1="540" y1="540" x2="540" y2="1140" stroke="{s.rgb(CYAN)}" stroke-width="4" stroke-dasharray="12 10" {s.glow}/>'
          f'</g>')

    # Left: Black hole + inward dot
    s.add(f'<circle id="{s.id("lbh")}" cx="260" cy="850" r="85" fill="#020617" stroke="{s.rgb(ORANGE)}" stroke-width="8"/>')
    s.add(f'<circle id="{s.id("ldot")}" cx="95" cy="850" r="12" fill="{s.rgb(ORANGE)}" {s.glow}/>')
    s.loop("ldot", {"x": 85, "opacity": 0.2}, cycle=0.75, at=0.1)

    # Right: White hole + outward dot
    s.add(f'<circle id="{s.id("rwh")}" cx="820" cy="850" r="85" fill="#ffffff" stroke="{s.rgb(CYAN)}" stroke-width="8" {s.glow}/>')
    s.add(f'<circle id="{s.id("rdot")}" cx="905" cy="850" r="12" fill="{s.rgb(CYAN)}" {s.glow}/>')
    s.loop("rdot", {"x": 95, "opacity": 0.2}, cycle=0.75, at=0.1)

    # Fade into next-episode card
    s.add(f'<g id="{s.id("card")}">'
          f'<rect x="170" y="1175" width="740" height="190" rx="28" fill="rgba(15,23,42,0.88)" stroke="{s.rgb(CYAN)}" stroke-width="5"/>'
          f'</g>')
    s.text("nxt-lbl", 540, 1245, "NEXT EPISODE", 30, CYAN, 800)
    s.text("nxt-ttl", 540, 1315, "INSIDE BLACK HOLES", 36, WHITE, 900)
    for k in ("card", "nxt-lbl", "nxt-ttl"):
        s.enter(k, {"y": 35}, at=max(0.4, d * 0.45), dur=0.55)
    return s.build()
