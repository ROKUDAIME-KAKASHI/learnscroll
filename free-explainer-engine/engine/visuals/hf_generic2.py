"""More script-driven animations: morphs, artworks, doors, networks, vehicles in motion,
scale rulers and icon bursts. Same (p, d, a, scene) -> (markup, css, js) contract."""
import math
import re

from engine.visuals.hf_archetypes import _follow, _poly_path, _reps, _rgb, _rgba, _svg, _t, icon, pick_icon
from engine.visuals.hf_generic import BLUE, GREEN, ORANGE, RED, YEL, _P, _counter, _icons, _rnd, _tag


def morph(p, d, a, scene):
    """Object A dissolves in a swirl of particles and re-forms as object B ("X morphing into Y")."""
    P = _P(scene)
    ics = (P.get("morph_icons") or _icons(scene, 2))[:2]
    if len(ics) < 2:
        ics = (ics + ["bulb", "check"])[:2]
    cx, cy = 540, 880
    rnd = _rnd(p)
    inner = [f'<circle id="{p}-halo" cx="{cx}" cy="{cy}" r="230" fill="{_rgba(a, 0.12)}"/>',
             f'<g id="{p}-A">' + icon(ics[0], f"{p}-ai", cx, cy, 300, (148, 163, 184)) + "</g>",
             f'<g id="{p}-B" opacity="0">' + icon(ics[1], f"{p}-bi", cx, cy, 320, a) + "</g>"]
    t_m = max(1.0, d * 0.4)
    js = [f'tl.fromTo("#{p}-A",{{opacity:0,scale:0.6,svgOrigin:"{cx} {cy}"}},{{opacity:1,scale:1,svgOrigin:"{cx} {cy}",duration:0.5,ease:"back.out(2)"}},0.1);',
          f'tl.to("#{p}-A",{{opacity:0,scale:0.2,rotation:-120,svgOrigin:"{cx} {cy}",duration:0.6,ease:"power2.in"}},{t_m:.2f});',
          f'tl.fromTo("#{p}-B",{{opacity:0,scale:0.2,rotation:120,svgOrigin:"{cx} {cy}"}},{{opacity:1,scale:1,rotation:0,svgOrigin:"{cx} {cy}",duration:0.7,ease:"back.out(2)"}},{t_m + 0.5:.2f});',
          f'tl.to("#{p}-B",{{y:-14,duration:0.9,yoyo:true,ease:"sine.inOut",repeat:{_reps(max(0.5, d - t_m - 1.3), 0.9) | 1}}},{t_m + 1.2:.2f});',
          f'tl.fromTo("#{p}-halo",{{scale:0.8,svgOrigin:"{cx} {cy}"}},{{scale:1.3,svgOrigin:"{cx} {cy}",duration:0.6,yoyo:true,repeat:1}},{t_m + 0.3:.2f});']
    for k in range(28):
        ang = k / 28 * 2 * math.pi
        r0, r1 = rnd.uniform(60, 150), rnd.uniform(220, 340)
        inner.append(f'<circle id="{p}-q{k}" cx="{cx}" cy="{cy}" r="{rnd.uniform(5, 11):.0f}" fill="{_rgb(a if k % 2 else YEL)}" opacity="0"/>')
        js.append(f'tl.fromTo("#{p}-q{k}",{{x:{r0 * math.cos(ang):.0f},y:{r0 * math.sin(ang):.0f},opacity:0}},'
                  f'{{x:{r1 * math.cos(ang + 1.6):.0f},y:{r1 * math.sin(ang + 1.6):.0f},opacity:1,duration:0.5,ease:"power2.out"}},{t_m + 0.1:.2f});')
        js.append(f'tl.to("#{p}-q{k}",{{x:0,y:0,opacity:0,duration:0.5,ease:"power2.in"}},{t_m + 0.6:.2f});')
    return _svg(p, "".join(inner)), "", "\n".join(js)


