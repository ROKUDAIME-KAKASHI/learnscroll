"""Free space & astrophysics animation plugins (GSAP + SVG)."""
import math
import random

from engine.visuals.hf_generic import BLUE, GREEN, RED, YEL, _P, _counter, _reps, _rgb, _rgba, _svg, _tag
from engine.visuals.plugins import register_animation


def _starfield(p: str, count: int = 28) -> str:
    rnd = random.Random(p + "-stars")
    return "".join(
        f'<circle cx="{rnd.randint(40, 1040)}" cy="{rnd.randint(240, 1480)}" '
        f'r="{rnd.uniform(1.5, 3.5):.1f}" fill="#fff" opacity="{rnd.uniform(0.25, 0.8):.2f}"/>'
        for _ in range(count)
    )


@register_animation("gravity_slingshot")
def gravity_slingshot(p, d, a, scene):
    """Moving planet pulls a spacecraft around its wake and flings it out at high speed."""
    inner = [
        _starfield(p),
        f'<path d="M180 1120 Q540 820 900 580" fill="none" stroke="rgba(255,255,255,0.22)" stroke-width="4" stroke-dasharray="10 12"/>',
        f'<g id="{p}-pl"><circle cx="540" cy="830" r="105" fill="{_rgba(YEL, 0.25)}" stroke="{_rgb(YEL)}" stroke-width="5" filter="url(#{p}-glow)"/>'
        f'<ellipse cx="540" cy="830" rx="175" ry="42" fill="none" stroke="{_rgba(YEL, 0.65)}" stroke-width="6" transform="rotate(-18 540 830)"/></g>',
        f'<path id="{p}-trail" d="M150 1140 C390 1090, 620 980, 675 820 C710 700, 560 580, 220 430" '
        f'fill="none" stroke="{_rgb(BLUE)}" stroke-width="6" stroke-dasharray="1400" stroke-dashoffset="1400" filter="url(#{p}-glow)"/>',
        f'<polygon id="{p}-ship" points="0,-22 18,16 0,8 -18,16" fill="#fff" filter="url(#{p}-glow)"/>',
        _tag(f"{p}-spd", 540, 1280, "12 km/s", 52, _rgb(BLUE), 900),
    ]
    js = [
        f'tl.fromTo("#{p}-pl",{{x:-90,y:65}},{{x:95,y:-75,duration:{d:.2f},ease:"none"}},0);',
        f'tl.fromTo("#{p}-trail",{{attr:{{"stroke-dashoffset":1400}}}},{{attr:{{"stroke-dashoffset":0}},duration:{d * 0.85:.2f},ease:"power1.in"}},0.2);',
        f'tl.fromTo("#{p}-ship",{{x:150,y:1140,rotation:55}},{{x:220,y:430,rotation:-55,duration:{d * 0.85:.2f},ease:"power1.in"}},0.2);',
        _counter(f"{p}-spd", 38, 0.4, d * 0.75, suffix=" km/s", decimals=0),
    ]
    return _svg(p, "".join(inner)), "", "\n".join(js)


@register_animation("rocket_gravity_turn")
def rocket_gravity_turn(p, d, a, scene):
    """Rocket launches vertically off Earth's horizon and curves into horizontal orbit."""
    inner = [
        _starfield(p),
        f'<path d="M-60 1320 Q540 1110 1140 1320 L1140 1540 L-60 1540 Z" fill="{_rgba(BLUE, 0.28)}" stroke="{_rgb(BLUE)}" stroke-width="5"/>',
        f'<path id="{p}-arc" d="M210 1200 Q220 680 890 590" fill="none" stroke="{_rgb(a)}" stroke-width="5" stroke-dasharray="1200" stroke-dashoffset="1200"/>',
        f'<g id="{p}-rk"><polygon points="0,-36 16,18 -16,18" fill="#fff" filter="url(#{p}-glow)"/>'
        f'<polygon points="-9,18 9,18 0,48" fill="{_rgb(RED)}"/></g>',
        _tag(f"{p}-vel", 540, 480, "0 km/h", 54, "#fff", 900),
    ]
    js = [
        f'tl.fromTo("#{p}-arc",{{attr:{{"stroke-dashoffset":1200}}}},{{attr:{{"stroke-dashoffset":0}},duration:{d * 0.85:.2f},ease:"power2.out"}},0.2);',
        f'tl.fromTo("#{p}-rk",{{x:210,y:1200,rotation:0}},{{x:890,y:590,rotation:88,duration:{d * 0.85:.2f},ease:"power2.out"}},0.2);',
        _counter(f"{p}-vel", 28000, 0.3, d * 0.8, suffix=" km/h", decimals=0),
    ]
    return _svg(p, "".join(inner)), "", "\n".join(js)


