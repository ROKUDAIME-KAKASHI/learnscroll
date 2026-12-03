"""Bespoke animations for clip-custom-smx74hzak: How Tsunamis Actually Happen

One function per scene, written from that scene's visual direction. Kit and rules: engine/visuals/kit.py
"""
from engine.visuals.kit import BLUE, GREEN, ORANGE, RED, WHITE, YEL, Scene, math  # noqa: F401

HEX_DEEP = "#0f172a"
HEX_SEA = "#0284c7"
HEX_FOAM = "#7dd3fc"
HEX_ROCK = "#475569"
HEX_FAULT = "#f97316"
HEX_WARN = "#ef4444"


def scene_1(p, d, a, sc):
    """0-4s HOOK
    VO: A deep-ocean tsunami isn't a towering wall—it's a 1-meter ripple racing at 800 km/h.
    Direction: A deep-ocean cross-section shows a low `1 m` swell streaking across the surface at `800 km/h` while a speed counter climbs.
    """
    s = Scene(p, d, a)
    s.define(
        f'<linearGradient id="{s.id("sea")}" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0%" stop-color="#0369a1" stop-opacity="0.85"/>'
        f'<stop offset="100%" stop-color="#0f172a" stop-opacity="0.95"/>'
        f'</linearGradient>'
        f'<clipPath id="{s.id("win")}"><rect x="90" y="640" width="900" height="720" rx="28"/></clipPath>'
    )
    # Cross-section frame & deep water
    s.add(f'<rect x="90" y="640" width="900" height="720" rx="28" fill="rgba(255,255,255,0.04)" stroke="rgba(255,255,255,0.28)" stroke-width="4"/>')
    s.add(
        f'<g clip-path="url(#{s.id("win")})">'
        f'<rect x="90" y="820" width="900" height="460" fill="url(#{s.id("sea")})"/>'
        f'<rect x="90" y="1280" width="900" height="80" fill="{HEX_ROCK}"/>'
        f'<path id="{s.id("swell")}" d="M-240 820 C-140 820 -100 784 0 784 C100 784 140 820 240 820 L240 850 L-240 850 Z" '
        f'fill="{HEX_FOAM}" {s.glow}/>'
        f'<g id="{s.id("streaks")}">'
        f'<line x1="150" y1="745" x2="360" y2="745" stroke="{HEX_FOAM}" stroke-width="6" stroke-linecap="round" opacity="0.8"/>'
        f'<line x1="210" y1="768" x2="390" y2="768" stroke="#fff" stroke-width="4" stroke-linecap="round" opacity="0.6"/>'
        f'</g>'
        f'</g>'
    )
    # Height callout: 1 m
    s.add(f'<g id="{s.id("hmark")}">'
          f'<line x1="870" y1="784" x2="870" y2="820" stroke="{s.rgb(YEL)}" stroke-width="6"/>'
          f'<line x1="852" y1="784" x2="888" y2="784" stroke="{s.rgb(YEL)}" stroke-width="5"/>'
          f'<line x1="852" y1="820" x2="888" y2="820" stroke="{s.rgb(YEL)}" stroke-width="5"/>'
          f'</g>')
    s.text("h1m", 790, 814, "1 m", 46, YEL, 900)
    s.counter("spd", 540, 540, 800, at=0.25, dur=max(1.5, d * 0.65), suffix=" km/h", size=84, color=YEL, start=120)

    s.enter("hmark", {"opacity": 0, "x": 20}, at=0.2, dur=0.4)
    s.enter("h1m", {"opacity": 0, "x": 20}, at=0.3, dur=0.4)
    s.from_to("swell", {"x": 80}, {"x": 920}, at=0.1, dur=max(1.8, d * 0.78), ease="power1.inOut")
    s.from_to("streaks", {"x": -120, "opacity": 0.2}, {"x": 620, "opacity": 0.9}, at=0.15, dur=max(1.6, d * 0.72), ease="power1.inOut")
    s.loop("h1m", {"scale": 1.08, "svgOrigin": "790 800"}, cycle=0.6, at=0.8)
    return s.build()


