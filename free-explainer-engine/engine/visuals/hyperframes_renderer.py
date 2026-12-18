"""HyperFrames renderer: writes each video as an editable HTML/GSAP (+ Three.js) project
and renders it with the HyperFrames CLI (headless Chrome, frame-exact, local and free).

Output project (kept under projects/<slug>/hyperframes/) can be opened and tweaked in the
HyperFrames preview/desktop app. Audio and the film finish are added by the main pipeline.
"""
import html
import json
import os
import shutil
import subprocess
from pathlib import Path

from engine.scene_planner.planner import ScenePlanItem
from engine.subtitles.generator import SubtitleCue
from engine.visuals.hf_archetypes import icon, icon_hero, icon_process, pick_icons
from engine.visuals.hf_generic import GENERIC_SCENES
from engine.visuals.hf_generic2 import GENERIC_SCENES_2
from engine.visuals.hf_topic_scenes import TOPIC_SCENES
from engine.visuals.plugins import load_all_plugins

from engine.visuals import bespoke  # noqa: E402  (per-episode animations)
from engine.visuals import looks as looks_mod  # noqa: E402  (per-video visual looks)
ALL_SCENES = {**GENERIC_SCENES, **GENERIC_SCENES_2, **TOPIC_SCENES, **load_all_plugins()}
from engine.visuals.renderer_2d import PALETTES, VISUAL_BG_OVERRIDES

W, H = 1080, 1920
KIT_DIR = Path(__file__).resolve().parent / "hyperframes_kit"
ROOT = Path(__file__).resolve().parents[2]


def _rgb(c) -> str:
    return f"rgb({c[0]},{c[1]},{c[2]})"


def _rgba(c, a: float) -> str:
    return f"rgba({c[0]},{c[1]},{c[2]},{a})"


def _esc(s: str) -> str:
    return html.escape(s, quote=True)


