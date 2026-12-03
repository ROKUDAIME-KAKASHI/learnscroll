"""Free general science, math & technology animation plugins (GSAP + SVG)."""
import math

from engine.visuals.hf_generic import BLUE, GREEN, RED, YEL, _reps, _rgb, _rgba, _svg, _tag
from engine.visuals.plugins import register_animation


@register_animation("pendulum_oscillate")
def pendulum_oscillate(p, d, a, scene):
    """Harmonic pendulum swinging smoothly with pivot and arc."""
    inner = [
        f'<circle cx="540" cy="520" r="14" fill="#fff"/>',
        f'<g id="{p}-pend"><line x1="540" y1="520" x2="540" y2="1040" stroke="rgba(255,255,255,0.65)" stroke-width="8"/>'
        f'<circle cx="540" cy="1040" r="56" fill="{_rgb(a)}" filter="url(#{p}-glow)"/></g>',
    ]
    js = [
        f'tl.fromTo("#{p}-pend",{{rotation:-32,svgOrigin:"540 520"}},{{rotation:32,svgOrigin:"540 520",duration:1.1,ease:"sine.inOut",yoyo:true,repeat:{_reps(d, 1.1) | 1}}},0);',
    ]
    return _svg(p, "".join(inner)), "", "\n".join(js)


@register_animation("prism_spectrum")
def prism_spectrum(p, d, a, scene):
    """White beam refracting through a glass prism into a 6-color rainbow spectrum."""
    cols = [(255, 80, 80), (255, 160, 60), (255, 230, 80), (80, 220, 120), (80, 170, 255), (170, 100, 255)]
    inner = [
        f'<line id="{p}-in" x1="100" y1="920" x2="465" y2="790" stroke="#fff" stroke-width="10" stroke-dasharray="500" stroke-dashoffset="500"/>',
        f'<polygon points="540,620 380,980 700,980" fill="rgba(255,255,255,0.12)" stroke="#fff" stroke-width="6"/>',
    ]
    js = [f'tl.fromTo("#{p}-in",{{attr:{{"stroke-dashoffset":500}}}},{{attr:{{"stroke-dashoffset":0}},duration:0.6,ease:"power2.out"}},0.2);']
    for k, c in enumerate(cols):
        y2 = 660 + k * 58
        inner.append(f'<line id="{p}-r{k}" x1="615" y1="790" x2="980" y2="{y2}" stroke="{_rgb(c)}" stroke-width="10" stroke-dasharray="500" stroke-dashoffset="500" filter="url(#{p}-glow)"/>')
        js.append(f'tl.fromTo("#{p}-r{k}",{{attr:{{"stroke-dashoffset":500}}}},{{attr:{{"stroke-dashoffset":0}},duration:0.65,ease:"power2.out"}},{0.65 + k * 0.08:.2f});')
    return _svg(p, "".join(inner)), "", "\n".join(js)


@register_animation("battery_charge")
def battery_charge(p, d, a, scene):
    """Lithium-ion battery cell filling up with glowing energy bars."""
    inner = [
        f'<rect x="340" y="540" width="400" height="620" rx="36" fill="rgba(255,255,255,0.06)" stroke="#fff" stroke-width="8"/>',
        f'<rect x="460" y="495" width="160" height="45" rx="12" fill="#fff"/>',
    ]
    js = []
    for k in range(4):
        y = 990 - k * 135
        inner.append(f'<rect id="{p}-b{k}" x="376" y="{y}" width="328" height="105" rx="16" fill="{_rgb(GREEN)}" opacity="0" filter="url(#{p}-glow)"/>')
        js.append(f'tl.to("#{p}-b{k}",{{opacity:1,duration:0.45,ease:"back.out(2)"}},{0.35 + k * 0.45:.2f});')
    return _svg(p, "".join(inner)), "", "\n".join(js)


@register_animation("data_packet_route")
def data_packet_route(p, d, a, scene):
    """Multi-hop network nodes with animated data packets routing across links."""
    pts = [(220, 840), (440, 650), (660, 990), (880, 840)]
    inner = [f'<polyline points="220,840 440,650 660,990 880,840" fill="none" stroke="{_rgba(a, 0.5)}" stroke-width="6"/>']
    for k, (x, y) in enumerate(pts):
        inner.append(f'<circle cx="{x}" cy="{y}" r="36" fill="#0b1020" stroke="{_rgb(a)}" stroke-width="6" filter="url(#{p}-glow)"/>')
    inner.append(f'<circle id="{p}-pk" cx="220" cy="840" r="18" fill="#fff" filter="url(#{p}-glow)"/>')
    js = [
        f'tl.to("#{p}-pk",{{x:220,y:-190,duration:0.7,ease:"power1.inOut"}},0.3);',
        f'tl.to("#{p}-pk",{{x:440,y:150,duration:0.7,ease:"power1.inOut"}},1.0);',
        f'tl.to("#{p}-pk",{{x:660,y:0,duration:0.7,ease:"power1.inOut"}},1.7);',
    ]
    return _svg(p, "".join(inner)), "", "\n".join(js)