def scene_2(p, d, a, sc):
    """4-9s RELATABLE_CONNECTION
    VO: You could float right over one in a fishing boat and never even notice.
    Direction: A small fishing boat bobs gently on calm blue water as the broad `1 m` tsunami wave glides unnoticed beneath its hull.
    """
    s = Scene(p, d, a)
    s.define(
        f'<linearGradient id="{s.id("ocean")}" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0%" stop-color="#0284c7" stop-opacity="0.9"/>'
        f'<stop offset="100%" stop-color="#0f172a" stop-opacity="0.95"/>'
        f'</linearGradient>'
        f'<clipPath id="{s.id("occlip")}"><rect x="80" y="680" width="920" height="680" rx="28"/></clipPath>'
    )
    s.add(
        f'<g clip-path="url(#{s.id("occlip")})">'
        f'<rect x="80" y="920" width="920" height="440" fill="url(#{s.id("ocean")})"/>'
        f'<path id="{s.id("wave")}" d="M-360 920 C-180 920 -120 886 0 886 C120 886 180 920 360 920 L360 950 L-360 950 Z" '
        f'fill="rgba(125,211,252,0.45)"/>'
        f'<g id="{s.id("under")}">'
        f'<path d="M-200 1040 Q0 1000 200 1040" fill="none" stroke="rgba(125,211,252,0.5)" stroke-width="6" stroke-dasharray="16 14"/>'
        f'<path d="M-220 1140 Q0 1100 220 1140" fill="none" stroke="rgba(125,211,252,0.35)" stroke-width="6" stroke-dasharray="16 14"/>'
        f'<path d="M-240 1240 Q0 1200 240 1240" fill="none" stroke="rgba(125,211,252,0.25)" stroke-width="6" stroke-dasharray="16 14"/>'
        f'</g>'
        f'</g>'
    )
    # Fishing boat centered at x=540, y=905
    s.add(
        f'<g id="{s.id("boat")}">'
        f'<path d="M410 900 L670 900 L635 944 L445 944 Z" fill="#f8fafc" stroke="#0f172a" stroke-width="5"/>'
        f'<rect x="475" y="838" width="110" height="62" rx="10" fill="#e2e8f0" stroke="#0f172a" stroke-width="4"/>'
        f'<rect x="495" y="852" width="38" height="26" rx="4" fill="#38bdf8"/>'
        f'<line x1="610" y1="900" x2="610" y2="770" stroke="#f8fafc" stroke-width="7" stroke-linecap="round"/>'
        f'<path d="M610 774 L665 796 L610 818 Z" fill="{s.rgb(YEL)}"/>'
        f'</g>'
    )
    s.text("lbl", 540, 1180, "1 m SWELL", 44, WHITE, 800)
    s.enter("boat", {"y": -40, "opacity": 0}, at=0.1, dur=0.5)
    s.enter("lbl", {"opacity": 0}, at=0.5, dur=0.4)
    s.from_to("wave", {"x": 40}, {"x": 1020}, at=0.2, dur=max(2.4, d * 0.8), ease="none")
    s.from_to("under", {"x": 60}, {"x": 1000}, at=0.2, dur=max(2.4, d * 0.8), ease="none")
    # Gentle lift as wave passes center
    s.to("boat", {"y": -16, "rotation": -2, "svgOrigin": "540 910"}, at=d * 0.35, dur=d * 0.2, ease="sine.inOut")
    s.to("boat", {"y": 0, "rotation": 2, "svgOrigin": "540 910"}, at=d * 0.55, dur=d * 0.2, ease="sine.inOut")
    s.loop("boat", {"y": -6, "rotation": -1.5, "svgOrigin": "540 910"}, cycle=0.9, at=d * 0.75)
    return s.build()


