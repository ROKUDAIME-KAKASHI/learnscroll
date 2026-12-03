"""Hand-built explanatory animations for specific ideas (HyperFrames engine).

Each one shows the idea of a narration line with motion, to scale where it matters:
gravity at the station's altitude, Newton's cannonball (real gravity simulation), tyre
contact patches, a message's trip under the ocean, a proportional time ruler, and the
1911 theft from the gallery wall. Same (p, d, a, scene) -> (markup, css, js) contract.
"""
import math

from engine.visuals.hf_archetypes import _cum_lengths, _follow, _poly_path, _rgb, _rgba, _svg, _t, icon

YEL = (250, 204, 21)
SKY = (96, 165, 250)


def _txt(id_, x, y, s, size=30, color="rgba(255,255,255,0.85)", weight=700, anchor="middle", extra=""):
    return (f'<text id="{id_}" x="{x}" y="{y}" text-anchor="{anchor}" fill="{color}" font-family="Inter" '
            f'font-weight="{weight}" font-size="{size}" {extra}>{s}</text>')


def _counter(el_id: str, value: float, t0: float, dur: float, suffix: str = "", commas: bool = False) -> str:
    c = r's=s.replace(/\B(?=(\d{3})+(?!\d))/g,",");' if commas else ""
    return _t(r'(function(){var el=document.querySelector("#@id@"),o={v:0};'
              r'tl.fromTo(o,{v:0},{v:@val@,duration:@dur@,ease:"power2.out",onUpdate:function(){var s=Math.round(o.v).toString();@c@el.textContent=s+"@suf@";}},@t0@);})();',
              id=el_id, val=value, dur=f"{dur:.2f}", t0=f"{t0:.2f}", suf=suffix, c=c)


# =========================================================================== gravity at altitude

