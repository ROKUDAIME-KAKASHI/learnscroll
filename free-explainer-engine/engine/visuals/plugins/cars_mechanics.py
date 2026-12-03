"""Free car & mechanical engineering animation plugins (GSAP + SVG)."""
import math

from engine.visuals.hf_generic import BLUE, GREEN, RED, YEL, _P, _counter, _reps, _rgb, _rgba, _svg, _tag
from engine.visuals.plugins import register_animation


@register_animation("venturi_airflow")
def venturi_airflow(p, d, a, scene):
    """Race car floor Venturi tunnel: rushing streamlines squeeze under the car,
    accelerating through the throat while low-pressure suction pulls the car down."""
    inner = [
        f'<rect x="80" y="1090" width="920" height="22" rx="8" fill="rgba(255,255,255,0.16)"/>',
        # Race car body + sculpted Venturi underbody floor
        f'<g id="{p}-car">'
        f'<path d="M180 880 L340 820 L660 800 L860 865 L900 940 L740 940 Q560 985 380 950 L180 940 Z" '
        f'fill="{_rgba(a, 0.22)}" stroke="{_rgb(a)}" stroke-width="5" filter="url(#{p}-glow)"/>'
        f'<circle cx="310" cy="955" r="54" fill="#0b1020" stroke="#fff" stroke-width="6"/>'
        f'<circle cx="770" cy="955" r="54" fill="#0b1020" stroke="#fff" stroke-width="6"/>'
        f'</g>',
    ]
    js = [f'tl.to("#{p}-car",{{y:16,duration:1.1,ease:"power2.inOut",yoyo:true,repeat:{_reps(d, 1.1) | 1}}},0.4);']
    # Venturi streamlines squeezing through throat
    for k, y0 in enumerate([985, 1010, 1035, 1060]):
        dy = (y0 - 1020) * 0.42
        path = f"M80 {y0} C260 {y0}, 390 {1020 + dy:.0f}, 540 {1020 + dy:.0f} C690 {1020 + dy:.0f}, 820 {y0}, 1000 {y0}"
        col = BLUE if k % 2 == 0 else a
        inner.append(f'<path id="{p}-st{k}" d="{path}" fill="none" stroke="{_rgb(col)}" stroke-width="5" '
                     f'stroke-dasharray="28 18" stroke-linecap="round" filter="url(#{p}-glow)"/>')
        js.append(f'tl.fromTo("#{p}-st{k}",{{attr:{{"stroke-dashoffset":0}}}},{{attr:{{"stroke-dashoffset":-460}},duration:1.1,ease:"none",repeat:{_reps(d, 1.1) | 1}}},0);')
    # Downforce suction arrows
    for k, x in enumerate([390, 540, 690]):
        inner.append(f'<path id="{p}-df{k}" d="M{x} 700 L{x} 785 M{x-18} 765 L{x} 788 L{x+18} 765" '
                     f'fill="none" stroke="{_rgb(GREEN)}" stroke-width="6" stroke-linecap="round" filter="url(#{p}-glow)"/>')
        js.append(f'tl.fromTo("#{p}-df{k}",{{y:-28,opacity:0.2}},{{y:14,opacity:1,duration:0.8,ease:"power2.in",yoyo:true,repeat:{_reps(d, 0.8) | 1}}},{k * 0.15:.2f});')
    inner.append(_tag(f"{p}-lbl", 540, 630, "LOW PRESSURE SUCTION", 34, _rgb(a), 800))
    return _svg(p, "".join(inner)), "", "\n".join(js)