def artwork(p, d, a, scene):
    """A gilded frame with a procedurally painted canvas (horizon, figure, sun), a spotlight
    sweeping across, a slow push-in, and highlight rings where the direction points."""
    rnd = _rnd(p)
    fx, fy, fw, fh = 230, 560, 620, 760
    pal = [(31, 58, 107), (201, 162, 79), (139, 69, 19), (34, 85, 60), (180, 60, 40), a]
    defs = (f'<linearGradient id="{p}-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{_rgb(pal[0])}"/>'
            f'<stop offset="1" stop-color="{_rgb(pal[1])}"/></linearGradient>'
            f'<radialGradient id="{p}-spot"><stop offset="0" stop-color="rgba(255,240,200,0.45)"/><stop offset="1" stop-color="rgba(255,240,200,0)"/></radialGradient>'
            f'<clipPath id="{p}-clip"><rect x="{fx}" y="{fy}" width="{fw}" height="{fh}"/></clipPath>')
    canvas = [f'<rect x="{fx}" y="{fy}" width="{fw}" height="{fh}" fill="url(#{p}-sky)"/>',
              f'<path d="M{fx},{fy + 520} Q{fx + 200},{fy + 440} {fx + 360},{fy + 500} T{fx + fw},{fy + 470} V{fy + fh} H{fx} Z" fill="{_rgb(pal[3])}"/>',
              f'<circle cx="{fx + 470}" cy="{fy + 170}" r="70" fill="rgba(255,214,130,0.9)"/>']
    for k in range(40):  # brush strokes
        x, y = fx + rnd.uniform(10, fw - 60), fy + rnd.uniform(10, fh - 20)
        canvas.append(f'<path d="M{x:.0f},{y:.0f} q{rnd.uniform(20, 60):.0f},{rnd.uniform(-14, 14):.0f} {rnd.uniform(40, 90):.0f},0" stroke="{_rgba(pal[rnd.randrange(6)], 0.55)}" '
                      f'stroke-width="{rnd.uniform(6, 14):.0f}" fill="none" stroke-linecap="round"/>')
    canvas.append(f'<path d="M{fx + 230},{fy + fh} Q{fx + 240},{fy + 420} {fx + 310},{fy + 400} Q{fx + 380},{fy + 420} {fx + 390},{fy + fh} Z" fill="{_rgb(pal[4])}"/>'
                  f'<circle cx="{fx + 310}" cy="{fy + 360}" r="52" fill="#d8b48a"/>')
    inner = [f'<rect x="{fx - 34}" y="{fy - 34}" width="{fw + 68}" height="{fh + 68}" rx="8" fill="#6b4a12" stroke="#e0b860" stroke-width="12"/>',
             f'<g id="{p}-cv" clip-path="url(#{p}-clip)"><g id="{p}-paint">' + "".join(canvas) + "</g>"
             f'<ellipse id="{p}-sp" cx="{fx + 150}" cy="{fy + 300}" rx="260" ry="300" fill="url(#{p}-spot)"/></g>',
             f'<circle id="{p}-ring" cx="{fx + 310}" cy="{fy + 400}" r="90" fill="none" stroke="{_rgb(YEL)}" stroke-width="6" opacity="0"/>']
    js = [f'tl.fromTo("#{p}-paint",{{scale:1,svgOrigin:"540 940"}},{{scale:1.18,svgOrigin:"{fx + 330} {fy + 380}",duration:{d:.2f},ease:"sine.inOut"}},0);',
          f'tl.fromTo("#{p}-sp",{{attr:{{cx:{fx + 80}}}}},{{attr:{{cx:{fx + fw - 80}}},duration:{max(1.5, d * 0.6):.2f},ease:"sine.inOut",yoyo:true,repeat:1}},0.2);',
          f'tl.fromTo("#{p}-ring",{{opacity:0,attr:{{r:150}}}},{{opacity:1,attr:{{r:90}},duration:0.5,ease:"back.out(2)"}},{max(1.2, d * 0.5):.2f});']
    return _svg(p, "".join(inner), defs), "", "\n".join(js)