@register_animation("pulsar_spin")
def pulsar_spin(p, d, a, scene):
    """Rapidly spinning neutron star sweeping twin lighthouse beams across space."""
    cx, cy = 540, 820
    inner = [
        _starfield(p),
        f'<g id="{p}-beam">'
        f'<polygon points="{cx},{cy} 120,420 260,360" fill="{_rgba(BLUE, 0.42)}" filter="url(#{p}-glow)"/>'
        f'<polygon points="{cx},{cy} 960,1220 820,1280" fill="{_rgba(BLUE, 0.42)}" filter="url(#{p}-glow)"/>'
        f'</g>',
        f'<circle cx="{cx}" cy="{cy}" r="54" fill="#fff" filter="url(#{p}-glow)"/>',
        f'<circle cx="{cx}" cy="{cy}" r="96" fill="none" stroke="{_rgb(a)}" stroke-width="4" stroke-dasharray="10 10"/>',
        _tag(f"{p}-hz", 540, 1260, "700 / sec", 54, _rgb(BLUE), 900),
    ]
    js = [
        f'tl.fromTo("#{p}-beam",{{rotation:0,svgOrigin:"{cx} {cy}"}},{{rotation:1800,svgOrigin:"{cx} {cy}",duration:{d:.2f},ease:"none"}},0);',
    ]
    return _svg(p, "".join(inner)), "", "\n".join(js)


@register_animation("lagrange_points")
def lagrange_points(p, d, a, scene):
    """Sun, Earth, and the 5 gravitational Lagrange balance points L1-L5."""
    inner = [
        _starfield(p),
        f'<circle cx="540" cy="840" r="88" fill="{_rgb(YEL)}" filter="url(#{p}-glow)"/>',
        f'<circle cx="540" cy="840" r="290" fill="none" stroke="rgba(255,255,255,0.22)" stroke-width="3" stroke-dasharray="8 10"/>',
        f'<circle cx="830" cy="840" r="32" fill="{_rgb(BLUE)}" filter="url(#{p}-glow)"/>',
    ]
    pts = [("L1", 720, 840), ("L2", 940, 840), ("L3", 250, 840), ("L4", 685, 588), ("L5", 685, 1092)]
    js = []
    for k, (lbl, x, y) in enumerate(pts):
        col = GREEN if lbl == "L2" else a
        inner.append(f'<g id="{p}-{lbl}" opacity="0"><circle cx="{x}" cy="{y}" r="18" fill="{_rgb(col)}" filter="url(#{p}-glow)"/>'
                     f'<text x="{x}" y="{y - 28}" text-anchor="middle" fill="#fff" font-family="Inter" font-weight="800" font-size="28">{lbl}</text></g>')
        js.append(f'tl.fromTo("#{p}-{lbl}",{{opacity:0,scale:0.3,svgOrigin:"{x} {y}"}},{{opacity:1,scale:1,svgOrigin:"{x} {y}",duration:0.45,ease:"back.out(2)"}},{0.25 + k * 0.22:.2f});')
    return _svg(p, "".join(inner)), "", "\n".join(js)


