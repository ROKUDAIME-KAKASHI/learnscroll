"""Dynamic Script-to-Animation Composer (Phrase-by-Phrase Beat Sequencer).

Splits a scene's narration/direction into short rhythmic phrases (~1.0-1.5s each)
and synthesizes a dedicated GSAP + SVG micro-animation beat for every phrase:
each beat extracts its own icon, motion verb, and numbers, enters cleanly,
animates for ~1s, and hands off to the next phrase's animation.
"""
import math
import re

from engine.visuals.hf_archetypes import icon, pick_icon
from engine.visuals.hf_generic import BLUE, GREEN, RED, YEL, _P, _counter, _icons, _rgb, _rgba, _svg, _tag
from engine.visuals.plugins import register_animation

_MOTION_VERBS = (
    ("orbit", r"\borbit|\brevolv|\bcircle|\bloop|\bsatellite|\bring|\baround"),
    ("collide", r"\bcollid|\bhit\b|\bbounc|\bpush|\bpull|\battract|\bslam|\bcrash|\bshock"),
    ("spin", r"\bspin|\brotat|\btwist|\bwhirl|\bturn\b|\btorque|\bswirl"),
    ("rise", r"\brise|\bclimb|\blift|\blaunch|\bdrop|\bfall\b|\bsink|\bsoar|\bjump|\bfly"),
    ("split", r"\bsplit|\bbranch|\bdivid|\bfan\b|\bspread|\bscatter|\bfractur|\bbreak"),
    ("merge", r"\bmerg|\bcombin|\bfocus|\bconverg|\bgather|\bjoin|\bfreez"),
    ("pulse", r"\bpuls|\bradiat|\bemit|\bglow|\bsignal|\bbeam|\bflash|\bspark|\bexplode"),
)

_PAL = (BLUE, GREEN, YEL, RED)


def _infer_motion(text: str, idx: int) -> str:
    t = text.lower()
    for name, pat in _MOTION_VERBS:
        if re.search(pat, t):
            return name
    h = sum(ord(c) for c in t) + idx * 7
    return ("pulse", "spin", "orbit", "split", "collide", "merge", "rise")[h % 7]


def _split_phrases(text: str, duration: float) -> list[str]:
    """Split narration/direction into ~1.0-1.5s phrase chunks (2-4 words each)."""
    # split on clause punctuation, but never inside numbers ("4,000", "1.5") or hyphenated words
    raw_chunks = [c.strip() for c in re.split(r"(?:,(?!\d)|\.(?!\d)|[;:—–]|\s-\s)+|\b(?:and|but|so|then|while|into|from|to)\b", text)
                  if c and c.strip()]
    phrases: list[str] = []
    for chunk in raw_chunks:
        words = chunk.split()
        for i in range(0, len(words), 3):
            part = " ".join(words[i:i + 3]).strip()
            if part:
                phrases.append(part)
    target_beats = max(2, min(6, int(round(duration / 1.25))))
    if not phrases:
        return ["beat"] * target_beats
    while len(phrases) > target_beats and len(phrases) > 1:
        # merge shortest adjacent pair
        idx = min(range(len(phrases) - 1), key=lambda i: len(phrases[i]) + len(phrases[i + 1]))
        phrases[idx : idx + 2] = [phrases[idx] + " " + phrases[idx + 1]]
    return phrases


def _short_tag(phrase: str) -> str:
    words = [w for w in re.sub(r"[^A-Za-z0-9°%./+\- ]+", "", phrase).split() if len(w) > 1]
    return " ".join(words[:2]).upper()