def doors(p, d, a, scene):
    """Three game-show doors: pick door 1, host opens a goat door, the switch reveals the car."""
    inner, js = [], []
    xs = [230, 540, 850]
    for k, x in enumerate(xs):
        inner.append(f'<rect x="{x - 130}" y="640" width="260" height="520" rx="16" fill="#111827" stroke="rgba(255,255,255,0.5)" stroke-width="4"/>')
        # behind door 2 the car, behind the others a dud (the "goat")
        inner.append(icon("car" if k == 1 else "warning", f"{p}-pz{k}", x, 900, 160, a if k == 1 else (148, 163, 184)))
        inner.append(f'<g id="{p}-d{k}"><rect x="{x - 126}" y="644" width="252" height="512" rx="14" fill="{_rgb((180, 83, 9) if k else (202, 138, 4))}" stroke="#fde68a" stroke-width="4"/>'
                     f'<circle cx="{x + 90}" cy="900" r="12" fill="#fde68a"/>'
                     f'<text x="{x}" y="820" text-anchor="middle" fill="#fff" font-family="Inter" font-weight="900" font-size="120">{k + 1}</text></g>')
    inner.append(f'<circle id="{p}-pick" cx="{xs[0]}" cy="580" r="26" fill="{_rgb(YEL)}" opacity="0"/>')
    js.append(f'tl.fromTo("#{p}-pick",{{opacity:0,scale:0,svgOrigin:"{xs[0]} 580"}},{{opacity:1,scale:1,svgOrigin:"{xs[0]} 580",duration:0.35,ease:"back.out(3)"}},0.4);')
    t1, t2 = max(1.0, d * 0.35), max(2.0, d * 0.65)
    js.append(f'tl.to("#{p}-d2",{{scaleX:0.08,svgOrigin:"{xs[2] - 126} 900",duration:0.5,ease:"power2.inOut"}},{t1:.2f});')
    js.append(f'tl.to("#{p}-pick",{{attr:{{cx:{xs[1]}}},duration:0.5,ease:"power2.inOut"}},{t2 - 0.6:.2f});')
    js.append(f'tl.to("#{p}-d1",{{scaleX:0.08,svgOrigin:"{xs[1] - 126} 900",duration:0.5,ease:"power2.inOut"}},{t2:.2f});')
    js.append(f'tl.fromTo("#{p}-pz1",{{scale:0.7,svgOrigin:"{xs[1]} 900"}},{{scale:1.15,svgOrigin:"{xs[1]} 900",duration:0.4,ease:"back.out(3)"}},{t2 + 0.3:.2f});')
    return _svg(p, "".join(inner)), "", "\n".join(js)