def scene_3(p, d, a, sc):
    """9-14s CURIOSITY_BUILD_UP
    VO: So how does a harmless 1-meter swell turn into a towering wall of water?
    Direction: A flat `1 m` ocean swell transforms into a rising coastal wave towering past `15 m` beside a glowing question mark.
    """
    s = Scene(p, d, a)
    # Height scale on right
    s.add(
        f'<line x1="830" y1="580" x2="830" y2="1320" stroke="rgba(255,255,255,0.4)" stroke-width="6"/>'
        f'<line x1="810" y1="1280" x2="850" y2="1280" stroke="{s.rgb(GREEN)}" stroke-width="6"/>'
        f'<line x1="810" y1="620" x2="850" y2="620" stroke="{s.rgb(RED)}" stroke-width="6"/>'
    )
    s.text("m1", 910, 1294, "1 m", 42, GREEN, 800)
    s.text("m15", 910, 634, "15+ m", 42, RED, 900)
    # Seafloor baseline
    s.add(f'<rect x="110" y="1320" width="660" height="44" rx="12" fill="{HEX_ROCK}"/>')
    # Rising wave body
    s.add(
        f'<path id="{s.id("wall")}" d="M130 1320 Q340 1300 440 1000 Q500 660 640 620 Q590 880 730 1320 Z" '
        f'fill="{HEX_SEA}" stroke="{HEX_FOAM}" stroke-width="8" {s.glow}/>'
    )
    s.set("wall", {"scaleY": 0.1, "transformOrigin": "50% 100%"}, 0)
    s.counter("ht", 450, 530, 15, at=0.3, dur=max(1.8, d * 0.6), suffix=" m", size=86, color=YEL, start=1)
    s.text("q", 230, 760, "?", 210, YEL, 900)
    s.enter("q", {"scale": 0.2, "svgOrigin": "230 700"}, at=0.4, dur=0.5, ease="back.out(2.2)")
    s.to("wall", {"scaleY": 1.0, "fill": "#0369a1", "transformOrigin": "50% 100%"}, at=0.25, dur=max(2.0, d * 0.65), ease="power3.out")
    s.loop("q", {"y": -16, "scale": 1.06, "svgOrigin": "230 700"}, cycle=0.8, at=1.0)
    s.loop("wall", {"scaleY": 1.04, "transformOrigin": "50% 100%"}, cycle=0.7, at=max(2.3, d * 0.68))
    return s.build()


