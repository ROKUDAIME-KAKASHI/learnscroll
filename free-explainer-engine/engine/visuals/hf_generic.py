"""Generic, parameterised scene animations for script-driven videos (HyperFrames engine).

Every builder turns one line of "scene-by-scene visual direction" into motion. Parameters
come from engine/scripting/director.py via `scene.params`:
    direction  - the visual-direction sentence
    icons      - icons picked for the scene (main first)
    left/right - comparison sides {"text", "icon", "value", "unit"}
    numbers    - [(value: float, label: str)] found in the direction/narration
    parts      - chain steps ("A -> B -> C" or "+"-separated layers)
    years      - [(year:int, text)] negative = BCE
    variant    - sub-style chosen by the director
On-screen text is limited to numbers and 1-3 word tags; the subtitles carry the sentences.
"""
import math
import random
import re

import engine.visuals.hf_icons_extra  # noqa: F401  (registers extra icons/keywords)
from engine.visuals.hf_archetypes import _follow, _poly_path, _reps, _rgb, _rgba, _svg, _t, icon, icon_hero, icon_process, pick_icon

YEL = (250, 204, 21)
RED = (239, 68, 68)
BLUE = (96, 165, 250)
GREEN = (52, 211, 153)
ORANGE = (249, 115, 22)


def _P(scene) -> dict:
    return getattr(scene, "params", None) or {}


def _rnd(p: str) -> random.Random:
    return random.Random(sum(ord(c) * (i + 1) for i, c in enumerate(p)))


def _tag(id_, x, y, s, size=30, color="rgba(255,255,255,0.85)", weight=700, anchor="middle"):
    s = (s or "").strip()
    words = s.split()
    if len(words) > 3:
        s = " ".join(words[:3])
    s = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return (f'<text id="{id_}" x="{x}" y="{y}" text-anchor="{anchor}" fill="{color}" font-family="Inter" '
            f'font-weight="{weight}" font-size="{size}">{s}</text>')


def _fmt_num(v: float) -> str:
    if abs(v) >= 1000:
        return f"{v:,.0f}"
    if v != int(v):
        return f"{v:.1f}".rstrip("0").rstrip(".")
    return str(int(v))


def _counter(el_id, value, t0, dur, prefix="", suffix="", decimals=0):
    commas = r's=s.replace(/\B(?=(\d{3})+(?!\d))/g,",");' if abs(value) >= 1000 else ""
    return _t(r'(function(){var el=document.querySelector("#@id@"),o={v:0};tl.fromTo(o,{v:0},{v:@val@,duration:@dur@,ease:"power2.out",'
              r'onUpdate:function(){var s=o.v.toFixed(@dec@);@c@el.textContent="@pre@"+s+"@suf@";}},@t0@);})();',
              id=el_id, val=value, dur=f"{dur:.2f}", t0=f"{t0:.2f}", pre=prefix, suf=suffix, dec=decimals, c=commas)


def _icons(scene, n=3):
    ic = list(_P(scene).get("icons") or [])
    used = set(ic)
    for f in ("bulb", "rocket", "chart", "target", "star", "globe", "clock", "check"):
        if len(ic) >= n:
            break
        if f not in used:
            ic.append(f)
            used.add(f)
    return ic[:n]


# =========================================================================== comparison

def compare(p, d, a, scene):
    """Two panels slide in (left vs right), icons idle-animate, a VS badge pops, meters fill
    to their values (or qualitatively), then the second side wins the spotlight."""
    P = _P(scene)
    L, R = P.get("left") or {}, P.get("right") or {}
    sides = [(L, 300, RED if not L.get("value") else a), (R, 780, a)]
    vals = [s.get("value") for s, _, _ in sides]
    vmax = max([v for v in vals if v] or [1])
    inner, js = [], []
    for k, (S, cx, col) in enumerate(sides):
        ic = S.get("icon") or ("warning" if k == 0 else "check")
        inner.append(f'<g id="{p}-pn{k}"><rect x="{cx - 220}" y="570" width="440" height="640" rx="36" fill="rgba(255,255,255,0.06)" '
                     f'stroke="{_rgba(col, 0.7)}" stroke-width="3"/>'
                     + icon(ic, f"{p}-ic{k}", cx, 820, 230, col) + "</g>")
        v = S.get("value")
        frac = (v / vmax) if v else (0.45 if k == 0 else 1.0)
        inner.append(f'<rect x="{cx - 160}" y="1080" width="320" height="34" rx="17" fill="rgba(255,255,255,0.1)"/>'
                     f'<rect id="{p}-bar{k}" x="{cx - 160}" y="1080" width="{320 * max(0.05, frac):.0f}" height="34" rx="17" fill="{_rgb(col)}" filter="url(#{p}-glow)"/>')
        if v is not None:
            inner.append(_tag(f"{p}-n{k}", cx, 1040, "0", 54, "#fff", 900))
            dec = 1 if v != int(v) and abs(v) < 100 else 0
            js.append(_counter(f"{p}-n{k}", v, 0.9 + k * 0.3, 1.0, suffix=(S.get("unit") or "")[:6], decimals=dec))
        elif S.get("text"):
            inner.append(_tag(f"{p}-n{k}", cx, 1170, S["text"], 32))
        js.append(f'tl.fromTo("#{p}-pn{k}",{{opacity:0,x:{-120 if k == 0 else 120}}},{{opacity:1,x:0,duration:0.55,ease:"power3.out"}},{0.15 + k * 0.15:.2f});')
        js.append(f'tl.fromTo("#{p}-bar{k}",{{scaleX:0,transformOrigin:"0% 50%"}},{{scaleX:1,transformOrigin:"0% 50%",duration:1.0,ease:"power2.out"}},{0.9 + k * 0.3:.2f});')
        js.append(f'tl.to("#{p}-ic{k}",{{y:-14,duration:0.9,yoyo:true,ease:"sine.inOut",repeat:{_reps(d - 0.8, 0.9) | 1}}},{0.8 + k * 0.4:.2f});')
    inner.append(f'<g id="{p}-vs"><circle cx="540" cy="820" r="62" fill="#0b1020" stroke="#fff" stroke-width="4"/>'
                 f'<text x="540" y="838" text-anchor="middle" fill="#fff" font-family="Inter" font-weight="900" font-size="44">VS</text></g>')
    js.append(f'tl.fromTo("#{p}-vs",{{scale:0,svgOrigin:"540 820"}},{{scale:1,svgOrigin:"540 820",duration:0.45,ease:"back.out(3)"}},0.6);')
    win = max(1.6, d * 0.55)
    js.append(f'tl.to("#{p}-pn0",{{opacity:0.45,duration:0.5}},{win:.2f});')
    js.append(f'tl.to("#{p}-pn1",{{scale:1.04,svgOrigin:"780 890",duration:0.5,ease:"back.out(2)"}},{win:.2f});')
    return _svg(p, "".join(inner)), "", "\n".join(js)


# =========================================================================== line graph

def _curve(shape: str, n=60):
    pts = []
    for i in range(n + 1):
        u = i / n
        if shape == "spike":
            v = math.exp(-((u - 0.3) ** 2) / 0.003)
        elif shape == "wide":
            v = 0.38 * math.exp(-((u - 0.45) ** 2) / 0.04)
        elif shape == "flat":
            v = 0.9 if u < 0.55 else 0.9 - (u - 0.55) * 1.2
        elif shape == "arch":
            v = math.sin(math.pi * u) ** 1.4 * 0.85
        elif shape == "decay":
            v = math.exp(-3.2 * u)
        elif shape == "cubic":
            v = u ** 3
        elif shape == "wobble":
            v = 0.5 + 0.35 * math.sin(u * 18) * math.exp(-u * 1.5)
        else:  # growth
            v = u ** 2.2
        pts.append((u, max(0.0, min(1.0, v))))
    return pts