def _beat_markup_js(p: str, k: int, phrase: str, t0: float, dur: float, ic1: str, ic2: str, col, num) -> tuple[str, list[str]]:
    """Build one ~1s micro-animation beat for a single phrase."""
    bid = f"{p}-b{k}"
    cx, cy = 540, 810
    motion = _infer_motion(phrase, k)
    bg_style = (k + sum(ord(c) for c in phrase)) % 4
    if bg_style == 0:
        backdrop = f'<rect id="{bid}-halo" x="290" y="560" width="500" height="500" rx="54" fill="{_rgba(col, 0.07)}" stroke="{_rgba(col, 0.32)}" stroke-width="4" stroke-dasharray="22 14"/>'
    elif bg_style == 1:
        backdrop = f'<path id="{bid}-halo" d="M260 640 L260 570 L330 570 M820 640 L820 570 L750 570 M260 980 L260 1050 L330 1050 M820 980 L820 1050 L750 1050" fill="none" stroke="{_rgba(col, 0.55)}" stroke-width="7" stroke-linecap="round"/>'
    elif bg_style == 2:
        backdrop = f'<line id="{bid}-halo" x1="220" y1="{cy}" x2="860" y2="{cy}" stroke="{_rgba(col, 0.25)}" stroke-width="4" stroke-dasharray="14 14"/>'
    else:
        backdrop = f'<circle id="{bid}-halo" cx="{cx}" cy="{cy}" r="250" fill="{_rgba(col, 0.07)}" stroke="{_rgba(col, 0.32)}" stroke-width="4" stroke-dasharray="18 14"/>'

    inner: list[str] = [backdrop]
    js: list[str] = [
        f'tl.fromTo("#{bid}",{{opacity:0,scale:0.65,svgOrigin:"{cx} {cy}"}},{{opacity:1,scale:1.03,svgOrigin:"{cx} {cy}",duration:0.18,ease:"back.out(2.5)"}},{t0:.2f});',
        f'tl.to("#{bid}-halo",{{scale:1.08,svgOrigin:"{cx} {cy}",duration:{max(0.55, dur - 0.2):.2f},ease:"power1.out"}},{t0 + 0.05:.2f});',
    ]
    anim_dur = max(0.55, dur - 0.25)

    if motion == "orbit":
        inner.append(f'<ellipse cx="{cx}" cy="{cy}" rx="280" ry="130" fill="none" stroke="{_rgba(col, 0.4)}" stroke-width="4" stroke-dasharray="10 10"/>')
        inner.append(icon(ic1, f"{bid}-c", cx, cy, 160, col))
        inner.append(f'<g id="{bid}-o">' + icon(ic2, f"{bid}-oi", cx + 280, cy, 100, YEL) + "</g>")
        js.append(f'tl.to("#{bid}-o",{{rotation:220,svgOrigin:"{cx} {cy}",duration:{anim_dur:.2f},ease:"power1.inOut"}},{t0 + 0.1:.2f});')
    elif motion == "collide":
        inner.append(f'<g id="{bid}-l">' + icon(ic1, f"{bid}-li", 260, cy, 155, col) + "</g>")
        inner.append(f'<g id="{bid}-r">' + icon(ic2, f"{bid}-ri", 820, cy, 155, RED) + "</g>")
        inner.append(f'<circle id="{bid}-sk" cx="{cx}" cy="{cy}" r="85" fill="none" stroke="{_rgb(YEL)}" stroke-width="8" opacity="0"/>')
        js.append(f'tl.to("#{bid}-l",{{x:150,duration:{anim_dur * 0.55:.2f},ease:"power3.in"}},{t0 + 0.1:.2f});')
        js.append(f'tl.to("#{bid}-r",{{x:-150,duration:{anim_dur * 0.55:.2f},ease:"power3.in"}},{t0 + 0.1:.2f});')
        js.append(f'tl.fromTo("#{bid}-sk",{{opacity:0.95,scale:0.2,svgOrigin:"{cx} {cy}"}},{{opacity:0,scale:1.7,svgOrigin:"{cx} {cy}",duration:{anim_dur * 0.5:.2f},ease:"power2.out"}},{t0 + 0.1 + anim_dur * 0.5:.2f});')
    elif motion == "spin":
        inner.append(f'<circle id="{bid}-rg" cx="{cx}" cy="{cy}" r="235" fill="none" stroke="{_rgba(col, 0.55)}" stroke-width="8" stroke-dasharray="28 18"/>')
        inner.append(f'<g id="{bid}-c">' + icon(ic1, f"{bid}-ci", cx, cy, 175, col) + "</g>")
        js.append(f'tl.to("#{bid}-rg",{{rotation:240,svgOrigin:"{cx} {cy}",duration:{anim_dur:.2f},ease:"power2.out"}},{t0 + 0.1:.2f});')
        js.append(f'tl.to("#{bid}-c",{{rotation:-180,svgOrigin:"{cx} {cy}",duration:{anim_dur:.2f},ease:"power2.out"}},{t0 + 0.1:.2f});')
    elif motion == "rise":
        inner.append(f'<line x1="{cx}" y1="530" x2="{cx}" y2="1080" stroke="rgba(255,255,255,0.22)" stroke-width="6" stroke-dasharray="10 10"/>')
        inner.append(f'<g id="{bid}-up">' + icon(ic1, f"{bid}-ui", cx, 980, 170, col) + "</g>")
        js.append(f'tl.to("#{bid}-up",{{y:-310,duration:{anim_dur:.2f},ease:"power3.out"}},{t0 + 0.1:.2f});')
    elif motion == "split":
        inner.append(icon(ic1, f"{bid}-s", 270, cy, 150, col))
        for j, ty in enumerate((650, 970)):
            inner.append(f'<path id="{bid}-p{j}" d="M355 {cy} C510 {cy}, 580 {ty}, 740 {ty}" fill="none" stroke="{_rgb(col)}" stroke-width="6" stroke-dasharray="550" stroke-dashoffset="550"/>')
            inner.append(icon(ic2, f"{bid}-t{j}", 810, ty, 115, YEL if j == 0 else GREEN))
            js.append(f'tl.to("#{bid}-p{j}",{{attr:{{"stroke-dashoffset":0}},duration:{anim_dur * 0.75:.2f},ease:"power2.out"}},{t0 + 0.1:.2f});')
    elif motion == "merge":
        inner.append(f'<circle id="{bid}-cr" cx="{cx}" cy="{cy}" r="110" fill="{_rgba(GREEN, 0.22)}" stroke="{_rgb(GREEN)}" stroke-width="6"/>')
        for j, sx in enumerate((250, 830)):
            inner.append(f'<g id="{bid}-m{j}">' + icon(ic1 if j == 0 else ic2, f"{bid}-mi{j}", sx, cy, 130, col) + "</g>")
            js.append(f'tl.to("#{bid}-m{j}",{{x:{cx - sx},scale:0.4,opacity:0,svgOrigin:"{sx} {cy}",duration:{anim_dur * 0.75:.2f},ease:"power3.in"}},{t0 + 0.1:.2f});')
    else:  # pulse / flash
        inner.append(f'<circle id="{bid}-wv" cx="{cx}" cy="{cy}" r="110" fill="none" stroke="{_rgb(col)}" stroke-width="7" opacity="0.9"/>')
        inner.append(f'<g id="{bid}-c">' + icon(ic1, f"{bid}-ci", cx, cy, 185, col) + "</g>")
        js.append(f'tl.fromTo("#{bid}-wv",{{scale:0.5,opacity:0.95,svgOrigin:"{cx} {cy}"}},{{scale:2.5,opacity:0,svgOrigin:"{cx} {cy}",duration:{anim_dur:.2f},ease:"power2.out"}},{t0 + 0.1:.2f});')

    if num is not None:
        val, unit = num
        inner.append(_tag(f"{bid}-n", cx, 1140, "0", 58, "#fff", 900))
        dec = 1 if val != int(val) and abs(val) < 100 else 0
        js.append(_counter(f"{bid}-n", val, t0 + 0.12, anim_dur * 0.75, suffix=(" " + unit[:8]).rstrip(), decimals=dec))
    # no phrase labels: the word-timed subtitles already carry the words, the beat carries the motion

    js.append(f'tl.to("#{bid}",{{opacity:0,scale:0.88,svgOrigin:"{cx} {cy}",duration:0.18,ease:"power2.in"}},{t0 + dur - 0.18:.2f});')
    return f'<g id="{bid}" opacity="0">{"".join(inner)}</g>', js