def _reps(duration: float, cycle: float) -> int:
    return max(0, int(duration // cycle) - 1)


# =========================================================================== visuals
# Each returns (markup, css, js). Coordinates use the 1080x1920 canvas. `p` = id prefix,
# `d` = scene duration (s), `a` = accent colour, `tl` = the scene timeline variable in JS.

def _svg(p: str, inner: str, defs: str = "") -> str:
    return (
        f'<svg id="{p}-svg" class="viz" viewBox="0 0 {W} {H}" width="{W}" height="{H}">'
        f'<defs><filter id="{p}-glow" x="-50%" y="-50%" width="200%" height="200%">'
        f'<feGaussianBlur stdDeviation="9" result="b"/><feMerge><feMergeNode in="b"/>'
        f'<feMergeNode in="SourceGraphic"/></feMerge></filter>{defs}</defs>{inner}</svg>'
    )


def viz_neural_network(p, d, a):
    nodes = [(240, 650), (540, 560), (840, 650), (200, 900), (540, 850), (880, 900), (340, 1120), (740, 1120)]
    edges = [(0, 1), (1, 2), (0, 3), (0, 4), (1, 4), (2, 4), (2, 5), (3, 6), (4, 6), (4, 7), (5, 7), (6, 7)]
    inner, js = [], []
    for i, (u, v) in enumerate(edges):
        (x1, y1), (x2, y2) = nodes[u], nodes[v]
        inner.append(f'<line id="{p}-e{i}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{_rgb(a)}" '
                     f'stroke-opacity="0.55" stroke-width="4" stroke-dasharray="600" stroke-dashoffset="600"/>')
        inner.append(f'<circle id="{p}-k{i}" cx="{x1}" cy="{y1}" r="7" fill="#fff" opacity="0" filter="url(#{p}-glow)"/>')
        js.append(f'tl.fromTo("#{p}-e{i}",{{attr:{{"stroke-dashoffset":600}}}},{{attr:{{"stroke-dashoffset":0}},duration:0.6,ease:"power2.out"}},{0.25 + i * 0.07:.2f});')
        cyc = 1.3 + (i % 4) * 0.2
        js.append(f'tl.fromTo("#{p}-k{i}",{{attr:{{cx:{x1},cy:{y1}}},opacity:0.95}},{{attr:{{cx:{x2},cy:{y2}}},opacity:0.95,duration:{cyc:.2f},ease:"none",repeat:{_reps(d - 1.2, cyc)}}},{1.1 + i * 0.09:.2f});')
    for i, (x, y) in enumerate(nodes):
        inner.append(f'<g id="{p}-n{i}" opacity="0"><circle cx="{x}" cy="{y}" r="46" fill="{_rgba(a, 0.18)}"/>'
                     f'<circle cx="{x}" cy="{y}" r="26" fill="{_rgb(a)}" stroke="#fff" stroke-width="3" filter="url(#{p}-glow)"/>'
                     f'<circle cx="{x - 8}" cy="{y - 9}" r="8" fill="rgba(255,255,255,0.55)"/></g>')
        js.append(f'tl.fromTo("#{p}-n{i}",{{opacity:0,scale:0.2,transformOrigin:"{x}px {y}px"}},{{opacity:1,scale:1,duration:0.55,ease:"back.out(2)"}},{0.15 + i * 0.08:.2f});')
        js.append(f'tl.to("#{p}-n{i}",{{scale:1.12,transformOrigin:"{x}px {y}px",duration:0.9,ease:"sine.inOut",yoyo:true,repeat:{_reps(d - 1.5, 0.9) | 1}}},{1.0 + i * 0.13:.2f});')
    return _svg(p, "".join(inner)), "", "\n".join(js)


def viz_diagram_flow(p, d, a, labels=None):
    """Step cards lighting up in order. Labels come from the scene (topic-specific)."""
    labels = [l for l in (labels or []) if l][:4] or ["Step 1", "Step 2", "Step 3"]
    n = len(labels)
    step = max(0.6, (d - 0.6) / n)
    cards, js = [], []
    for i, lbl in enumerate(labels):
        y = 560 + i * 170
        cards.append(f'<div id="{p}-c{i}" class="card" style="top:{y}px"><span class="num">{i + 1}</span>{_esc(lbl)}</div>')
        if i < n - 1:
            cards.append(f'<div id="{p}-l{i}" class="link" style="top:{y + 104}px"></div>')
        t = 0.3 + i * step
        js.append(f'tl.fromTo("#{p}-c{i}",{{opacity:0,x:80}},{{opacity:1,x:0,duration:0.5,ease:"power3.out"}},{0.2 + i * 0.12:.2f});')
        js.append(f'tl.to("#{p}-c{i}",{{backgroundColor:"{_rgba(a, 0.32)}",borderColor:"{_rgb(a)}",boxShadow:"0 0 46px {_rgba(a, 0.55)}",scale:1.05,duration:0.3}},{t:.2f});')
        if i < n - 1:
            js.append(f'tl.to("#{p}-c{i}",{{backgroundColor:"rgba(255,255,255,0.07)",boxShadow:"0 0 0px rgba(0,0,0,0)",scale:1,duration:0.3}},{t + step:.2f});')
            js.append(f'tl.fromTo("#{p}-l{i}",{{scaleY:0}},{{scaleY:1,duration:0.35,ease:"power2.out"}},{t + step * 0.6:.2f});')
    css = (f'#{p} .card{{position:absolute;left:220px;width:640px;height:100px;border-radius:26px;'
           f'border:2px solid rgba(255,255,255,0.25);background:rgba(255,255,255,0.07);color:#fff;font:700 36px Inter;'
           f'letter-spacing:0.01em;display:flex;align-items:center;gap:22px;padding:0 34px;white-space:nowrap}}'
           f'#{p} .num{{flex:none;width:52px;height:52px;border-radius:50%;background:{_rgb(a)};color:#0a0e18;'
           f'font:900 28px Inter;display:flex;align-items:center;justify-content:center}}'
           f'#{p} .link{{position:absolute;left:537px;width:6px;height:66px;background:{_rgb(a)};transform-origin:top;border-radius:3px}}')
    return "".join(cards), css, "\n".join(js)


def viz_timeline(p, d, a, items=None):
    """Vertical progress rail. Items come from the scene (topic-specific)."""
    items = [f"{i + 1:02d}  {t}" for i, t in enumerate([x for x in (items or []) if x][:4])] or ["01  Start", "02  Finish"]
    y0, y1 = 560, 1140
    gap = (y1 - y0) / max(1, len(items) - 1)
    m = [f'<div class="rail"></div><div id="{p}-fill" class="rail fill"></div>']
    js = [f'tl.fromTo("#{p}-fill",{{scaleY:0}},{{scaleY:1,duration:{max(1.0, d * 0.85):.2f},ease:"sine.inOut"}},0.2);']
    for i, txt in enumerate(items):
        y = y0 + i * gap
        t = 0.2 + max(1.0, d * 0.85) * (i / max(1, len(items) - 1))
        m.append(f'<div id="{p}-d{i}" class="dot" style="top:{y - 18:.0f}px"></div>'
                 f'<div id="{p}-t{i}" class="lbl" style="top:{y - 28:.0f}px">{_esc(txt)}</div>')
        js.append(f'tl.fromTo("#{p}-d{i}",{{scale:0.6,backgroundColor:"rgba(255,255,255,0.25)"}},{{scale:1.25,backgroundColor:"{_rgb(a)}",boxShadow:"0 0 30px {_rgb(a)}",duration:0.35,ease:"back.out(3)"}},{t:.2f});')
        js.append(f'tl.fromTo("#{p}-t{i}",{{opacity:0.35,x:-16}},{{opacity:1,x:0,duration:0.4,ease:"power2.out"}},{t:.2f});')
    css = (f'#{p} .rail{{position:absolute;left:297px;top:{y0}px;width:6px;height:{y1 - y0}px;background:rgba(255,255,255,0.18);border-radius:3px}}'
           f'#{p} .fill{{background:{_rgb(a)};transform-origin:top;box-shadow:0 0 24px {_rgb(a)}}}'
           f'#{p} .dot{{position:absolute;left:282px;width:36px;height:36px;border-radius:50%;border:3px solid #fff}}'
           f'#{p} .lbl{{position:absolute;left:350px;color:#fff;font:700 40px Inter}}')
    return "".join(m), css, "\n".join(js)


def viz_history_timeline(p, d, a):
    items = ["2560 BCE  Great Pyramid", "69 BCE  Cleopatra", "2007 CE  iPhone"]
    m, css, js = viz_timeline(p, d, (245, 158, 11), items)
    return m.replace(">01  ", ">").replace(">02  ", ">").replace(">03  ", ">"), css, js


def viz_kinetic_text(p, d, a, scene):
    """Key-statement scene: a big counting stat (when the narration has a number) and the
    scene's key phrase revealed word by word, over a dim depth-of-field bokeh backdrop."""
    import re as _re

    bokeh, _, bjs = viz_particles(p + "-bk", d, a)
    m = [f'<div id="{p}-bkw" style="position:absolute;inset:0;opacity:0.45">{bokeh}</div>']
    js = [bjs]
    css = []
    phrase_top = 760
    if scene.stat_value:
        raw = scene.stat_value.replace(",", "")
        decimals = len(raw.split(".")[1]) if "." in raw else 0
        commas = "," in scene.stat_value
        unit = scene.stat_label or ""
        suffix = "%" if unit == "%" else ""
        label = "" if unit == "%" else unit.upper()
        m.append(f'<div id="{p}-stat" class="stat">0{suffix}</div>')
        if label:
            m.append(f'<div id="{p}-unit" class="unit">{_esc(label)}</div>')
        comma_js = r's=s.replace(/\B(?=(\d{3})+(?!\d))/g,",");' if commas else ""
        js.append(
            f'(function(){{var el=document.querySelector("#{p}-stat");var o={{v:0}};'
            f'function fmt(v){{var s=v.toFixed({decimals});{comma_js}return s+"{suffix}";}}'
            f'tl.fromTo(o,{{v:0}},{{v:{raw},duration:{min(1.6, max(0.8, d * 0.35)):.2f},ease:"power2.out",'
            f'onUpdate:function(){{el.textContent=fmt(o.v);}}}},0.35);}})();'
        )
        js.append(f'tl.fromTo("#{p}-stat",{{opacity:0,scale:0.7}},{{opacity:1,scale:1,duration:0.5,ease:"back.out(2)"}},0.3);')
        if label:
            js.append(f'tl.fromTo("#{p}-unit",{{opacity:0,y:16}},{{opacity:1,y:0,duration:0.4,ease:"power2.out"}},0.7);')
        css.append(f'#{p} .stat{{position:absolute;left:0;right:0;top:560px;text-align:center;color:{_rgb(a)};'
                   f'font:900 200px/1 Inter;letter-spacing:-0.04em;text-shadow:0 0 60px {_rgba(a, 0.55)}}}'
                   f'#{p} .unit{{position:absolute;left:120px;right:120px;top:790px;text-align:center;color:#fff;'
                   f'font:800 38px Inter;letter-spacing:0.18em;opacity:0.9}}')
        phrase_top = 900
    words = scene.key_phrase.split()
    spans = []
    for i, w in enumerate(words):
        key = len(_re.sub(r"\W", "", w)) >= 6 or any(ch.isdigit() for ch in w)
        spans.append(f'<span id="{p}-w{i}" class="kw{" hot" if key else ""}">{_esc(w)}</span>')
        js.append(f'tl.fromTo("#{p}-w{i}",{{opacity:0,y:40,filter:"blur(8px)"}},{{opacity:1,y:0,filter:"blur(0px)",duration:0.45,ease:"power3.out"}},{(1.0 if scene.stat_value else 0.45) + i * 0.09:.2f});')
    m.append(f'<div id="{p}-phrase" class="phrase">{" ".join(spans)}</div><div id="{p}-rule" class="rule"></div>')
    js.append(f'tl.fromTo("#{p}-rule",{{scaleX:0}},{{scaleX:1,duration:0.6,ease:"power3.out"}},{(1.0 if scene.stat_value else 0.45) + len(words) * 0.09:.2f});')
    size = 74 if len(scene.key_phrase) <= 40 else 62
    css.append(f'#{p} .phrase{{position:absolute;left:110px;right:110px;top:{phrase_top}px;text-align:center;color:#fff;'
               f'font:900 {size}px/1.18 Inter;letter-spacing:-0.02em;text-shadow:0 6px 30px rgba(0,0,0,0.5)}}'
               f'#{p} .kw{{display:inline-block}}#{p} .hot{{color:{_rgb(a)}}}'
               f'#{p} .rule{{position:absolute;left:390px;width:300px;height:8px;border-radius:4px;background:{_rgb(a)};'
               f'top:{phrase_top - 40}px;transform-origin:center;box-shadow:0 0 24px {_rgb(a)}}}')
    return "".join(m), "".join(css), "\n".join(js)


def viz_particles(p, d, a):
    import random

    # One SVG, two shared radial gradients, one blur filter for the near layer: cheap to capture.
    rnd = random.Random(11)
    defs = "".join(
        f'<radialGradient id="{p}-g{k}"><stop offset="0" stop-color="{_rgb(c)}" stop-opacity="0.9"/>'
        f'<stop offset="0.55" stop-color="{_rgb(c)}" stop-opacity="0.32"/><stop offset="1" stop-color="{_rgb(c)}" stop-opacity="0"/></radialGradient>'
        for k, c in enumerate((a, (255, 255, 255)))
    ) + f'<filter id="{p}-soft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="5"/></filter>'
    far, near, js = [], [], []
    for i in range(44):
        depth = rnd.random()
        r = 4 + 46 * depth ** 2
        x, y = rnd.uniform(40, W - 40), rnd.uniform(420, 1500)
        op = 0.95 - 0.45 * depth
        el = f'<circle id="{p}-b{i}" cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="url(#{p}-g{0 if i % 4 else 1})" opacity="0"/>'
        (near if depth > 0.55 else far).append(el)
        js.append(f'tl.fromTo("#{p}-b{i}",{{y:0,x:0,opacity:0}},{{y:{-(60 + 260 * depth):.0f},x:{rnd.uniform(-40, 40):.0f},opacity:{op:.2f},duration:{d:.2f},ease:"none"}},0);')
    inner = f'<g>{"".join(far)}</g><g filter="url(#{p}-soft)">{"".join(near)}</g>'
    return _svg(p, inner, defs), "", "\n".join(js)


def viz_finance_chart(p, d, a):
    pts = []
    for i in range(31):
        u = i / 30
        pts.append(f"{140 + 800 * u:.1f},{1080 - 480 * u ** 2.3:.1f}")
    path = "M" + " L".join(pts)
    area = path + " L940,1080 L140,1080 Z"
    defs = (f'<linearGradient id="{p}-ag" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{_rgb(a)}" stop-opacity="0.45"/>'
            f'<stop offset="1" stop-color="{_rgb(a)}" stop-opacity="0"/></linearGradient>')
    inner = (f'<line x1="140" y1="1080" x2="960" y2="1080" stroke="rgba(255,255,255,0.5)" stroke-width="4"/>'
             f'<line x1="140" y1="1080" x2="140" y2="580" stroke="rgba(255,255,255,0.5)" stroke-width="4"/>'
             + "".join(f'<line x1="140" y1="{y}" x2="960" y2="{y}" stroke="rgba(255,255,255,0.08)" stroke-width="2"/>' for y in (960, 840, 720, 600))
             + f'<path id="{p}-area" d="{area}" fill="url(#{p}-ag)" opacity="0"/>'
             f'<path id="{p}-line" d="{path}" fill="none" stroke="{_rgb(a)}" stroke-width="9" stroke-linecap="round" '
             f'stroke-dasharray="1400" stroke-dashoffset="1400" filter="url(#{p}-glow)"/>'
             f'<circle id="{p}-dot" cx="940" cy="600" r="16" fill="#fff" stroke="{_rgb(a)}" stroke-width="5" opacity="0"/>'
             f'<text id="{p}-txt" x="540" y="1160" text-anchor="middle" fill="rgb(167,243,208)" font-family="Inter" font-weight="700" font-size="36" opacity="0">COMPOUNDING ACCELERATES OVER TIME</text>')
    draw = max(1.2, d * 0.7)
    js = (f'tl.fromTo("#{p}-line",{{attr:{{"stroke-dashoffset":1400}}}},{{attr:{{"stroke-dashoffset":0}},duration:{draw:.2f},ease:"power2.in"}},0.3);'
          f'tl.fromTo("#{p}-area",{{opacity:0}},{{opacity:1,duration:{draw:.2f},ease:"power2.in"}},0.3);'
          f'tl.fromTo("#{p}-dot",{{opacity:0,scale:0,transformOrigin:"940px 600px"}},{{opacity:1,scale:1,duration:0.4,ease:"back.out(3)"}},{0.3 + draw:.2f});'
          f'tl.fromTo("#{p}-txt",{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.5}},0.5);')
    return _svg(p, inner, defs), "", js


def viz_math_paradox(p, d, a):
    inner, js = [], []
    for i in range(23):
        c, r = i % 6, i // 6
        x, y = 190 + c * 135, 640 + r * 105
        inner.append(f'<circle id="{p}-p{i}" cx="{x}" cy="{y}" r="26" fill="rgba(255,255,255,0.12)" stroke="rgba(255,255,255,0.6)" stroke-width="2"/>')
        js.append(f'tl.to("#{p}-p{i}",{{attr:{{fill:"{_rgb(a)}"}},duration:0.2}},{0.3 + i * min(0.12, (d * 0.6) / 23):.2f});')
    hit = 0.3 + 23 * min(0.12, (d * 0.6) / 23) + 0.2
    for i in (4, 17):
        cx, cy = 190 + (i % 6) * 135, 640 + (i // 6) * 105
        js.append(f'tl.to("#{p}-p{i}",{{attr:{{fill:"rgb(250,204,21)",r:34}},duration:0.4,ease:"back.out(3)"}},{hit:.2f});')
    inner.append(f'<rect x="160" y="1080" width="760" height="60" rx="30" fill="rgba(255,255,255,0.1)" stroke="rgba(255,255,255,0.35)" stroke-width="2"/>'
                 f'<rect id="{p}-bar" x="160" y="1080" width="760" height="60" rx="30" fill="{_rgb(a)}" filter="url(#{p}-glow)"/>'
                 f'<text id="{p}-pct" x="540" y="1205" text-anchor="middle" fill="#fff" font-family="Inter" font-weight="700" font-size="40">23 PEOPLE → 0.0% MATCH</text>')
    js.append(f'tl.fromTo("#{p}-bar",{{scaleX:0.02,transformOrigin:"160px 1110px"}},{{scaleX:0.507,duration:{max(1.0, d * 0.7):.2f},ease:"power2.out"}},0.3);')
    js.append(f'(function(){{var o={{v:0}};var el=document.querySelector("#{p}-pct");'
              f'tl.fromTo(o,{{v:0}},{{v:50.7,duration:{max(1.0, d * 0.7):.2f},ease:"power2.out",onUpdate:function(){{el.textContent="23 PEOPLE → "+o.v.toFixed(1)+"% MATCH";}}}},0.3);}})();')
    return _svg(p, "".join(inner)), "", "\n".join(js)


def viz_code_pointers(p, d, a):
    inner = (f'<rect x="120" y="600" width="840" height="530" rx="28" fill="rgba(15,23,42,0.92)" stroke="{_rgba(a, 0.7)}" stroke-width="3"/>'
             f'<circle cx="170" cy="645" r="10" fill="#ef4444"/><circle cx="205" cy="645" r="10" fill="#f59e0b"/><circle cx="240" cy="645" r="10" fill="#22c55e"/>'
             f'<text x="300" y="656" fill="rgba(255,255,255,0.45)" font-family="JetBrains Mono" font-size="26">memory.py</text>')
    boxes = [("x", 190, 730, a), ("y", 190, 910, (16, 185, 129)), ("10", 690, 730, (255, 255, 255)), ("20", 690, 910, (255, 255, 255))]
    for i, (t, x, y, col) in enumerate(boxes):
        inner += (f'<g id="{p}-bx{i}" opacity="0"><rect x="{x}" y="{y}" width="180" height="80" rx="16" fill="{_rgba(col, 0.15)}" stroke="{_rgb(col)}" stroke-width="3"/>'
                  f'<text x="{x + 90}" y="{y + 52}" text-anchor="middle" fill="#fff" font-family="JetBrains Mono" font-weight="700" font-size="40">{t}</text></g>')
    inner += (f'<line id="{p}-ax" x1="370" y1="770" x2="370" y2="770" stroke="{_rgb(a)}" stroke-width="6" stroke-linecap="round" filter="url(#{p}-glow)"/>'
              f'<line id="{p}-ay" x1="370" y1="950" x2="370" y2="950" stroke="rgb(16,185,129)" stroke-width="6" stroke-linecap="round" filter="url(#{p}-glow)"/>')
    css = f"#{p} svg text{{font-family:'JetBrains Mono',monospace}}"
    js = "".join(f'tl.fromTo("#{p}-bx{i}",{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.4,ease:"power2.out"}},{0.2 + i * 0.12:.2f});' for i in range(4))
    js += (f'tl.fromTo("#{p}-ax",{{attr:{{x2:370,y2:770}}}},{{attr:{{x2:685,y2:770}},duration:0.5,ease:"power2.out"}},0.9);'
           f'tl.fromTo("#{p}-ay",{{attr:{{x2:370,y2:950}}}},{{attr:{{x2:685,y2:770}},duration:0.5,ease:"power2.out"}},1.2);'
           f'tl.to("#{p}-ax",{{attr:{{y2:950}},duration:0.6,ease:"power3.inOut"}},{max(1.9, d * 0.5):.2f});')
    return _svg(p, inner), css, js


def viz_car_aero(p, d, a):
    ty = 1090
    body = (f"M150,{ty - 30} L280,{ty - 32} Q330,{ty - 90} 420,{ty - 92} L560,{ty - 100} Q610,{ty - 150} 680,{ty - 140} "
            f"L790,{ty - 112} L850,{ty - 180} L925,{ty - 182} L915,{ty - 40} Z")
    defs = (f'<linearGradient id="{p}-car" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ff5a5a"/>'
            f'<stop offset="1" stop-color="#9b1010"/></linearGradient>')
    inner = [f'<line x1="40" y1="{ty}" x2="1040" y2="{ty}" stroke="rgba(255,255,255,0.6)" stroke-width="5"/>',
             f'<g id="{p}-road">' + "".join(f'<rect x="{x}" y="{ty + 18}" width="70" height="8" fill="{_rgba(a, 0.8)}"/>' for x in range(-140, 1200, 140)) + "</g>"]
    for i, by in enumerate((740, 800, 860)):
        path = "M" + " L".join(f"{x},{by - 70 * pow(2.718, -((x - 580) ** 2) / 38000.0):.1f}" for x in range(60, 1040, 30))
        inner.append(f'<path id="{p}-s{i}" d="{path}" fill="none" stroke="rgb(56,189,248)" stroke-width="4" stroke-opacity="0.85" stroke-dasharray="60 30" filter="url(#{p}-glow)"/>')
    inner.append(f'<ellipse cx="540" cy="{ty - 2}" rx="420" ry="16" fill="rgba(0,0,0,0.45)"/>'
                 f'<path d="{body}" fill="url(#{p}-car)" stroke="rgba(255,255,255,0.85)" stroke-width="3"/>'
                 f'<path d="M560,{ty - 100} Q610,{ty - 140} 660,{ty - 132}" stroke="rgba(255,255,255,0.6)" stroke-width="4" fill="none"/>')
    for i, wx in enumerate((300, 770)):
        wy = ty - 42
        inner.append(f'<g id="{p}-w{i}"><circle cx="{wx}" cy="{wy}" r="50" fill="#141418" stroke="#c8c8d2" stroke-width="7"/>'
                     f'<line x1="{wx - 30}" y1="{wy}" x2="{wx + 30}" y2="{wy}" stroke="#9a9aa8" stroke-width="5"/>'
                     f'<line x1="{wx}" y1="{wy - 30}" x2="{wx}" y2="{wy + 30}" stroke="#9a9aa8" stroke-width="5"/></g>')
    for i, ax in enumerate((380, 600, 820)):
        inner.append(f'<g id="{p}-dn{i}"><line x1="{ax}" y1="640" x2="{ax}" y2="820" stroke="rgb(250,204,21)" stroke-width="7"/>'
                     f'<polygon points="{ax - 18},{805} {ax + 18},{805} {ax},{835}" fill="rgb(250,204,21)"/></g>')
    inner.append(f'<text id="{p}-t" x="540" y="600" text-anchor="middle" fill="rgb(250,204,21)" font-family="Inter" font-weight="900" font-size="40">DOWNFORCE &gt; CAR WEIGHT</text>')
    js = [f'tl.fromTo("#{p}-road",{{x:0}},{{x:-140,duration:0.35,ease:"none",repeat:{_reps(d, 0.35)}}},0);']
    for i in range(3):
        js.append(f'tl.fromTo("#{p}-s{i}",{{attr:{{"stroke-dashoffset":0}}}},{{attr:{{"stroke-dashoffset":-900}},duration:{d:.2f},ease:"none"}},0);')
    for i, wx in enumerate((300, 770)):
        js.append(f'tl.fromTo("#{p}-w{i}",{{rotation:0,svgOrigin:"{wx} {ty - 42}"}},{{rotation:{int(d * 900)},svgOrigin:"{wx} {ty - 42}",duration:{d:.2f},ease:"none"}},0);')
    for i in range(3):
        js.append(f'tl.fromTo("#{p}-dn{i}",{{y:-30,opacity:0}},{{y:0,opacity:1,duration:0.5,ease:"power3.out"}},{0.4 + i * 0.15:.2f});')
        js.append(f'tl.to("#{p}-dn{i}",{{y:14,duration:0.6,ease:"sine.inOut",yoyo:true,repeat:{_reps(d - 1.2, 0.6) | 1}}},{1.0 + i * 0.1:.2f});')
    js.append(f'tl.fromTo("#{p}-t",{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.5}},0.3);')
    return _svg(p, "".join(inner), defs), "", "\n".join(js)


def viz_undersea_cables(p, d, a):
    defs = (f'<linearGradient id="{p}-sea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="rgb(14,116,144)" stop-opacity="0.65"/>'
            f'<stop offset="1" stop-color="rgb(3,20,40)" stop-opacity="0.95"/></linearGradient>')
    cable = "M180,780 " + " ".join(f"L{x},{780 + 290 * __import__('math').sin(3.14159 * (x - 180) / 720):.1f}" for x in range(200, 901, 20))
    inner = (f'<rect x="40" y="680" width="1000" height="560" rx="24" fill="url(#{p}-sea)"/>'
             f'<path id="{p}-wave" d="M40,690 Q140,660 240,690 T440,690 T640,690 T840,690 T1040,690" stroke="rgba(165,243,252,0.6)" stroke-width="4" fill="none"/>'
             f'<path d="M40,630 L230,630 L250,840 L40,840 Z" fill="rgb(180,110,30)"/><path d="M850,630 L1040,630 L1040,840 L830,840 Z" fill="rgb(180,110,30)"/>'
             f'<path d="M40,1180 Q300,1150 540,1190 T1040,1170 L1040,1240 L40,1240 Z" fill="rgba(120,90,50,0.6)"/>'
             f'<path id="{p}-cable" d="{cable}" fill="none" stroke="rgb(34,211,238)" stroke-width="8" stroke-dasharray="1600" stroke-dashoffset="1600" filter="url(#{p}-glow)"/>'
             + "".join(f'<circle id="{p}-pk{k}" r="13" cx="180" cy="780" fill="#fff" filter="url(#{p}-glow)" opacity="0"/>' for k in range(3))
             + f'<text id="{p}-t" x="540" y="585" text-anchor="middle" fill="rgb(165,243,252)" font-family="Inter" font-weight="900" font-size="36">99% OF INTERNET DATA = UNDERSEA FIBER</text>')
    js = (f'tl.fromTo("#{p}-cable",{{attr:{{"stroke-dashoffset":1600}}}},{{attr:{{"stroke-dashoffset":0}},duration:1.2,ease:"power2.inOut"}},0.2);'
          f'tl.fromTo("#{p}-wave",{{x:0}},{{x:-100,duration:1.6,ease:"none",repeat:{_reps(d, 1.6)}}},0);'
          f'tl.fromTo("#{p}-t",{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.5}},0.3);'
          f'(function(){{var path=document.querySelector("#{p}-cable");var L=path.getTotalLength();'
          f'[0,1,2].forEach(function(k){{var el=document.querySelector("#{p}-pk"+k);var o={{u:0}};'
          f'tl.fromTo(o,{{u:0}},{{u:1,duration:1.4,ease:"none",repeat:{_reps(d - 1.4, 1.4)},onUpdate:function(){{var pt=path.getPointAtLength(o.u*L);el.setAttribute("cx",pt.x);el.setAttribute("cy",pt.y);}}}},1.4+k*0.45);'
          f'tl.set(el,{{opacity:1}},1.4+k*0.45);}});}})();')
    return _svg(p, inner, defs), "", js


def viz_art_gallery(p, d, a):
    defs = (f'<linearGradient id="{p}-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3b4a6b"/><stop offset="1" stop-color="#d8a25e"/></linearGradient>'
            f'<radialGradient id="{p}-spot"><stop offset="0" stop-color="rgba(255,240,180,0.55)"/><stop offset="1" stop-color="rgba(255,240,180,0)"/></radialGradient>')
    inner = (f'<rect x="232" y="552" width="616" height="526" rx="10" fill="#2b2520" stroke="rgb(217,179,92)" stroke-width="18"/>'
             f'<rect x="280" y="600" width="520" height="430" fill="url(#{p}-sky)"/>'
             f'<circle cx="450" cy="750" r="80" fill="rgba(255,190,90,0.9)"/>'
             f'<path d="M280,1030 L470,820 L640,1030 Z" fill="rgb(16,120,90)"/><path d="M470,1030 L660,780 L800,1030 Z" fill="rgb(20,83,45)"/>'
             f'<ellipse id="{p}-sp" cx="420" cy="800" rx="170" ry="210" fill="url(#{p}-spot)"/>')
    sw = [((24, 24, 27), "60%"), ((71, 85, 105), "30%"), (a, "10%")]
    for i, (c, lbl) in enumerate(sw):
        x = 250 + i * 210
        inner += (f'<g id="{p}-sw{i}" opacity="0"><rect x="{x}" y="1120" width="160" height="66" rx="16" fill="{_rgb(c)}" stroke="rgba(255,255,255,0.7)" stroke-width="2"/>'
                  f'<text x="{x + 80}" y="1165" text-anchor="middle" fill="#fff" font-family="Inter" font-weight="700" font-size="32">{lbl}</text></g>')
    js = (f'tl.fromTo("#{p}-sp",{{attr:{{cx:380}}}},{{attr:{{cx:700}},duration:2.2,ease:"sine.inOut",yoyo:true,repeat:{_reps(d, 2.2) | 1}}},0);'
          + "".join(f'tl.fromTo("#{p}-sw{i}",{{opacity:0,y:24}},{{opacity:1,y:0,duration:0.45,ease:"back.out(2)"}},{0.6 + i * 0.2:.2f});' for i in range(3)))
    return _svg(p, inner, defs), "", js


def _stickman(p, k, cx, cy, col, facing):
    hy = cy - 105
    return (f'<g id="{p}-m{k}"><circle cx="{cx}" cy="{hy}" r="34" fill="#fff" stroke="{col}" stroke-width="6"/>'
            f'<circle cx="{cx + 10 * facing - 4}" cy="{hy - 4}" r="4.5" fill="{col}"/><circle cx="{cx + 10 * facing + 12}" cy="{hy - 4}" r="4.5" fill="{col}"/>'
            f'<path id="{p}-mo{k}" d="M{cx + 10 * facing - 6},{hy + 12} Q{cx + 10 * facing + 3},{hy + 20} {cx + 10 * facing + 12},{hy + 12}" stroke="{col}" stroke-width="3" fill="none"/>'
            f'<line x1="{cx}" y1="{hy + 34}" x2="{cx}" y2="{cy + 20}" stroke="{col}" stroke-width="8" stroke-linecap="round"/>'
            f'<line id="{p}-arm{k}" x1="{cx}" y1="{hy + 56}" x2="{cx + 78 * facing}" y2="{hy + 30}" stroke="{col}" stroke-width="7" stroke-linecap="round"/>'
            f'<line x1="{cx}" y1="{hy + 56}" x2="{cx - 50 * facing}" y2="{hy + 92}" stroke="{col}" stroke-width="7" stroke-linecap="round"/>'
            f'<line x1="{cx}" y1="{cy + 20}" x2="{cx - 32}" y2="{cy + 112}" stroke="{col}" stroke-width="8" stroke-linecap="round"/>'
            f'<line x1="{cx}" y1="{cy + 20}" x2="{cx + 32}" y2="{cy + 112}" stroke="{col}" stroke-width="8" stroke-linecap="round"/></g>')


def viz_stickmen_dialogue(p, d, a, heading="", caption="", left_speaks=True, narration=""):
    """Two presenters at a whiteboard. The board is *drawn*, not written: icons for the ideas
    in this line appear one by one, linked by arrows (the subtitles carry the words)."""
    import re as _re

    chunks = [c for c in _re.split(r"[,.;:!?—]", narration or caption) if c.strip()] or [caption]
    icons = pick_icons((chunks * 3)[:3], narration or caption)
    board_icons = []
    for i, ic in enumerate(icons):
        x = 360 + i * 180
        board_icons.append(icon(ic, f"{p}-bi{i}", x, 755, 118, a, stroke="rgb(15,23,42)", fill=_rgba(a, 0.12)))
        if i < 2:
            board_icons.append(f'<path id="{p}-ba{i}" d="M{x + 70},755 L{x + 112},755 M{x + 100},743 L{x + 112},755 L{x + 100},767" '
                               f'stroke="rgb(51,65,85)" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    bub_x = 195 if left_speaks else 885
    inner = (f'<line x1="80" y1="1270" x2="1000" y2="1270" stroke="rgba(148,163,184,0.7)" stroke-width="4"/>'
             f'<line x1="360" y1="950" x2="320" y2="1270" stroke="rgb(71,85,105)" stroke-width="8"/>'
             f'<line x1="720" y1="950" x2="760" y2="1270" stroke="rgb(71,85,105)" stroke-width="8"/>'
             f'<g id="{p}-wb"><rect x="270" y="560" width="540" height="390" rx="26" fill="#fff" stroke="rgb(51,65,85)" stroke-width="6"/>'
             f'<line id="{p}-wbl" x1="320" y1="880" x2="760" y2="880" stroke="{_rgb(a)}" stroke-width="6" stroke-linecap="round"/>'
             + "".join(board_icons) + "</g>"
             + _stickman(p, 0, 175, 1155, "rgb(13,148,136)", 1) + _stickman(p, 1, 905, 1155, "rgb(217,119,6)", -1)
             + f'<g id="{p}-bub"><rect x="{bub_x - 80}" y="905" width="160" height="80" rx="22" fill="rgb(15,23,42)" '
               f'stroke="{"rgb(16,185,129)" if left_speaks else "rgb(245,158,11)"}" stroke-width="3"/>'
             + "".join(f'<circle id="{p}-dot{j}" cx="{bub_x - 36 + j * 36}" cy="945" r="9" fill="#fff"/>' for j in range(3)) + "</g>")
    board = ""
    k = 0 if left_speaks else 1
    cx = 175 if left_speaks else 905
    fc = 1 if left_speaks else -1
    step = max(0.5, (d - 1.2) / 3)
    draw_js = ""
    for i in range(3):
        x = 360 + i * 180
        t = 0.6 + i * step
        draw_js += (f'tl.fromTo("#{p}-bi{i}",{{opacity:0,scale:0.3,svgOrigin:"{x} 755"}},{{opacity:1,scale:1,svgOrigin:"{x} 755",duration:0.45,ease:"back.out(2.4)"}},{t:.2f});'
                    f'tl.to("#{p}-bi{i}",{{rotation:6,svgOrigin:"{x} 755",duration:0.5,yoyo:true,repeat:{_reps(max(0.6, d - t - 0.5), 0.5) | 1},ease:"sine.inOut"}},{t + 0.5:.2f});')
        if i < 2:
            draw_js += f'tl.fromTo("#{p}-ba{i}",{{opacity:0,x:-14}},{{opacity:1,x:0,duration:0.3}},{t + step * 0.6:.2f});'
    for j in range(3):
        draw_js += f'tl.fromTo("#{p}-dot{j}",{{y:0}},{{y:-10,duration:0.25,yoyo:true,repeat:{_reps(d, 0.5) | 1},ease:"sine.inOut"}},{0.7 + j * 0.12:.2f});'
    draw_js += f'tl.fromTo("#{p}-wbl",{{scaleX:0,svgOrigin:"540 880"}},{{scaleX:1,svgOrigin:"540 880",duration:{max(0.8, d - 1.0):.2f},ease:"power1.inOut"}},0.6);'
    js = (f'tl.fromTo("#{p}-wb",{{opacity:0,y:30}},{{opacity:1,y:0,duration:0.6,ease:"power3.out"}},0.15);'
          + draw_js +
          f'tl.fromTo("#{p}-bub",{{opacity:0,scale:0.6,svgOrigin:"{bub_x} 945"}},{{opacity:1,scale:1,svgOrigin:"{bub_x} 945",duration:0.4,ease:"back.out(3)"}},0.6);'
          f'tl.to("#{p}-m0",{{y:-6,duration:0.45,yoyo:true,ease:"sine.inOut",repeat:{_reps(d, 0.45) | 1}}},0);'
          f'tl.to("#{p}-m1",{{y:-6,duration:0.55,yoyo:true,ease:"sine.inOut",repeat:{_reps(d, 0.55) | 1}}},0.2);'
          f'tl.to("#{p}-arm{k}",{{attr:{{y2:{1155 - 105 + 4}}},duration:0.35,yoyo:true,ease:"sine.inOut",repeat:{_reps(d, 0.35) | 1}}},0.3);'
          f'tl.to("#{p}-mo{k}",{{scaleY:1.8,svgOrigin:"{cx + 10 * fc + 3} {1155 - 105 + 14}",duration:0.16,yoyo:true,repeat:{_reps(d, 0.16) | 1}}},0.3);')
    return _svg(p, inner) + board, "", js


def viz_space_orbit(p, d, a):
    """Three.js: lit Earth with procedural continents + atmosphere, starfield, orbiting satellite."""
    markup = (f'<canvas id="{p}-gl" width="{W}" height="{H}" style="position:absolute;inset:0;width:{W}px;height:{H}px" data-layout-ignore></canvas>'
              )
    css = f'#{p} .lab{{position:absolute;left:120px;right:120px;top:640px;text-align:center;color:rgb(147,197,253);font:900 38px Inter;letter-spacing:0.02em;text-shadow:0 4px 18px rgba(0,0,0,0.6)}}'
    js = f"""
(function(){{
  function rng(s){{return function(){{s|=0;s=s+0x6D2B79F5|0;var t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296;}};}}
  var R=rng(42), canvas=document.getElementById("{p}-gl");
  var renderer=new THREE.WebGLRenderer({{canvas:canvas,antialias:true,alpha:true,preserveDrawingBuffer:true}});
  renderer.setPixelRatio(1); renderer.setSize({W},{H},false);
  var scene=new THREE.Scene(), cam=new THREE.PerspectiveCamera(40,{W}/{H},0.1,200);
  // procedural earth texture (seeded): ocean gradient + blobby continents + cloud wisps
  var tc=document.createElement("canvas"); tc.width=1024; tc.height=512; var g=tc.getContext("2d");
  var og=g.createLinearGradient(0,0,0,512); og.addColorStop(0,"#0b2d5c"); og.addColorStop(0.5,"#1557a8"); og.addColorStop(1,"#0b2d5c");
  g.fillStyle=og; g.fillRect(0,0,1024,512);
  var lands=["#1f4d27","#2a5a30","#4a5a2c","#6b5f3a","#24502b"];
  for(var c=0;c<11;c++){{var cx=R()*1024, cy=130+R()*250, n=70+R()*90, sx=60+R()*110, sy=30+R()*70;
    for(var j=0;j<n;j++){{g.globalAlpha=0.55+R()*0.45; g.fillStyle=lands[Math.floor(R()*lands.length)]; g.beginPath();
      g.arc(cx+(R()-0.5)*sx*2, cy+(R()-0.5)*sy*2, 4+R()*16, 0, 6.283); g.fill();}}}}
  g.globalAlpha=1;
  g.fillStyle="#ffffff";
  for(var k=0;k<220;k++){{g.globalAlpha=0.08+R()*0.2; g.beginPath(); g.ellipse(R()*1024,110+R()*292,10+R()*34,2+R()*5,(R()-0.5)*0.5,0,6.283); g.fill();}}
  g.globalAlpha=1;
  var tex=new THREE.CanvasTexture(tc);
  var earth=new THREE.Mesh(new THREE.SphereGeometry(3.6,128,96), new THREE.MeshStandardMaterial({{map:tex,roughness:0.75,metalness:0.0}}));
  earth.position.set(0,-5.6,0); earth.rotation.x=0.9; earth.rotation.z=0.3; scene.add(earth);
  var atm=new THREE.Mesh(new THREE.SphereGeometry(3.82,64,48), new THREE.MeshBasicMaterial({{color:0x4ea8ff,transparent:true,opacity:0.22,side:THREE.BackSide,blending:THREE.AdditiveBlending}}));
  atm.position.copy(earth.position); scene.add(atm);
  var sp=[]; for(var i=0;i<900;i++){{var th=R()*6.283, ph=Math.acos(2*R()-1), r=60+R()*40; sp.push(r*Math.sin(ph)*Math.cos(th), r*Math.sin(ph)*Math.sin(th), -Math.abs(r*Math.cos(ph)));}}
  var sg=new THREE.BufferGeometry(); sg.setAttribute("position", new THREE.Float32BufferAttribute(sp,3));
  scene.add(new THREE.Points(sg,new THREE.PointsMaterial({{color:0xffffff,size:0.35,sizeAttenuation:true,transparent:true,opacity:0.9}})));
  var sat=new THREE.Group();
  sat.scale.setScalar(1.1); sat.add(new THREE.Mesh(new THREE.BoxGeometry(0.22,0.16,0.16), new THREE.MeshStandardMaterial({{color:0xe5e7eb,metalness:0.6,roughness:0.45}})));
  var pm=new THREE.MeshStandardMaterial({{color:0x1d4ed8,metalness:0.4,roughness:0.5,emissive:0x0b1e5b}});
  var p1=new THREE.Mesh(new THREE.BoxGeometry(0.5,0.02,0.18),pm); p1.position.x=0.38; sat.add(p1);
  var p2=p1.clone(); p2.position.x=-0.38; sat.add(p2); scene.add(sat);
  var orbit=new THREE.Mesh(new THREE.TorusGeometry(4.7,0.008,8,256), new THREE.MeshBasicMaterial({{color:0xffffff,transparent:true,opacity:0.35}}));
  orbit.position.copy(earth.position); orbit.rotation.x=0.12; scene.add(orbit);
  var key=new THREE.DirectionalLight(0xfff1dc,1.7); key.position.set(-7,3,4); scene.add(key);
  var rim=new THREE.DirectionalLight(0x6fb4ff,1.2); rim.position.set(6,2,-4); scene.add(rim);
  scene.add(new THREE.AmbientLight(0x1b2a4a,0.6));
  function renderAt(t){{
    var u=Math.min(1,t/{d:.3f});
    earth.rotation.y=0.6+t*0.06;
    var ang=Math.PI*0.66-u*Math.PI*0.32;
    sat.position.set(4.7*Math.cos(ang), earth.position.y+4.7*Math.sin(ang)*Math.cos(0.12), -4.7*Math.sin(ang)*Math.sin(0.12));
    sat.rotation.set(t*0.4,t*0.7,0.2);
    cam.position.set(0, 0.3-0.2*u, 14.5-1.5*u); cam.lookAt(0,-0.9,0);
    renderer.render(scene,cam);
  }}
  window.addEventListener("hf-seek",function(e){{renderAt(e.detail.time);}});
  renderAt(0);
}})();
"""
    return markup, css, js


VIZ = {
    "neural_network": viz_neural_network,
    "diagram_flow": viz_diagram_flow,
    "timeline": viz_timeline,
    "history_timeline": viz_history_timeline,
    "finance_chart": viz_finance_chart,
    "math_paradox": viz_math_paradox,
    "code_pointers": viz_code_pointers,
    "car_aero": viz_car_aero,
    "undersea_cables": viz_undersea_cables,
    "art_gallery": viz_art_gallery,
    "space_orbit": viz_space_orbit,
}

# =========================================================================== camera

CAMERA_JS = {
    "slow_zoom_in": '{{scale:1}},{{scale:1.08,duration:{d},ease:"sine.inOut"}}',
    "slow_zoom_out": '{{scale:1.08}},{{scale:1,duration:{d},ease:"sine.inOut"}}',
    "pan_up": '{{scale:1.07,y:60}},{{scale:1.07,y:-60,duration:{d},ease:"sine.inOut"}}',
    "pan_right": '{{scale:1.07,x:-50}},{{scale:1.07,x:50,duration:{d},ease:"sine.inOut"}}',
}


# =========================================================================== scene file

def _scene_html(scene: ScenePlanItem, sid: str, dur: float, fade_in: float, look=None) -> str:
    if scene.visual_type in VISUAL_BG_OVERRIDES:
        top, bottom, accent = VISUAL_BG_OVERRIDES[scene.visual_type]
    else:
        top, bottom, accent = PALETTES.get(scene.music_mood, PALETTES["curiosity"])
    light = scene.visual_type == "stickmen_dialogue"
    if look is not None:
        accent, light = look.accent, look.light
    p = sid
    vt = scene.visual_type
    # Explain with motion, not sentences: the subtitles already carry the words.
    custom = bespoke.resolve(vt)
    if custom is not None:
        markup, vcss, vjs = custom(p, dur, accent, scene)
    elif vt in ALL_SCENES:
        markup, vcss, vjs = ALL_SCENES[vt](p, dur, accent, scene)
    elif vt == "stickmen_dialogue":
        markup, vcss, vjs = viz_stickmen_dialogue(p, dur, accent, scene.heading, scene.caption, scene.id % 2 == 1, scene.narration)
    elif vt in ("diagram_flow", "timeline", "icon_process"):
        markup, vcss, vjs = icon_process(p, dur, accent, scene)
    elif vt == "kinetic_text" or vt == "icon_hero" or vt not in VIZ:
        markup, vcss, vjs = icon_hero(p, dur, accent, scene)
    else:
        markup, vcss, vjs = VIZ.get(vt, viz_particles)(p, dur, accent)

    look_css, look_defs = "", ""
    bg_css = (f"radial-gradient(ellipse 80% 45% at 50% 38%, {_rgba(accent, 0.07 if light else 0.2)} 0%, rgba(0,0,0,0) 70%),\n"
              f"                  linear-gradient(180deg, {_rgb(top)} 0%, {_rgb(bottom)} 100%)")
    if look is not None:  # the video's look: recolour the scene, swap background, fonts and line feel
        markup, vcss, vjs = (looks_mod.recolor(x, look) for x in (markup, vcss, vjs))
        if not look.glow:
            markup = looks_mod.flatten_glow(markup, p)
        bg_css, look_css, look_defs = look.background, looks_mod.scene_css(p, look), looks_mod.scene_defs(p, look)

    n = len(scene.heading)
    hsize = 68 if n <= 22 else 60 if n <= 38 else 52 if n <= 56 else 44
    ink = _rgb(look.ink) if look is not None else "rgb(15,23,42)" if light else "#ffffff"
    cam = CAMERA_JS.get(scene.camera, '{{scale:1}},{{scale:1.03,duration:{d},ease:"sine.inOut"}}').format(d=f"{dur:.2f}")
    stage = scene.stage.replace("_", " ")

    return f"""<template>
  <style>
    #{p} {{ position:absolute; inset:0; overflow:hidden; font-family:Inter, sans-serif; }}
    #{p} .bg {{ position:absolute; inset:0;
      background: {bg_css}; }}
    #{p} .cam {{ position:absolute; inset:0; transform-origin:50% 45%; }}
    #{p} .viz {{ position:absolute; left:0; top:0; }}
    #{p} .badge {{ position:absolute; left:120px; top:200px; padding:12px 30px; border-radius:40px;
      background:{_rgba(accent, 0.22)}; border:2px solid {_rgba(accent, 0.85)}; color:{ink};
      font:700 28px Inter; letter-spacing:0.14em; }}
    #{p} .head {{ position:absolute; left:120px; top:290px; width:840px; color:{ink};
      font:900 {hsize}px/1.12 Inter; letter-spacing:-0.02em; text-shadow:0 6px 24px {"rgba(255,255,255,0.6)" if light else "rgba(0,0,0,0.45)"}; }}
    #{p} .bar {{ position:absolute; left:0; bottom:0; height:10px; width:{W}px; background:{_rgb(accent)}; transform-origin:left; }}
    {vcss}
    {look_css}
  </style>
  <div id="{p}" data-composition-id="{p}" data-width="{W}" data-height="{H}" data-layout-allow-overlap>
    <div id="{p}-wrap" style="position:absolute;inset:0">
      {look_defs}
      <div class="bg"></div>
      <div id="{p}-cam" class="cam">{markup}</div>
      <div id="{p}-badge" class="badge">{_esc(stage)}</div>
      {f'<div id="{p}-head" class="head">{_esc(scene.heading)}</div>' if scene.heading.strip() else ""}
      <div id="{p}-bar" class="bar"></div>
    </div>
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    tl.fromTo("#{p}-wrap", {{opacity:{0 if fade_in > 0 else 1}}}, {{opacity:1, duration:{max(0.01, fade_in):.2f}, ease:"none"}}, 0);
    tl.fromTo("#{p}-cam", {cam}, 0);
    tl.fromTo("#{p}-badge", {{opacity:0, y:-14}}, {{opacity:1, y:0, duration:0.45, ease:"power3.out"}}, 0.1);
    {f'tl.fromTo("#{p}-head", {{opacity:0, y:46, filter:"blur(10px)"}}, {{opacity:1, y:0, filter:"blur(0px)", duration:0.6, ease:"power3.out"}}, 0.18);' if scene.heading.strip() else ""}
    tl.fromTo("#{p}-bar", {{scaleX:0}}, {{scaleX:1, duration:{dur:.2f}, ease:"none"}}, 0);
    {vjs}
    window.__timelines["{p}"] = tl;
  </script>
</template>
"""


def _captions_html(cues: list[SubtitleCue], total: float, accent_for, look=None) -> str:
    groups, js = [], []
    txt = _rgb(look.caption_text) if look is not None else "#ffffff"
    panel = look.caption_panel if look is not None else "rgba(6,10,20,0.66)"
    font = look.font if look is not None else "Inter"
    shadow = "none" if look is not None and look.light else "0 3px 10px rgba(0,0,0,0.5)"
    for gi, c in enumerate(cues):
        cid = f"cap-g{gi}"
        acc = accent_for(c.start_sec)
        dark_text = sum(acc) / 3 > 150
        start, dur = c.start_sec, max(0.2, c.end_sec - c.start_sec)
        words = c.words or [(w, c.start_sec, c.end_sec) for w in c.text.split()]
        if c.words:  # upcoming words start dimmed; each lights up when spoken
            js.append(f'tl.set("#{cid} .w",{{opacity:0.45}},{start:.3f});')
        spans = []
        for wi, (w, ws, we) in enumerate(words):
            wid = f"{cid}-w{wi}"
            spans.append(f'<span id="{wid}" class="w">{_esc(w)}</span>')
            if c.words:
                js.append(f'tl.set("#{wid}",{{opacity:1}},{ws:.3f});')
                js.append(f'tl.fromTo("#{wid}",{{backgroundColor:"rgba(0,0,0,0)",color:"{txt}",scale:1}},'
                          f'{{backgroundColor:"{_rgb(acc)}",color:"{"#0a0e18" if dark_text else "#ffffff"}",scale:1.08,duration:0.08}},{ws:.3f});')
                js.append(f'tl.to("#{wid}",{{backgroundColor:"rgba(0,0,0,0)",color:"{txt}",scale:1,duration:0.08}},{max(ws + 0.09, we):.3f});')
        groups.append(f'<div id="{cid}" class="clip grp" data-start="{start:.3f}" data-duration="{dur:.3f}" data-track-index="1">'
                      f'<div id="{cid}-in" class="panel" style="border-color:{_rgba(acc, 0.6)}">{" ".join(spans)}</div></div>')
        js.append(f'tl.fromTo("#{cid}-in",{{opacity:0,y:22,scale:0.96}},{{opacity:1,y:0,scale:1,duration:0.18,ease:"power3.out"}},{start:.3f});')
    return f"""<template>
  <style>
    #captions {{ position:absolute; inset:0; pointer-events:none; }}
    #captions .grp {{ position:absolute; left:0; right:0; top:1440px; display:flex; justify-content:center; }}
    #captions .panel {{ max-width:930px; padding:22px 34px; border-radius:30px; background:{panel};
      border:2px solid; text-align:center; font:900 50px/1.32 {font}; color:{txt}; box-shadow:0 18px 50px rgba(0,0,0,0.35); }}
    #captions .w {{ display:inline-block; padding:0 10px; border-radius:14px; text-shadow:{shadow}; }}
  </style>
  <div id="captions" data-composition-id="captions" data-width="{W}" data-height="{H}" data-layout-allow-overlap data-layout-allow-caption-zone>
    {"".join(groups)}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    {"".join(js)}
    window.__timelines["captions"] = tl;
  </script>
</template>
"""


def build_hyperframes_project(
    scenes: list[ScenePlanItem],
    durations: list[float],
    cues: list[SubtitleCue],
    project_dir: Path,
    fps: int = 30,
    transition_sec: float = 0.35,
) -> Path:
    """Write index.html + one composition per scene + a captions composition."""
    # Rebuild in place: replace generated files, keep .hyperframes/ (the CLI's edit history).
    for sub in ("compositions", "assets/lib"):
        shutil.rmtree(project_dir / sub, ignore_errors=True)
    (project_dir / "compositions").mkdir(parents=True, exist_ok=True)
    shutil.copytree(KIT_DIR / "lib", project_dir / "assets" / "lib", dirs_exist_ok=True)

    clip_id = next((sc.visual_type[len(bespoke.PREFIX):].rpartition(":")[0] for sc in scenes
                    if sc.visual_type.startswith(bespoke.PREFIX)), "")
    look = looks_mod.look_for(clip_id) if clip_id else None
    if look is not None and look.id == "midnight":
        look = None  # the classic look is the original rendering

    starts, t = [], 0.0
    for dsec in durations:
        starts.append(round(t * fps) / fps)
        t += dsec
    total = round(t * fps) / fps

    hosts = []
    for i, (sc, st, dsec) in enumerate(zip(scenes, starts, durations)):
        sid = f"s{i + 1}"
        is_last = i == len(scenes) - 1
        slot = (total - st) if is_last else (starts[i + 1] - st + transition_sec)
        fade = 0.0 if i == 0 else transition_sec
        (project_dir / "compositions" / f"{sid}.html").write_text(_scene_html(sc, sid, slot, fade, look), encoding="utf-8")
        hosts.append(f'<div id="{sid}" data-composition-id="{sid}" data-composition-src="compositions/{sid}.html" '
                     f'data-start="{st:.4f}" data-duration="{slot:.4f}" data-track-index="{i % 2}" data-track-kind="graphics" '
                     f'data-width="{W}" data-height="{H}" style="z-index:{i + 1}"></div>')

    def accent_for(time_s: float):
        if look is not None:
            return look.accent
        idx = max(0, sum(1 for s in starts if s <= time_s) - 1)
        sc = scenes[idx]
        return (VISUAL_BG_OVERRIDES.get(sc.visual_type) or PALETTES.get(sc.music_mood, PALETTES["curiosity"]))[2]

    (project_dir / "compositions" / "captions.html").write_text(_captions_html(cues, total, accent_for, look), encoding="utf-8")
    hosts.append(f'<div id="captions" data-composition-id="captions" data-composition-src="compositions/captions.html" '
                 f'data-start="0" data-duration="{total:.4f}" data-track-index="2" data-track-kind="captions" '
                 f'data-width="{W}" data-height="{H}" style="z-index:{len(scenes) + 5}"></div>')

    index = f"""<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <script src="assets/lib/gsap.min.js"></script>
    <script src="assets/lib/three.min.js"></script>
    <style>
      * {{ margin:0; padding:0; box-sizing:border-box; }}
      html, body {{ width:{W}px; height:{H}px; overflow:hidden; background:{_rgb(look.base) if look is not None else "#05070d"}; }}
      #root {{ position:relative; width:100%; height:100%; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{total:.4f}" data-width="{W}" data-height="{H}" data-fps="{fps}">
      {chr(10).join("      " + h for h in hosts)}
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""
    (project_dir / "index.html").write_text(index, encoding="utf-8")
    (project_dir / "meta.json").write_text(json.dumps({"generator": "free-explainer-engine", "scenes": len(scenes)}, indent=2), encoding="utf-8")
    return project_dir


def _launcher() -> Path:
    for base in (ROOT / ".agents" / "skills", ROOT / ".claude" / "skills", Path.home() / ".claude" / "skills"):
        cand = base / "hyperframes" / "scripts" / "plugin-cli.mjs"
        if cand.exists():
            return cand
    raise FileNotFoundError("HyperFrames skill not found. Install it: npx skills add heygen-com/hyperframes")


def run_hyperframes(project_dir: Path, args: list[str], cli_version: str, timeout: int = 1800) -> subprocess.CompletedProcess:
    env = os.environ.copy()
    env["HYPERFRAMES_NO_TELEMETRY"] = "1"  # keep renders fully local/private
    cmd = ["node", str(_launcher()), "--cli-version", cli_version, *args]
    return subprocess.run(cmd, cwd=str(project_dir), env=env, capture_output=True, text=True, encoding="utf-8",
                          errors="replace", timeout=timeout, stdin=subprocess.DEVNULL)


def render_hyperframes(project_dir: Path, out_mp4: Path, fps: int, cli_version: str = "0.10.2", quality: str = "looks") -> Path:
    out_mp4.parent.mkdir(parents=True, exist_ok=True)
    res = run_hyperframes(project_dir, ["render", "--quality", quality, "--fps", str(fps), "-o", str(out_mp4.resolve())], cli_version)
    if res.returncode != 0 or not out_mp4.exists() or out_mp4.stat().st_size < 10_000:
        raise RuntimeError(f"HyperFrames render failed (code {res.returncode}):\n{(res.stdout + res.stderr)[-3000:]}")
    return out_mp4