def scene_4(p, d, a, sc):
    """14-23s CORE_EXPLANATION
    VO: Deep underwater, locked tectonic plates suddenly snap upward. That jolt lifts billions of tons of ocean, sending energy racing outward from seafloor to surface.
    Direction: Two oceanic tectonic plates lock under stress, then snap upward, lifting the entire water column and launching outward shockwaves.
    """
    s = Scene(p, d, a)
    s.define(
        f'<linearGradient id="{s.id("col")}" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0%" stop-color="#38bdf8" stop-opacity="0.72"/>'
        f'<stop offset="100%" stop-color="#0c4a6e" stop-opacity="0.92"/>'
        f'</linearGradient>'
    )
    # Water column
    s.add(f'<rect id="{s.id("water")}" x="90" y="680" width="900" height="470" rx="18" fill="url(#{s.id("col")})"/>')
    # Tectonic plates: left subducting, right overriding (snaps up)
    s.add(
        f'<polygon id="{s.id("pL")}" points="90,1150 530,1150 610,1370 90,1370" fill="#334155" stroke="#64748b" stroke-width="5"/>'
        f'<polygon id="{s.id("pR")}" points="510,1150 990,1150 990,1370 590,1370" fill="#475569" stroke="#94a3b8" stroke-width="5"/>'
    )
    # Stress glow at fault
    s.add(f'<circle id="{s.id("stress")}" cx="535" cy="1175" r="46" fill="{HEX_WARN}" opacity="0" {s.glow}/>')
    # Shockwave rings + upward energy arrows
    s.add(
        f'<circle id="{s.id("ring1")}" cx="540" cy="1120" r="35" fill="none" stroke="{s.rgb(YEL)}" stroke-width="8" opacity="0"/>'
        f'<circle id="{s.id("ring2")}" cx="540" cy="1120" r="35" fill="none" stroke="{HEX_FOAM}" stroke-width="6" opacity="0"/>'
    )
    s.arrow("up1", 540, 1080, 540, 740, YEL, 12)
    s.arrow("outL", 460, 700, 150, 700, BLUE, 10)
    s.arrow("outR", 620, 700, 930, 700, BLUE, 10)
    for k in ("up1", "outL", "outR"):
        s.set(k, {"opacity": 0}, 0)

    # Phase 1: plates lock & tremble under stress
    t_snap = d * 0.36
    s.to("pL", {"x": 22}, at=0.2, dur=t_snap - 0.3, ease="power1.in")
    s.to("stress", {"opacity": 0.9, "scale": 1.3, "svgOrigin": "535 1175"}, at=0.3, dur=t_snap - 0.4)
    s.from_to("pR", {"x": -4}, {"x": 4, "repeat": 7, "yoyo": True}, at=0.5, dur=0.08, ease="none")

    # Phase 2: sudden snap upward!
    s.to("pR", {"y": -90}, at=t_snap, dur=0.25, ease="back.out(2.2)")
    s.to("water", {"y": -75}, at=t_snap + 0.05, dur=0.35, ease="power2.out")
    s.to("stress", {"opacity": 0, "scale": 2.2, "svgOrigin": "535 1175"}, at=t_snap, dur=0.4)
    s.from_to("ring1", {"scale": 0.5, "opacity": 1, "svgOrigin": "540 1120"}, {"scale": 6.5, "opacity": 0, "svgOrigin": "540 1120"}, at=t_snap + 0.05, dur=1.2, ease="power2.out")
    s.from_to("ring2", {"scale": 0.5, "opacity": 0.9, "svgOrigin": "540 1120"}, {"scale": 8.0, "opacity": 0, "svgOrigin": "540 1120"}, at=t_snap + 0.25, dur=1.4, ease="power2.out")
    s.enter("up1", {"y": 140}, at=t_snap + 0.15, dur=0.6)
    s.enter("outL", {"x": 120}, at=t_snap + 0.5, dur=0.7)
    s.enter("outR", {"x": -120}, at=t_snap + 0.5, dur=0.7)

    # Phase 3: ongoing surface energy ripple
    s.loop("outL", {"x": -24}, cycle=0.7, at=t_snap + 1.3)
    s.loop("outR", {"x": 24}, cycle=0.7, at=t_snap + 1.3)
    return s.build()


def scene_5(p, d, a, sc):
    """23-29s THE_BIG_REVEAL
    VO: But here's the twist: shallow coasts brake the front of the wave, piling all that water sky-high.
    Direction: As the seafloor slopes upward, the wave's front slows from `800 km/h` to `40 km/h`, compressing horizontally and surging vertically.
    """
    s = Scene(p, d, a)
    # Sloping seafloor from deep left to shallow right
    s.add(f'<polygon points="90,1360 440,1360 990,1040 990,1380 90,1380" fill="{HEX_ROCK}"/>')
    s.add(f'<rect x="90" y="1040" width="900" height="320" fill="rgba(2,132,199,0.22)"/>')
    # Wave block that compresses horizontally & surges vertically as it hits the slope
    s.add(
        f'<path id="{s.id("surge")}" d="M0 1040 Q120 960 240 1040 L240 1120 L0 1120 Z" '
        f'fill="{HEX_SEA}" stroke="{HEX_FOAM}" stroke-width="6" {s.glow}/>'
    )
    s.counter("spd", 540, 520, 40, at=0.35, dur=max(1.8, d * 0.65), suffix=" km/h", size=80, color=RED, start=800)
    s.text("tall", 790, 660, "30 m WALL", 48, YEL, 900)
    s.set("tall", {"opacity": 0}, 0)

    # Move across and pile up at the shallow slope
    s.from_to("surge", {"x": 100, "scaleX": 1.3, "scaleY": 0.6, "transformOrigin": "50% 100%"},
              {"x": 640, "scaleX": 0.65, "scaleY": 3.4, "fill": HEX_FAULT, "transformOrigin": "50% 100%"},
              at=0.2, dur=max(2.2, d * 0.68), ease="power2.inOut")
    s.enter("tall", {"y": 40, "scale": 0.6, "svgOrigin": "790 660"}, at=d * 0.58, dur=0.45, ease="back.out(2)")
    s.loop("surge", {"scaleY": 3.55, "transformOrigin": "50% 100%"}, cycle=0.65, at=d * 0.72)
    return s.build()


