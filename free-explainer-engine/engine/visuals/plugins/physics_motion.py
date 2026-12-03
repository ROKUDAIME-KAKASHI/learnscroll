"""Physics-of-motion plugins: free fall and weightlessness.

free_fall_box  - an elevator cabin falling down its shaft. The camera rides with the cabin, so the
                 shaft streams upward with constant acceleration (displacement ~ t^2, i.e. real g),
                 while the person and a ball inside drift off the floor: everything falls together.
zero_g_float   - inside an orbiting cabin: a water droplet wobbles and drifts, a pen tumbles slowly,
                 Earth turns past the window. Pure motion, no text.
"""
from engine.visuals.hf_archetypes import icon
from engine.visuals.hf_generic import BLUE, YEL, _reps, _rgb, _rgba, _svg, _tag
from engine.visuals.plugins import register_animation


@register_animation("free_fall_box", triggers=[r"elevator|freely falling|free[- ]?fall(?:ing)? (?:box|cabin|room|lift)"])
def free_fall_box(p, d, a, scene):
    cx, top, bot = 540, 420, 1380
    fall_start = 1.0
    fall = max(2.0, d - fall_start - 0.2)
    # shaft markers: a long strip that scrolls up; constant g -> power2.in over the fall
    strip = "".join(
        f'<line x1="250" y1="{y}" x2="330" y2="{y}" stroke="rgba(255,255,255,0.35)" stroke-width="6"/>'
        f'<line x1="750" y1="{y}" x2="830" y2="{y}" stroke="rgba(255,255,255,0.35)" stroke-width="6"/>'
        for y in range(300, 300 + 220 * 40, 220)
    )
    inner = [
        '<line x1="290" y1="250" x2="290" y2="1600" stroke="rgba(255,255,255,0.18)" stroke-width="8"/>',
        '<line x1="790" y1="250" x2="790" y2="1600" stroke="rgba(255,255,255,0.18)" stroke-width="8"/>',
        f'<g id="{p}-strip">{strip}</g>',
        f'<line id="{p}-cable" x1="{cx}" y1="0" x2="{cx}" y2="{top}" stroke="rgba(255,255,255,0.7)" stroke-width="6"/>',
        f'<circle id="{p}-snap" cx="{cx}" cy="{top - 60}" r="26" fill="{_rgb(YEL)}" opacity="0" filter="url(#{p}-glow)"/>',
        f'<rect x="340" y="{top}" width="400" height="{bot - top}" rx="22" fill="{_rgba(a, 0.12)}" '
        f'stroke="{_rgb(a)}" stroke-width="7" filter="url(#{p}-glow)"/>',
        f'<line x1="340" y1="{bot - 4}" x2="740" y2="{bot - 4}" stroke="{_rgb(a)}" stroke-width="12"/>',
        f'<g id="{p}-man">' + icon("person", f"{p}-mi", 470, bot - 150, 230, (255, 255, 255)) + "</g>",
        f'<circle id="{p}-ball" cx="640" cy="{bot - 46}" r="40" fill="{_rgb(BLUE)}" stroke="#fff" stroke-width="4"/>',
        # equal gravity arrows: cabin and passenger fall at the same rate
        f'<g id="{p}-g" opacity="0">'
        f'<path d="M860 760 L860 1060 M830 1020 L860 1066 L890 1020" fill="none" stroke="{_rgb(YEL)}" stroke-width="10" stroke-linecap="round"/>'
        f'<path d="M220 760 L220 1060 M190 1020 L220 1066 L250 1020" fill="none" stroke="{_rgb(YEL)}" stroke-width="10" stroke-linecap="round"/>'
        "</g>",
        _tag(f"{p}-eq", 540, 1520, "same fall", 40, _rgb(YEL), 800),
    ]
    js = [
        f'tl.fromTo("#{p}-snap",{{opacity:0,scale:0.3,svgOrigin:"{cx} {top - 60}"}},{{opacity:1,scale:1.6,svgOrigin:"{cx} {top - 60}",duration:0.25}},{fall_start - 0.25:.2f});',
        f'tl.to("#{p}-snap",{{opacity:0,duration:0.3}},{fall_start:.2f});',
        f'tl.to("#{p}-cable",{{y:-700,duration:0.6,ease:"power2.in"}},{fall_start:.2f});',
        f'tl.to("#{p}-strip",{{y:-6400,duration:{fall:.2f},ease:"power2.in"}},{fall_start:.2f});',
        f'tl.to("#{p}-g",{{opacity:1,duration:0.4}},{fall_start + 0.4:.2f});',
        f'tl.fromTo("#{p}-eq",{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.4}},{fall_start + 0.9:.2f});',
        # weightless: passenger and ball leave the floor and drift
        f'tl.to("#{p}-man",{{y:-120,rotation:-14,svgOrigin:"470 {bot - 150}",duration:{fall:.2f},ease:"sine.out"}},{fall_start + 0.1:.2f});',
        f'tl.to("#{p}-ball",{{y:-330,x:-30,duration:{fall:.2f},ease:"sine.out"}},{fall_start + 0.1:.2f});',
    ]
    return _svg(p, "".join(inner)), "", "\n".join(js)


