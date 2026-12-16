"""Bespoke animations for clip-custom-smx9cwnb5: How Earthquakes Form

One function per scene, written from that scene's visual direction. Kit and rules: engine/visuals/kit.py
"""
from engine.visuals.kit import BLUE, GREEN, ORANGE, RED, WHITE, YEL, Scene, math  # noqa: F401

HEX_CRUST_L = "#475569"
HEX_CRUST_C = "#64748b"
HEX_CRUST_R = "#57534e"
HEX_MANTLE = "#ea580c"
HEX_RED = "#ef4444"
HEX_ORANGE = "#f97316"
HEX_YEL = "#facc15"
HEX_BLUE = "#38bdf8"
HEX_GREEN = "#34d399"


def scene_1(p, d, a, sc):
    """0-4s HOOK
    VO: The ground under your feet is not one piece—it never stops moving.
    Direction: Cross-section of Earth's crust cracking into interlocking tectonic plates that slowly drift and slide past each other.
    """
    s = Scene(p, d, a)
    s.define(
        f'<linearGradient id="{s.id("mantle-g")}" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0%" stop-color="#f97316" stop-opacity="0.85"/>'
        f'<stop offset="100%" stop-color="#7c2d12" stop-opacity="0.95"/></linearGradient>'
    )
    # Mantle layer underneath
    s.add(f'<rect id="{s.id("mantle")}" x="70" y="960" width="940" height="330" rx="28" fill="url(#{s.id("mantle-g")})"/>')
    # Convection arrows inside mantle
    s.arrow("conv-l", 340, 1180, 180, 1120, YEL, 8)
    s.arrow("conv-c", 470, 1120, 620, 1120, YEL, 8)
    s.arrow("conv-r", 760, 1180, 910, 1120, YEL, 8)

    # Three interlocking tectonic plate slabs with grass strip on top
    s.group(
        "plate-l",
        '<polygon points="70,690 365,690 340,785 385,870 350,975 70,975" fill="#475569" stroke="#cbd5e1" stroke-width="5"/>'
        '<rect x="70" y="672" width="295" height="20" rx="8" fill="#22c55e"/>',
    )
    s.group(
        "plate-c",
        '<polygon points="365,690 715,690 685,785 730,875 690,975 350,975 385,870 340,785" fill="#64748b" stroke="#cbd5e1" stroke-width="5"/>'
        '<rect x="365" y="672" width="350" height="20" rx="8" fill="#16a34a"/>'
        '<rect x="505" y="610" width="70" height="62" rx="6" fill="#e2e8f0"/>'
        '<polygon points="495,610 540,565 585,610" fill="#ef4444"/>',
    )
    s.group(
        "plate-r",
        '<polygon points="715,690 1010,690 1010,975 690,975 730,875 685,785" fill="#57534e" stroke="#cbd5e1" stroke-width="5"/>'
        '<rect x="715" y="672" width="295" height="20" rx="8" fill="#22c55e"/>',
    )

    # Glowing magma cracks along the two fault seams
    s.add(
        f'<path id="{s.id("crack1")}" d="M365 690 L340 785 L385 870 L350 975" fill="none" stroke="{HEX_YEL}" '
        f'stroke-width="8" stroke-linecap="round" stroke-dasharray="320" stroke-dashoffset="320" {s.glow}/>'
        f'<path id="{s.id("crack2")}" d="M715 690 L685 785 L730 875 L690 975" fill="none" stroke="{HEX_YEL}" '
        f'stroke-width="8" stroke-linecap="round" stroke-dasharray="320" stroke-dashoffset="320" {s.glow}/>'
    )

    s.enter("mantle", {"y": 60}, at=0.0, dur=0.5)
    s.enter("plate-l", {"y": -40}, at=0.1, dur=0.45)
    s.enter("plate-c", {"y": -40}, at=0.15, dur=0.45)
    s.enter("plate-r", {"y": -40}, at=0.2, dur=0.45)
    s.draw("crack1", 320, at=0.55, dur=0.6)
    s.draw("crack2", 320, at=0.65, dur=0.6)

    # Plates drift and slide past each other continuously
    drift_dur = max(1.8, d - 1.1)
    s.to("plate-l", {"x": -28, "y": 10}, at=1.0, dur=drift_dur, ease="sine.inOut")
    s.to("plate-c", {"x": 22, "y": -10}, at=1.0, dur=drift_dur, ease="sine.inOut")
    s.to("plate-r", {"x": 30, "y": 14}, at=1.0, dur=drift_dur, ease="sine.inOut")
    s.to("crack1", {"x": -10, "opacity": 0.9}, at=1.0, dur=drift_dur, ease="sine.inOut")
    s.to("crack2", {"x": 14, "opacity": 0.9}, at=1.0, dur=drift_dur, ease="sine.inOut")

    s.loop("conv-l", {"x": -18}, cycle=0.8, at=0.5)
    s.loop("conv-c", {"x": 18}, cycle=0.8, at=0.5)
    s.loop("conv-r", {"x": 18}, cycle=0.8, at=0.5)
    return s.build()