def gravity_altitude(p, d, a, scene):
    """To-scale Earth limb with the station's orbit just above it (400 km = 6% of the radius),
    gravity arrows on a person and on the station, and gauges filling to 100% vs 90%."""
    ecx, ecy, R = 540, 2290, 1100
    orbit = R * 1.063
    defs = (f'<radialGradient id="{p}-earth" cx="0.5" cy="0.06" r="0.9"><stop offset="0" stop-color="#3b8ee8"/>'
            f'<stop offset="0.35" stop-color="#1655a8"/><stop offset="1" stop-color="#06204a"/></radialGradient>'
            f'<marker id="{p}-ah" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="3.2" markerHeight="3.2" orient="auto-start-reverse">'
            f'<path d="M0,0 L10,5 L0,10 Z" fill="{_rgb(YEL)}"/></marker>')
    th = math.radians(-101)
    px, py = ecx + R * math.cos(th), ecy + R * math.sin(th)
    top = ecy - R
    inner = [
        f'<g id="{p}-planet"><circle cx="{ecx}" cy="{ecy}" r="{R + 30}" fill="{_rgba(SKY, 0.16)}"/>'
        f'<circle cx="{ecx}" cy="{ecy}" r="{R}" fill="url(#{p}-earth)"/>'
        f'<path d="M{ecx - 640},{top + 240} Q{ecx - 380},{top + 110} {ecx - 170},{top + 160} Q{ecx + 30},{top + 220} {ecx + 150},{top + 140} '
        f'Q{ecx + 380},{top + 80} {ecx + 640},{top + 230}" fill="none" stroke="rgba(74,160,90,0.5)" stroke-width="56" stroke-linecap="round"/></g>',
        f'<circle id="{p}-orbit" cx="{ecx}" cy="{ecy}" r="{orbit:.1f}" fill="none" stroke="rgba(255,255,255,0.6)" stroke-width="3" stroke-dasharray="14 12"/>',
        icon("person", f"{p}-man", px, py - 50, 92, a),
        f'<line id="{p}-gman" x1="{px:.1f}" y1="{py + 6:.1f}" x2="{px + (ecx - px) * 0.15:.1f}" y2="{py + 6 + (ecy - py) * 0.15:.1f}" '
        f'stroke="{_rgb(YEL)}" stroke-width="9" stroke-linecap="round" marker-end="url(#{p}-ah)"/>',
        f'<g id="{p}-iss">' + icon("satellite", f"{p}-sat", ecx, ecy - orbit, 116, SKY)
        + f'<line x1="{ecx}" y1="{ecy - orbit + 26:.1f}" x2="{ecx}" y2="{ecy - orbit + 26 + 0.9 * 0.15 * R:.1f}" '
          f'stroke="{_rgb(YEL)}" stroke-width="9" stroke-linecap="round" marker-end="url(#{p}-ah)"/></g>',
        _txt(f"{p}-km", ecx + 300, int(ecy - orbit - 36), "400 km up", 30),
    ]
    js = [
        f'tl.fromTo("#{p}-planet",{{y:260,opacity:0}},{{y:0,opacity:1,duration:0.9,ease:"power3.out"}},0);',
        f'tl.fromTo("#{p}-orbit",{{opacity:0}},{{opacity:1,duration:0.5}},0.7);',
        f'tl.fromTo("#{p}-km",{{opacity:0,x:-20}},{{opacity:1,x:0,duration:0.4}},1.0);',
        f'tl.fromTo("#{p}-man",{{opacity:0,y:30}},{{opacity:1,y:0,duration:0.4,ease:"back.out(2)"}},0.8);',
        f'tl.fromTo("#{p}-iss",{{rotation:-8,svgOrigin:"{ecx} {ecy}"}},{{rotation:12,svgOrigin:"{ecx} {ecy}",duration:{d:.2f},ease:"none"}},0);',
        f'tl.fromTo("#{p}-iss",{{opacity:0}},{{opacity:1,duration:0.4}},0.9);',
        f'tl.fromTo("#{p}-gman",{{opacity:0}},{{opacity:1,duration:0.3}},1.3);',
    ]
    for k, (gx, val, ic, col) in enumerate(((380, 100, "person", a), (700, 90, "satellite", SKY))):
        inner.append(f'<rect x="{gx - 55}" y="580" width="110" height="360" rx="24" fill="rgba(255,255,255,0.08)" stroke="rgba(255,255,255,0.3)" stroke-width="3"/>')
        inner.append(f'<rect id="{p}-bar{k}" x="{gx - 55}" y="{580 + 360 * (1 - val / 100):.0f}" width="110" height="{360 * val / 100:.0f}" rx="24" '
                     f'fill="{_rgb(YEL)}" opacity="0.92" filter="url(#{p}-glow)"/>')
        inner.append(_txt(f"{p}-v{k}", gx, 555, "0%", 50, "#fff", 900))
        inner.append(icon(ic, f"{p}-gi{k}", gx, 1010, 84, col))
        js.append(f'tl.fromTo("#{p}-bar{k}",{{scaleY:0,transformOrigin:"50% 100%"}},{{scaleY:1,transformOrigin:"50% 100%",duration:1.0,ease:"power2.out"}},{1.4 + k * 0.5:.2f});')
        js.append(f'tl.fromTo("#{p}-gi{k}",{{opacity:0,scale:0.5,svgOrigin:"{gx} 1010"}},{{opacity:1,scale:1,svgOrigin:"{gx} 1010",duration:0.4}},{1.3 + k * 0.5:.2f});')
        js.append(_counter(f"{p}-v{k}", val, 1.4 + k * 0.5, 1.0, "%"))
    return _svg(p, "".join(inner), defs), "", "\n".join(js)


# =========================================================================== Newton's cannonball

def _simulate_shot(r0: float, R: float, k: float, max_steps: int = 6000) -> list[tuple[float, float]]:
    """Projectile launched horizontally from (0, -r0) at k x circular speed under central gravity."""
    gm = r0  # circular speed at r0 == 1
    x, y, vx, vy = 0.0, -r0, k, 0.0
    dt = 2 * math.pi * r0 / 3000
    pts, travelled, last = [(x, y)], 0.0, math.atan2(y, x)
    for i in range(max_steps):
        r = math.hypot(x, y)
        vx += -gm * x / r ** 3 * dt
        vy += -gm * y / r ** 3 * dt
        x += vx * dt
        y += vy * dt
        ang = math.atan2(y, x)
        travelled += abs((ang - last + math.pi) % (2 * math.pi) - math.pi)
        last = ang
        if i % 8 == 0:
            pts.append((x, y))
        if math.hypot(x, y) <= R or travelled >= 2 * math.pi:
            pts.append((x, y))
            break
    return pts