def scene_6(p, d, a, sc):
    """29-34s REAL_WORLD_APPLICATION
    VO: Seafloor pressure sensors spot that tiny bump early, buying coastal towns precious minutes to evacuate.
    Direction: A seafloor pressure sensor detects the passing bump, beams a signal to a buoy and satellite, and triggers coastal warning sirens.
    """
    s = Scene(p, d, a)
    # Ocean layer + seafloor
    s.add(f'<rect x="90" y="840" width="900" height="440" rx="18" fill="rgba(2,132,199,0.22)"/>')
    s.add(f'<rect x="90" y="1280" width="900" height="64" rx="12" fill="{HEX_ROCK}"/>')
    # 1. Seafloor sensor
    s.add(f'<rect id="{s.id("sens")}" x="200" y="1236" width="84" height="44" rx="10" fill="{s.rgb(GREEN)}" stroke="#fff" stroke-width="4"/>')
    s.add(f'<circle id="{s.id("ping")}" cx="242" cy="1236" r="24" fill="none" stroke="{s.rgb(YEL)}" stroke-width="6" opacity="0"/>')
    # 2. Acoustic path to surface buoy
    s.add(f'<path id="{s.id("ac")}" d="M242 1220 L380 860" fill="none" stroke="{s.rgb(YEL)}" stroke-width="7" stroke-dasharray="390" stroke-dashoffset="390"/>')
    s.add(f'<g id="{s.id("buoy")}"><polygon points="345,840 415,840 398,795 362,795" fill="{s.rgb(ORANGE)}" stroke="#fff" stroke-width="4"/>'
          f'<line x1="380" y1="795" x2="380" y2="755" stroke="#fff" stroke-width="5"/></g>')
    # 3. Radio path to satellite & down to coastal siren
    s.add(f'<path id="{s.id("up")}" d="M380 750 L620 530" fill="none" stroke="{HEX_FOAM}" stroke-width="6" stroke-dasharray="330" stroke-dashoffset="330"/>')
    s.icon("wifi", "sat", 640, 520, 110, BLUE)
    s.add(f'<path id="{s.id("dn")}" d="M660 540 L870 920" fill="none" stroke="{s.rgb(RED)}" stroke-width="6" stroke-dasharray="440" stroke-dashoffset="440"/>')
    s.icon("warning", "siren", 870, 980, 130, RED)
    s.text("ew", 540, 1410, "EARLY WARNING", 46, GREEN, 900)

    s.enter("sens", {"scale": 0.4, "svgOrigin": "242 1258"}, at=0.1, dur=0.35)
    s.from_to("ping", {"scale": 0.5, "opacity": 1, "svgOrigin": "242 1236"}, {"scale": 3.5, "opacity": 0, "svgOrigin": "242 1236"}, at=0.35, dur=0.9)
    s.draw("ac", 390, at=0.5, dur=0.65)
    s.enter("buoy", {"y": 20}, at=0.8, dur=0.4)
    s.draw("up", 330, at=1.15, dur=0.6)
    s.enter("sat", {"scale": 0.4, "svgOrigin": "640 520"}, at=1.4, dur=0.4, ease="back.out(2)")
    s.draw("dn", 440, at=1.75, dur=0.6)
    s.enter("siren", {"scale": 0.3, "svgOrigin": "870 980"}, at=2.2, dur=0.45, ease="back.out(2.5)")
    s.enter("ew", {"y": 30}, at=2.4, dur=0.4)
    s.loop("siren", {"scale": 1.15, "svgOrigin": "870 980"}, cycle=0.4, at=2.65)
    return s.build()