def network(p, d, a, scene):
    """Dots on a ring: one connects to all others, then every pair wires up (full mesh) while
    a pair counter climbs."""
    P = _P(scene)
    n = 23 if re.search(r"\b2[23]\b", P.get("direction", "")) else 14
    cx, cy, R = 540, 880, 330
    pts = [(cx + R * math.cos(k / n * 2 * math.pi - math.pi / 2), cy + R * math.sin(k / n * 2 * math.pi - math.pi / 2)) for k in range(n)]
    inner, js = [], []
    t1 = max(1.0, d * 0.35)
    lines = 0
    for i in range(n):
        for j in range(i + 1, n):
            (x1, y1), (x2, y2) = pts[i], pts[j]
            first = i == 0
            inner.append(f'<line id="{p}-l{i}_{j}" x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" stroke="{_rgb(YEL if first else a)}" '
                         f'stroke-width="{3 if first else 1.5}" opacity="0"/>')
            t = 0.4 + j * 0.03 if first else t1 + (lines % 120) * (max(0.6, d - t1 - 0.8) / 120)
            js.append(f'tl.to("#{p}-l{i}_{j}",{{opacity:{0.9 if first else 0.45},duration:0.15}},{t:.2f});')
            lines += 0 if first else 1
    for k, (x, y) in enumerate(pts):
        inner.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{18 if k == 0 else 13}" fill="{_rgb(YEL if k == 0 else a)}" stroke="#fff" stroke-width="3"/>')
    inner.append(_tag(f"{p}-n", cx, cy + 20, "0", 90, "#fff", 900))
    js.append(_counter(f"{p}-n", n * (n - 1) // 2, t1, max(0.8, d - t1 - 0.5)))
    return _svg(p, "".join(inner)), "", "\n".join(js)


def vehicle_run(p, d, a, scene):
    """Top-down road: the car drives a path (S-curve swerve / straight launch race / slide into
    a spot) with motion streaks; drag race shows two cars and the EV pulls ahead."""
    P = _P(scene)
    t = P.get("direction", "").lower()
    inner = [f'<rect x="140" y="520" width="800" height="800" rx="30" fill="#1f2937"/>']
    for k in range(8):
        inner.append(f'<rect id="{p}-dash{k}" x="534" y="{540 + k * 110}" width="12" height="60" rx="6" fill="rgba(255,255,255,0.5)"/>')
    js = [f'tl.fromTo("#{p}-svg rect[id^={p}-dash]",{{y:0}},{{y:110,duration:0.3,ease:"none",repeat:{_reps(d, 0.3)}}},0);']
    if re.search(r"drag|launch|race|pulling ahead", t):
        for k, (x, col, dist) in enumerate(((380, a, -620), (700, (148, 163, 184), -420))):
            inner.append(f'<g id="{p}-c{k}">' + icon("car", f"{p}-ci{k}", x, 1200, 170, col) + "</g>")
            js.append(f'tl.fromTo("#{p}-c{k}",{{y:0,rotation:-90,svgOrigin:"{x} 1200"}},{{y:{dist},rotation:-90,svgOrigin:"{x} 1200",duration:{max(1.5, d * 0.7):.2f},ease:"power{3 if k == 0 else 1}.in"}},0.3);')
        return _svg(p, "".join(inner)), "", "\n".join(js)
    path = [(540 + 220 * math.sin(i / 40 * 2 * math.pi), 1260 - i * 17) for i in range(41)]
    inner.append(f'<path id="{p}-rt" d="{_poly_path(path)}" fill="none" stroke="{_rgba(a, 0.35)}" stroke-width="8" stroke-dasharray="16 14"/>')
    inner.append(icon("warning", f"{p}-hz", 640, 900, 110, RED))
    inner.append(f'<circle id="{p}-car" r="30" fill="{_rgb(a)}" filter="url(#{p}-glow)" opacity="0"/>')
    js.append(_follow(f"{p}-rt", f"{p}-car", 0.3, max(1.6, d - 0.8), draw=False, ease="power1.inOut"))
    js.append(f'tl.fromTo("#{p}-hz",{{scale:0.6,svgOrigin:"640 900"}},{{scale:1.1,svgOrigin:"640 900",duration:0.4,yoyo:true,repeat:{_reps(d, 0.4) | 1}}},0);')
    return _svg(p, "".join(inner)), "", "\n".join(js)


def scale_ruler(p, d, a, scene):
    """A ruler that keeps zooming out (log scale) as milestones from the script appear:
    number lines, folding-paper heights, caliper vs book, distance rulers."""
    P = _P(scene)
    nums = [n for n in (P.get("numbers") or []) if n[0] > 0][:4]
    inner = [f'<line x1="80" y1="1000" x2="1000" y2="1000" stroke="#fff" stroke-width="6"/>']
    inner.append(f'<g id="{p}-tk">' + "".join(f'<line x1="{80 + k * 46}" y1="{975 if k % 5 else 960}" x2="{80 + k * 46}" y2="1000" stroke="#fff" stroke-width="{4 if k % 5 == 0 else 2}"/>' for k in range(21)) + "</g>")
    js = [f'tl.fromTo("#{p}-tk",{{scaleX:1,svgOrigin:"80 1000"}},{{scaleX:0.25,svgOrigin:"80 1000",duration:{d - 0.4:.2f},ease:"power2.in",repeat:0}},0.3);']
    ics = _icons(scene, max(3, len(nums)))
    count = max(3, len(nums))
    for k in range(count):
        x = 200 + k * (700 / max(1, count - 1))
        h = 140 + k * 120
        inner.append(f'<g id="{p}-m{k}"><line x1="{x:.0f}" y1="1000" x2="{x:.0f}" y2="{1000 - h}" stroke="{_rgb(a)}" stroke-width="5" stroke-dasharray="10 8"/>'
                     + icon(ics[k % len(ics)], f"{p}-mi{k}", x, 1000 - h - 60, 100, a)
                     + (_tag(f"{p}-mt{k}", int(x), 1060, f"{nums[k][0]:g} {nums[k][1]}".strip(), 30) if k < len(nums) else "") + "</g>")
        js.append(f'tl.fromTo("#{p}-m{k}",{{opacity:0,y:40}},{{opacity:1,y:0,duration:0.45,ease:"back.out(2)"}},{0.4 + k * max(0.4, (d - 1.2) / count):.2f});')
    return _svg(p, "".join(inner)), "", "\n".join(js)


def icon_burst(p, d, a, scene):
    """Badges/icons from the direction pop into a grid one after another and gently float;
    the last one glows (e.g. 'five badges pop in', 'icons of spices, glass and horses')."""
    P = _P(scene)
    items = [x for x in (P.get("parts") or []) if x][:6]
    used: set[str] = set()
    ics = []
    for it in items:
        ic = pick_icon(it.lower(), used)
        if ic:
            used.add(ic)
            ics.append((ic, it))
    for ic in _icons(scene, 6):
        if len(ics) >= max(3, len(items)):
            break
        if ic not in used:
            used.add(ic)
            ics.append((ic, ""))
    ics = ics[:6]
    n = len(ics)
    cols = 3 if n > 4 else 2
    inner, js = [], []
    for k, (ic, lab) in enumerate(ics):
        r, c = divmod(k, cols)
        x = 540 + (c - (cols - 1) / 2) * 300
        y = 700 + r * 330
        inner.append(f'<g id="{p}-b{k}"><circle cx="{x:.0f}" cy="{y}" r="110" fill="{_rgba(a, 0.12)}" stroke="{_rgba(a, 0.8)}" stroke-width="4"/>'
                     + icon(ic, f"{p}-bi{k}", x, y, 130, a) + (_tag(f"{p}-bt{k}", int(x), y + 160, lab, 30) if lab and len(lab.split()) <= 2 else "") + "</g>")
        js.append(f'tl.fromTo("#{p}-b{k}",{{opacity:0,scale:0.2,svgOrigin:"{x:.0f} {y}"}},{{opacity:1,scale:1,svgOrigin:"{x:.0f} {y}",duration:0.45,ease:"back.out(3)"}},{0.3 + k * 0.3:.2f});')
        js.append(f'tl.to("#{p}-bi{k}",{{y:-12,duration:0.8,yoyo:true,ease:"sine.inOut",repeat:{_reps(d - 1 - k * 0.3, 0.8) | 1}}},{0.8 + k * 0.3:.2f});')
    return _svg(p, "".join(inner)), "", "\n".join(js)


def _gear_path(cx, cy, r, teeth):
    pts = []
    for i in range(teeth * 4):
        ang = i * math.pi * 2 / (teeth * 4)
        rr = r if (i % 4) in (0, 1) else r * 0.82
        pts.append(f"{cx + rr * math.cos(ang):.1f},{cy + rr * math.sin(ang):.1f}")
    return " ".join(pts)


def gears(p, d, a, scene):
    """Meshing gears (differential, gearbox, turbo shaft): each turns at a speed set by its
    tooth ratio and in the opposite direction to its neighbour; a shaft pulse shows power."""
    specs = [(360, 820, 170, 16, a), (604, 820, 85, 8, YEL), (604, 1060, 150, 14, BLUE), (780, 640, 110, 10, GREEN)]
    inner, js = [], []
    base_turn = 360 * max(1, int(d / 2))
    for k, (cx, cy, r, teeth, col) in enumerate(specs):
        inner.append(f'<g id="{p}-g{k}"><polygon points="{_gear_path(cx, cy, r, teeth)}" fill="{_rgba(col, 0.25)}" stroke="{_rgb(col)}" stroke-width="5" stroke-linejoin="round"/>'
                     f'<circle cx="{cx}" cy="{cy}" r="{r * 0.28:.0f}" fill="#0b1020" stroke="{_rgb(col)}" stroke-width="5"/>'
                     f'<line x1="{cx}" y1="{cy - r * 0.6:.0f}" x2="{cx}" y2="{cy + r * 0.6:.0f}" stroke="{_rgb(col)}" stroke-width="5"/></g>')
        direction = 1 if k % 2 == 0 else -1
        turn = base_turn * (16 / teeth) * direction
        js.append(f'tl.fromTo("#{p}-g{k}",{{rotation:0,svgOrigin:"{cx} {cy}"}},{{rotation:{turn:.0f},svgOrigin:"{cx} {cy}",duration:{d:.2f},ease:"none"}},0);')
        js.append(f'tl.fromTo("#{p}-g{k}",{{opacity:0,scale:0.6,svgOrigin:"{cx} {cy}"}},{{opacity:1,scale:1,svgOrigin:"{cx} {cy}",duration:0.5,ease:"back.out(2)"}},{0.1 + k * 0.15:.2f});')
    inner.append(f'<line x1="120" y1="820" x2="360" y2="820" stroke="rgba(255,255,255,0.4)" stroke-width="18" stroke-linecap="round"/>'
                 f'<circle id="{p}-pw" cx="120" cy="820" r="16" fill="#fff" filter="url(#{p}-glow)"/>')
    js.append(f'tl.fromTo("#{p}-pw",{{attr:{{cx:120}},opacity:1}},{{attr:{{cx:360}},opacity:0.2,duration:0.6,ease:"power1.in",repeat:{_reps(d, 0.6)}}},0);')
    return _svg(p, "".join(inner)), "", "\n".join(js)


GENERIC_SCENES_2 = {
    "gears": gears,
    "morph": morph, "artwork": artwork, "doors": doors, "network": network,
    "vehicle_run": vehicle_run, "scale_ruler": scale_ruler, "icon_burst": icon_burst,
}