def scene_2(p, d, a, sc):
    """4-9s RELATABLE_CONNECTION
    VO: Those giant tectonic plates creep at about the speed your fingernails grow.
    Direction: Side-by-side motion comparison of a drifting tectonic plate and a growing fingernail, both advancing at `3.5 cm/yr`.
    """
    s = Scene(p, d, a)
    s.add('<line x1="540" y1="480" x2="540" y2="1130" stroke="rgba(255,255,255,0.22)" stroke-width="4" stroke-dasharray="14 12"/>')

    # Left: Drifting tectonic plate
    s.text("lbl-l", 290, 560, "TECTONIC PLATE", 34, WHITE, 800)
    s.add(
        f'<rect x="100" y="885" width="380" height="36" rx="12" fill="rgba(234,88,12,0.55)"/>'
        f'<g id="{s.id("slab")}">'
        f'<polygon points="110,730 330,730 350,805 320,885 110,885" fill="{HEX_CRUST_L}" stroke="#cbd5e1" stroke-width="5"/>'
        f'<rect x="110" y="715" width="220" height="18" rx="6" fill="#22c55e"/></g>'
    )
    s.arrow("arr-l", 140, 650, 290, 650, BLUE, 8)

    # Right: Growing fingernail
    s.text("lbl-r", 790, 560, "FINGERNAIL", 34, WHITE, 800)
    s.add(
        f'<g id="{s.id("finger")}">'
        f'<rect x="590" y="720" width="230" height="165" rx="78" fill="#fdba74" stroke="#fed7aa" stroke-width="4"/>'
        f'<rect x="705" y="742" width="100" height="120" rx="44" fill="#fb7185" opacity="0.55"/>'
        f'<rect id="{s.id("nail")}" x="795" y="746" width="110" height="112" rx="34" fill="#fef3c7" stroke="#fde68a" stroke-width="4"/>'
        f'</g>'
    )
    s.set("nail", {"scaleX": 0.25, "transformOrigin": "0% 50%"}, 0)

    # Matching progress tracks at y=985
    for kx, bar_id in ((110, "bar-l"), (610, "bar-r")):
        s.add(f'<rect x="{kx}" y="985" width="360" height="22" rx="11" fill="rgba(255,255,255,0.12)"/>')
        for t in range(5):
            tx = kx + t * 90
            s.add(f'<line x1="{tx}" y1="1015" x2="{tx}" y2="1032" stroke="rgba(255,255,255,0.45)" stroke-width="3"/>')
        s.add(f'<rect id="{s.id(bar_id)}" x="{kx}" y="985" width="360" height="22" rx="11" fill="{HEX_YEL}"/>')
        s.set(bar_id, {"scaleX": 0.05, "transformOrigin": "0% 50%"}, 0)

    # Shared speed readout
    s.add('<rect x="300" y="1165" width="480" height="135" rx="28" fill="rgba(255,255,255,0.08)" stroke="rgba(255,255,255,0.2)" stroke-width="3"/>')
    s.counter("rate", 540, 1255, 3.5, at=0.4, dur=max(1.8, d * 0.65), suffix=" cm/yr", size=68, color=YEL, decimals=1, start=0.0)

    s.enter("lbl-l", {"y": -20}, at=0.1, dur=0.4)
    s.enter("lbl-r", {"y": -20}, at=0.15, dur=0.4)
    s.enter("slab", {"x": -40}, at=0.2, dur=0.5)
    s.enter("finger", {"x": 40}, at=0.25, dur=0.5)

    creep_dur = max(2.2, d - 0.8)
    s.to("slab", {"x": 95}, at=0.6, dur=creep_dur, ease="none")
    s.to("nail", {"scaleX": 1.0, "transformOrigin": "0% 50%"}, at=0.6, dur=creep_dur, ease="none")
    s.to("bar-l", {"scaleX": 0.85, "transformOrigin": "0% 50%"}, at=0.6, dur=creep_dur, ease="none")
    s.to("bar-r", {"scaleX": 0.85, "transformOrigin": "0% 50%"}, at=0.6, dur=creep_dur, ease="none")
    s.loop("arr-l", {"x": 16}, cycle=0.7, at=0.5)
    return s.build()


