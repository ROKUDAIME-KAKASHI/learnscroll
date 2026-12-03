"""Custom per-topic animation plugins.

Add bespoke, topic-specific animations here (or in new files under engine/visuals/plugins/)
using `@register_animation("my_scene", triggers=[r"keyword"])` — the director automatically
picks up every registered plugin's triggers without editing core engine files.
"""
from engine.visuals.hf_generic import BLUE, GREEN, YEL, _reps, _rgb, _rgba, _svg, _tag
from engine.visuals.plugins import register_animation


@register_animation("maglev_levitation", triggers=[r"maglev|magnetic levitation|superconduct"])
def maglev_levitation(p, d, a, scene):
    """Custom topic plugin: superconducting train floating over magnetic guideway."""
    inner = [
        f'<rect x="120" y="1020" width="840" height="44" rx="14" fill="{_rgba(BLUE, 0.25)}" stroke="{_rgb(BLUE)}" stroke-width="4"/>',
        f'<g id="{p}-tr">'
        f'<path d="M240 840 Q310 740 780 740 L860 840 L840 905 L240 905 Z" fill="{_rgba(a, 0.3)}" stroke="{_rgb(a)}" stroke-width="5" filter="url(#{p}-glow)"/>'
        f'</g>',
    ]
    js = [f'tl.to("#{p}-tr",{{y:-22,duration:1.1,yoyo:true,ease:"sine.inOut",repeat:{_reps(d, 1.1) | 1}}},0);']
    for k, x in enumerate([320, 465, 610, 755]):
        inner.append(f'<path id="{p}-mg{k}" d="M{x} 995 L{x} 930 M{x-14} 948 L{x} 928 L{x+14} 948" '
                     f'fill="none" stroke="{_rgb(GREEN)}" stroke-width="5" stroke-linecap="round"/>')
        js.append(f'tl.to("#{p}-mg{k}",{{opacity:0.35,duration:0.6,yoyo:true,repeat:{_reps(d, 0.6) | 1}}},{k * 0.12:.2f});')
    inner.append(_tag(f"{p}-lbl", 540, 1150, "ZERO FRICTION", 34, _rgb(GREEN), 800))
    return _svg(p, "".join(inner)), "", "\n".join(js)


@register_animation("quantum_superposition", triggers=[r"superposition|qubit|schr[oö]dinger"])
def quantum_superposition(p, d, a, scene):
    """Custom topic plugin: qubit state oscillating between |0> and |1> on Bloch ring."""
    cx, cy = 540, 820
    inner = [
        f'<circle cx="{cx}" cy="{cy}" r="240" fill="none" stroke="{_rgba(a, 0.45)}" stroke-width="5"/>',
        f'<ellipse cx="{cx}" cy="{cy}" rx="240" ry="76" fill="none" stroke="rgba(255,255,255,0.28)" stroke-width="3" stroke-dasharray="10 10"/>',
        f'<line id="{p}-vec" x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy - 210}" stroke="{_rgb(YEL)}" stroke-width="8" stroke-linecap="round" filter="url(#{p}-glow)"/>',
        f'<circle cx="{cx}" cy="{cy}" r="22" fill="#fff"/>',
        _tag(f"{p}-z", cx, 535, "|0⟩", 40, _rgb(BLUE), 900),
        _tag(f"{p}-o", cx, 1130, "|1⟩", 40, _rgb(a), 900),
    ]
    js = [f'tl.to("#{p}-vec",{{rotation:180,svgOrigin:"{cx} {cy}",duration:1.4,yoyo:true,ease:"sine.inOut",repeat:{_reps(d, 1.4) | 1}}},0);']
    return _svg(p, "".join(inner)), "", "\n".join(js)