@register_animation("turbo_spool")
def turbo_spool(p, d, a, scene):
    """Cutaway turbocharger: hot exhaust pulses spin the turbine wheel, driving the
    cold compressor wheel via a central shaft to push boost into the engine."""
    inner, js = [], []
    # Housing + connecting shaft
    inner.append(f'<rect x="380" y="845" width="320" height="30" rx="12" fill="rgba(255,255,255,0.28)"/>')
    inner.append(f'<circle cx="330" cy="860" r="155" fill="{_rgba(RED, 0.14)}" stroke="{_rgb(RED)}" stroke-width="5"/>')
    inner.append(f'<circle cx="750" cy="860" r="155" fill="{_rgba(BLUE, 0.14)}" stroke="{_rgb(BLUE)}" stroke-width="5"/>')
    for idx, (cx, col) in enumerate([(330, RED), (750, BLUE)]):
        blades = "".join(
            f'<line x1="{cx}" y1="860" x2="{cx + 115 * math.cos(i * math.pi / 4):.1f}" '
            f'y2="{860 + 115 * math.sin(i * math.pi / 4):.1f}" stroke="{_rgb(col)}" stroke-width="10" stroke-linecap="round"/>'
            for i in range(8)
        )
        inner.append(f'<g id="{p}-w{idx}">{blades}<circle cx="{cx}" cy="860" r="28" fill="#0b1020" stroke="#fff" stroke-width="4"/></g>')
        js.append(f'tl.fromTo("#{p}-w{idx}",{{rotation:0,svgOrigin:"{cx} 860"}},{{rotation:{720 * max(1, int(d / 2))},svgOrigin:"{cx} 860",duration:{d:.2f},ease:"power1.inOut"}},0);')
    # Exhaust & boost pulses
    for k in range(3):
        inner.append(f'<circle id="{p}-ex{k}" cx="120" cy="740" r="14" fill="{_rgb(RED)}" filter="url(#{p}-glow)"/>')
        inner.append(f'<circle id="{p}-in{k}" cx="750" cy="705" r="14" fill="{_rgb(BLUE)}" filter="url(#{p}-glow)"/>')
        js.append(f'tl.fromTo("#{p}-ex{k}",{{attr:{{cx:110,cy:740}},opacity:1}},{{attr:{{cx:310,cy:830}},opacity:0.15,duration:0.65,ease:"power2.in",repeat:{_reps(d, 0.65)}}},{k * 0.22:.2f});')
        js.append(f'tl.fromTo("#{p}-in{k}",{{attr:{{cx:750,cy:705}},opacity:0.2}},{{attr:{{cx:970,cy:705}},opacity:1,duration:0.65,ease:"power2.out",repeat:{_reps(d, 0.65)}}},{0.2 + k * 0.22:.2f});')
    inner.append(_tag(f"{p}-t1", 330, 1080, "EXHAUST TURBINE", 28, _rgb(RED), 800))
    inner.append(_tag(f"{p}-t2", 750, 1080, "BOOST COMPRESSOR", 28, _rgb(BLUE), 800))
    return _svg(p, "".join(inner)), "", "\n".join(js)


@register_animation("brake_thermal")
def brake_thermal(p, d, a, scene):
    """Spinning drilled carbon-ceramic brake rotor heating to 1,000°C under caliper clamp."""
    nums = _P(scene).get("numbers") or []
    target_t = int(nums[0][0]) if nums else 1000
    cx, cy = 540, 840
    holes = []
    for ring_r in (155, 205, 255):
        for i in range(12):
            ang = i * math.pi / 6 + (0.2 if ring_r == 205 else 0)
            holes.append(f'<circle cx="{cx + ring_r * math.cos(ang):.1f}" cy="{cy + ring_r * math.sin(ang):.1f}" r="9" fill="#0b1020"/>')
    inner = [
        f'<circle id="{p}-glowr" cx="{cx}" cy="{cy}" r="310" fill="{_rgba(RED, 0.12)}" filter="url(#{p}-glow)"/>',
        f'<g id="{p}-disc">'
        f'<circle cx="{cx}" cy="{cy}" r="290" fill="{_rgba(a, 0.22)}" stroke="{_rgb(a)}" stroke-width="8"/>'
        f'<circle cx="{cx}" cy="{cy}" r="110" fill="#13192b" stroke="rgba(255,255,255,0.4)" stroke-width="5"/>'
        + "".join(holes) + "</g>",
        # Brake caliper on right
        f'<path id="{p}-cal" d="M740 690 L875 690 Q910 840 875 990 L740 990 Z" fill="{_rgb(RED)}" stroke="#fff" stroke-width="4"/>',
        _tag(f"{p}-temp", cx, 1240, "200°C", 74, "#fff", 900),
    ]
    js = [
        f'tl.fromTo("#{p}-disc",{{rotation:0,svgOrigin:"{cx} {cy}"}},{{rotation:900,svgOrigin:"{cx} {cy}",duration:{d:.2f},ease:"power2.out"}},0);',
        f'tl.to("#{p}-glowr",{{fill:"rgba(255,95,40,0.55)",scale:1.1,svgOrigin:"{cx} {cy}",duration:{d * 0.7:.2f},ease:"power2.inOut"}},0.3);',
        f'tl.to("#{p}-cal",{{x:-12,duration:0.4,ease:"power2.out"}},0.3);',
        _counter(f"{p}-temp", target_t, 0.3, d * 0.75, suffix="°C", decimals=0),
    ]
    return _svg(p, "".join(inner)), "", "\n".join(js)