def scene_3(p, d, a, sc):
    """9-14s CURIOSITY_BUILD_UP
    VO: So if plates crawl that slowly, how can they trigger a violent earthquake?
    Direction: Camera zooms into a jagged fault boundary where two plates press together and a glowing stress meter begins climbing.
    """
    s = Scene(p, d, a)
    # Zoomable fault boundary group centered at (540, 820)
    s.group(
        "fault-zoom",
        f'<polygon points="150,600 525,600 495,680 555,750 490,825 560,900 500,975 535,1045 150,1045" '
        f'fill="{HEX_CRUST_L}" stroke="#cbd5e1" stroke-width="6"/>'
        f'<polygon points="930,600 545,600 515,680 575,750 510,825 580,900 520,975 555,1045 930,1045" '
        f'fill="{HEX_CRUST_R}" stroke="#cbd5e1" stroke-width="6"/>'
        f'<path id="{s.id("seam")}" d="M535 600 L505 680 L565 750 L500 825 L570 900 L510 975 L545 1045" '
        f'fill="none" stroke="{HEX_ORANGE}" stroke-width="12" stroke-linecap="round" {s.glow}/>',
    )
    s.set("fault-zoom", {"scale": 0.78, "svgOrigin": "540 820"}, 0)

    # Force arrows pressing inward
    s.arrow("push-l", 70, 820, 210, 820, ORANGE, 12)
    s.arrow("push-r", 1010, 820, 870, 820, ORANGE, 12)

    # Question mark / curiosity pulse at top
    s.text("qmark", 540, 515, "?", 86, YEL, 900)

    # Glowing stress meter at bottom
    s.text("stress-lbl", 260, 1185, "STRESS", 36, WHITE, 800)
    s.counter("stress-pct", 840, 1185, 65, at=0.8, dur=max(2.0, d * 0.7), suffix="%", size=48, color=ORANGE, start=10)
    s.add('<rect x="180" y="1220" width="720" height="44" rx="22" fill="rgba(255,255,255,0.12)" stroke="rgba(255,255,255,0.35)" stroke-width="3"/>')
    s.add(f'<rect id="{s.id("meter")}" x="186" y="1226" width="708" height="32" rx="16" fill="{HEX_YEL}" {s.glow}/>')
    s.set("meter", {"scaleX": 0.1, "transformOrigin": "0% 50%"}, 0)

    s.enter("qmark", {"scale": 0.3, "svgOrigin": "540 515"}, at=0.1, dur=0.45, ease="back.out(2.5)")
    s.to("fault-zoom", {"scale": 1.12, "svgOrigin": "540 820"}, at=0.3, dur=max(2.4, d - 0.6), ease="power2.inOut")
    s.to("seam", {"stroke": HEX_RED, "strokeWidth": 16}, at=0.8, dur=max(2.0, d - 1.0))
    s.to("meter", {"scaleX": 0.65, "fill": HEX_ORANGE, "transformOrigin": "0% 50%"}, at=0.8, dur=max(2.0, d * 0.7), ease="power2.out")
    s.loop("push-l", {"x": 22}, cycle=0.55, at=0.4)
    s.loop("push-r", {"x": -22}, cycle=0.55, at=0.4)
    s.loop("qmark", {"y": -10}, cycle=0.7, at=0.7)
    return s.build()