@register_animation("ion_thruster")
def ion_thruster(p, d, a, scene):
    """Solar-powered electric grid firing a glowing blue xenon ion beam."""
    inner = [
        _starfield(p),
        f'<rect x="190" y="770" width="280" height="140" rx="22" fill="rgba(255,255,255,0.1)" stroke="#fff" stroke-width="5"/>',
        f'<rect x="270" y="610" width="120" height="160" rx="10" fill="{_rgba(BLUE, 0.25)}" stroke="{_rgb(BLUE)}" stroke-width="4"/>',
        f'<rect x="270" y="910" width="120" height="160" rx="10" fill="{_rgba(BLUE, 0.25)}" stroke="{_rgb(BLUE)}" stroke-width="4"/>',
        f'<polygon id="{p}-beam" points="470,800 980,710 980,970 470,880" fill="{_rgba(BLUE, 0.45)}" filter="url(#{p}-glow)"/>',
        _tag(f"{p}-lbl", 540, 1180, "NONSTOP ACCELERATION", 32, _rgb(BLUE), 800),
    ]
    js = [
        f'tl.fromTo("#{p}-beam",{{opacity:0.45,scaleX:0.75,transformOrigin:"470px 840px"}},{{opacity:0.95,scaleX:1.05,transformOrigin:"470px 840px",duration:0.7,yoyo:true,repeat:{_reps(d, 0.7) | 1}}},0);',
    ]
    return _svg(p, "".join(inner)), "", "\n".join(js)


@register_animation("black_hole_lens")
def black_hole_lens(p, d, a, scene):
    """Warped photon ring and swirling accretion disk with infalling matter particles."""
    cx, cy = 540, 840
    inner = [
        _starfield(p),
        f'<ellipse id="{p}-d1" cx="{cx}" cy="{cy}" rx="345" ry="98" fill="none" stroke="{_rgb(RED)}" stroke-width="18" filter="url(#{p}-glow)" transform="rotate(-14 {cx} {cy})"/>',
        f'<circle id="{p}-pr" cx="{cx}" cy="{cy}" r="145" fill="none" stroke="{_rgb(YEL)}" stroke-width="14" filter="url(#{p}-glow)"/>',
        f'<circle cx="{cx}" cy="{cy}" r="126" fill="#03050a"/>',
    ]
    js = [
        f'tl.to("#{p}-d1",{{rotation:706,svgOrigin:"{cx} {cy}",duration:{d:.2f},ease:"none"}},0);',
        f'tl.to("#{p}-pr",{{scale:1.08,svgOrigin:"{cx} {cy}",duration:0.75,yoyo:true,ease:"sine.inOut",repeat:{_reps(d, 0.75) | 1}}},0);',
    ]
    for k in range(4):
        ang = k * math.pi / 2
        sx, sy = cx + 310 * math.cos(ang), cy + 160 * math.sin(ang)
        inner.append(f'<circle id="{p}-mp{k}" cx="{sx:.0f}" cy="{sy:.0f}" r="11" fill="{_rgb(YEL)}" filter="url(#{p}-glow)"/>')
        js.append(f'tl.to("#{p}-mp{k}",{{x:{cx - sx:.0f},y:{cy - sy:.0f},scale:0.2,opacity:0,duration:1.1,ease:"power2.in",repeat:{_reps(d, 1.1) | 1}}},{k * 0.25:.2f});')
    return _svg(p, "".join(inner)), "", "\n".join(js)


@register_animation("redshift_stretch")
def redshift_stretch(p, d, a, scene):
    """Short blue wave visibly stretching into a long infrared wave across expanding space."""
    blue_pts = " ".join(f"{120 + i * 16},{840 + 90 * math.sin(i * 0.65):.1f}" for i in range(54))
    red_pts = " ".join(f"{120 + i * 16},{840 + 90 * math.sin(i * 0.22):.1f}" for i in range(54))
    inner = [
        f'<polyline id="{p}-wv" points="{blue_pts}" fill="none" stroke="{_rgb(BLUE)}" stroke-width="8" stroke-linecap="round" filter="url(#{p}-glow)"/>',
        _tag(f"{p}-lbl", 540, 1080, "WAVELENGTH STRETCHING", 32, _rgb(RED), 800),
    ]
    js = [
        f'tl.to("#{p}-wv",{{attr:{{points:"{red_pts}"}},stroke:"{_rgb(RED)}",duration:{d * 0.8:.2f},ease:"power2.inOut"}},0.3);',
    ]
    return _svg(p, "".join(inner)), "", "\n".join(js)