@register_animation("active_suspension")
def active_suspension(p, d, a, scene):
    """Forward camera scans bumps ahead while actuator lifts wheel and keeps cabin dead flat."""
    pts = " ".join(
        f"{80 + i * 25},{1060 - (75 * math.exp(-((i - 18) ** 2) / 6.0)):.1f}"
        for i in range(38)
    )
    inner = [
        f'<polyline points="{pts}" fill="none" stroke="rgba(255,255,255,0.45)" stroke-width="8" stroke-linecap="round"/>',
        # Flat cabin bar
        f'<rect id="{p}-cab" x="220" y="690" width="640" height="58" rx="18" fill="{_rgba(GREEN, 0.24)}" stroke="{_rgb(GREEN)}" stroke-width="5" filter="url(#{p}-glow)"/>',
        # Laser scan cone
        f'<polygon id="{p}-scan" points="350,748 640,1045 730,1045" fill="{_rgba(BLUE, 0.2)}" stroke="{_rgb(BLUE)}" stroke-width="2"/>',
        # Actuator strut + wheel
        f'<line id="{p}-strut" x1="480" y1="748" x2="480" y2="950" stroke="{_rgb(a)}" stroke-width="16" stroke-linecap="round"/>',
        f'<g id="{p}-whl"><circle cx="480" cy="985" r="72" fill="#0b1020" stroke="#fff" stroke-width="10"/>'
        f'<circle cx="480" cy="985" r="24" fill="{_rgb(a)}"/></g>',
        _tag(f"{p}-lbl", 540, 640, "CABIN LEVEL", 34, _rgb(GREEN), 800),
    ]
    js = [
        f'tl.to("#{p}-whl",{{y:-72,duration:0.45,ease:"power2.out",yoyo:true,repeat:{_reps(d - 0.6, 0.9) | 1}}},0.8);',
        f'tl.to("#{p}-strut",{{scaleY:0.65,transformOrigin:"480px 748px",duration:0.45,ease:"power2.out",yoyo:true,repeat:{_reps(d - 0.6, 0.9) | 1}}},0.8);',
        f'tl.fromTo("#{p}-scan",{{opacity:0.25}},{{opacity:0.7,duration:0.6,yoyo:true,repeat:{_reps(d, 0.6) | 1}}},0);',
    ]
    return _svg(p, "".join(inner)), "", "\n".join(js)


@register_animation("piston_cycle")
def piston_cycle(p, d, a, scene):
    """Animated cylinder + piston + spark flash + crank throw."""
    inner = [
        f'<rect x="390" y="540" width="300" height="440" rx="18" fill="rgba(255,255,255,0.06)" stroke="rgba(255,255,255,0.4)" stroke-width="6"/>',
        # Side intake/exhaust ports
        f'<rect x="290" y="760" width="100" height="54" rx="10" fill="{_rgba(BLUE, 0.35)}" stroke="{_rgb(BLUE)}" stroke-width="3"/>',
        f'<rect x="690" y="710" width="100" height="54" rx="10" fill="{_rgba(RED, 0.35)}" stroke="{_rgb(RED)}" stroke-width="3"/>',
        # Spark plug + flash
        f'<rect x="524" y="480" width="32" height="68" rx="6" fill="#fff"/>',
        f'<circle id="{p}-spk" cx="540" cy="595" r="78" fill="{_rgb(YEL)}" opacity="0" filter="url(#{p}-glow)"/>',
        # Piston + rod
        f'<g id="{p}-pst"><rect x="406" y="640" width="268" height="110" rx="14" fill="{_rgba(a, 0.4)}" stroke="{_rgb(a)}" stroke-width="5"/>'
        f'<line x1="540" y1="750" x2="540" y2="1060" stroke="#fff" stroke-width="16" stroke-linecap="round"/></g>',
        f'<circle cx="540" cy="1090" r="95" fill="rgba(255,255,255,0.08)" stroke="{_rgb(a)}" stroke-width="5"/>',
        _tag(f"{p}-in", 230, 795, "FUEL IN", 24, _rgb(BLUE), 800),
        _tag(f"{p}-ex", 850, 745, "EXHAUST", 24, _rgb(RED), 800),
    ]
    cyc = 0.55
    reps = _reps(d, cyc) | 1
    js = [
        f'tl.fromTo("#{p}-pst",{{y:0}},{{y:155,duration:{cyc / 2:.2f},ease:"sine.inOut",yoyo:true,repeat:{reps}}},0);',
        f'tl.fromTo("#{p}-spk",{{opacity:0.95,scale:0.4,svgOrigin:"540 595"}},{{opacity:0,scale:1.25,svgOrigin:"540 595",duration:{cyc:.2f},ease:"power2.out",repeat:{reps // 2}}},0);',
    ]
    return _svg(p, "".join(inner)), "", "\n".join(js)