def scene_4(p, d, a, sc):
    """14-23s CORE_EXPLANATION
    VO: At a fault line, jagged rock edges lock from friction. As plates keep pushing, the rock slowly bends and stores energy.
    Direction: Close-up of rough rock teeth locking along a fault while the surrounding crust visibly bows and builds stored strain toward `100%`.
    """
    s = Scene(p, d, a)
    # Left plate with strata layers that bow downward near the locked fault
    s.group(
        "left-block",
        f'<polygon points="100,560 520,560 480,645 555,725 475,810 555,895 480,980 525,1070 100,1070" '
        f'fill="{HEX_CRUST_L}" stroke="#cbd5e1" stroke-width="6"/>'
        f'<path id="{s.id("sl1")}" d="M120 675 Q310 675 495 675" fill="none" stroke="#94a3b8" stroke-width="14" stroke-linecap="round"/>'
        f'<path id="{s.id("sl2")}" d="M120 800 Q310 800 480 800" fill="none" stroke="#cbd5e1" stroke-width="14" stroke-linecap="round"/>'
        f'<path id="{s.id("sl3")}" d="M120 925 Q310 925 495 925" fill="none" stroke="#94a3b8" stroke-width="14" stroke-linecap="round"/>',
    )
    # Right plate with strata layers that bow upward near the locked fault
    s.group(
        "right-block",
        f'<polygon points="980,560 540,560 500,645 575,725 495,810 575,895 500,980 545,1070 980,1070" '
        f'fill="{HEX_CRUST_R}" stroke="#cbd5e1" stroke-width="6"/>'
        f'<path id="{s.id("sr1")}" d="M555 675 Q740 675 960 675" fill="none" stroke="#a8a29e" stroke-width="14" stroke-linecap="round"/>'
        f'<path id="{s.id("sr2")}" d="M565 800 Q740 800 960 800" fill="none" stroke="#d6d3d1" stroke-width="14" stroke-linecap="round"/>'
        f'<path id="{s.id("sr3")}" d="M555 925 Q740 925 960 925" fill="none" stroke="#a8a29e" stroke-width="14" stroke-linecap="round"/>',
    )

    # Friction lock highlights on the interlocking rock teeth
    s.add(
        f'<g id="{s.id("lock-pts")}" {s.glow}>'
        f'<circle cx="530" cy="725" r="22" fill="{HEX_ORANGE}" opacity="0.85"/>'
        f'<circle cx="530" cy="895" r="22" fill="{HEX_ORANGE}" opacity="0.85"/>'
        f'</g>'
    )
    s.text("lock-lbl", 540, 505, "LOCKED BY FRICTION", 36, ORANGE, 900)

    # Stored strain bar at bottom
    s.text("strain-lbl", 280, 1210, "STORED STRAIN", 36, WHITE, 800)
    s.counter("strain-pct", 840, 1210, 100, at=1.0, dur=max(2.5, d * 0.72), suffix="%", size=54, color=RED, start=20)
    s.add('<rect x="160" y="1245" width="760" height="46" rx="23" fill="rgba(255,255,255,0.12)" stroke="rgba(255,255,255,0.35)" stroke-width="3"/>')
    s.add(f'<rect id="{s.id("strain-bar")}" x="166" y="1251" width="748" height="34" rx="17" fill="{HEX_ORANGE}" {s.glow}/>')
    s.set("strain-bar", {"scaleX": 0.2, "transformOrigin": "0% 50%"}, 0)

    s.enter("left-block", {"x": -40}, at=0.1, dur=0.5)
    s.enter("right-block", {"x": 40}, at=0.1, dur=0.5)
    s.enter("lock-lbl", {"y": -20}, at=0.3, dur=0.4)
    s.enter("lock-pts", {"scale": 0.2, "svgOrigin": "530 810"}, at=0.4, dur=0.4, ease="back.out(2)")

    # Outer plates push & bow while center teeth stay locked
    bend_dur = max(3.0, d * 0.72)
    s.to("left-block", {"skewY": 8, "y": -20, "svgOrigin": "530 810"}, at=1.0, dur=bend_dur, ease="power1.inOut")
    s.to("right-block", {"skewY": 8, "y": 20, "svgOrigin": "530 810"}, at=1.0, dur=bend_dur, ease="power1.inOut")
    s.to("lock-pts", {"scale": 1.45, "opacity": 1, "svgOrigin": "530 810"}, at=1.0, dur=bend_dur)
    s.to("strain-bar", {"scaleX": 1.0, "fill": HEX_RED, "transformOrigin": "0% 50%"}, at=1.0, dur=bend_dur, ease="power1.inOut")

    # Tense vibration at high strain near the end
    s.loop("lock-pts", {"x": 5}, cycle=0.07, at=max(1.5, d * 0.55))
    return s.build()