def line_graph(p, d, a, scene):
    """Axes draw on, then one or two curves draw left-to-right with a glowing tip and soft area
    fill. Curve shapes follow the direction (spike vs wide, flat torque, growth, decay...)."""
    P = _P(scene)
    shapes = P.get("shapes") or ["growth"]
    x0, y0, x1, y1 = 140, 1180, 960, 600
    defs = "".join(f'<linearGradient id="{p}-ag{k}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c}" stop-opacity="0.4"/>'
                   f'<stop offset="1" stop-color="{c}" stop-opacity="0"/></linearGradient>'
                   for k, c in enumerate((_rgb(RED if len(shapes) > 1 else a), _rgb(a))))
    inner = [f'<path id="{p}-axes" d="M{x0},{y1 - 20} V{y0} H{x1 + 20}" fill="none" stroke="rgba(255,255,255,0.6)" stroke-width="5" stroke-linecap="round"/>']
    inner += [f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="rgba(255,255,255,0.07)" stroke-width="2"/>' for y in (1040, 900, 760, 620)]
    js = [f'tl.fromTo("#{p}-axes",{{opacity:0}},{{opacity:1,duration:0.4}},0.1);']
    draw = max(1.4, d * 0.55)
    for k, shape in enumerate(shapes[:2]):
        col = RED if (len(shapes) > 1 and k == 0) else a
        pts = [(x0 + (x1 - x0) * u, y0 - (y0 - y1) * v) for u, v in _curve(shape)]
        path = _poly_path(pts)
        area = path + f" L{x1},{y0} L{x0},{y0} Z"
        t0 = 0.4 + k * (draw * 0.6)
        inner.append(f'<path id="{p}-area{k}" d="{area}" fill="url(#{p}-ag{k if len(shapes) > 1 else 1})" opacity="0"/>')
        inner.append(f'<path id="{p}-ln{k}" d="{path}" fill="none" stroke="{_rgb(col)}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round" filter="url(#{p}-glow)"/>')
        inner.append(f'<circle id="{p}-tip{k}" r="14" fill="#fff" stroke="{_rgb(col)}" stroke-width="5" opacity="0"/>')
        js.append(_follow(f"{p}-ln{k}", f"{p}-tip{k}", t0, draw, draw=True, ease="power1.inOut"))
        js.append(f'tl.fromTo("#{p}-area{k}",{{opacity:0}},{{opacity:1,duration:{draw:.2f}}},{t0:.2f});')
        tag = (P.get("tags") or [None, None])[k] if P.get("tags") else None
        if tag:
            tx, ty = pts[int(len(pts) * (0.3 if shape == "spike" else 0.6))]
            inner.append(_tag(f"{p}-tg{k}", tx, ty - 30, tag, 30, _rgb(col)))
            js.append(f'tl.fromTo("#{p}-tg{k}",{{opacity:0,y:10}},{{opacity:1,y:0,duration:0.4}},{t0 + draw * 0.6:.2f});')
    return _svg(p, "".join(inner), defs), "", "\n".join(js)


# =========================================================================== gauges & meters

def gauge(p, d, a, scene):
    """Dial with ticks and a sweeping needle, a thermometer that fills, or a stopwatch whose
    hand sweeps while a counter ticks up to the number in the direction."""
    P = _P(scene)
    variant = P.get("variant", "dial")
    nums = P.get("numbers") or []
    val, label = (nums[0] if nums else (None, ""))
    inner, js = [], []
    cx, cy = 540, 900
    if variant == "thermo":
        inner.append(f'<rect x="490" y="560" width="100" height="520" rx="50" fill="rgba(255,255,255,0.08)" stroke="#fff" stroke-width="6"/>')
        inner.append(f'<circle cx="540" cy="1120" r="90" fill="{_rgb(RED)}" stroke="#fff" stroke-width="6" filter="url(#{p}-glow)"/>')
        inner.append(f'<rect id="{p}-mer" x="515" y="600" width="50" height="520" rx="25" fill="{_rgb(RED)}"/>')
        for i in range(9):
            inner.append(f'<line x1="600" y1="{620 + i * 55}" x2="{640 if i % 2 == 0 else 625}" y2="{620 + i * 55}" stroke="rgba(255,255,255,0.6)" stroke-width="4"/>')
        js.append(f'tl.fromTo("#{p}-mer",{{scaleY:0.05,transformOrigin:"50% 100%"}},{{scaleY:1,transformOrigin:"50% 100%",duration:{max(1.5, d * 0.6):.2f},ease:"power2.in"}},0.3);')
        for k in range(5):
            inner.append(icon("fire", f"{p}-hf{k}", 300 + (k % 2) * 480, 1180 - k * 120, 70, a))
            js.append(f'tl.fromTo("#{p}-hf{k}",{{opacity:0,y:40}},{{opacity:0.9,y:-60,duration:1.6,ease:"power1.out",repeat:{_reps(d - k * 0.3, 1.6)}}},{0.3 + k * 0.3:.2f});')
        if val is not None:
            inner.append(_tag(f"{p}-n", 760, 760, "0", 72, _rgb(RED), 900))
            js.append(_counter(f"{p}-n", val, 0.3, max(1.5, d * 0.6), suffix=label[:6]))
    elif variant == "timer":
        inner.append(f'<circle cx="{cx}" cy="{cy}" r="250" fill="rgba(255,255,255,0.06)" stroke="#fff" stroke-width="10"/>')
        inner.append(f'<rect x="{cx - 30}" y="{cy - 300}" width="60" height="40" rx="10" fill="#fff"/>')
        for i in range(12):
            ang = i * math.pi / 6
            inner.append(f'<line x1="{cx + 215 * math.sin(ang):.0f}" y1="{cy - 215 * math.cos(ang):.0f}" x2="{cx + 235 * math.sin(ang):.0f}" y2="{cy - 235 * math.cos(ang):.0f}" stroke="#fff" stroke-width="6"/>')
        circ = 2 * math.pi * 200
        inner.append(f'<circle id="{p}-arc" cx="{cx}" cy="{cy}" r="200" fill="none" stroke="{_rgb(a)}" stroke-width="40" stroke-dasharray="{circ:.0f}" '
                     f'stroke-dashoffset="{circ:.0f}" transform="rotate(-90 {cx} {cy})" opacity="0.55"/>')
        inner.append(f'<line id="{p}-hand" x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy - 200}" stroke="{_rgb(a)}" stroke-width="10" stroke-linecap="round"/>')
        inner.append(f'<circle cx="{cx}" cy="{cy}" r="16" fill="#fff"/>')
        js.append(f'tl.fromTo("#{p}-hand",{{rotation:0,svgOrigin:"{cx} {cy}"}},{{rotation:{360 * max(1, int(d / 2))},svgOrigin:"{cx} {cy}",duration:{d - 0.4:.2f},ease:"none"}},0.3);')
        js.append(f'tl.fromTo("#{p}-arc",{{attr:{{"stroke-dashoffset":{circ:.0f}}}}},{{attr:{{"stroke-dashoffset":0}},duration:{d - 0.4:.2f},ease:"none"}},0.3);')
        if val is not None:
            inner.append(_tag(f"{p}-n", cx, cy + 340, "0", 76, "#fff", 900))
            js.append(_counter(f"{p}-n", val, 0.3, max(1.5, d * 0.7), suffix=(" " + label[:12]) if label else "",
                               decimals=1 if val != int(val) else 0))
    else:  # dial
        r = 300
        inner.append(f'<path d="M{cx - r},{cy} A{r},{r} 0 0 1 {cx + r},{cy}" fill="none" stroke="rgba(255,255,255,0.12)" stroke-width="44" stroke-linecap="round"/>')
        arc_len = math.pi * r
        frac = 0.82
        if val is not None and label.strip() == "%":
            frac = max(0.05, min(1.0, val / 100))
        inner.append(f'<path id="{p}-arc" d="M{cx - r},{cy} A{r},{r} 0 0 1 {cx + r},{cy}" fill="none" stroke="{_rgb(a)}" stroke-width="44" stroke-linecap="round" '
                     f'stroke-dasharray="{arc_len:.0f}" stroke-dashoffset="{arc_len:.0f}" filter="url(#{p}-glow)"/>')
        for i in range(11):
            ang = math.pi + i * math.pi / 10
            inner.append(f'<line x1="{cx + (r - 70) * math.cos(ang):.0f}" y1="{cy + (r - 70) * math.sin(ang):.0f}" x2="{cx + (r - 40) * math.cos(ang):.0f}" '
                         f'y2="{cy + (r - 40) * math.sin(ang):.0f}" stroke="#fff" stroke-width="{6 if i % 5 == 0 else 3}"/>')
        inner.append(f'<line id="{p}-ndl" x1="{cx}" y1="{cy}" x2="{cx - r + 60}" y2="{cy}" stroke="{_rgb(RED)}" stroke-width="12" stroke-linecap="round"/>')
        inner.append(f'<circle cx="{cx}" cy="{cy}" r="26" fill="#fff"/>')
        sweep = max(1.4, d * 0.55)
        js.append(f'tl.fromTo("#{p}-ndl",{{rotation:0,svgOrigin:"{cx} {cy}"}},{{rotation:{180 * frac:.0f},svgOrigin:"{cx} {cy}",duration:{sweep:.2f},ease:"power2.inOut"}},0.4);')
        js.append(f'tl.to("#{p}-ndl",{{rotation:{180 * frac - 4:.0f},svgOrigin:"{cx} {cy}",duration:0.18,yoyo:true,repeat:{_reps(d - sweep - 0.5, 0.36) | 1}}},{0.4 + sweep:.2f});')
        js.append(f'tl.fromTo("#{p}-arc",{{attr:{{"stroke-dashoffset":{arc_len:.0f}}}}},{{attr:{{"stroke-dashoffset":{arc_len * (1 - frac):.0f}}},duration:{sweep:.2f},ease:"power2.inOut"}},0.4);')
        ic = (_icons(scene, 1) or ["gauge"])[0]
        inner.append(icon(ic, f"{p}-ic", cx, cy + 150, 120, a))
        if val is not None:
            inner.append(_tag(f"{p}-n", cx, cy + 300, "0", 80, "#fff", 900))
            js.append(_counter(f"{p}-n", val, 0.4, sweep, suffix=(label if label.strip() == "%" else (" " + label[:10] if label else "")),
                               decimals=1 if val != int(val) else 0))
    return _svg(p, "".join(inner)), "", "\n".join(js)


# =========================================================================== to-scale timeline

def timeline_scale(p, d, a, scene):
    """Years from the script placed to scale on a vertical ruler; a marker sweeps down,
    each event pops with an icon, and brackets show the gaps between them."""
    P = _P(scene)
    years = sorted({y for y, _ in (P.get("years") or [])})
    if len(years) < 2:
        return _zoom_timeline(p, d, a, scene)
    years = years[:4]
    texts = {y: t for y, t in P.get("years")}
    y_top, y_bot = 600, 1230
    lo, hi = years[0], years[-1]
    span = max(1, hi - lo)

    def ypos(yr):
        return y_top + (yr - lo) / span * (y_bot - y_top)

    inner = [f'<rect x="372" y="{y_top}" width="16" height="{y_bot - y_top}" rx="8" fill="rgba(255,255,255,0.12)"/>',
             f'<rect id="{p}-fill" x="372" y="{y_top}" width="16" height="{y_bot - y_top}" rx="8" fill="{_rgb(a)}" filter="url(#{p}-glow)"/>']
    sweep = max(1.6, d * 0.5)
    js = [f'tl.fromTo("#{p}-fill",{{scaleY:0,transformOrigin:"50% 0%"}},{{scaleY:1,transformOrigin:"50% 0%",duration:{sweep:.2f},ease:"power1.inOut"}},0.3);']
    used: set[str] = set()
    for i, yr in enumerate(years):
        y = ypos(yr)
        ic = pick_icon(texts.get(yr, ""), used) or ("pyramid" if yr < 0 else "calendar")
        used.add(ic)
        lab = f"{abs(yr)} BCE" if yr < 0 else (f"{yr} CE" if yr < 1000 else str(yr))
        t = 0.3 + sweep * (y - y_top) / (y_bot - y_top)
        inner.append(f'<g id="{p}-m{i}"><circle cx="230" cy="{y:.0f}" r="64" fill="{_rgba(a, 0.15)}" stroke="{_rgb(a)}" stroke-width="3"/>'
                     + icon(ic, f"{p}-i{i}", 230, y, 80, a)
                     + f'<circle cx="380" cy="{y:.0f}" r="16" fill="{_rgb(a)}" stroke="#fff" stroke-width="4"/>'
                     + _tag(f"{p}-yl{i}", 430, int(y + 11), lab, 34, "#fff", 800, "start") + "</g>")
        js.append(f'tl.fromTo("#{p}-m{i}",{{opacity:0,x:-30}},{{opacity:1,x:0,duration:0.4,ease:"back.out(2)"}},{t:.2f});')
    for k in range(len(years) - 1):
        ya, yb = ypos(years[k]), ypos(years[k + 1])
        gap = years[k + 1] - years[k]
        col = _rgb(a) if k == len(years) - 2 else "rgba(255,255,255,0.75)"
        inner.append(f'<g id="{p}-br{k}"><path d="M800,{ya + 8:.0f} H830 V{yb - 8:.0f} H800" fill="none" stroke="{col}" stroke-width="6" stroke-linejoin="round"/>'
                     + _tag(f"{p}-bt{k}", 850, int((ya + yb) / 2 + 12), f"{gap:,} yrs", 34, col, 900, "start") + "</g>")
        js.append(f'tl.fromTo("#{p}-br{k}",{{opacity:0,scaleY:0,svgOrigin:"830 {ya:.0f}"}},{{opacity:1,scaleY:1,svgOrigin:"830 {ya:.0f}",duration:0.6}},{0.5 + sweep + k * 0.4:.2f});')
    return _svg(p, "".join(inner)), "", "\n".join(js)


def _zoom_timeline(p, d, a, scene):
    """No usable years: a horizontal timeline that 'zooms out', ticks spreading apart while
    era icons slide along it."""
    inner = [f'<line x1="60" y1="900" x2="1020" y2="900" stroke="rgba(255,255,255,0.5)" stroke-width="6"/>',
             f'<g id="{p}-ticks">' + "".join(f'<line x1="{540 + k * 40}" y1="880" x2="{540 + k * 40}" y2="920" stroke="#fff" stroke-width="4"/>' for k in range(-13, 14)) + "</g>"]
    ics = _icons(scene, 3)
    js = [f'tl.fromTo("#{p}-ticks",{{scaleX:0.25,svgOrigin:"540 900"}},{{scaleX:1.6,svgOrigin:"540 900",duration:{d - 0.3:.2f},ease:"power1.inOut"}},0.2);']
    for i, ic in enumerate(ics):
        x = 240 + i * 300
        inner.append(f'<g id="{p}-e{i}">' + icon(ic, f"{p}-ei{i}", x, 740, 130, a) + f'<line x1="{x}" y1="810" x2="{x}" y2="880" stroke="{_rgb(a)}" stroke-width="5"/></g>')
        js.append(f'tl.fromTo("#{p}-e{i}",{{opacity:0,y:-40}},{{opacity:1,y:0,duration:0.5,ease:"back.out(2)"}},{0.4 + i * 0.4:.2f});')
        js.append(f'tl.to("#{p}-e{i}",{{x:{(i - 1) * 120},duration:{max(0.5, d - 1.5):.2f},ease:"power1.inOut"}},{1.2:.2f});')
    return _svg(p, "".join(inner)), "", "\n".join(js)


# =========================================================================== flow chain

def flow_chain(p, d, a, scene):
    """'A -> B -> C' directions (energy, data, exhaust, signals): icon nodes on a glowing path,
    a token travels through, then a continuous stream keeps flowing."""
    P = _P(scene)
    parts = [x for x in (P.get("parts") or []) if x][:4]
    if len(parts) < 2:
        parts = [""] * 3
    scene.points = [w if len(w.split()) <= 3 else "" for w in parts]
    return icon_process(p, d, a, scene)


# =========================================================================== waves

_WAVE_JS = r"""
(function(){
  var o={t:0}, els=[@ids@], amps=[@amps@], lens=[@lens@], ys=[@ys@], mode="@mode@";
  function path(k, phase, amp, lam, y){ var s="M40,"+y; for(var x=40;x<=1040;x+=8){
      var A=amp, L=lam;
      if(mode==="redshift"){ var u=Math.min(1,o.t/@dur@); L=lam*(1+1.6*u); }
      if(mode==="decay"){ A=amp*Math.max(0,1-o.t/@dur@); }
      s+=" L"+x+","+(y+A*Math.sin((x/L)*6.283-phase)).toFixed(1); } return s; }
  function draw(){ for(var k=0;k<els.length;k++){ var sign=(mode==="cancel"&&k===1)?-1:1;
      var ph=o.t*6+(mode==="cancel"&&k===1?Math.PI:0);
      if(mode==="cancel"&&k===2){ var u=Math.min(1,o.t/(@dur@*0.5)); document.querySelector(els[k]).setAttribute("d", path(k, ph, amps[k]*(1-u), lens[k], ys[k])); continue; }
      document.querySelector(els[k]).setAttribute("d", path(k, ph, amps[k], lens[k], ys[k])); } }
  draw();
  tl.fromTo(o,{t:0},{t:@dur@,duration:@dur@,ease:"none",onUpdate:draw},0);
})();
"""


def waves(p, d, a, scene):
    """Live sine waves: travelling (signal/sound), redshift (wavelength stretches, blue->red),
    noise-cancelling (anti-phase wave flattens the sum), or decay (sound dies in a vacuum)."""
    P = _P(scene)
    mode = P.get("variant", "travel")
    ids, amps, lens, ys, inner = [], [], [], [], []
    if mode == "cancel":
        spec = [(ORANGE, 70, 220, 720), (BLUE, 70, 220, 900), (GREEN, 70, 220, 1100)]
    elif mode == "redshift":
        spec = [(BLUE, 90, 120, 900)]
    else:
        spec = [(a, 80, 160, 900)]
    for k, (col, amp, lam, y) in enumerate(spec):
        gid = f"{p}-w{k}"
        inner.append(f'<path id="{gid}" d="M40,{y} L1040,{y}" fill="none" stroke="{_rgb(col)}" stroke-width="9" stroke-linecap="round" filter="url(#{p}-glow)"/>')
        ids.append(f'"#{gid}"')
        amps.append(str(amp))
        lens.append(str(lam))
        ys.append(str(y))
    js = [_t(_WAVE_JS, ids=",".join(ids), amps=",".join(amps), lens=",".join(lens), ys=",".join(ys), mode=mode, dur=f"{d:.2f}")]
    if mode == "redshift":
        js.append(f'tl.to("#{p}-w0",{{stroke:"rgb(239,68,68)",duration:{d * 0.8:.2f},ease:"none"}},0.2);')
    if mode in ("travel", "decay"):
        ics = _icons(scene, 2)
        inner.append(icon(ics[0], f"{p}-src", 110, 720, 130, a))
        inner.append(icon(ics[1], f"{p}-dst", 970, 720, 130, a))
        js.append(f'tl.fromTo("#{p}-src",{{scale:0.9,svgOrigin:"110 720"}},{{scale:1.1,svgOrigin:"110 720",duration:0.3,yoyo:true,repeat:{_reps(d, 0.3) | 1}}},0);')
    if mode == "cancel":
        inner.append(icon("headphones", f"{p}-hp", 540, 1260, 120, a))
    return _svg(p, "".join(inner)), "", "\n".join(js)


# =========================================================================== impact

def impact(p, d, a, scene):
    """An object rushes in and hits: flash, shockwave rings, crack lines and debris that fly
    out and fall (seeded, deterministic). Explosion variant: a silent burst with rays."""
    P = _P(scene)
    rnd = _rnd(p)
    variant = P.get("variant", "hit")
    cx, cy = 600, 860
    hit = 0.9
    inner, js = [], []
    if variant == "burst":
        hit = 0.5
        cyc = 1.6
        reps = _reps(d - hit, cyc)  # keep flashing through the whole scene
        for k in range(16):
            ang = k * math.pi / 8
            inner.append(f'<line id="{p}-ray{k}" x1="{cx}" y1="{cy}" x2="{cx + 380 * math.cos(ang):.0f}" y2="{cy + 380 * math.sin(ang):.0f}" '
                         f'stroke="{_rgb(YEL if k % 2 else a)}" stroke-width="8" stroke-linecap="round" opacity="0"/>')
            js.append(f'tl.fromTo("#{p}-ray{k}",{{opacity:1,scale:0.1,svgOrigin:"{cx} {cy}"}},{{opacity:0,scale:1,svgOrigin:"{cx} {cy}",duration:{cyc:.2f},ease:"power2.out",repeat:{reps}}},{hit + (k % 3) * 0.05:.2f});')
        inner.append(f'<circle id="{p}-core" cx="{cx}" cy="{cy}" r="60" fill="#fff" filter="url(#{p}-glow)"/>')
        js.append(f'tl.fromTo("#{p}-core",{{scale:0.1,opacity:1,svgOrigin:"{cx} {cy}"}},{{scale:3,opacity:0,svgOrigin:"{cx} {cy}",duration:{cyc:.2f},ease:"power3.out",repeat:{reps}}},{hit:.2f});')
        # a persistent nova between flashes, so the scene never goes empty
        inner.append(f'<circle id="{p}-nova" cx="{cx}" cy="{cy}" r="70" fill="{_rgb(YEL)}" opacity="0.85" filter="url(#{p}-glow)"/>')
        inner.append(f'<circle id="{p}-halo" cx="{cx}" cy="{cy}" r="150" fill="{_rgba(a, 0.18)}"/>')
        js.append(f'tl.fromTo("#{p}-nova",{{scale:0.2,svgOrigin:"{cx} {cy}"}},{{scale:1,svgOrigin:"{cx} {cy}",duration:0.4,ease:"back.out(3)"}},{hit:.2f});')
        js.append(f'tl.to("#{p}-nova",{{scale:1.35,svgOrigin:"{cx} {cy}",duration:0.4,yoyo:true,ease:"sine.inOut",repeat:{_reps(d - hit - 0.4, 0.4) | 1}}},{hit + 0.4:.2f});')
        js.append(f'tl.to("#{p}-halo",{{scale:1.5,svgOrigin:"{cx} {cy}",duration:0.8,yoyo:true,ease:"sine.inOut",repeat:{_reps(d, 0.8) | 1}}},0);')
        inner.append(icon("star", f"{p}-wit", 540, 1240, 110, a))
    else:
        target = (_icons(scene, 2) + ["glass"])[1] if variant == "hit" else "glass"
        inner.append(f'<g id="{p}-tg">' + icon(P.get("target_icon") or "glass", f"{p}-tgi", cx, cy, 320, a) + "</g>")
        mover = P.get("mover_icon") or (_icons(scene, 1)[0])
        inner.append(f'<g id="{p}-mv">' + icon(mover, f"{p}-mvi", 0, 0, 150, a) + "</g>")
        js.append(f'tl.fromTo("#{p}-tg",{{opacity:0,scale:0.9,svgOrigin:"{cx} {cy}"}},{{opacity:1,scale:1,svgOrigin:"{cx} {cy}",duration:0.4}},0);')
        js.append(f'tl.fromTo("#{p}-mv",{{x:-150,y:{cy - 260}}},{{x:{cx - 170},y:{cy - 20},duration:{hit - 0.15:.2f},ease:"power3.in"}},0.15);')
        js.append(f'tl.to("#{p}-mv",{{x:{cx - 330},y:{cy + 160},rotation:-40,opacity:0.3,duration:0.8,ease:"power2.out"}},{hit:.2f});')
        js.append(f'tl.to("#{p}-tg",{{x:14,duration:0.05,yoyo:true,repeat:5}},{hit:.2f});')
        for k in range(9):
            ang = k * 2 * math.pi / 9 + rnd.uniform(-0.2, 0.2)
            L = rnd.uniform(120, 220)
            inner.append(f'<line id="{p}-ck{k}" x1="{cx}" y1="{cy}" x2="{cx + L * math.cos(ang):.0f}" y2="{cy + L * math.sin(ang):.0f}" stroke="#fff" stroke-width="4" '
                         f'stroke-dasharray="{L:.0f}" stroke-dashoffset="{L:.0f}"/>')
            js.append(f'tl.to("#{p}-ck{k}",{{attr:{{"stroke-dashoffset":0}},duration:0.25,ease:"power2.out"}},{hit + k * 0.02:.2f});')
    for k in range(3):
        inner.append(f'<circle id="{p}-sw{k}" cx="{cx}" cy="{cy}" r="20" fill="none" stroke="{_rgb(a)}" stroke-width="6" opacity="0"/>')
        js.append(f'tl.fromTo("#{p}-sw{k}",{{attr:{{r:20}},opacity:0.9}},{{attr:{{r:{320 + k * 80}}},opacity:0,duration:1.0,ease:"power2.out"}},{hit + k * 0.12:.2f});')
    for k in range(22):
        ang = rnd.uniform(0, 2 * math.pi)
        sp = rnd.uniform(160, 420)
        dx, dy = sp * math.cos(ang), sp * math.sin(ang) + 260
        s = rnd.uniform(8, 20)
        inner.append(f'<rect id="{p}-db{k}" x="{cx - s / 2:.0f}" y="{cy - s / 2:.0f}" width="{s:.0f}" height="{s:.0f}" fill="{_rgba((255, 255, 255), 0.85) if k % 3 else _rgb(a)}" opacity="0"/>')
        js.append(f'tl.fromTo("#{p}-db{k}",{{x:0,y:0,rotation:0,opacity:1}},{{x:{dx:.0f},y:{dy:.0f},rotation:{rnd.randint(-360, 360)},opacity:0,duration:1.3,ease:"power1.out"}},{hit:.2f});')
    return _svg(p, "".join(inner)), "", "\n".join(js)


# =========================================================================== exploded layers

def layers(p, d, a, scene):
    """Isometric slabs stacked tight, then pulled apart into an exploded view, glowing in
    turn; short tags name each layer when the direction lists them."""
    P = _P(scene)
    parts = [x for x in (P.get("parts") or []) if x][:4] or ["", "", ""]
    n = len(parts)
    cols = [a, BLUE, GREEN, YEL]
    inner, js = [], []
    for i in range(n):
        y = 900 + (i - (n - 1) / 2) * 34
        pts = f"300,{y} 540,{y - 110} 780,{y} 540,{y + 110}"
        inner.append(f'<g id="{p}-ly{i}"><polygon points="{pts}" fill="{_rgba(cols[i % 4], 0.35)}" stroke="{_rgb(cols[i % 4])}" stroke-width="4"/>'
                     f'<polygon points="300,{y} 540,{y + 110} 540,{y + 130} 300,{y + 20}" fill="{_rgba(cols[i % 4], 0.6)}"/>'
                     f'<polygon points="780,{y} 540,{y + 110} 540,{y + 130} 780,{y + 20}" fill="{_rgba(cols[i % 4], 0.45)}"/>'
                     + (_tag(f"{p}-lt{i}", 820, int(y + 10), parts[i], 30, _rgb(cols[i % 4]), 800, "start") if parts[i] else "") + "</g>")
        spread = (i - (n - 1) / 2) * 170 - (i - (n - 1) / 2) * 34
        js.append(f'tl.fromTo("#{p}-ly{i}",{{opacity:0,y:-60}},{{opacity:1,y:0,duration:0.4,ease:"power3.out"}},{0.2 + i * 0.12:.2f});')
        js.append(f'tl.to("#{p}-ly{i}",{{y:{spread:.0f},duration:0.9,ease:"power3.inOut"}},{0.9:.2f});')
        js.append(f'tl.to("#{p}-ly{i}",{{scale:1.05,svgOrigin:"540 {y:.0f}",duration:0.3,yoyo:true,repeat:1}},{2.0 + i * 0.4:.2f});')
    return _svg(p, "".join(inner)), "", "\n".join(js)


# =========================================================================== space

def space(p, d, a, scene):
    """Space dioramas: black hole (rotating accretion ring, infalling stars), solar line-up
    (planets on orbits, highlighted world pulses), spacetime funnel (warped grid + orbiting
    mass), star field (twinkling sky over a ridge), or generic orbits."""
    P = _P(scene)
    v = P.get("variant", "orbits")
    rnd = _rnd(p)
    inner, js = [], []
    for k in range(70):
        x, y, r = rnd.uniform(40, 1040), rnd.uniform(500, 1320), rnd.uniform(1.5, 4)
        inner.append(f'<circle id="{p}-st{k}" cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="#fff" opacity="{rnd.uniform(0.3, 0.9):.2f}"/>')
        if k % 3 == 0:
            js.append(f'tl.to("#{p}-st{k}",{{opacity:0.1,duration:{rnd.uniform(0.3, 0.9):.2f},yoyo:true,repeat:{_reps(d, 0.6) | 1}}},{rnd.uniform(0, 1):.2f});')
    cx, cy = 540, 900
    if v == "blackhole":
        defs = (f'<radialGradient id="{p}-disk" cx="0.5" cy="0.5" r="0.5"><stop offset="0.45" stop-color="rgba(0,0,0,0)"/>'
                f'<stop offset="0.6" stop-color="#fde68a"/><stop offset="0.8" stop-color="#f97316"/><stop offset="1" stop-color="rgba(120,20,0,0)"/></radialGradient>')
        inner.append(f'<g id="{p}-disk"><ellipse cx="{cx}" cy="{cy}" rx="420" ry="130" fill="url(#{p}-disk)"/></g>')
        inner.append(f'<ellipse id="{p}-ring" cx="{cx}" cy="{cy}" rx="330" ry="100" fill="none" stroke="#fde68a" stroke-width="10" stroke-dasharray="60 40" filter="url(#{p}-glow)"/>')
        inner.append(f'<circle cx="{cx}" cy="{cy}" r="190" fill="none" stroke="#fb923c" stroke-width="14" filter="url(#{p}-glow)"/>')
        inner.append(f'<circle cx="{cx}" cy="{cy}" r="175" fill="#000"/>')
        js.append(f'tl.fromTo("#{p}-ring",{{attr:{{"stroke-dashoffset":0}}}},{{attr:{{"stroke-dashoffset":-1000}},duration:{d:.2f},ease:"none"}},0);')
        js.append(f'tl.fromTo("#{p}-disk",{{scale:0.8,opacity:0,svgOrigin:"{cx} {cy}"}},{{scale:1,opacity:1,svgOrigin:"{cx} {cy}",duration:0.8}},0);')
        for k in range(6):
            ang0 = k * math.pi / 3
            pts = []
            for i in range(60):
                u = i / 59
                r = 520 * (1 - u) + 175 * u
                ang = ang0 + u * 4
                pts.append((cx + r * math.cos(ang), cy + r * 0.45 * math.sin(ang)))
            inner.append(f'<path id="{p}-sp{k}" d="{_poly_path(pts)}" fill="none" stroke="none"/><circle id="{p}-dot{k}" r="7" fill="#fff" opacity="0"/>')
            js.append(_follow(f"{p}-sp{k}", f"{p}-dot{k}", 0.3 + k * 0.4, 2.2, ease="power2.in", rep=_reps(d - 0.3 - k * 0.4, 2.2)))
        return _svg(p, "".join(inner), defs), "", "\n".join(js)
    if v == "solar":
        inner.append(f'<circle cx="-40" cy="{cy}" r="200" fill="#fbbf24" filter="url(#{p}-glow)"/>')
        names = ["mercury", "venus", "earth", "mars"]
        hi = P.get("highlight") or []
        cols = [(156, 163, 175), (249, 115, 22), (59, 130, 246), (220, 38, 38)]
        for k, nm in enumerate(names):
            R = 260 + k * 170
            inner.append(f'<circle cx="-40" cy="{cy}" r="{R}" fill="none" stroke="rgba(255,255,255,0.18)" stroke-width="3"/>')
            size = 26 + k * 6
            inner.append(f'<g id="{p}-pl{k}"><circle cx="{-40 + R}" cy="{cy}" r="{size}" fill="{_rgb(cols[k])}"/>'
                         + (f'<circle cx="{-40 + R}" cy="{cy}" r="{size + 18}" fill="none" stroke="#fff" stroke-width="4"/>' if nm in hi else "") + "</g>")
            js.append(f'tl.fromTo("#{p}-pl{k}",{{rotation:{-20 - k * 6},svgOrigin:"-40 {cy}"}},{{rotation:{20 - k * 4},svgOrigin:"-40 {cy}",duration:{d:.2f},ease:"none"}},0);')
            if nm in hi:
                js.append(f'tl.to("#{p}-pl{k}",{{scale:1.25,svgOrigin:"{-40 + R} {cy}",duration:0.5,yoyo:true,repeat:{_reps(d - 1, 0.5) | 1}}},0.8);')
        return _svg(p, "".join(inner)), "", "\n".join(js)
    if v == "spacetime":
        for i in range(-6, 7):
            pts_h, pts_v = [], []
            for j in range(41):
                u = -6 + j * 0.3
                for (X, Y, acc) in ((u, i, pts_h), (i, u, pts_v)):
                    r = math.hypot(X, Y)
                    sink = 260 * math.exp(-r * r / 6)
                    acc.append((cx + X * 70, cy - 80 + Y * 28 + sink))
            inner.append(f'<path d="{_poly_path(pts_h)}" fill="none" stroke="{_rgba(a, 0.45)}" stroke-width="2.5"/>')
            inner.append(f'<path d="{_poly_path(pts_v)}" fill="none" stroke="{_rgba(a, 0.45)}" stroke-width="2.5"/>')
        inner.append(f'<circle id="{p}-mass" cx="{cx}" cy="{cy + 150}" r="70" fill="#fbbf24" filter="url(#{p}-glow)"/>')
        js.append(f'tl.fromTo("#{p}-mass",{{attr:{{cy:{cy - 300}}},opacity:0}},{{attr:{{cy:{cy + 150}}},opacity:1,duration:1.0,ease:"bounce.out"}},0.2);')
        orb = [(cx + 300 * math.cos(t / 30 * 2 * math.pi), cy + 120 + 90 * math.sin(t / 30 * 2 * math.pi)) for t in range(31)]
        inner.append(f'<path id="{p}-orb" d="{_poly_path(orb)}" fill="none" stroke="rgba(255,255,255,0.25)" stroke-width="2"/><circle id="{p}-moon" r="22" fill="{_rgb(BLUE)}" opacity="0"/>')
        js.append(_follow(f"{p}-orb", f"{p}-moon", 1.0, 2.0, rep=_reps(d - 1.0, 2.0)))
        return _svg(p, "".join(inner)), "", "\n".join(js)
    if v == "sky":
        inner.append('<path d="M0,1320 L0,1150 L180,1020 L320,1110 L470,960 L640,1100 L800,1000 L1080,1160 L1080,1320 Z" fill="#05070d"/>')
        for k in range(8):
            x, y = rnd.uniform(100, 980), rnd.uniform(560, 900)
            inner.append(icon("star", f"{p}-bs{k}", x, y, rnd.uniform(30, 60), YEL))
            js.append(f'tl.to("#{p}-bs{k}",{{opacity:0.25,scale:0.7,svgOrigin:"{x:.0f} {y:.0f}",duration:{rnd.uniform(0.15, 0.4):.2f},yoyo:true,repeat:{_reps(d, 0.3) | 1}}},{rnd.uniform(0, 0.6):.2f});')
        return _svg(p, "".join(inner)), "", "\n".join(js)
    # orbits (default)
    ic = (_icons(scene, 2))
    inner.append(f'<circle cx="{cx}" cy="{cy}" r="150" fill="{_rgba(BLUE, 0.85)}" filter="url(#{p}-glow)"/>')
    for k, (rx, ry, per) in enumerate(((330, 120, 2.6), (440, 170, 3.8))):
        orb = [(cx + rx * math.cos(t / 40 * 2 * math.pi), cy + ry * math.sin(t / 40 * 2 * math.pi)) for t in range(41)]
        inner.append(f'<path id="{p}-o{k}" d="{_poly_path(orb)}" fill="none" stroke="rgba(255,255,255,0.3)" stroke-width="3" stroke-dasharray="10 10"/>'
                     f'<circle id="{p}-s{k}" r="{18 + k * 6}" fill="{_rgb(a if k == 0 else (229, 231, 235))}" opacity="0"/>')
        js.append(_follow(f"{p}-o{k}", f"{p}-s{k}", 0.2 + k * 0.3, per, rep=_reps(d - 0.2 - k * 0.3, per)))
    inner.append(icon(ic[0], f"{p}-cic", cx, cy, 150, (255, 255, 255)))
    return _svg(p, "".join(inner)), "", "\n".join(js)


# =========================================================================== particles

def particle_field(p, d, a, scene):
    """Particles with a purpose: air streaming past an object, rain falling, heat rising,
    or molecules bouncing inside a container that compresses."""
    P = _P(scene)
    v = P.get("variant", "air")
    rnd = _rnd(p)
    inner, js = [], []
    ic = _icons(scene, 1)[0]
    if v == "molecules":
        inner.append(f'<rect id="{p}-box" x="240" y="600" width="600" height="600" rx="30" fill="rgba(255,255,255,0.05)" stroke="#fff" stroke-width="5"/>')
        inner.append(f'<rect id="{p}-pis" x="250" y="560" width="580" height="40" rx="8" fill="#9ca3af"/>')
        js.append(f'tl.to("#{p}-pis",{{y:220,duration:{max(1.2, d * 0.5):.2f},ease:"power2.inOut"}},0.6);')
        for k in range(36):
            x, y = rnd.uniform(270, 810), rnd.uniform(640, 1170)
            inner.append(f'<circle id="{p}-m{k}" cx="{x:.0f}" cy="{y:.0f}" r="14" fill="{_rgb(BLUE if k % 3 else a)}"/>')
            dx, dy, dur = rnd.uniform(-120, 120), rnd.uniform(-120, 120), rnd.uniform(0.35, 0.7)
            js.append(f'tl.to("#{p}-m{k}",{{x:{dx:.0f},y:{dy:.0f},duration:{dur:.2f},yoyo:true,ease:"none",repeat:{_reps(d, dur) | 1}}},0);')
        js.append(f'tl.to("#{p}-box",{{attr:{{y:820,height:380}},duration:{max(1.2, d * 0.5):.2f},ease:"power2.inOut"}},0.6);')
        return _svg(p, "".join(inner)), "", "\n".join(js)
    inner.append(icon(ic, f"{p}-obj", 540, 900, 260, a))
    js.append(f'tl.fromTo("#{p}-obj",{{opacity:0,scale:0.7,svgOrigin:"540 900"}},{{opacity:1,scale:1,svgOrigin:"540 900",duration:0.6,ease:"back.out(2)"}},0.1);')
    for k in range(48):
        x, y = rnd.uniform(40, 1040), rnd.uniform(540, 1280)
        dur = rnd.uniform(0.6, 1.4)
        if v == "rain":
            inner.append(f'<line id="{p}-p{k}" x1="{x:.0f}" y1="{y:.0f}" x2="{x - 8:.0f}" y2="{y + 34:.0f}" stroke="{_rgba(BLUE, 0.8)}" stroke-width="4" stroke-linecap="round"/>')
            js.append(f'tl.fromTo("#{p}-p{k}",{{y:-500}},{{y:500,duration:{dur * 0.7:.2f},ease:"none",repeat:{_reps(d, dur * 0.7)}}},{rnd.uniform(0, 0.6):.2f});')
        elif v == "heat":
            inner.append(f'<circle id="{p}-p{k}" cx="{x:.0f}" cy="{y + 200:.0f}" r="{rnd.uniform(10, 26):.0f}" fill="{_rgba(ORANGE if k % 2 else RED, 0.45)}"/>')
            js.append(f'tl.fromTo("#{p}-p{k}",{{y:0,opacity:0.9,scale:0.6}},{{y:-420,opacity:0,scale:1.4,duration:{dur * 1.5:.2f},ease:"power1.out",repeat:{_reps(d, dur * 1.5)}}},{rnd.uniform(0, 0.8):.2f});')
        else:  # air / wind / smoke streaming past the object
            inner.append(f'<line id="{p}-p{k}" x1="{x - 1100:.0f}" y1="{y:.0f}" x2="{x - 1040:.0f}" y2="{y:.0f}" stroke="{_rgba(BLUE, 0.75)}" stroke-width="5" stroke-linecap="round"/>')
            bend = (-70 if y < 900 else 70) * math.exp(-((y - 900) ** 2) / 40000)
            js.append(f'tl.fromTo("#{p}-p{k}",{{x:0,y:0}},{{x:2200,y:{bend:.0f},duration:{dur:.2f},ease:"none",repeat:{_reps(d, dur)}}},{rnd.uniform(0, 0.8):.2f});')
    return _svg(p, "".join(inner)), "", "\n".join(js)


# =========================================================================== map pin

def map_pin(p, d, a, scene):
    """City map (streets, blocks); the pin drops and pulses. With 'drift': it slides off by a
    few blocks, turns red, then snaps back to the exact corner."""
    P = _P(scene)
    rnd = _rnd(p)
    inner = [f'<rect x="60" y="540" width="960" height="760" rx="30" fill="#0f1a2e"/>']
    for k in range(7):
        inner.append(f'<line x1="60" y1="{600 + k * 110}" x2="1020" y2="{600 + k * 110}" stroke="rgba(255,255,255,0.18)" stroke-width="{14 if k % 3 == 0 else 6}"/>')
        inner.append(f'<line x1="{120 + k * 140}" y1="540" x2="{120 + k * 140}" y2="1300" stroke="rgba(255,255,255,0.18)" stroke-width="{14 if k % 3 == 1 else 6}"/>')
    for k in range(10):
        inner.append(f'<rect x="{rnd.choice(range(140, 900, 140)) + 14}" y="{rnd.choice(range(610, 1200, 110)) + 12}" width="110" height="84" rx="8" fill="{_rgba(a, 0.12)}"/>')
    tx, ty = 540, 930
    inner.append(f'<circle id="{p}-pulse" cx="{tx}" cy="{ty}" r="20" fill="none" stroke="{_rgb(a)}" stroke-width="5" opacity="0"/>')
    inner.append(f'<g id="{p}-pin">' + icon("pin", f"{p}-pi", tx, ty - 70, 140, a) + "</g>")
    js = [f'tl.fromTo("#{p}-pin",{{y:-500,opacity:0}},{{y:0,opacity:1,duration:0.8,ease:"bounce.out"}},0.3);',
          f'tl.fromTo("#{p}-pulse",{{attr:{{r:20}},opacity:0.9}},{{attr:{{r:140}},opacity:0,duration:1.2,repeat:{_reps(d - 1.1, 1.2)}}},1.1);']
    if P.get("variant") == "drift":
        js.append(f'tl.to("#{p}-pin",{{x:300,y:-160,duration:1.0,ease:"power1.inOut"}},{max(1.4, d * 0.35):.2f});')
        js.append(f'tl.to("#{p}-pin",{{x:0,y:0,duration:0.5,ease:"back.out(2)"}},{max(2.6, d * 0.7):.2f});')
    return _svg(p, "".join(inner)), "", "\n".join(js)


# =========================================================================== lock & key

def lock_key(p, d, a, scene):
    """A message envelope travels phone -> padlock -> phone. At the lock it scrambles into
    flickering glyphs; a key flies in and unlocks it on arrival. Optional interceptor sees
    only noise."""
    P = _P(scene)
    rnd = _rnd(p)
    inner, js = [], []
    inner.append(icon("phone", f"{p}-ph0", 180, 900, 170, a))
    inner.append(icon("phone", f"{p}-ph1", 900, 900, 170, a))
    inner.append(f'<g id="{p}-lk">' + icon("lock", f"{p}-lki", 540, 700, 180, YEL) + "</g>")
    path = f"M260,900 Q540,640 820,900"
    inner.append(f'<path id="{p}-route" d="{path}" fill="none" stroke="rgba(255,255,255,0.25)" stroke-width="6" stroke-dasharray="14 12"/>')
    inner.append(f'<circle id="{p}-pkt" r="22" fill="{_rgb(a)}" filter="url(#{p}-glow)" opacity="0"/>')
    travel = max(1.8, d * 0.6)
    js.append(_follow(f"{p}-route", f"{p}-pkt", 0.4, travel, ease="power1.inOut"))
    glyphs = "0123456789ABCDEF#@%&"
    for k in range(10):
        x, y = 340 + k * 42, 1120
        g = rnd.choice(glyphs)
        inner.append(f'<text id="{p}-g{k}" x="{x}" y="{y}" fill="{_rgb(a)}" font-family="JetBrains Mono" font-weight="700" font-size="44" opacity="0">{g}</text>')
        js.append(f'tl.fromTo("#{p}-g{k}",{{opacity:0}},{{opacity:1,duration:0.08,yoyo:true,repeat:{_reps(travel, 0.16) | 1}}},{0.4 + travel * 0.4 + k * 0.03:.2f});')
    inner.append(f'<g id="{p}-key">' + icon("key", f"{p}-ki", 0, 0, 140, YEL) + "</g>")
    js.append(f'tl.fromTo("#{p}-lk",{{scale:0,svgOrigin:"540 700"}},{{scale:1,svgOrigin:"540 700",duration:0.4,ease:"back.out(3)"}},0.2);')
    js.append(f'tl.fromTo("#{p}-key",{{x:1100,y:600,rotation:-90,opacity:0}},{{x:900,y:760,rotation:0,opacity:1,duration:0.6,ease:"power3.out"}},{0.4 + travel - 0.2:.2f});')
    js.append(f'tl.to("#{p}-ph1",{{scale:1.12,svgOrigin:"900 900",duration:0.25,yoyo:true,repeat:1}},{0.4 + travel:.2f});')
    if P.get("variant") == "intercept":
        inner.append(f'<g id="{p}-hk">' + icon("person", f"{p}-hki", 540, 1250, 130, RED, fill="#0b0b10") + "</g>")
        js.append(f'tl.fromTo("#{p}-hk",{{opacity:0,y:60}},{{opacity:1,y:0,duration:0.5}},{0.4 + travel * 0.3:.2f});')
    return _svg(p, "".join(inner)), "", "\n".join(js)


# =========================================================================== equation

def equation(p, d, a, scene):
    """The formula from the direction builds glyph by glyph (it IS the visual for maths),
    with an orbit of related icons and a glow pulse on the result."""
    P = _P(scene)
    eq = (P.get("formula") or "").strip() or "a = b"
    eq = eq[:28]
    size = 96 if len(eq) <= 12 else 72 if len(eq) <= 20 else 56
    inner = [f'<rect x="80" y="720" width="920" height="300" rx="40" fill="rgba(255,255,255,0.05)" stroke="{_rgba(a, 0.6)}" stroke-width="3"/>']
    js = []
    cw = size * 0.6
    x0 = 540 - cw * len(eq) / 2
    for i, ch in enumerate(eq):
        chs = ch.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        col = _rgb(a) if ch in "=∝×^²³+-" else "#fff"
        inner.append(f'<text id="{p}-c{i}" x="{x0 + i * cw + cw / 2:.0f}" y="{900 + size * 0.35:.0f}" text-anchor="middle" fill="{col}" '
                     f'font-family="JetBrains Mono" font-weight="700" font-size="{size}">{chs}</text>')
        js.append(f'tl.fromTo("#{p}-c{i}",{{opacity:0,y:30}},{{opacity:1,y:0,duration:0.25,ease:"back.out(3)"}},{0.3 + i * 0.05:.2f});')
    js.append(f'tl.to("#{p}-svg rect",{{attr:{{"stroke-width":8}},duration:0.4,yoyo:true,repeat:{_reps(d - 1.5, 0.8) | 1}}},{1.2 + len(eq) * 0.05:.2f});')
    for k, ic in enumerate(_icons(scene, 3)):
        x = 240 + k * 300
        inner.append(icon(ic, f"{p}-i{k}", x, 1160, 110, a))
        js.append(f'tl.fromTo("#{p}-i{k}",{{opacity:0,y:30}},{{opacity:1,y:0,duration:0.4}},{1.0 + k * 0.2:.2f});')
        js.append(f'tl.to("#{p}-i{k}",{{y:-12,duration:0.8,yoyo:true,ease:"sine.inOut",repeat:{_reps(d - 1.5, 0.8) | 1}}},{1.5 + k * 0.2:.2f});')
    return _svg(p, "".join(inner)), "", "\n".join(js)


# =========================================================================== spiral / grid / crowd / bars / end card

def spiral(p, d, a, scene):
    """Fibonacci squares appear one by one while the golden spiral draws through them;
    sunflower seeds (phyllotaxis) bloom around it."""
    fib = [1, 1, 2, 3, 5, 8, 13]
    inner, js = [], []
    arc_pts = []
    # Fibonacci tiling in unit space: each new square attaches right, down, left, up in turn.
    x0, y0, x1, y1 = 0, 0, 1, 1
    raw = [(0, 0, 1)]
    for i, s in enumerate(fib[1:], 1):
        side = (i - 1) % 4
        if side == 0:
            raw.append((x1, y0, s)); x1 += s
        elif side == 1:
            raw.append((x0, y1, s)); y1 += s
        elif side == 2:
            raw.append((x0 - s, y1 - s, s)); x0 -= s
        else:
            raw.append((x0, y0 - s, s)); y0 -= s
    unit = 620 / max(x1 - x0, y1 - y0)
    ox = 540 - (x0 + x1) / 2 * unit
    oy = 900 - (y0 + y1) / 2 * unit
    rects = [(ox + rx * unit, oy + ry * unit, s * unit) for rx, ry, s in raw]
    for i, (rx, ry, s) in enumerate(rects):
        inner.append(f'<rect id="{p}-r{i}" x="{rx:.0f}" y="{ry:.0f}" width="{s:.0f}" height="{s:.0f}" fill="{_rgba(a, 0.08 + i * 0.03)}" stroke="{_rgba(a, 0.7)}" stroke-width="3"/>')
        js.append(f'tl.fromTo("#{p}-r{i}",{{opacity:0,scale:0.6,svgOrigin:"{rx + s / 2:.0f} {ry + s / 2:.0f}"}},{{opacity:1,scale:1,svgOrigin:"{rx + s / 2:.0f} {ry + s / 2:.0f}",duration:0.35,ease:"back.out(2)"}},{0.2 + i * 0.22:.2f});')
    # golden spiral approximation r = a*phi^(2θ/π)
    phi = (1 + 5 ** 0.5) / 2
    scx, scy = (min(r[0] for r in rects) + max(r[0] + r[2] for r in rects)) / 2, (min(r[1] for r in rects) + max(r[1] + r[2] for r in rects)) / 2
    for i in range(160):
        th = i / 160 * 4 * math.pi
        r = 6 * phi ** (2 * th / math.pi)
        arc_pts.append((scx + r * math.cos(th), scy + r * math.sin(th)))
    inner.append(f'<path id="{p}-sp" d="{_poly_path(arc_pts)}" fill="none" stroke="{_rgb(YEL)}" stroke-width="7" stroke-linecap="round" filter="url(#{p}-glow)"/>'
                 f'<circle id="{p}-tip" r="12" fill="#fff" opacity="0"/>')
    js.append(_follow(f"{p}-sp", f"{p}-tip", 1.6, max(1.4, d - 2.0), draw=True, ease="power1.inOut"))
    return _svg(p, "".join(inner)), "", "\n".join(js)


def grid(p, d, a, scene):
    """A grid of cells (pixels, tiles, QR modules, data) lighting in a sweeping wave, then a
    pattern emerges (seeded)."""
    rnd = _rnd(p)
    inner, js = [], []
    n, size, gap = 10, 76, 10
    x0 = 540 - (n * (size + gap)) / 2
    for i in range(n):
        for j in range(n):
            on = rnd.random() < 0.5
            x, y = x0 + j * (size + gap), 520 + i * (size + gap)
            inner.append(f'<rect id="{p}-c{i}_{j}" x="{x:.0f}" y="{y:.0f}" width="{size}" height="{size}" rx="10" fill="{_rgb(a) if on else "rgba(255,255,255,0.08)"}" opacity="0.15"/>')
            js.append(f'tl.to("#{p}-c{i}_{j}",{{opacity:{1 if on else 0.5},duration:0.25}},{0.3 + (i + j) * 0.06:.2f});')
    js.append(f'tl.to("#{p}-svg rect",{{opacity:0.6,duration:0.3,yoyo:true,repeat:1,stagger:{{each:0.004,from:"center"}}}},{max(2.0, d * 0.6):.2f});')
    return _svg(p, "".join(inner)), "", "\n".join(js)


def crowd(p, d, a, scene):
    """Rows of people rise in a wave; speech bubbles and ideas hop between them."""
    rnd = _rnd(p)
    inner, js = [], []
    for row in range(3):
        for k in range(6):
            x = 140 + k * 160 + (80 if row % 2 else 0)
            y = 1240 - row * 170
            inner.append(f'<g id="{p}-pp{row}_{k}">' + icon("person", f"{p}-pi{row}_{k}", x, y, 130 - row * 10, a,
                                                         fill=_rgba(a, 0.15 + 0.1 * row)) + "</g>")
            js.append(f'tl.fromTo("#{p}-pp{row}_{k}",{{opacity:0,y:60}},{{opacity:1,y:0,duration:0.4,ease:"power3.out"}},{0.2 + row * 0.25 + k * 0.05:.2f});')
    ics = _icons(scene, 3)
    for k, ic in enumerate(ics):
        x = 250 + k * 290
        inner.append(f'<g id="{p}-b{k}" opacity="0">' + icon("chat", f"{p}-bc{k}", x, 640, 150, a) + icon(ic, f"{p}-bi{k}", x, 630, 70, a) + "</g>")
        js.append(f'tl.fromTo("#{p}-b{k}",{{opacity:0,scale:0.4,svgOrigin:"{x} 640"}},{{opacity:1,scale:1,svgOrigin:"{x} 640",duration:0.4,ease:"back.out(3)"}},{1.2 + k * 0.5:.2f});')
    return _svg(p, "".join(inner)), "", "\n".join(js)


def bars(p, d, a, scene):
    """Bars grow to the numbers in the script (to scale), each with an icon; the biggest glows."""
    P = _P(scene)
    nums = [n for n in (P.get("numbers") or []) if n[0] and n[0] > 0][:4]
    if len(nums) < 2:
        nums = [(30.0, ""), (100.0, "")]
    vmax = max(v for v, _ in nums)
    n = len(nums)
    bw = 160
    gap = (900 - n * bw) / (n + 1)
    ics = _icons(scene, n)
    inner, js = [], []
    for k, (v, lab) in enumerate(nums):
        x = 90 + gap + k * (bw + gap)
        h = 620 * v / vmax
        best = v == vmax
        col = a if best else (148, 163, 184)
        inner.append(f'<rect id="{p}-b{k}" x="{x:.0f}" y="{1210 - h:.0f}" width="{bw}" height="{h:.0f}" rx="18" fill="{_rgb(col)}" {"filter=" + chr(34) + "url(#" + p + "-glow)" + chr(34) if best else ""}/>')
        inner.append(_tag(f"{p}-n{k}", int(x + bw / 2), int(1190 - h - 20), "0", 44, "#fff", 900))
        inner.append(icon(ics[k], f"{p}-i{k}", x + bw / 2, 1275, 80, col))
        js.append(f'tl.fromTo("#{p}-b{k}",{{scaleY:0,transformOrigin:"50% 100%"}},{{scaleY:1,transformOrigin:"50% 100%",duration:1.0,ease:"power3.out"}},{0.3 + k * 0.25:.2f});')
        js.append(_counter(f"{p}-n{k}", v, 0.3 + k * 0.25, 1.0, suffix=lab[:4] if lab.strip() in ("%", "x") else "", decimals=1 if v != int(v) and v < 100 else 0))
    return _svg(p, "".join(inner)), "", "\n".join(js)


def end_card(p, d, a, scene):
    """Animated outro, no text: the episode's key icons orbit in, merge into a glowing core,
    then a rocket/arrow swooshes off toward the next episode."""
    ics = _icons(scene, 3)
    cx, cy = 540, 880
    inner, js = [], []
    inner.append(f'<circle id="{p}-core" cx="{cx}" cy="{cy}" r="120" fill="{_rgba(a, 0.2)}" stroke="{_rgb(a)}" stroke-width="6" filter="url(#{p}-glow)"/>')
    for k, ic in enumerate(ics):
        ang = k * 2 * math.pi / 3 - math.pi / 2
        x, y = cx + 300 * math.cos(ang), cy + 300 * math.sin(ang)
        inner.append(f'<g id="{p}-k{k}">' + icon(ic, f"{p}-ki{k}", x, y, 150, a) + "</g>")
        js.append(f'tl.fromTo("#{p}-k{k}",{{opacity:0,scale:0.3,svgOrigin:"{x:.0f} {y:.0f}"}},{{opacity:1,scale:1,svgOrigin:"{x:.0f} {y:.0f}",duration:0.45,ease:"back.out(2)"}},{0.2 + k * 0.2:.2f});')
        js.append(f'tl.to("#{p}-k{k}",{{x:{cx - x:.0f},y:{cy - y:.0f},scale:0.3,opacity:0,svgOrigin:"{x:.0f} {y:.0f}",duration:0.6,ease:"power3.in"}},{min(d * 0.45, 1.8):.2f});')
    js.append(f'tl.fromTo("#{p}-core",{{scale:0.4,svgOrigin:"{cx} {cy}"}},{{scale:1.25,svgOrigin:"{cx} {cy}",duration:0.4,ease:"back.out(3)"}},{min(d * 0.45, 1.8) + 0.55:.2f});')
    inner.append(f'<g id="{p}-go">' + icon("rocket", f"{p}-gi", cx, cy, 170, a) + "</g>")
    js.append(f'tl.fromTo("#{p}-go",{{opacity:0,scale:0.3,svgOrigin:"{cx} {cy}"}},{{opacity:1,scale:1,svgOrigin:"{cx} {cy}",duration:0.35}},{min(d * 0.45, 1.8) + 0.6:.2f});')
    js.append(f'tl.to("#{p}-go",{{x:700,y:-700,rotation:45,duration:0.8,ease:"power3.in"}},{max(min(d * 0.45, 1.8) + 1.3, d - 1.0):.2f});')
    for k in range(10):
        inner.append(f'<circle id="{p}-tr{k}" cx="{cx}" cy="{cy}" r="{10 - k * 0.6:.1f}" fill="{_rgb(YEL)}" opacity="0"/>')
        js.append(f'tl.fromTo("#{p}-tr{k}",{{opacity:0.9,x:0,y:0}},{{opacity:0,x:{-60 - k * 40},y:{60 + k * 40},duration:0.6}},{max(min(d * 0.45, 1.8) + 1.3, d - 1.0) + k * 0.04:.2f});')
    return _svg(p, "".join(inner)), "", "\n".join(js)


def hero(p, d, a, scene):
    return icon_hero(p, d, a, scene)


GENERIC_SCENES = {
    "compare": compare, "line_graph": line_graph, "gauge": gauge, "timeline_scale": timeline_scale,
    "flow_chain": flow_chain, "waves": waves, "impact": impact, "layers": layers, "space": space,
    "particle_field": particle_field, "map_pin": map_pin, "lock_key": lock_key, "equation": equation,
    "spiral": spiral, "grid": grid, "crowd": crowd, "bars": bars, "end_card": end_card, "hero": hero,
}