@register_animation("dna_helix")
def dna_helix(p, d, a, scene):
    """Double-helix strands with base-pair rungs lighting up sequentially."""
    inner, js = [], []
    for k in range(10):
        y = 540 + k * 68
        dx = int(130 * math.sin(k * 0.7))
        inner.append(f'<line id="{p}-rg{k}" x1="{540 - dx}" y1="{y}" x2="{540 + dx}" y2="{y}" stroke="{_rgb(BLUE if k % 2 == 0 else a)}" stroke-width="8" stroke-linecap="round" opacity="0.2"/>')
        inner.append(f'<circle cx="{540 - dx}" cy="{y}" r="14" fill="#fff"/>')
        inner.append(f'<circle cx="{540 + dx}" cy="{y}" r="14" fill="{_rgb(a)}"/>')
        js.append(f'tl.to("#{p}-rg{k}",{{opacity:1,duration:0.35}},{0.2 + k * 0.14:.2f});')
    return _svg(p, "".join(inner)), "", "\n".join(js)


@register_animation("doppler_effect")
def doppler_effect(p, d, a, scene):
    """Moving wave source compressing wavefronts ahead (blue) and stretching behind (red)."""
    inner, js = [], []
    for k in range(6):
        cx = 420 + k * 34
        r = 260 - k * 36
        col = BLUE if k > 2 else RED
        inner.append(f'<circle id="{p}-dp{k}" cx="{cx}" cy="840" r="{r}" fill="none" stroke="{_rgb(col)}" stroke-width="5" opacity="0"/>')
        js.append(f'tl.to("#{p}-dp{k}",{{opacity:0.85,duration:0.45}},{0.2 + k * 0.2:.2f});')
    inner.append(f'<circle cx="620" cy="840" r="22" fill="#fff" filter="url(#{p}-glow)"/>')
    return _svg(p, "".join(inner)), "", "\n".join(js)


@register_animation("heat_engine")
def heat_engine(p, d, a, scene):
    """Hot reservoir -> work output -> cold sink thermodynamic cycle."""
    inner = [
        f'<rect x="280" y="540" width="520" height="120" rx="22" fill="{_rgba(RED, 0.3)}" stroke="{_rgb(RED)}" stroke-width="5"/>',
        f'<circle id="{p}-fw" cx="540" cy="840" r="95" fill="{_rgba(a, 0.22)}" stroke="{_rgb(a)}" stroke-width="8"/>',
        f'<rect x="280" y="1020" width="520" height="120" rx="22" fill="{_rgba(BLUE, 0.3)}" stroke="{_rgb(BLUE)}" stroke-width="5"/>',
        _tag(f"{p}-ht", 540, 612, "HOT SOURCE", 34, "#fff", 800),
        _tag(f"{p}-cd", 540, 1092, "COLD SINK", 34, "#fff", 800),
    ]
    js = [f'tl.to("#{p}-fw",{{rotation:720,svgOrigin:"540 840",duration:{d:.2f},ease:"none"}},0);']
    return _svg(p, "".join(inner)), "", "\n".join(js)


@register_animation("radar_sweep")
def radar_sweep(p, d, a, scene):
    """Rotating 360-degree radar/lidar sweep with pinging target blips."""
    cx, cy = 540, 840
    inner = [
        f'<circle cx="{cx}" cy="{cy}" r="310" fill="rgba(0,255,140,0.05)" stroke="{_rgb(GREEN)}" stroke-width="4"/>',
        f'<circle cx="{cx}" cy="{cy}" r="190" fill="none" stroke="{_rgba(GREEN, 0.35)}" stroke-width="2"/>',
        f'<polygon id="{p}-sw" points="{cx},{cy} {cx},{cy - 310} {cx + 170},{cy - 255}" fill="{_rgba(GREEN, 0.32)}" filter="url(#{p}-glow)"/>',
        f'<circle id="{p}-tg" cx="{cx + 140}" cy="{cy - 140}" r="16" fill="#fff" opacity="0" filter="url(#{p}-glow)"/>',
    ]
    js = [
        f'tl.fromTo("#{p}-sw",{{rotation:0,svgOrigin:"{cx} {cy}"}},{{rotation:720,svgOrigin:"{cx} {cy}",duration:{d:.2f},ease:"none"}},0);',
        f'tl.fromTo("#{p}-tg",{{opacity:1,scale:1.4,svgOrigin:"{cx + 140} {cy - 140}"}},{{opacity:0.15,scale:0.8,svgOrigin:"{cx + 140} {cy - 140}",duration:1.2,repeat:{_reps(d, 1.2) | 1}}},0.3);',
    ]
    return _svg(p, "".join(inner)), "", "\n".join(js)