def scene_5(p, d, a, sc):
    """23-29s THE_BIG_REVEAL
    VO: Here's the twist: the rock finally snaps free. That stored energy races outward as seismic waves.
    Direction: The locked rock teeth suddenly shear and snap apart, launching expanding concentric seismic wave rings outward from the focus.
    """
    s = Scene(p, d, a)
    # Two plates starting in stressed/bent position
    s.group(
        "snap-l",
        f'<polygon points="100,560 520,560 480,645 555,725 475,810 555,895 480,980 525,1070 100,1070" '
        f'fill="{HEX_CRUST_L}" stroke="#cbd5e1" stroke-width="6"/>',
    )
    s.group(
        "snap-r",
        f'<polygon points="980,560 540,560 500,645 575,725 495,810 575,895 500,980 545,1070 980,1070" '
        f'fill="{HEX_CRUST_R}" stroke="#cbd5e1" stroke-width="6"/>',
    )
    s.set("snap-l", {"skewY": 7, "svgOrigin": "530 810"}, 0)
    s.set("snap-r", {"skewY": 7, "svgOrigin": "530 810"}, 0)

    # Concentric seismic wave rings from focus (530, 815)
    ring_colors = [HEX_YEL, HEX_ORANGE, HEX_RED, HEX_YEL, HEX_ORANGE, HEX_RED]
    for i, col in enumerate(ring_colors):
        w = 10 if i % 2 == 0 else 14
        s.add(
            f'<circle id="{s.id(f"wave{i}")}" cx="530" cy="815" r="240" fill="none" '
            f'stroke="{col}" stroke-width="{w}" opacity="0" {s.glow}/>'
        )
        s.set(f"wave{i}", {"scale": 0.05, "svgOrigin": "530 815"}, 0)

    # Flash & focus dot
    s.add(f'<circle id="{s.id("flash")}" cx="530" cy="815" r="70" fill="#ffffff" opacity="0" {s.glow}/>')
    s.add(f'<circle id="{s.id("focus")}" cx="530" cy="815" r="18" fill="{HEX_YEL}" opacity="0" {s.glow}/>')
    s.text("focus-lbl", 530, 1270, "SEISMIC WAVES", 42, YEL, 900)
    s.set("focus-lbl", {"opacity": 0}, 0)

    # Sudden shear snap!
    snap_at = 0.75
    s.to("snap-l", {"y": -95, "skewY": 0, "svgOrigin": "530 810"}, at=snap_at, dur=0.22, ease="power4.out")
    s.to("snap-r", {"y": 95, "skewY": 0, "svgOrigin": "530 810"}, at=snap_at, dur=0.22, ease="power4.out")
    s.from_to("flash", {"scale": 0.2, "opacity": 0.95, "svgOrigin": "530 815"}, {"scale": 2.1, "opacity": 0, "svgOrigin": "530 815"}, at=snap_at, dur=0.45, ease="power2.out")
    s.to("focus", {"opacity": 1}, at=snap_at, dur=0.2)
    s.to("focus-lbl", {"opacity": 1}, at=snap_at + 0.3, dur=0.35)

    # Launch expanding concentric seismic waves
    wave_span = max(2.0, d - snap_at - 1.2)
    for i in range(6):
        wt = snap_at + 0.08 + i * (wave_span / 6)
        s.from_to(
            f"wave{i}",
            {"scale": 0.05, "opacity": 0.95, "svgOrigin": "530 815"},
            {"scale": 1.95, "opacity": 0, "svgOrigin": "530 815"},
            at=wt,
            dur=1.6,
            ease="power1.out",
        )
    s.loop("focus", {"scale": 1.35, "svgOrigin": "530 815"}, cycle=0.45, at=snap_at + 0.3)
    return s.build()