@register_animation("aerodynamic_drag")
def aerodynamic_drag(p, d, a, scene):
    """Wind tunnel streamlines curving smoothly over a sleek aerodynamic profile."""
    inner = [
        f'<path d="M260 880 Q440 760 820 880 Q440 930 260 880 Z" fill="{_rgba(a, 0.3)}" stroke="{_rgb(a)}" stroke-width="5" filter="url(#{p}-glow)"/>',
    ]
    js = []
    for k, y in enumerate([680, 745, 810, 930, 995]):
        arc = -100 if y < 860 else 70
        path = f"M80 {y} Q480 {y + arc} 1000 {y}"
        inner.append(f'<path id="{p}-w{k}" d="{path}" fill="none" stroke="{_rgb(BLUE if k % 2 == 0 else a)}" '
                     f'stroke-width="5" stroke-dasharray="36 22" stroke-linecap="round"/>')
        js.append(f'tl.fromTo("#{p}-w{k}",{{attr:{{"stroke-dashoffset":0}}}},{{attr:{{"stroke-dashoffset":-580}},duration:1.2,ease:"none",repeat:{_reps(d, 1.2) | 1}}},0);')
    return _svg(p, "".join(inner)), "", "\n".join(js)


@register_animation("regen_braking")
def regen_braking(p, d, a, scene):
    """Spinning wheel reverses energy into a glowing battery pack."""
    inner = [
        f'<g id="{p}-wh"><circle cx="290" cy="860" r="145" fill="#0b1020" stroke="#fff" stroke-width="10"/>'
        f'<line x1="290" y1="730" x2="290" y2="990" stroke="{_rgb(a)}" stroke-width="6"/>'
        f'<line x1="160" y1="860" x2="420" y2="860" stroke="{_rgb(a)}" stroke-width="6"/></g>',
        f'<line x1="435" y1="860" x2="670" y2="860" stroke="rgba(255,255,255,0.25)" stroke-width="10" stroke-linecap="round"/>',
        f'<circle id="{p}-ep" cx="435" cy="860" r="16" fill="{_rgb(GREEN)}" filter="url(#{p}-glow)"/>',
        f'<rect x="680" y="750" width="220" height="220" rx="28" fill="rgba(255,255,255,0.06)" stroke="{_rgb(GREEN)}" stroke-width="5"/>',
        f'<rect id="{p}-fill" x="700" y="770" width="180" height="180" rx="18" fill="{_rgb(GREEN)}" filter="url(#{p}-glow)"/>',
        _tag(f"{p}-lbl", 790, 1030, "RECHARGING", 28, _rgb(GREEN), 800),
    ]
    js = [
        f'tl.fromTo("#{p}-wh",{{rotation:0,svgOrigin:"290 860"}},{{rotation:540,svgOrigin:"290 860",duration:{d:.2f},ease:"power3.out"}},0);',
        f'tl.fromTo("#{p}-ep",{{attr:{{cx:435}}}},{{attr:{{cx:675}},duration:0.75,ease:"power1.inOut",repeat:{_reps(d, 0.75) | 1}}},0);',
        f'tl.fromTo("#{p}-fill",{{scaleY:0.15,transformOrigin:"790px 950px"}},{{scaleY:1,transformOrigin:"790px 950px",duration:{d * 0.8:.2f},ease:"power2.out"}},0.2);',
    ]
    return _svg(p, "".join(inner)), "", "\n".join(js)


