"""Content-driven scene animations for the HyperFrames engine.

No paragraphs of on-screen text: the subtitles already carry the words. Scenes explain with
motion: icons, physical simulations, to-scale diagrams. Each builder returns
(markup, css, js) for one scene; `p` = id prefix, `d` = duration, `a` = accent (r, g, b).

JS templates use @name@ tokens (see _t) instead of f-strings to keep braces readable.
"""
import math
import re

W, H = 1080, 1920


def _rgb(c) -> str:
    return f"rgb({c[0]},{c[1]},{c[2]})"


def _rgba(c, al: float) -> str:
    return f"rgba({c[0]},{c[1]},{c[2]},{al})"


def _t(template: str, **kw) -> str:
    for k, v in kw.items():
        template = template.replace(f"@{k}@", str(v))
    return template


def _reps(duration: float, cycle: float) -> int:
    return max(0, int(duration // cycle) - 1)


def _svg(p: str, inner: str, defs: str = "") -> str:
    return (
        f'<svg id="{p}-svg" class="viz" viewBox="0 0 {W} {H}" width="{W}" height="{H}">'
        f'<defs><filter id="{p}-glow" x="-50%" y="-50%" width="200%" height="200%">'
        f'<feGaussianBlur stdDeviation="8" result="b"/><feMerge><feMergeNode in="b"/>'
        f'<feMergeNode in="SourceGraphic"/></feMerge></filter>{defs}</defs>{inner}</svg>'
    )


def _poly_path(pts) -> str:
    return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)


def _cum_lengths(pts) -> list[float]:
    out, acc = [0.0], 0.0
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        acc += math.hypot(x2 - x1, y2 - y1)
        out.append(acc)
    return out


# Animate a dot along an SVG path (and optionally draw the path behind it) from t0 for dur.
_FOLLOW_JS = r"""
(function(){
  var path=document.querySelector("#@path@"), dot=document.querySelector("#@dot@");
  var L=path.getTotalLength(), o={u:0}, draw=@draw@;
  if(draw){ path.setAttribute("stroke-dasharray", L); path.setAttribute("stroke-dashoffset", L); }
  tl.fromTo(o,{u:0},{u:1,duration:@dur@,ease:"@ease@",repeat:@rep@,onUpdate:function(){
    var pt=path.getPointAtLength(o.u*L); dot.setAttribute("cx",pt.x); dot.setAttribute("cy",pt.y);
    if(draw){ path.setAttribute("stroke-dashoffset", L*(1-o.u)); }
  }},@t0@);
  tl.fromTo(dot,{opacity:0},{opacity:1,duration:0.05},@t0@);
})();
"""


def _follow(path_id, dot_id, t0, dur, draw=False, ease="none", rep=0) -> str:
    return _t(_FOLLOW_JS, path=path_id, dot=dot_id, t0=f"{t0:.3f}", dur=f"{dur:.3f}",
              draw="true" if draw else "false", ease=ease, rep=rep)


# =========================================================================== icons
# 100x100 line icons. @S@ stroke, @A@ accent, @F@ soft fill.

def _gear() -> str:
    pts = []
    for i in range(16):
        ang = i * math.pi / 8
        r = 42 if i % 2 == 0 else 32
        pts.append(f"{50 + r * math.cos(ang):.1f},{50 + r * math.sin(ang):.1f}")
    return (f'<polygon points="{" ".join(pts)}" fill="@F@" stroke="@S@" stroke-width="6" stroke-linejoin="round"/>'
            '<circle cx="50" cy="50" r="12" fill="none" stroke="@A@" stroke-width="6"/>')


def _people() -> str:
    one = ('<circle cx="{x}" cy="{y}" r="{r}" fill="@F@" stroke="@S@" stroke-width="5"/>'
           '<path d="M{a} {b} Q{a} {c} {x} {c} Q{e} {c} {e} {b} Z" fill="@F@" stroke="@S@" stroke-width="5" stroke-linejoin="round"/>')
    out = ""
    for x, y, r, s in ((26, 40, 10, 18), (74, 40, 10, 18), (50, 30, 13, 24)):
        out += one.format(x=x, y=y, r=r, a=x - s, e=x + s, b=90, c=y + r + 10)
    return out


ICONS = {
    "clock": '<circle cx="50" cy="50" r="40" fill="@F@" stroke="@S@" stroke-width="6"/><line x1="50" y1="50" x2="50" y2="24" stroke="@S@" stroke-width="6" stroke-linecap="round"/><line x1="50" y1="50" x2="68" y2="60" stroke="@A@" stroke-width="6" stroke-linecap="round"/><circle cx="50" cy="50" r="5" fill="@S@"/>',
    "coffee": '<path d="M22 38 H70 V66 Q70 84 52 84 H40 Q22 84 22 66 Z" fill="@F@" stroke="@S@" stroke-width="6" stroke-linejoin="round"/><path d="M70 46 Q86 46 86 58 Q86 70 70 68" fill="none" stroke="@S@" stroke-width="6"/><path d="M34 28 Q28 20 34 12 M48 28 Q42 20 48 12 M62 28 Q56 20 62 12" fill="none" stroke="@A@" stroke-width="5" stroke-linecap="round"/>',
    "coin": '<circle cx="50" cy="50" r="38" fill="@F@" stroke="@S@" stroke-width="6"/><circle cx="50" cy="50" r="27" fill="none" stroke="@A@" stroke-width="3"/><path d="M60 37 Q51 29 42 33 Q33 40 47 47 Q61 53 55 63 Q48 71 38 63 M50 24 V30 M50 70 V76" fill="none" stroke="@S@" stroke-width="6" stroke-linecap="round"/>',
    "chart": '<path d="M16 14 V84 H88" fill="none" stroke="@S@" stroke-width="6" stroke-linecap="round"/><path d="M24 72 L42 56 L56 64 L80 30" fill="none" stroke="@A@" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/><path d="M66 28 H82 V44" fill="none" stroke="@A@" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>',
    "brain": '<path d="M50 20 Q30 12 22 30 Q10 38 18 54 Q14 72 32 78 Q42 90 50 80 Q58 90 68 78 Q86 72 82 54 Q90 38 78 30 Q70 12 50 20 Z" fill="@F@" stroke="@S@" stroke-width="6" stroke-linejoin="round"/><path d="M50 22 V80 M32 40 Q40 46 34 56 M68 40 Q60 46 66 56" fill="none" stroke="@A@" stroke-width="5" stroke-linecap="round"/>',
    "bulb": '<path d="M50 10 Q78 10 78 40 Q78 56 64 66 V74 H36 V66 Q22 56 22 40 Q22 10 50 10 Z" fill="@F@" stroke="@S@" stroke-width="6" stroke-linejoin="round"/><path d="M38 84 H62 M42 92 H58" stroke="@S@" stroke-width="6" stroke-linecap="round"/><path d="M42 42 L50 54 L58 42" fill="none" stroke="@A@" stroke-width="5" stroke-linecap="round"/>',
    "person": '<circle cx="50" cy="28" r="16" fill="@F@" stroke="@S@" stroke-width="6"/><path d="M18 90 Q18 52 50 52 Q82 52 82 90 Z" fill="@F@" stroke="@S@" stroke-width="6" stroke-linejoin="round"/>',
    "people": _people(),
    "globe": '<circle cx="50" cy="50" r="38" fill="@F@" stroke="@S@" stroke-width="6"/><ellipse cx="50" cy="50" rx="16" ry="38" fill="none" stroke="@A@" stroke-width="4"/><path d="M12 50 H88 M18 31 H82 M18 69 H82" stroke="@A@" stroke-width="4"/>',
    "phone": '<rect x="28" y="8" width="44" height="84" rx="10" fill="@F@" stroke="@S@" stroke-width="6"/><rect x="35" y="20" width="30" height="52" rx="3" fill="@A@" opacity="0.55"/><circle cx="50" cy="82" r="4" fill="@S@"/>',
    "server": '<rect x="16" y="12" width="68" height="22" rx="5" fill="@F@" stroke="@S@" stroke-width="5"/><rect x="16" y="39" width="68" height="22" rx="5" fill="@F@" stroke="@S@" stroke-width="5"/><rect x="16" y="66" width="68" height="22" rx="5" fill="@F@" stroke="@S@" stroke-width="5"/><circle cx="30" cy="23" r="4" fill="@A@"/><circle cx="30" cy="50" r="4" fill="@A@"/><circle cx="30" cy="77" r="4" fill="@A@"/>',
    "doc": '<path d="M22 8 H62 L80 26 V92 H22 Z" fill="@F@" stroke="@S@" stroke-width="6" stroke-linejoin="round"/><path d="M62 8 V26 H80" fill="none" stroke="@S@" stroke-width="5"/><path d="M33 44 H69 M33 58 H69 M33 72 H55" stroke="@A@" stroke-width="5" stroke-linecap="round"/>',
    "check": '<circle cx="50" cy="50" r="38" fill="@F@" stroke="@S@" stroke-width="6"/><path d="M31 52 L45 66 L71 36" fill="none" stroke="@A@" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>',
    "warning": '<path d="M50 10 L92 86 H8 Z" fill="@F@" stroke="@S@" stroke-width="6" stroke-linejoin="round"/><path d="M50 38 V60" stroke="@A@" stroke-width="8" stroke-linecap="round"/><circle cx="50" cy="73" r="5" fill="@A@"/>',
    "gear": _gear(),
    "rocket": '<path d="M50 6 Q74 28 68 64 H32 Q26 28 50 6 Z" fill="@F@" stroke="@S@" stroke-width="6" stroke-linejoin="round"/><circle cx="50" cy="34" r="8" fill="@A@"/><path d="M33 50 L18 72 L32 68 M67 50 L82 72 L68 68" fill="none" stroke="@S@" stroke-width="5" stroke-linejoin="round"/><path d="M41 68 Q50 96 59 68" fill="@A@"/>',
    "search": '<circle cx="42" cy="42" r="28" fill="@F@" stroke="@S@" stroke-width="7"/><path d="M63 63 L88 88" stroke="@A@" stroke-width="10" stroke-linecap="round"/>',
    "target": '<circle cx="50" cy="50" r="40" fill="@F@" stroke="@S@" stroke-width="6"/><circle cx="50" cy="50" r="26" fill="none" stroke="@S@" stroke-width="6"/><circle cx="50" cy="50" r="11" fill="@A@"/>',
    "calendar": '<rect x="12" y="18" width="76" height="70" rx="8" fill="@F@" stroke="@S@" stroke-width="6"/><path d="M12 38 H88 M32 10 V26 M68 10 V26" stroke="@S@" stroke-width="6" stroke-linecap="round"/><rect x="26" y="50" width="12" height="12" rx="2" fill="@A@"/><rect x="44" y="50" width="12" height="12" rx="2" fill="@A@" opacity="0.6"/><rect x="62" y="50" width="12" height="12" rx="2" fill="@A@" opacity="0.6"/>',
    "trophy": '<path d="M28 12 H72 V38 Q72 62 50 62 Q28 62 28 38 Z" fill="@F@" stroke="@S@" stroke-width="6" stroke-linejoin="round"/><path d="M28 20 H14 Q12 40 30 44 M72 20 H86 Q88 40 70 44" fill="none" stroke="@S@" stroke-width="5"/><path d="M50 62 V78 M34 88 H66" stroke="@S@" stroke-width="6" stroke-linecap="round"/><circle cx="50" cy="34" r="8" fill="@A@"/>',
    "code": '<path d="M34 26 L12 50 L34 74 M66 26 L88 50 L66 74" fill="none" stroke="@S@" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/><path d="M57 18 L43 82" stroke="@A@" stroke-width="7" stroke-linecap="round"/>',
    "chat": '<path d="M14 18 H86 V66 H44 L26 84 V66 H14 Z" fill="@F@" stroke="@S@" stroke-width="6" stroke-linejoin="round"/><circle cx="34" cy="42" r="5" fill="@A@"/><circle cx="50" cy="42" r="5" fill="@A@"/><circle cx="66" cy="42" r="5" fill="@A@"/>',
    "lock": '<rect x="20" y="44" width="60" height="46" rx="8" fill="@F@" stroke="@S@" stroke-width="6"/><path d="M32 44 V30 Q32 12 50 12 Q68 12 68 30 V44" fill="none" stroke="@S@" stroke-width="6"/><circle cx="50" cy="66" r="7" fill="@A@"/>',
    "tire": '<circle cx="50" cy="50" r="42" fill="#18181c" stroke="@S@" stroke-width="5"/><circle cx="50" cy="50" r="20" fill="@F@" stroke="@A@" stroke-width="5"/><circle cx="50" cy="50" r="6" fill="@S@"/>',
    "arrow_down": '<path d="M50 10 V80 M24 56 L50 84 L76 56" fill="none" stroke="@A@" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>',
    "wing": '<path d="M8 46 Q40 24 92 40 Q60 50 8 54 Z" fill="@F@" stroke="@S@" stroke-width="5" stroke-linejoin="round"/><path d="M20 66 H80 M30 80 H70" stroke="@A@" stroke-width="5" stroke-linecap="round" stroke-dasharray="10 8"/>',
    "crown": '<path d="M12 74 L18 28 L36 50 L50 20 L64 50 L82 28 L88 74 Z" fill="@F@" stroke="@S@" stroke-width="6" stroke-linejoin="round"/><path d="M16 84 H84" stroke="@A@" stroke-width="7" stroke-linecap="round"/><circle cx="50" cy="56" r="6" fill="@A@"/>',
    "frame": '<rect x="10" y="14" width="80" height="72" rx="3" fill="@F@" stroke="@S@" stroke-width="7"/><path d="M18 78 L42 50 L56 64 L66 54 L82 78 Z" fill="@A@" opacity="0.8"/><circle cx="32" cy="34" r="7" fill="@A@"/>',
    "newspaper": '<rect x="12" y="14" width="76" height="72" rx="4" fill="@F@" stroke="@S@" stroke-width="6"/><rect x="22" y="24" width="56" height="12" fill="@A@"/><path d="M22 48 H46 M22 60 H46 M22 72 H46" stroke="@S@" stroke-width="4"/><rect x="54" y="46" width="24" height="28" fill="@A@" opacity="0.5"/>',
    "pyramid": '<path d="M50 12 L92 84 H8 Z" fill="@F@" stroke="@S@" stroke-width="6" stroke-linejoin="round"/><path d="M50 12 L60 84 M29 48 H71 M19 66 H81" stroke="@A@" stroke-width="4"/>',
    "bolt": '<path d="M58 6 L22 56 H46 L38 94 L78 40 H54 Z" fill="@A@" stroke="@S@" stroke-width="5" stroke-linejoin="round"/>',
    "satellite": '<rect x="38" y="38" width="24" height="24" rx="4" fill="@S@"/><rect x="4" y="42" width="30" height="16" fill="@A@" stroke="@S@" stroke-width="3"/><rect x="66" y="42" width="30" height="16" fill="@A@" stroke="@S@" stroke-width="3"/><path d="M50 38 V24" stroke="@S@" stroke-width="4"/><circle cx="50" cy="20" r="5" fill="@S@"/>',
    "bank": '<path d="M10 36 L50 12 L90 36 Z" fill="@F@" stroke="@S@" stroke-width="6" stroke-linejoin="round"/><path d="M22 42 V76 M40 42 V76 M60 42 V76 M78 42 V76" stroke="@S@" stroke-width="7"/><path d="M10 86 H90" stroke="@A@" stroke-width="8" stroke-linecap="round"/>',
}

# keyword regex -> icon, checked in order against step labels / narration
KEYWORDS = [
    (r"coffee|caffeine", "coffee"), (r"cortisol|adenosine|energy|crash|power", "bolt"),
    (r"orbit|satellite|space ?station|astronaut", "satellite"), (r"gravity|fall|falling|down|weight|downforce|push", "arrow_down"),
    (r"earth|world|global|continent|internet|ocean|planet", "globe"),
    (r"minute|hour|time|wait|later|day|night|sleep|month|year", "clock"),
    (r"money|fund|sav|invest|cost|dollar|\$|cac|ltv|value|price|revenue|payback|budget", "coin"),
    (r"bank|account", "bank"),
    (r"grow|compound|chart|ratio|percent|%|scale|metric|measur", "chart"),
    (r"brain|memor|neuron|think|recall|learn|principle|analog", "brain"),
    (r"idea|insight|solution|rule|truth|basic", "bulb"),
    (r"crowd|people|customer|audience|team|pairs", "people"),
    (r"person|you\b|speaker|employee|thief|subject", "person"),
    (r"phone|message|iphone|smartphone", "phone"),
    (r"server|data|cloud|station|landing|fiber|cable", "server"),
    (r"resume|document|writing|sentence|page|report|bullet|object", "doc"),
    (r"headline|news", "newspaper"), (r"painting|portrait|museum|louvre|gallery|art", "frame"),
    (r"pyramid|egypt|ancient", "pyramid"), (r"cleopatra|queen|king|pharaoh|reign|ruled", "crown"),
    (r"tire|tyre|wheel|tread|groove|rubber|slick", "tire"), (r"wing|aero|air", "wing"),
    (r"speed|fast|momentum|start|launch|sideways|km/h", "rocket"),
    (r"lookup|search|find|question|column", "search"), (r"target|goal|grip|focus|point|contact", "target"),
    (r"code|variable|program|function|label|x =", "code"),
    (r"speak|talk|say|voice|prompt|role|context|reason|example|format|task", "chat"),
    (r"secure|\block(?:s|ed|ing)?\b|\bsafe\b|emergency", "lock"), (r"risk|danger|mistake|forced|warning", "warning"),
    (r"famous|icon|best|win|born", "trophy"), (r"check|done|result|success|clear|direct|again", "check"),
    (r"\bgears?\b|\bcog\b|gearbox|transmission|sprocket|differential", "gear"),
]


def pick_icon(text: str, used: set[str]) -> str | None:
    t = text.lower()
    for pat, icon in KEYWORDS:
        if icon not in used and re.search(pat, t):
            return icon
    return None


def pick_icons(texts: list[str], extra_text: str = "", n: int | None = None) -> list[str]:
    """One distinct icon per text (falls back to the narration, then a neutral set)."""
    used: set[str] = set()
    out = []
    fallback = ["bulb", "rocket", "chart", "target", "check", "star", "globe", "clock"]
    for tx in texts[: n or len(texts)]:
        ic = pick_icon(tx, used) or pick_icon(extra_text, used) or next(f for f in fallback if f not in used)
        used.add(ic)
        out.append(ic)
    return out


def icon(name: str, gid: str, cx: float, cy: float, size: float, accent, stroke="#ffffff", fill=None, extra="") -> str:
    """Outer <g id> (animate this, origin = its centre) wrapping a static scaled icon."""
    body = _t(ICONS.get(name, ICONS["bulb"]), S=stroke, A=_rgb(accent), F=fill or "rgba(255,255,255,0.08)")
    s = size / 100.0
    return (f'<g id="{gid}" {extra}><g transform="translate({cx - size / 2:.1f},{cy - size / 2:.1f}) scale({s:.4f})">'
            f'{body}</g></g>')


# =========================================================================== generic: icon journey

def icon_process(p, d, a, scene):
    """Steps as icons on a glowing path; a token travels through them and each one pops."""
    labels = [x for x in (scene.points or []) if x][:4] or ["", "", ""]
    n = max(2, len(labels))
    labels = (labels + [""] * n)[:n]
    icons = pick_icons(labels, scene.narration)
    ys = [600 + i * (640 / (n - 1)) for i in range(n)]
    xs = [300 if i % 2 == 0 else 780 for i in range(n)]
    seg = []
    for i in range(n - 1):
        x0, y0, x1, y1 = xs[i], ys[i], xs[i + 1], ys[i + 1]
        for k in range(41):
            u = k / 40
            # cubic with vertical tangents
            bx = (1 - u) ** 3 * x0 + 3 * (1 - u) ** 2 * u * x0 + 3 * (1 - u) * u ** 2 * x1 + u ** 3 * x1
            by = (1 - u) ** 3 * y0 + 3 * (1 - u) ** 2 * u * (y0 + y1) / 2 + 3 * (1 - u) * u ** 2 * (y0 + y1) / 2 + u ** 3 * y1
            if seg and k == 0:
                continue
            seg.append((bx, by))
    cum = _cum_lengths(seg)
    total = cum[-1]
    node_idx = [0] + [40 * i for i in range(1, n)]
    t0, travel = 0.5, max(1.6, d - 1.4)
    inner = [f'<path d="{_poly_path(seg)}" fill="none" stroke="rgba(255,255,255,0.14)" stroke-width="10" stroke-linecap="round"/>',
             f'<path id="{p}-trail" d="{_poly_path(seg)}" fill="none" stroke="{_rgb(a)}" stroke-width="10" stroke-linecap="round" filter="url(#{p}-glow)"/>']
    js = []
    for i in range(n):
        x, y = xs[i], ys[i]
        tn = t0 + travel * (cum[min(node_idx[i], len(cum) - 1)] / total)
        inner.append(f'<circle id="{p}-ring{i}" cx="{x}" cy="{y}" r="96" fill="none" stroke="{_rgb(a)}" stroke-width="5" opacity="0"/>')
        inner.append(f'<g id="{p}-node{i}"><circle cx="{x}" cy="{y}" r="96" fill="{_rgba(a, 0.14)}" stroke="{_rgba(a, 0.9)}" stroke-width="4"/>'
                     + icon(icons[i], f"{p}-ic{i}", x, y, 116, a) + "</g>")
        if labels[i]:
            lx = x
            inner.append(f'<text id="{p}-lb{i}" x="{lx}" y="{y + 140}" text-anchor="middle" fill="#fff" fill-opacity="0.85" '
                         f'font-family="Inter" font-weight="700" font-size="30">{_esc(labels[i])}</text>')
            js.append(f'tl.fromTo("#{p}-lb{i}",{{opacity:0,y:12}},{{opacity:1,y:0,duration:0.35}},{tn + 0.05:.2f});')
        js.append(f'tl.fromTo("#{p}-node{i}",{{opacity:0.25,scale:0.7,svgOrigin:"{x} {y}"}},{{opacity:0.45,scale:0.85,svgOrigin:"{x} {y}",duration:0.4}},{0.1 + i * 0.1:.2f});')
        js.append(f'tl.to("#{p}-node{i}",{{opacity:1,scale:1.12,svgOrigin:"{x} {y}",duration:0.22,ease:"back.out(3)"}},{tn:.2f});')
        js.append(f'tl.to("#{p}-node{i}",{{scale:1,svgOrigin:"{x} {y}",duration:0.3}},{tn + 0.22:.2f});')
        js.append(f'tl.fromTo("#{p}-ring{i}",{{attr:{{r:96}},opacity:0.9}},{{attr:{{r:170}},opacity:0,duration:0.7,ease:"power2.out"}},{tn:.2f});')
        js.append(f'tl.to("#{p}-ic{i}",{{rotation:8,svgOrigin:"{x} {y}",duration:0.5,yoyo:true,repeat:{_reps(max(0.5, d - tn), 0.5) | 1},ease:"sine.inOut"}},{tn + 0.3:.2f});')
    inner.append(f'<circle id="{p}-tok" r="18" cx="{xs[0]}" cy="{ys[0]}" fill="#fff" filter="url(#{p}-glow)" opacity="0"/>')
    js.append(_follow(f"{p}-trail", f"{p}-tok", t0, travel, draw=True, ease="power1.inOut"))
    return _svg(p, "".join(inner)), "", "\n".join(js)


# =========================================================================== generic: icon hero

def icon_hero(p, d, a, scene):
    """A big animated icon for the idea, satellites of related icons orbiting it, and a
    progress ring that fills to the scene's percentage (or fully) — no sentences."""
    words = [scene.key_phrase, scene.narration]
    used: set[str] = set()
    main = pick_icon(scene.key_phrase, used) or pick_icon(scene.narration, used) or "bulb"
    used.add(main)
    sats = []
    for chunk in re.split(r"[,.;—]", scene.narration):
        ic = pick_icon(chunk, used)
        if ic:
            used.add(ic)
            sats.append(ic)
        if len(sats) == 3:
            break
    for f in ("bulb", "gear", "target", "chart"):
        if len(sats) >= 3:
            break
        if f not in used:
            used.add(f)
            sats.append(f)
    cx, cy = 540, 860
    pct = 1.0
    if scene.stat_value and scene.stat_label == "%":
        try:
            pct = min(1.0, float(scene.stat_value.replace(",", "")) / 100.0)
        except ValueError:
            pct = 1.0
    circ = 2 * math.pi * 250
    inner = [f'<circle cx="{cx}" cy="{cy}" r="250" fill="none" stroke="rgba(255,255,255,0.1)" stroke-width="16"/>',
             f'<circle id="{p}-ring" cx="{cx}" cy="{cy}" r="250" fill="none" stroke="{_rgb(a)}" stroke-width="16" stroke-linecap="round" '
             f'stroke-dasharray="{circ:.1f}" stroke-dashoffset="{circ:.1f}" transform="rotate(-90 {cx} {cy})" filter="url(#{p}-glow)"/>']
    for k in range(3):
        inner.append(f'<circle id="{p}-pulse{k}" cx="{cx}" cy="{cy}" r="190" fill="none" stroke="{_rgb(a)}" stroke-width="4" opacity="0"/>')
    inner.append(f'<circle cx="{cx}" cy="{cy}" r="190" fill="{_rgba(a, 0.14)}"/>')
    inner.append(icon(main, f"{p}-hero", cx, cy, 250, a))
    for k, ic in enumerate(sats):
        inner.append(f'<g id="{p}-sat{k}"><circle cx="0" cy="0" r="64" fill="rgba(10,14,24,0.85)" stroke="{_rgba(a, 0.8)}" stroke-width="3"/>'
                     + icon(ic, f"{p}-sic{k}", 0, 0, 78, a) + "</g>")
    if scene.stat_value:
        inner.append(f'<text id="{p}-stat" x="{cx}" y="{cy + 345}" text-anchor="middle" fill="{_rgb(a)}" font-family="Inter" '
                     f'font-weight="900" font-size="84" opacity="0">0</text>')
    js = [
        f'tl.fromTo("#{p}-hero",{{opacity:0,scale:0.4,svgOrigin:"{cx} {cy}"}},{{opacity:1,scale:1,svgOrigin:"{cx} {cy}",duration:0.7,ease:"back.out(2)"}},0.2);',
        f'tl.to("#{p}-hero",{{y:-16,duration:1.1,yoyo:true,ease:"sine.inOut",repeat:{_reps(d - 1, 1.1) | 1}}},0.9);',
        f'tl.to("#{p}-ring",{{attr:{{"stroke-dashoffset":{circ * (1 - pct):.1f}}},duration:{max(1.0, d * 0.55):.2f},ease:"power2.inOut"}},0.4);',
    ]
    for k in range(3):
        js.append(f'tl.fromTo("#{p}-pulse{k}",{{attr:{{r:190}},opacity:0.7}},{{attr:{{r:330}},opacity:0,duration:1.8,ease:"power1.out",repeat:{_reps(d - 0.6 - k * 0.6, 1.8)}}},{0.6 + k * 0.6:.2f});')
    js.append(_t(r"""
(function(){
  var sats=[@ids@], o={a:0}, cx=@cx@, cy=@cy@;
  function place(){ for(var k=0;k<sats.length;k++){ var ang=o.a+k*2.0944; var x=cx+380*Math.cos(ang), y=cy+170*Math.sin(ang);
      var s=0.75+0.3*(Math.sin(ang)+1)/2; var el=document.querySelector(sats[k]);
      el.setAttribute("transform","translate("+x.toFixed(1)+","+y.toFixed(1)+") scale("+s.toFixed(3)+")");
      var appear=Math.min(1, o.a/0.35);
      el.setAttribute("opacity", ((0.55+0.45*(Math.sin(ang)+1)/2)*appear).toFixed(2)); } }
  place();
  tl.fromTo(o,{a:0},{a:@turn@,duration:@d@,ease:"none",onUpdate:place},0);
})();
""", ids=",".join(f'"#{p}-sat{k}"' for k in range(len(sats))), cx=cx, cy=cy, turn=f"{min(2 * math.pi, d * 0.5):.3f}", d=f"{d:.2f}"))
    if scene.stat_value:
        raw = scene.stat_value.replace(",", "")
        suffix = "%" if scene.stat_label == "%" else ""
        dec = len(raw.split(".")[1]) if "." in raw else 0
        commas = r's=s.replace(/\B(?=(\d{3})+(?!\d))/g,",");' if "," in scene.stat_value else ""
        js.append(_t(r"""
(function(){ var el=document.querySelector("#@p@-stat"), o={v:0};
  function fmt(v){ var s=v.toFixed(@dec@); @commas@ return s+"@suf@"; }
  tl.fromTo(el,{opacity:0},{opacity:1,duration:0.3},0.5);
  tl.fromTo(o,{v:0},{v:@raw@,duration:@dur@,ease:"power2.inOut",onUpdate:function(){ el.textContent=fmt(o.v); }},0.4);
})();
""", p=p, dec=dec, commas=commas, suf=suffix, raw=raw, dur=f"{max(1.0, d * 0.55):.2f}"))
    return _svg(p, "".join(inner)), "", "\n".join(js)


def _esc(s: str) -> str:
    return (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;"))