@register_animation("guernica_monochrome", triggers=[r"draining all color|monochrome.*canvas|newspaper.*ink"])
def guernica_monochrome(p, d, a, scene):
    """Custom Picasso plugin: monumental 3.5x7.8m canvas draining color into stark newspaper monochrome."""
    inner = [
        f'<rect id="{p}-fr" x="110" y="640" width="860" height="400" rx="14" fill="rgba(255,255,255,0.08)" stroke="#fff" stroke-width="8"/>',
        f'<polygon id="{p}-s1" points="140,1010 380,680 520,1010" fill="rgba(220,225,235,0.22)" stroke="#fff" stroke-width="4"/>',
        f'<polygon id="{p}-s2" points="420,670 690,710 560,1010" fill="rgba(160,170,185,0.25)" stroke="#fff" stroke-width="4"/>',
        f'<polygon id="{p}-s3" points="650,1010 780,680 940,1010" fill="rgba(240,240,245,0.18)" stroke="#fff" stroke-width="4"/>',
        _tag(f"{p}-dim", 540, 1130, "3.5m × 7.8m", 46, "#fff", 900),
    ]
    js = [
        f'tl.fromTo("#{p}-s1",{{x:-90,opacity:0}},{{x:0,opacity:1,duration:0.6,ease:"power3.out"}},0.15);',
        f'tl.fromTo("#{p}-s2",{{y:-70,opacity:0}},{{y:0,opacity:1,duration:0.6,ease:"power3.out"}},0.35);',
        f'tl.fromTo("#{p}-s3",{{x:90,opacity:0}},{{x:0,opacity:1,duration:0.6,ease:"power3.out"}},0.55);',
        f'tl.to("#{p}-fr",{{scale:1.04,svgOrigin:"540 840",duration:1.1,yoyo:true,ease:"sine.inOut",repeat:{_reps(d, 1.1) | 1}}},0.4);',
    ]
    return _svg(p, "".join(inner)), "", "\n".join(js)


@register_animation("cubist_fracture", triggers=[r"cubist|fractured.*face|shattered.*perspective"])
def cubist_fracture(p, d, a, scene):
    """Custom Picasso plugin: fractured geometric cubist planes shifting out of alignment."""
    shards = [
        ("M320 620 L540 580 L510 860 L300 820 Z", "rgba(255,255,255,0.18)", -28, -18),
        ("M540 580 L760 630 L740 880 L510 860 Z", "rgba(180,190,210,0.22)", 26, -12),
        ("M310 820 L520 860 L490 1090 L290 1040 Z", "rgba(120,130,150,0.25)", -20, 22),
        ("M520 860 L750 880 L730 1070 L490 1090 Z", "rgba(230,235,245,0.16)", 24, 20),
    ]
    inner, js = [], []
    for k, (path, fill, dx, dy) in enumerate(shards):
        inner.append(f'<path id="{p}-sh{k}" d="{path}" fill="{fill}" stroke="#fff" stroke-width="5"/>')
        js.append(f'tl.fromTo("#{p}-sh{k}",{{x:0,y:0}},{{x:{dx},y:{dy},duration:0.9,ease:"power2.inOut",yoyo:true,repeat:{_reps(d, 0.9) | 1}}},{0.15 * k:.2f});')
    inner.append(f'<circle cx="430" cy="730" r="24" fill="#fff"/><circle cx="635" cy="755" r="24" fill="none" stroke="#fff" stroke-width="6"/>')
    return _svg(p, "".join(inner)), "", "\n".join(js)


@register_animation("guernica_eye_bulb", triggers=[r"eye[- ]shaped sun|eye.*lightbulb|lightbulb.*sun|guernica.*lamp"])
def guernica_eye_bulb(p, d, a, scene):
    """Custom Picasso plugin: the iconic Guernica eye-sun with jagged electric bulb rays."""
    cx, cy = 540, 760
    rays = "".join(
        f'<polygon points="{cx + (-180 + k * 60)},{cy + 95} {cx + (-150 + k * 60)},{cy + 95} {cx + (-210 + k * 75)},{cy + 340}" '
        f'fill="rgba(255,255,255,0.25)"/>'
        for k in range(6)
    )
    inner = [
        f'<g id="{p}-rays" opacity="0.2">{rays}</g>',
        f'<path d="M260 {cy} Q{cx} {cy - 170} 820 {cy} Q{cx} {cy + 170} 260 {cy} Z" fill="rgba(255,255,255,0.1)" stroke="#fff" stroke-width="6"/>',
        f'<circle id="{p}-blb" cx="{cx}" cy="{cy}" r="54" fill="{_rgb(YEL)}" filter="url(#{p}-glow)"/>',
    ]
    js = [
        f'tl.to("#{p}-rays",{{opacity:0.9,duration:0.5,yoyo:true,ease:"power2.inOut",repeat:{_reps(d, 0.5) | 1}}},0.2);',
        f'tl.fromTo("#{p}-blb",{{scale:0.8,svgOrigin:"{cx} {cy}"}},{{scale:1.15,svgOrigin:"{cx} {cy}",duration:0.6,yoyo:true,repeat:{_reps(d, 0.6) | 1}}},0);',
    ]
    return _svg(p, "".join(inner)), "", "\n".join(js)