@register_animation("zero_g_float", triggers=[
    r"float\w* (?:\w+ ){0,2}(?:droplet|water|pen\b|ball|object)|weightless|zero[- ]g\b"])
def zero_g_float(p, d, a, scene):
    reps = _reps(d, 1.6) | 1
    inner = [
        # cabin window with Earth turning past
        '<circle cx="540" cy="1260" r="250" fill="#030712" stroke="rgba(255,255,255,0.4)" stroke-width="14"/>',
        f'<clipPath id="{p}-win"><circle cx="540" cy="1260" r="243"/></clipPath>',
        f'<g clip-path="url(#{p}-win)"><g id="{p}-earth">'
        f'<circle cx="540" cy="1900" r="560" fill="{_rgb(BLUE)}"/>'
        '<path d="M120 1430 Q300 1380 420 1420 Q560 1470 700 1400 Q840 1350 960 1420" fill="none" '
        'stroke="rgba(74,180,100,0.65)" stroke-width="44" stroke-linecap="round"/></g></g>',
        # water droplet with highlight
        f'<g id="{p}-drop"><circle cx="540" cy="690" r="92" fill="{_rgba(BLUE, 0.85)}" stroke="#bfe3ff" stroke-width="5" '
        f'filter="url(#{p}-glow)"/><ellipse cx="510" cy="655" rx="26" ry="16" fill="rgba(255,255,255,0.75)"/></g>',
        f'<g id="{p}-q">' + _tag(f"{p}-qm", 540, 520, "?", 120, _rgb(YEL), 900) + "</g>",
        # tumbling pen
        f'<g id="{p}-pen"><rect x="700" y="880" width="190" height="26" rx="13" fill="{_rgb(a)}"/>'
        '<path d="M890 880 L930 893 L890 906 Z" fill="#fff"/></g>',
    ]
    js = [
        f'tl.fromTo("#{p}-drop",{{opacity:0,scale:0.4,svgOrigin:"540 690"}},{{opacity:1,scale:1,svgOrigin:"540 690",duration:0.6,ease:"back.out(2)"}},0.1);',
        f'tl.to("#{p}-drop",{{scaleX:1.12,scaleY:0.9,svgOrigin:"540 690",duration:0.8,yoyo:true,ease:"sine.inOut",repeat:{_reps(d, 0.8) | 1}}},0.7);',
        f'tl.to("#{p}-drop",{{x:-60,y:-40,duration:1.6,yoyo:true,ease:"sine.inOut",repeat:{reps}}},0.7);',
        f'tl.fromTo("#{p}-q",{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.4}},0.6);',
        f'tl.to("#{p}-q",{{y:-24,duration:0.9,yoyo:true,ease:"sine.inOut",repeat:{_reps(d, 0.9) | 1}}},1.0);',
        f'tl.fromTo("#{p}-pen",{{opacity:0}},{{opacity:1,duration:0.4}},0.3);',
        f'tl.to("#{p}-pen",{{rotation:300,svgOrigin:"795 893",x:-90,y:60,duration:{max(1.0, d - 0.3):.2f},ease:"none"}},0.3);',
        f'tl.to("#{p}-earth",{{rotation:-14,svgOrigin:"540 1900",duration:{d:.2f},ease:"none"}},0);',
    ]
    return _svg(p, "".join(inner)), "", "\n".join(js)