def scene_7(p, d, a, sc):
    """34-38s STRONG_CLOSING
    VO: A tsunami isn't a wind wave—it's the entire ocean floor springing back.
    Direction: A split contrast between a surface wind ripple and a full-depth seafloor uplift fades into a next-episode card.
    """
    s = Scene(p, d, a)
    # Top panel: Wind wave (surface only)
    s.add(f'<g id="{s.id("grp")}">')
    s.add(f'<rect x="110" y="510" width="860" height="360" rx="24" fill="rgba(255,255,255,0.05)" stroke="rgba(255,255,255,0.2)" stroke-width="4"/>')
    s.add(f'<rect x="130" y="650" width="820" height="190" rx="14" fill="rgba(2,132,199,0.28)"/>')
    s.add(f'<path id="{s.id("wrip")}" d="M160 650 Q260 615 360 650 T560 650 T760 650 T920 650" fill="none" stroke="{HEX_FOAM}" stroke-width="8"/>')
    s.text("twind", 540, 575, "WIND WAVE", 40, WHITE, 800)

    # Bottom panel: Tsunami (full-depth uplift)
    s.add(f'<rect x="110" y="920" width="860" height="430" rx="24" fill="rgba(255,255,255,0.05)" stroke="rgba(255,255,255,0.2)" stroke-width="4"/>')
    s.add(f'<rect id="{s.id("tcol")}" x="130" y="1020" width="820" height="240" rx="14" fill="rgba(2,132,199,0.55)"/>')
    s.add(f'<rect id="{s.id("tflr")}" x="130" y="1260" width="820" height="60" rx="10" fill="{HEX_FAULT}"/>')
    s.text("ttsu", 540, 985, "TSUNAMI", 42, YEL, 900)
    s.add('</g>')

    # Next episode card
    s.add(f'<g id="{s.id("next")}">'
          f'<rect x="140" y="810" width="800" height="250" rx="30" fill="rgba(15,23,42,0.92)" stroke="{s.rgb(YEL)}" stroke-width="6" {s.glow}/>'
          f'</g>')
    s.text("nxt1", 540, 900, "NEXT EPISODE", 38, YEL, 800)
    s.text("nxt2", 540, 980, "OCEAN PULLS BACK", 52, WHITE, 900)
    for k in ("next", "nxt1", "nxt2"):
        s.set(k, {"opacity": 0}, 0)

    s.enter("grp", {"opacity": 0, "y": 25}, at=0.05, dur=0.4)
    s.loop("wrip", {"x": 22}, cycle=0.45, at=0.2)
    s.to("tflr", {"y": -32}, at=0.6, dur=0.45, ease="back.out(2)")
    s.to("tcol", {"y": -32}, at=0.65, dur=0.45, ease="power2.out")
    # Fade into next-episode card
    t_card = max(1.8, d * 0.62)
    s.to("grp", {"opacity": 0.18}, at=t_card, dur=0.4)
    for k in ("next", "nxt1", "nxt2"):
        s.enter(k, {"scale": 0.9, "svgOrigin": "540 935"}, at=t_card + 0.1, dur=0.45, ease="back.out(1.6)")
    s.loop("next", {"y": -8}, cycle=0.7, at=t_card + 0.6)
    return s.build()