@register_animation("telescope_mirror")
def telescope_mirror(p, d, a, scene):
    """Hexagonal gold JWST-style mirror segments unfolding and focusing starlight."""
    cx, cy = 540, 820
    offsets = [(0, 0), (0, -130), (0, 130), (-112, -65), (-112, 65), (112, -65), (112, 65)]
    inner, js = [_starfield(p)], []
    for k, (dx, dy) in enumerate(offsets):
        hx, hy = cx + dx, cy + dy
        pts = " ".join(f"{hx + 62 * math.cos(i * math.pi / 3):.1f},{hy + 62 * math.sin(i * math.pi / 3):.1f}" for i in range(6))
        inner.append(f'<polygon id="{p}-hx{k}" points="{pts}" fill="{_rgba(YEL, 0.78)}" stroke="#fff" stroke-width="4" opacity="0"/>')
        js.append(f'tl.fromTo("#{p}-hx{k}",{{opacity:0,scale:0.2,svgOrigin:"{hx} {hy}"}},{{opacity:1,scale:1,svgOrigin:"{hx} {hy}",duration:0.55,ease:"back.out(2)"}},{0.2 + k * 0.14:.2f});')
    return _svg(p, "".join(inner)), "", "\n".join(js)


@register_animation("planet_atmosphere")
def planet_atmosphere(p, d, a, scene):
    """Curved planet surface + glowing atmosphere shell trapping/scattering light rays."""
    inner = [
        _starfield(p),
        f'<path d="M-80 1240 Q540 940 1160 1240 L1160 1520 L-80 1520 Z" fill="{_rgba(a, 0.35)}" stroke="{_rgb(a)}" stroke-width="5"/>',
        f'<path d="M-80 1120 Q540 820 1160 1120" fill="none" stroke="{_rgba(BLUE, 0.6)}" stroke-width="32" filter="url(#{p}-glow)"/>',
        f'<path id="{p}-ray" d="M220 520 L540 1050 L790 660" fill="none" stroke="{_rgb(YEL)}" stroke-width="7" stroke-dasharray="1200" stroke-dashoffset="1200" filter="url(#{p}-glow)"/>',
    ]
    js = [
        f'tl.fromTo("#{p}-ray",{{attr:{{"stroke-dashoffset":1200}}}},{{attr:{{"stroke-dashoffset":0}},duration:{d * 0.75:.2f},ease:"power2.out"}},0.2);',
    ]
    return _svg(p, "".join(inner)), "", "\n".join(js)


@register_animation("eclipse_transit")
def eclipse_transit(p, d, a, scene):
    """Planet/moon transiting across a bright star while a brightness curve dips below."""
    inner = [
        _starfield(p),
        f'<circle cx="540" cy="720" r="165" fill="{_rgb(YEL)}" filter="url(#{p}-glow)"/>',
        f'<circle id="{p}-tr" cx="240" cy="720" r="64" fill="#070a12"/>',
        f'<polyline id="{p}-lc" points="160,1140 380,1140 460,1240 620,1240 700,1140 920,1140" fill="none" stroke="{_rgb(a)}" stroke-width="7" stroke-dasharray="1000" stroke-dashoffset="1000"/>',
    ]
    js = [
        f'tl.fromTo("#{p}-tr",{{attr:{{cx:240}}}},{{attr:{{cx:840}},duration:{d * 0.85:.2f},ease:"none"}},0.2);',
        f'tl.fromTo("#{p}-lc",{{attr:{{"stroke-dashoffset":1000}}}},{{attr:{{"stroke-dashoffset":0}},duration:{d * 0.85:.2f},ease:"none"}},0.2);',
    ]
    return _svg(p, "".join(inner)), "", "\n".join(js)