@register_animation("dynamic_scene", triggers=[r"phrase[- ]by[- ]phrase|beat[- ]by[- ]beat|word[- ]by[- ]word|rapid beats"])
def compose_dynamic_scene(p, d, a, scene):
    """Compose a rapid sequence of ~1-1.5s micro-animations, one per spoken phrase."""
    P = _P(scene)
    source = getattr(scene, "narration", "") or P.get("direction") or ""
    phrases = _split_phrases(source, d)
    n = len(phrases)
    beat_dur = max(0.85, d / n)
    fallback_ics = _icons(scene, max(4, n + 1))
    nums = list(P.get("numbers") or [])

    groups, js = [], []
    used: set[str] = set()
    for k, phrase in enumerate(phrases):
        t0 = k * beat_dur
        dur = min(beat_dur, d - t0)
        if dur < 0.45:
            break
        ic1 = pick_icon(phrase.lower(), used) or fallback_ics[k % len(fallback_ics)]
        used.add(ic1)
        ic2 = pick_icon(phrase.lower(), used) or fallback_ics[(k + 1) % len(fallback_ics)]
        used.add(ic2)
        col = _PAL[k % len(_PAL)]
        num = nums[0] if (k == n - 1 and nums) else None
        g_markup, g_js = _beat_markup_js(p, k, phrase, t0, dur, ic1, ic2, col, num)
        groups.append(g_markup)
        js.extend(g_js)

    return _svg(p, "".join(groups)), "", "\n".join(js)