def newton_cannon(p, d, a, scene):
    """Each shot is faster and lands farther, until one keeps falling around the planet:
    an orbit. Trajectories are integrated from real inverse-square gravity."""
    cx, cy, R = 540, 980, 300
    r0 = R + 44
    defs = (f'<radialGradient id="{p}-earth" cx="0.4" cy="0.3" r="0.8"><stop offset="0" stop-color="#3b8ee8"/>'
            f'<stop offset="0.6" stop-color="#1655a8"/><stop offset="1" stop-color="#082a5e"/></radialGradient>')
    mx, my = cx + 40, cy - r0 + 2  # muzzle
    inner = [f'<circle cx="{cx}" cy="{cy}" r="{R + 24}" fill="{_rgba(SKY, 0.2)}"/>',
             f'<circle id="{p}-planet" cx="{cx}" cy="{cy}" r="{R}" fill="url(#{p}-earth)"/>',
             f'<path d="M{cx - 150},{cy - 110} Q{cx - 60},{cy - 180} {cx + 40},{cy - 130} Q{cx + 120},{cy - 80} {cx + 170},{cy - 20}" '
             f'stroke="rgba(74,160,90,0.6)" stroke-width="44" fill="none" stroke-linecap="round"/>',
             f'<path d="M{cx - 50},{cy - R + 10} L{cx},{cy - r0 + 8} L{cx + 50},{cy - R + 10} Z" fill="#6b5a3a" stroke="#cdb98a" stroke-width="3"/>',
             f'<rect x="{cx - 6}" y="{cy - r0 - 6}" width="48" height="16" rx="6" fill="#d1d5db"/>',
             f'<circle id="{p}-flash" cx="{mx}" cy="{my}" r="10" fill="{_rgb(YEL)}" opacity="0" filter="url(#{p}-glow)"/>']
    js = [f'tl.fromTo("#{p}-planet",{{scale:0.85,opacity:0,svgOrigin:"{cx} {cy}"}},{{scale:1,opacity:1,svgOrigin:"{cx} {cy}",duration:0.6,ease:"power3.out"}},0);']
    t_orbit = min(3.4, d * 0.45)
    shots = [(0.85, 0.4, min(1.0, t_orbit * 0.28)), (0.95, 0.4 + t_orbit * 0.34, min(1.4, t_orbit * 0.4)), (1.0, t_orbit, None)]
    for i, (k, t0, dur) in enumerate(shots):
        pts = [(cx + x, cy + y) for x, y in _simulate_shot(r0, R, k)]
        pts[0] = (mx, my)
        final = dur is None
        dash = '' if final else 'stroke-dasharray="10 10"'
        inner.append(f'<path id="{p}-tr{i}" d="{_poly_path(pts)}" fill="none" stroke="{_rgb(YEL) if final else _rgb(a)}" '
                     f'stroke-width="{7 if final else 5}" stroke-opacity="{1 if final else 0.75}" stroke-linecap="round" {dash}/>')
        inner.append(f'<circle id="{p}-b{i}" r="13" cx="{mx}" cy="{my}" fill="#fff" filter="url(#{p}-glow)" opacity="0"/>')
        js.append(f'tl.fromTo("#{p}-flash",{{opacity:1,attr:{{r:8}}}},{{opacity:0,attr:{{r:36}},duration:0.35}},{t0:.2f});')
        if not final:
            js.append(_follow(f"{p}-tr{i}", f"{p}-b{i}", t0, dur, draw=True))
            ex, ey = pts[-1]
            inner.append(f'<circle id="{p}-puff{i}" cx="{ex:.0f}" cy="{ey:.0f}" r="10" fill="none" stroke="#fff" stroke-width="4" opacity="0"/>')
            js.append(f'tl.fromTo("#{p}-puff{i}",{{opacity:0.9,attr:{{r:8}}}},{{opacity:0,attr:{{r:48}},duration:0.6}},{t0 + dur:.2f});')
            js.append(f'tl.to("#{p}-b{i}",{{opacity:0,duration:0.3}},{t0 + dur + 0.1:.2f});')
        else:
            first = 2.0
            js.append(_follow(f"{p}-tr{i}", f"{p}-b{i}", t0, first, draw=True))
            loops = int(max(0.0, d - t0 - first) / 2.0)
            if loops:
                js.append(_follow(f"{p}-tr{i}", f"{p}-b{i}", t0 + first, 2.0, draw=False, rep=loops - 1))
            inner.append(f'<line id="{p}-pull" x1="{mx}" y1="{my}" x2="{mx}" y2="{my}" stroke="{_rgb(YEL)}" stroke-width="6" stroke-linecap="round" opacity="0"/>')
            js.append(_t(r"""
(function(){ var b=document.querySelector("#@b@"), ln=document.querySelector("#@ln@"), o={u:0};
  tl.fromTo(o,{u:0},{u:1,duration:@dur@,ease:"none",onUpdate:function(){
    var x=+b.getAttribute("cx"), y=+b.getAttribute("cy"), dx=@cx@-x, dy=@cy@-y, L=Math.hypot(dx,dy)||1;
    ln.setAttribute("x1",x); ln.setAttribute("y1",y); ln.setAttribute("x2",x+dx/L*70); ln.setAttribute("y2",y+dy/L*70);
  }},@t0@);
  tl.fromTo(ln,{opacity:0},{opacity:1,duration:0.3},@t0@);
})();
""", b=f"{p}-b{i}", ln=f"{p}-pull", cx=cx, cy=cy, dur=f"{max(0.5, d - t0 - 0.2):.2f}", t0=f"{t0 + 0.2:.2f}"))
    return _svg(p, "".join(inner), defs), "", "\n".join(js)