@register_animation("differential_turn")
def differential_turn(p, d, a, scene):
    """Top-down axle differential: inner wheel turns slower than outer wheel around a corner."""
    inner = [
        f'<rect x="260" y="845" width="560" height="28" rx="12" fill="rgba(255,255,255,0.25)"/>',
        f'<circle id="{p}-diff" cx="540" cy="859" r="76" fill="{_rgba(a, 0.25)}" stroke="{_rgb(a)}" stroke-width="6"/>',
        f'<g id="{p}-wl"><rect x="170" y="750" width="84" height="218" rx="22" fill="#13192b" stroke="{_rgb(BLUE)}" stroke-width="6"/></g>',
        f'<g id="{p}-wr"><rect x="826" y="750" width="84" height="218" rx="22" fill="#13192b" stroke="{_rgb(GREEN)}" stroke-width="6"/></g>',
        _tag(f"{p}-t1", 212, 1020, "1.0x", 34, _rgb(BLUE), 900),
        _tag(f"{p}-t2", 868, 1020, "1.6x", 34, _rgb(GREEN), 900),
    ]
    js = [
        f'tl.fromTo("#{p}-diff",{{rotation:0,svgOrigin:"540 859"}},{{rotation:360,svgOrigin:"540 859",duration:{d:.2f},ease:"none"}},0);',
        f'tl.to("#{p}-wl",{{y:-18,duration:0.9,yoyo:true,ease:"sine.inOut",repeat:{_reps(d, 0.9) | 1}}},0);',
        f'tl.to("#{p}-wr",{{y:-44,duration:0.55,yoyo:true,ease:"sine.inOut",repeat:{_reps(d, 0.55) | 1}}},0);',
    ]
    return _svg(p, "".join(inner)), "", "\n".join(js)


@register_animation("crumple_impact")
def crumple_impact(p, d, a, scene):
    """Front crumple zone folds accordion-style while rigid passenger cage stays green."""
    inner = [
        f'<rect x="100" y="700" width="52" height="360" rx="10" fill="rgba(255,255,255,0.35)"/>',
        f'<rect id="{p}-cz" x="160" y="810" width="290" height="140" rx="18" fill="{_rgba(RED, 0.28)}" stroke="{_rgb(RED)}" stroke-width="5"/>',
        f'<rect id="{p}-cage" x="450" y="760" width="430" height="240" rx="28" fill="{_rgba(GREEN, 0.22)}" stroke="{_rgb(GREEN)}" stroke-width="6" filter="url(#{p}-glow)"/>',
        _tag(f"{p}-lbl1", 305, 1015, "CRUMPLE ZONE", 24, _rgb(RED), 800),
        _tag(f"{p}-lbl2", 665, 1050, "SAFETY CAGE", 28, _rgb(GREEN), 800),
    ]
    js = [
        f'tl.fromTo("#{p}-cz",{{x:80,scaleX:1,transformOrigin:"160px 880px"}},{{x:0,scaleX:0.42,transformOrigin:"160px 880px",duration:0.6,ease:"power3.in"}},0.4);',
        f'tl.fromTo("#{p}-cage",{{x:80}},{{x:-165,duration:0.6,ease:"power3.in"}},0.4);',
    ]
    return _svg(p, "".join(inner)), "", "\n".join(js)


@register_animation("tire_grip")
def tire_grip(p, d, a, scene):
    """Animated tire contact patch pressing onto asphalt pores."""
    inner = [
        f'<rect x="140" y="1020" width="800" height="36" rx="12" fill="rgba(255,255,255,0.18)"/>',
        f'<g id="{p}-tr"><ellipse cx="540" cy="840" rx="220" ry="185" fill="#13192b" stroke="{_rgb(a)}" stroke-width="10"/>'
        f'<rect x="380" y="990" width="320" height="36" rx="10" fill="{_rgb(a)}" filter="url(#{p}-glow)"/></g>',
        _tag(f"{p}-lbl", 540, 1120, "100% CONTACT PATCH", 32, _rgb(a), 800),
    ]
    js = [
        f'tl.fromTo("#{p}-tr",{{y:-60,scaleY:1,transformOrigin:"540px 1020px"}},{{y:0,scaleY:0.9,transformOrigin:"540px 1020px",duration:0.7,ease:"power2.out"}},0.3);',
    ]
    return _svg(p, "".join(inner)), "", "\n".join(js)