def scene_6(p, d, a, sc):
    """29-34s REAL_WORLD_APPLICATION
    VO: Sensors track that silent bend to warn cities seconds before the shaking arrives.
    Direction: A seismic station needle spikes as an alert pulse races ahead of the slower shockwave toward a city skyline in `5 s`.
    """
    s = Scene(p, d, a)
    # Top panel: Seismograph trace + 5s warning badge
    s.add('<rect x="90" y="490" width="540" height="220" rx="22" fill="rgba(15,23,42,0.85)" stroke="rgba(255,255,255,0.28)" stroke-width="4"/>')
    s.add(
        f'<path id="{s.id("trace")}" d="M120 600 L230 600 L250 535 L270 675 L290 515 L315 685 L340 545 L360 645 L385 590 L600 600" '
        f'fill="none" stroke="{HEX_YEL}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" '
        f'stroke-dasharray="760" stroke-dashoffset="760" {s.glow}/>'
    )
    s.add('<rect x="670" y="490" width="320" height="220" rx="22" fill="rgba(255,255,255,0.08)" stroke="rgba(255,255,255,0.28)" stroke-width="4"/>')
    s.text("warn-lbl", 830, 560, "EARLY WARNING", 30, GREEN, 800)
    s.counter("lead-s", 830, 650, 5, at=0.4, dur=max(1.4, d * 0.45), suffix=" s", size=72, color=YEL, start=0)

    # Bottom panel: Ground line, sensor station (left), city skyline (right)
    s.add('<line x1="80" y1="1170" x2="1000" y2="1170" stroke="rgba(255,255,255,0.4)" stroke-width="6" stroke-linecap="round"/>')
    # Seismic sensor station
    s.add(
        f'<g id="{s.id("station")}">'
        f'<polygon points="150,1170 190,1010 230,1170" fill="{HEX_BLUE}" opacity="0.85"/>'
        f'<circle cx="190" cy="995" r="18" fill="{HEX_YEL}" {s.glow}/>'
        f'</g>'
    )
    # City skyline
    s.add(
        f'<g id="{s.id("city")}">'
        f'<rect x="740" y="990" width="55" height="180" rx="6" fill="#475569"/>'
        f'<rect x="805" y="910" width="68" height="260" rx="6" fill="#64748b"/>'
        f'<rect x="882" y="960" width="60" height="210" rx="6" fill="#475569"/>'
        f'<circle id="{s.id("city-beacon")}" cx="839" cy="885" r="16" fill="#64748b" {s.glow}/>'
        f'</g>'
    )

    # Fast digital alert pulse vs slower seismic shockwave
    s.add(f'<circle id="{s.id("alert-pulse")}" cx="220" cy="995" r="18" fill="{HEX_GREEN}" opacity="0" {s.glow}/>')
    s.add(
        f'<path id="{s.id("shockwave")}" d="M235 1090 Q275 1130 235 1170" fill="none" stroke="{HEX_RED}" '
        f'stroke-width="14" stroke-linecap="round" opacity="0" {s.glow}/>'
    )

    s.draw("trace", 760, at=0.2, dur=1.2, ease="power2.out")
    # Alert pulse races ahead fast
    s.from_to("alert-pulse", {"x": 0, "opacity": 1}, {"x": 580, "opacity": 1}, at=0.55, dur=1.1, ease="power2.out")
    s.to("city-beacon", {"fill": HEX_GREEN, "scale": 1.35, "svgOrigin": "839 885"}, at=1.55, dur=0.25)

    # Slower shockwave trails behind
    wave_dur = max(2.2, d - 1.0)
    s.from_to("shockwave", {"x": 0, "opacity": 0.95}, {"x": 510, "opacity": 0.95}, at=0.75, dur=wave_dur, ease="none")
    s.loop("city", {"x": 4}, cycle=0.08, at=max(1.8, d - 0.9))
    return s.build()


def scene_7(p, d, a, sc):
    """34-38s STRONG_CLOSING
    VO: Earthquakes are locked plates catching up. Next: why tsunamis rise near shore.
    Direction: Next-episode card.
    """
    s = Scene(p, d, a)
    s.add('<rect x="330" y="510" width="420" height="72" rx="36" fill="rgba(56,189,248,0.18)" stroke="#38bdf8" stroke-width="4"/>')
    s.text("badge", 540, 560, "NEXT EPISODE", 34, BLUE, 900)

    # Stylized rising tsunami wave over sloping seabed
    s.add('<polygon points="120,1040 960,1040 960,890 680,960 120,1010" fill="#475569"/>')
    s.add(
        f'<path id="{s.id("tsunami")}" d="M120 960 Q360 940 520 840 Q640 755 710 830 Q640 845 645 920 L120 990 Z" '
        f'fill="{HEX_BLUE}" opacity="0.9" {s.glow}/>'
    )
    s.text("title1", 540, 1170, "Why Tsunamis Rise", 58, WHITE, 900)
    s.text("title2", 540, 1245, "Near Shore", 58, YEL, 900)

    s.enter("badge", {"y": -25}, at=0.1, dur=0.45)
    s.enter("tsunami", {"x": -120, "scaleY": 0.6, "transformOrigin": "50% 100%"}, at=0.25, dur=0.8, ease="power2.out")
    s.enter("title1", {"y": 30}, at=0.5, dur=0.45)
    s.enter("title2", {"y": 30}, at=0.65, dur=0.45)
    s.loop("tsunami", {"y": -14, "scaleY": 1.06, "transformOrigin": "50% 100%"}, cycle=0.9, at=1.1)
    return s.build()