# =========================================================================== tyre contact patches

def tire_contact(p, d, a, scene):
    """Top-down footprints: grooved tread vs slick. Rubber that touches the road glows;
    bars fill to how much of the patch actually grips (grooves leave gaps)."""
    inner, js = [], []
    road = "".join(f'<rect x="{x}" y="{y}" width="6" height="40" rx="3" fill="rgba(255,255,255,0.10)"/>'
                   for x in range(110, 1000, 70) for y in range(520, 1300, 120))
    inner.append(f'<g id="{p}-road">{road}</g>')
    for k, (cx, grooved) in enumerate(((300, True), (780, False))):
        x0, y0, w, h = cx - 130, 600, 260, 420
        inner.append(f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="60" fill="#151519" stroke="rgba(255,255,255,0.35)" stroke-width="4"/>')
        if grooved:
            blocks = []
            for c in range(3):
                for r in range(6):
                    bx, by = x0 + 22 + c * 78, y0 + 22 + r * 66
                    blocks.append(f'<rect x="{bx}" y="{by}" width="60" height="48" rx="10"/>')
            inner.append(f'<g id="{p}-patch{k}" fill="{_rgb(a)}" opacity="0" filter="url(#{p}-glow)">{"".join(blocks)}</g>')
            # tread grooves as dark channels on top
        else:
            inner.append(f'<rect id="{p}-patch{k}" x="{x0 + 18}" y="{y0 + 18}" width="{w - 36}" height="{h - 36}" rx="46" fill="{_rgb(a)}" opacity="0" filter="url(#{p}-glow)"/>')
        val = 64 if grooved else 100
        inner.append(f'<rect x="{x0}" y="1090" width="{w}" height="30" rx="15" fill="rgba(255,255,255,0.1)"/>')
        inner.append(f'<rect id="{p}-bar{k}" x="{x0}" y="1090" width="{w * val / 100:.0f}" height="30" rx="15" fill="{_rgb(a)}"/>')
        inner.append(icon("tire", f"{p}-ti{k}", cx, 1200, 90, a))
        inner.append(f'<text id="{p}-v{k}" x="{cx}" y="1075" text-anchor="middle" fill="#fff" font-family="Inter" font-weight="900" font-size="40">0%</text>')
        t = 0.5 + k * 0.7
        js.append(f'tl.fromTo("#{p}-patch{k}",{{opacity:0,scale:1.06,svgOrigin:"{cx} {y0 + h / 2}"}},{{opacity:0.85,scale:1,svgOrigin:"{cx} {y0 + h / 2}",duration:0.5,ease:"power3.out"}},{t:.2f});')
        js.append(f'tl.fromTo("#{p}-bar{k}",{{scaleX:0,transformOrigin:"0% 50%"}},{{scaleX:1,transformOrigin:"0% 50%",duration:0.9,ease:"power2.out"}},{t + 0.3:.2f});')
        js.append(f'tl.fromTo("#{p}-ti{k}",{{rotation:0,svgOrigin:"{cx} 1200"}},{{rotation:{int(d * 360)},svgOrigin:"{cx} 1200",duration:{d:.2f},ease:"none"}},0);')
        js.append(_counter(f"{p}-v{k}", val, t + 0.3, 0.9, "%"))
    js.append(f'tl.fromTo("#{p}-road",{{y:0}},{{y:120,duration:0.4,ease:"none",repeat:{max(0, int(d / 0.4) - 1)}}},0);')
    return _svg(p, "".join(inner)), "", "\n".join(js)


# =========================================================================== message under the ocean

def packet_journey(p, d, a, scene):
    """Phone -> coastal landing station -> down to the seabed -> across the ocean floor ->
    landing station -> data centre. Packets of light race along the real route."""
    defs = (f'<linearGradient id="{p}-sea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="rgb(14,116,144)" stop-opacity="0.75"/>'
            f'<stop offset="1" stop-color="rgb(3,18,36)"/></linearGradient>')
    route = [(190, 620), (190, 830), (250, 900), (300, 1180)]
    for k in range(1, 12):
        x = 300 + k * 44
        route.append((x, 1180 + 14 * math.sin(k * 0.9)))
    route += [(830, 1180), (880, 900), (900, 830), (900, 620)]
    # densify for even motion
    dense = []
    for (x1, y1), (x2, y2) in zip(route, route[1:]):
        for s in range(8):
            u = s / 8
            dense.append((x1 + (x2 - x1) * u, y1 + (y2 - y1) * u))
    dense.append(route[-1])
    cum = _cum_lengths(dense)
    inner = [f'<rect x="40" y="900" width="1000" height="380" rx="20" fill="url(#{p}-sea)"/>',
             f'<path id="{p}-wave" d="M40,905 Q140,880 240,905 T440,905 T640,905 T840,905 T1040,905 T1240,905" stroke="rgba(165,243,252,0.6)" stroke-width="4" fill="none"/>',
             '<path d="M40,860 L270,860 L310,1280 L40,1280 Z" fill="rgb(120,92,52)"/>',
             '<path d="M820,860 L1040,860 L1040,1280 L780,1280 Z" fill="rgb(120,92,52)"/>',
             '<path d="M300,1230 Q540,1205 790,1235 L790,1280 L300,1280 Z" fill="rgba(92,72,44,0.8)"/>',
             f'<path id="{p}-cable" d="{_poly_path(dense)}" fill="none" stroke="rgba(34,211,238,0.35)" stroke-width="8" stroke-linejoin="round"/>',
             f'<path id="{p}-lit" d="{_poly_path(dense)}" fill="none" stroke="rgb(34,211,238)" stroke-width="8" stroke-linejoin="round" filter="url(#{p}-glow)"/>',
             f'<text x="560" y="1150" text-anchor="middle" fill="rgba(165,243,252,0.85)" font-family="Inter" font-weight="700" font-size="30">seafloor fiber</text>']
    stops = [(0, "phone", 190, 560), (len(dense) * 0.14, "server", 190, 790), (len(dense) * 0.86, "server", 900, 790), (len(dense) - 1, "globe", 900, 560)]
    travel, t0 = max(2.0, d * 0.55), 0.4
    js = [_follow(f"{p}-lit", f"{p}-pk0", t0, travel, draw=True, ease="power1.inOut")]
    for k in range(1, 3):
        js.append(_follow(f"{p}-cable", f"{p}-pk{k}", t0 + travel + (k - 1) * 0.5, 1.4, rep=max(0, int((d - t0 - travel) / 1.4) - 1)))
    for k in range(3):
        inner.append(f'<circle id="{p}-pk{k}" r="13" cx="190" cy="620" fill="#fff" filter="url(#{p}-glow)" opacity="0"/>')
    for i, (idx, ic, x, y) in enumerate(stops):
        tn = t0 + travel * (cum[int(idx)] / cum[-1])
        inner.append(f'<circle id="{p}-halo{i}" cx="{x}" cy="{y}" r="70" fill="{_rgba(a, 0.15)}" stroke="{_rgba(a, 0.8)}" stroke-width="3"/>')
        inner.append(icon(ic, f"{p}-ic{i}", x, y, 92, a))
        js.append(f'tl.fromTo("#{p}-ic{i}",{{opacity:0.35,scale:0.8,svgOrigin:"{x} {y}"}},{{opacity:1,scale:1.15,svgOrigin:"{x} {y}",duration:0.25,ease:"back.out(3)"}},{tn:.2f});')
        js.append(f'tl.to("#{p}-ic{i}",{{scale:1,svgOrigin:"{x} {y}",duration:0.3}},{tn + 0.25:.2f});')
        js.append(f'tl.fromTo("#{p}-halo{i}",{{opacity:0.3}},{{opacity:1,duration:0.3}},{tn:.2f});')
    js.append(f'tl.fromTo("#{p}-wave",{{x:0}},{{x:-200,duration:2.0,ease:"none",repeat:{max(0, int(d / 2.0) - 1)}}},0);')
    return _svg(p, "".join(inner), defs), "", "\n".join(js)


# =========================================================================== proportional time ruler

def time_scale(p, d, a, scene):
    """A to-scale ruler from 2560 BCE to 2007 CE. A marker sweeps down; brackets grow to show
    the Pyramid-to-Cleopatra gap is longer than Cleopatra-to-iPhone."""
    gold = (245, 158, 11)
    y_top, y_bot = 580, 1250
    span = 2560 + 2007

    def ypos(year):  # negative = BCE
        return y_top + (year + 2560) / span * (y_bot - y_top)

    yc, yi = ypos(-69), ypos(2007)
    inner = [f'<rect x="372" y="{y_top}" width="16" height="{y_bot - y_top}" rx="8" fill="rgba(255,255,255,0.12)"/>',
             f'<rect id="{p}-fill" x="372" y="{y_top}" width="16" height="{y_bot - y_top}" rx="8" fill="{_rgb(gold)}" filter="url(#{p}-glow)"/>']
    for yr in range(-2500, 2001, 500):
        y = ypos(yr)
        inner.append(f'<line x1="392" y1="{y:.0f}" x2="{416 if yr % 1000 == 0 else 406}" y2="{y:.0f}" stroke="rgba(255,255,255,0.4)" stroke-width="3"/>')
    marks = [(y_top, "pyramid", "2560 BCE"), (yc, "crown", "69 BCE"), (yi, "phone", "2007")]
    js = [f'tl.fromTo("#{p}-fill",{{scaleY:0,transformOrigin:"50% 0%"}},{{scaleY:1,transformOrigin:"50% 0%",duration:{max(1.6, d * 0.5):.2f},ease:"power1.inOut"}},0.3);']
    sweep = max(1.6, d * 0.5)
    for i, (y, ic, lab) in enumerate(marks):
        t = 0.3 + sweep * (y - y_top) / (y_bot - y_top)
        inner.append(f'<g id="{p}-m{i}"><circle cx="230" cy="{y:.0f}" r="66" fill="{_rgba(gold, 0.15)}" stroke="{_rgb(gold)}" stroke-width="3"/>'
                     + icon(ic, f"{p}-i{i}", 230, y, 84, gold)
                     + f'<circle cx="380" cy="{y:.0f}" r="16" fill="{_rgb(gold)}" stroke="#fff" stroke-width="4"/>'
                     + f'<text x="430" y="{y + 11:.0f}" fill="rgba(255,255,255,0.9)" font-family="Inter" font-weight="700" font-size="32">{lab}</text></g>')
        js.append(f'tl.fromTo("#{p}-m{i}",{{opacity:0,x:-30}},{{opacity:1,x:0,duration:0.4,ease:"back.out(2)"}},{t:.2f});')
    for k, (ya, yb, txt) in enumerate(((y_top, yc, "2,491 yrs"), (yc, yi, "2,076 yrs"))):
        x = 760 + k * 0
        inner.append(f'<g id="{p}-br{k}"><path d="M{x - 30},{ya + 6:.0f} H{x} V{yb - 6:.0f} H{x - 30}" fill="none" stroke="{_rgb(a) if k else "rgba(255,255,255,0.7)"}" stroke-width="6" stroke-linejoin="round"/>'
                     f'<text x="{x + 24}" y="{(ya + yb) / 2 + 12:.0f}" fill="{_rgb(a) if k else "#fff"}" font-family="Inter" font-weight="900" font-size="38">{txt}</text></g>')
        t = 0.3 + sweep + 0.2 + k * 0.5
        js.append(f'tl.fromTo("#{p}-br{k}",{{opacity:0,scaleY:0,svgOrigin:"760 {ya:.0f}"}},{{opacity:1,scaleY:1,svgOrigin:"760 {ya:.0f}",duration:0.6,ease:"power3.out"}},{t:.2f});')
    js.append(f'tl.to("#{p}-br1",{{scale:1.06,svgOrigin:"760 {(yc + yi) / 2:.0f}",duration:0.4,yoyo:true,repeat:3}},{0.3 + sweep + 1.3:.2f});')
    return _svg(p, "".join(inner)), "", "\n".join(js)


# =========================================================================== the empty wall (1911 theft)

def empty_wall(p, d, a, scene):
    """A portrait on a gallery wall; a figure walks in, lifts it and leaves. Empty hooks and a
    pale rectangle remain; headlines fly in and a crowd gathers to stare at nothing."""
    s = max(1.0, d / 6.5)  # stretch the choreography to the scene length
    wall = (58, 46, 40)
    defs = (f'<linearGradient id="{p}-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5d6b4a"/>'
            f'<stop offset="1" stop-color="#3b3322"/></linearGradient>'
            f'<radialGradient id="{p}-spot" cx="0.5" cy="0.3" r="0.6"><stop offset="0" stop-color="rgba(255,236,190,0.35)"/>'
            f'<stop offset="1" stop-color="rgba(255,236,190,0)"/></radialGradient>')
    fx, fy, fw, fh = 400, 600, 280, 380
    portrait = (f'<rect x="{fx - 16}" y="{fy - 16}" width="{fw + 32}" height="{fh + 32}" rx="6" fill="#8a6a2a" stroke="#d9b35c" stroke-width="8"/>'
                f'<rect x="{fx}" y="{fy}" width="{fw}" height="{fh}" fill="url(#{p}-sky)"/>'
                f'<path d="M{fx + 60},{fy + fh} Q{fx + 70},{fy + 200} {fx + 140},{fy + 190} Q{fx + 210},{fy + 200} {fx + 220},{fy + fh} Z" fill="#2a2016"/>'
                f'<ellipse cx="{fx + 140}" cy="{fy + 150}" rx="58" ry="74" fill="#2a1d12"/>'
                f'<ellipse cx="{fx + 140}" cy="{fy + 160}" rx="40" ry="54" fill="#c9a36b"/>'
                f'<path d="M{fx + 122},{fy + 186} Q{fx + 140},{fy + 194} {fx + 158},{fy + 186}" stroke="#6b4a2a" stroke-width="3" fill="none"/>')
    inner = [f'<rect x="60" y="520" width="960" height="760" rx="20" fill="{_rgb(wall)}"/>',
             f'<rect x="60" y="1200" width="960" height="80" fill="rgba(0,0,0,0.3)"/>',
             f'<ellipse cx="540" cy="760" rx="330" ry="330" fill="url(#{p}-spot)"/>',
             f'<rect x="{fx - 16}" y="{fy - 16}" width="{fw + 32}" height="{fh + 32}" fill="rgba(255,255,255,0.10)"/>']
    for hx, hy in ((fx + 20, fy - 30), (fx + fw - 20, fy - 30), (fx + 20, fy + fh + 30), (fx + fw - 20, fy + fh + 30)):
        inner.append(f'<circle cx="{hx}" cy="{hy}" r="7" fill="#9ca3af"/>')
    inner.append(f'<g id="{p}-art">{portrait}</g>')
    inner.append(f'<g id="{p}-thief">' + icon("person", f"{p}-th", 0, 0, 230, (40, 40, 48), stroke="#0b0b10", fill="#0b0b10") + '</g>')
    js = [f'tl.fromTo("#{p}-thief",{{x:1250,y:1000}},{{x:760,y:1000,duration:{0.9 * s:.2f},ease:"power1.inOut"}},{0.3 * s:.2f});',
          f'tl.to("#{p}-art",{{y:-30,duration:{0.3 * s:.2f},ease:"power2.out"}},{1.3 * s:.2f});',
          f'tl.to("#{p}-art",{{x:230,y:150,scale:0.55,svgOrigin:"540 790",duration:{0.6 * s:.2f},ease:"power2.inOut"}},{1.7 * s:.2f});',
          f'tl.to("#{p}-thief",{{x:1300,duration:{0.9 * s:.2f},ease:"power2.in"}},{2.3 * s:.2f});',
          f'tl.to("#{p}-art",{{x:770,duration:{0.9 * s:.2f},ease:"power2.in"}},{2.3 * s:.2f});',
          f'tl.set("#{p}-art",{{opacity:0}},{3.25 * s:.2f});']
    news = [(-200, 520, -14), (1280, 640, 12), (-200, 980, 8), (1280, 1100, -10)]
    for k, (sx, sy, rot) in enumerate(news):
        tx, ty = (250, 600, 830, 820)[k], (560, 600, 1060, 1080)[k] + 0
        inner.append(f'<g id="{p}-np{k}" opacity="0">' + icon("newspaper", f"{p}-npi{k}", 0, 0, 170, (220, 38, 38), fill="#f3f4f6", stroke="#111827") + '</g>')
        t = (2.9 + k * 0.25) * s
        js.append(f'tl.fromTo("#{p}-np{k}",{{x:{sx},y:{sy},rotation:{rot * 4},opacity:1}},{{x:{tx},y:{ty},rotation:{rot},opacity:1,duration:0.5,ease:"back.out(1.6)"}},{t:.2f});')
        js.append(f'tl.fromTo("#{p}-np{k}",{{opacity:1}},{{opacity:0.0,duration:0.4}},{(4.6 + k * 0.1) * s:.2f});')
    for k in range(7):
        x = 200 + k * 113
        inner.append(f'<g id="{p}-cr{k}" opacity="0">' + icon("person", f"{p}-cri{k}", x, 1210, 120, a, fill="rgba(20,20,28,0.9)") + '</g>')
        js.append(f'tl.fromTo("#{p}-cr{k}",{{opacity:0,y:90}},{{opacity:1,y:0,duration:0.5,ease:"power3.out"}},{(4.7 + k * 0.12) * s:.2f});')
    inner.append(f'<circle id="{p}-flash" cx="540" cy="790" r="20" fill="#fff" opacity="0"/>')
    for k in range(3):
        js.append(f'tl.fromTo("#{p}-flash",{{opacity:0.9,attr:{{r:20}}}},{{opacity:0,attr:{{r:240}},duration:0.35}},{(5.2 + k * 0.35) * s:.2f});')
    return _svg(p, "".join(inner), defs), "", "\n".join(js)


TOPIC_SCENES = {
    "gravity_altitude": gravity_altitude,
    "newton_cannon": newton_cannon,
    "tire_contact": tire_contact,
    "packet_journey": packet_journey,
    "time_scale": time_scale,
    "empty_wall": empty_wall,
}
