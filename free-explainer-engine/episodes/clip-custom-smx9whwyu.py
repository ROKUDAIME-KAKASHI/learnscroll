"""Bespoke animations for clip-custom-smx9whwyu: How Earthquakes Form

One function per scene, written from that scene's visual direction. Kit and rules: engine/visuals/kit.py
"""
from engine.visuals.kit import BLUE, GREEN, ORANGE, RED, WHITE, YEL, Scene, math  # noqa: F401

HEX_SLATE = "#475569"
HEX_DARK = "#334155"
HEX_CRUST = "#64748b"
HEX_MAGMA = "#ea580c"
HEX_RED = "#ef4444"
HEX_BLUE = "#38bdf8"
HEX_YEL = "#facc15"


def scene_1(p, d, a, sc):
    """0-4s HOOK
    VO: The ground under you isn't solid—it moves three centimeters every year.
    Direction: Cross-section of Earth's crust splitting into two tectonic plates that drift at `3 cm/yr` as a counter ticks up.
    """
    s = Scene(p, d, a)
    # Mantle glow underneath
    s.add(f'<rect id="{s.id("mantle")}" x="90" y="1090" width="900" height="170" rx="28" fill="rgba(234,88,12,0.28)" stroke="{HEX_MAGMA}" stroke-width="4"/>')
    # Left tectonic plate
    s.group("plateL", (
        f'<polygon points="100,740 532,740 520,1090 100,1090" fill="{HEX_DARK}" stroke="rgba(255,255,255,0.25)" stroke-width="5"/>'
        f'<polygon points="100,740 532,740 528,830 100,830" fill="{HEX_CRUST}"/>'
        f'<line x1="100" y1="940" x2="525" y2="940" stroke="rgba(255,255,255,0.16)" stroke-width="6"/>'
    ))
    # Right tectonic plate
    s.group("plateR", (
        f'<polygon points="548,740 980,740 980,1090 560,1090" fill="{HEX_DARK}" stroke="rgba(255,255,255,0.25)" stroke-width="5"/>'
        f'<polygon points="548,740 980,740 980,830 552,830" fill="{HEX_CRUST}"/>'
        f'<line x1="555" y1="940" x2="980" y2="940" stroke="rgba(255,255,255,0.16)" stroke-width="6"/>'
    ))
    # Rift crack line down the center
    s.add(f'<path id="{s.id("rift")}" d="M540 730 L532 840 L548 950 L536 1095" fill="none" stroke="{HEX_YEL}" stroke-width="10" '
          f'stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="400" stroke-dashoffset="400" {s.glow}/>')
    # Opposing drift arrows
    s.arrow("arrL", 430, 670, 210, 670, YEL, 10)
    s.arrow("arrR", 650, 670, 870, 670, YEL, 10)
    s.counter("rate", 540, 560, 3, at=0.5, dur=max(1.2, d * 0.55), suffix=" cm/yr", size=78, color=YEL, decimals=0)

    s.enter("mantle", {"opacity": 0, "y": 30}, at=0.0, dur=0.4)
    s.enter("plateL", {"x": -40}, at=0.05, dur=0.4)
    s.enter("plateR", {"x": 40}, at=0.05, dur=0.4)
    s.draw("rift", 400, at=0.35, dur=0.55)
    s.enter("arrL", {"x": 30}, at=0.7, dur=0.4)
    s.enter("arrR", {"x": -30}, at=0.7, dur=0.4)
    # Plates slowly drift apart
    s.to("plateL", {"x": -48}, at=0.8, dur=max(1.5, d - 0.9), ease="power1.out")
    s.to("plateR", {"x": 48}, at=0.8, dur=max(1.5, d - 0.9), ease="power1.out")
    s.loop("mantle", {"opacity": 0.65}, 0.8, at=0.6)
    s.loop("arrL", {"x": -14}, 0.7, at=1.2)
    s.loop("arrR", {"x": 14}, 0.7, at=1.2)
    return s.build()


def scene_2(p, d, a, sc):
    """4-9s RELATABLE_CONNECTION
    VO: That's about as fast as your fingernails grow, so you never feel it.
    Direction: Side-by-side scale bar comparing a drifting tectonic plate edge to a growing fingernail, both advancing at `3 cm/yr`.
    """
    s = Scene(p, d, a)
    # Center divider
    s.add('<line x1="540" y1="480" x2="540" y2="1280" stroke="rgba(255,255,255,0.18)" stroke-width="4" stroke-dasharray="14 12"/>')
    s.text("lblL", 300, 520, "PLATE", 48, BLUE, 900)
    s.text("lblR", 780, 520, "FINGERNAIL", 48, YEL, 900)

    # Scale tracks (vertical tracks from y=1120 up to y=640, 480px = 3 cm)
    for cx, col in ((300, HEX_BLUE), (780, HEX_YEL)):
        s.add(f'<rect x="{cx - 12}" y="640" width="24" height="480" rx="12" fill="rgba(255,255,255,0.1)"/>')
        for step in range(4):
            yy = 1120 - step * 160
            s.add(f'<line x1="{cx - 45}" y1="{yy}" x2="{cx + 45}" y2="{yy}" stroke="rgba(255,255,255,0.45)" stroke-width="5"/>')

    # Left: tectonic plate block rising along the scale
    s.add(f'<rect id="{s.id("pbar")}" x="210" y="640" width="180" height="480" rx="18" fill="rgba(56,189,248,0.28)" stroke="{HEX_BLUE}" stroke-width="6"/>')
    s.set("pbar", {"scaleY": 0.04, "transformOrigin": "50% 100%"}, 0)
    s.group("pedge", (
        f'<polygon points="180,1095 420,1095 405,1145 195,1145" fill="{HEX_CRUST}" stroke="#fff" stroke-width="5"/>'
    ))

    # Right: finger + growing fingernail rising at exact same rate
    s.add(f'<rect id="{s.id("nbar")}" x="690" y="640" width="180" height="480" rx="18" fill="rgba(250,204,21,0.22)" stroke="{HEX_YEL}" stroke-width="6"/>')
    s.set("nbar", {"scaleY": 0.04, "transformOrigin": "50% 100%"}, 0)
    s.group("finger", (
        '<rect x="720" y="1115" width="120" height="170" rx="56" fill="#eab38f" stroke="#fff" stroke-width="5"/>'
        '<rect x="740" y="1125" width="80" height="64" rx="26" fill="#fde68a" opacity="0.9"/>'
    ))

    # Shared 3 cm/yr counter at bottom
    s.counter("cm", 540, 1365, 3, at=0.4, dur=max(1.8, d * 0.65), suffix=" cm/yr", size=72, color=WHITE, decimals=0)

    dur_move = max(1.8, d * 0.65)
    s.enter("lblL", {"y": -20}, at=0.05, dur=0.4)
    s.enter("lblR", {"y": -20}, at=0.1, dur=0.4)
    s.to("pbar", {"scaleY": 1, "transformOrigin": "50% 100%"}, at=0.4, dur=dur_move, ease="none")
    s.to("nbar", {"scaleY": 1, "transformOrigin": "50% 100%"}, at=0.4, dur=dur_move, ease="none")
    s.to("pedge", {"y": -480}, at=0.4, dur=dur_move, ease="none")
    s.to("finger", {"y": -480}, at=0.4, dur=dur_move, ease="none")
    # Gentle pulse when both hit 3 cm together
    s.loop("pbar", {"opacity": 0.7}, 0.6, at=0.4 + dur_move)
    s.loop("nbar", {"opacity": 0.7}, 0.6, at=0.4 + dur_move)
    return s.build()


def scene_3(p, d, a, sc):
    """9-14s CURIOSITY_BUILD_UP
    VO: So if Earth moves that slowly, how can it suddenly shatter whole cities?
    Direction: Camera zooms into a locked fault line beneath a city skyline as red stress arrows build up underground.
    """
    s = Scene(p, d, a)
    # Entire world group for smooth camera zoom
    skyline = (
        '<rect x="160" y="610" width="90" height="190" rx="6" fill="#1e293b" stroke="rgba(255,255,255,0.4)" stroke-width="4"/>'
        '<rect x="275" y="530" width="110" height="270" rx="6" fill="#1e293b" stroke="rgba(255,255,255,0.4)" stroke-width="4"/>'
        '<rect x="410" y="580" width="95" height="220" rx="6" fill="#1e293b" stroke="rgba(255,255,255,0.4)" stroke-width="4"/>'
        '<rect x="530" y="500" width="120" height="300" rx="6" fill="#1e293b" stroke="rgba(255,255,255,0.4)" stroke-width="4"/>'
        '<rect x="675" y="570" width="100" height="230" rx="6" fill="#1e293b" stroke="rgba(255,255,255,0.4)" stroke-width="4"/>'
        '<rect x="800" y="625" width="95" height="175" rx="6" fill="#1e293b" stroke="rgba(255,255,255,0.4)" stroke-width="4"/>'
        '<rect x="300" y="560" width="22" height="26" fill="#facc15"/><rect x="338" y="560" width="22" height="26" fill="#facc15"/>'
        '<rect x="558" y="535" width="24" height="28" fill="#facc15"/><rect x="600" y="535" width="24" height="28" fill="#facc15"/>'
        '<rect x="558" y="585" width="24" height="28" fill="#facc15"/><rect x="600" y="585" width="24" height="28" fill="#facc15"/>'
    )
    underground = (
        f'<polygon points="90,800 620,800 450,1320 90,1320" fill="{HEX_DARK}" stroke="rgba(255,255,255,0.22)" stroke-width="5"/>'
        f'<polygon points="620,800 990,800 990,1320 450,1320" fill="#1e293b" stroke="rgba(255,255,255,0.22)" stroke-width="5"/>'
        '<line x1="90" y1="800" x2="990" y2="800" stroke="#94a3b8" stroke-width="8"/>'
        f'<line id="{s.id("fline")}" x1="620" y1="800" x2="450" y2="1320" stroke="{HEX_RED}" stroke-width="10" stroke-linecap="round" {s.glow}/>'
    )
    s.group("world", skyline + underground)
    # Red stress arrows underground
    s.arrow("sa1", 190, 960, 440, 960, RED, 12)
    s.arrow("sa2", 160, 1130, 390, 1130, RED, 12)
    s.arrow("sa3", 890, 960, 640, 960, RED, 12)
    s.arrow("sa4", 860, 1130, 590, 1130, RED, 12)
    s.text("qmark", 540, 1050, "?", 110, YEL, 900)

    s.enter("world", {"opacity": 0, "y": 30}, at=0.0, dur=0.45)
    # Camera zooms into the locked fault beneath the city
    s.to("world", {"scale": 1.28, "svgOrigin": "540 980"}, at=0.4, dur=max(1.8, d * 0.75), ease="power2.inOut")
    for idx, key in enumerate(("sa1", "sa3", "sa2", "sa4")):
        t0 = 0.55 + idx * 0.3
        s.enter(key, {"scale": 0.2, "opacity": 0, "svgOrigin": "540 1045"}, at=t0, dur=0.45, ease="back.out(2)")
        s.loop(key, {"scale": 1.08}, 0.55, at=t0 + 0.5)
    s.enter("qmark", {"scale": 0.3, "svgOrigin": "540 1050"}, at=d * 0.55, dur=0.4, ease="back.out(3)")
    s.loop("fline", {"opacity": 0.45}, 0.35, at=d * 0.45)
    return s.build()


def scene_4(p, d, a, sc):
    """14-23s CORE_EXPLANATION
    VO: Where two plates meet at a fault, jagged rock edges lock tight. Yet the plates keep pushing, bending the rock like a spring.
    Direction: Jagged rock teeth along the fault snag together while surrounding plates push inward, bending the rock layers like a compressed spring.
    """
    s = Scene(p, d, a)
    # Left rock block with jagged teeth at x=540
    left_poly = "100,560 520,560 565,640 515,720 570,800 515,880 570,960 515,1040 565,1120 520,1200 100,1200"
    right_poly = "520,560 980,560 980,1200 520,1200 565,1120 515,1040 570,960 515,880 570,800 515,720 565,640"
    s.add(f'<polygon id="{s.id("blkL")}" points="{left_poly}" fill="{HEX_DARK}" stroke="rgba(255,255,255,0.35)" stroke-width="5"/>')
    s.add(f'<polygon id="{s.id("blkR")}" points="{right_poly}" fill="#1e293b" stroke="rgba(255,255,255,0.35)" stroke-width="5"/>')

    # Rock strata lines that bend like a spring while teeth stay locked
    strata_y = [660, 790, 920, 1050]
    for i, yy in enumerate(strata_y):
        s.add(f'<path id="{s.id(f"stL{i}")}" d="M125 {yy} Q320 {yy} 525 {yy}" fill="none" stroke="{HEX_BLUE}" stroke-width="8" stroke-linecap="round"/>')
        s.add(f'<path id="{s.id(f"stR{i}")}" d="M555 {yy} Q760 {yy} 955 {yy}" fill="none" stroke="{HEX_BLUE}" stroke-width="8" stroke-linecap="round"/>')

    # Glowing strain core at the locked teeth
    s.add(f'<ellipse id="{s.id("strain")}" cx="540" cy="880" rx="58" ry="240" fill="rgba(239,68,68,0.0)" stroke="{HEX_RED}" stroke-width="6" opacity="0" {s.glow}/>')
    s.arrow("pushL", 70, 880, 195, 880, ORANGE, 12)
    s.arrow("pushR", 1010, 880, 885, 880, ORANGE, 12)
    s.text("locklbl", 540, 490, "LOCKED FAULT", 46, YEL, 900)

    s.enter("blkL", {"x": -60}, at=0.05, dur=0.5)
    s.enter("blkR", {"x": 60}, at=0.05, dur=0.5)
    s.enter("locklbl", {"y": -20}, at=0.3, dur=0.4)
    s.enter("pushL", {"x": -40}, at=0.8, dur=0.4)
    s.enter("pushR", {"x": 40}, at=0.8, dur=0.4)

    # Bend rock layers like a compressed spring over d * 0.55
    bend_start = 1.2
    bend_dur = max(2.0, d * 0.55)
    for i, yy in enumerate(strata_y):
        s.to(f"stL{i}", {"attr": {"d": f"M155 {yy} Q340 {yy - 95} 525 {yy}"}, "stroke": HEX_RED},
             at=bend_start, dur=bend_dur, ease="power2.inOut")
        s.to(f"stR{i}", {"attr": {"d": f"M555 {yy} Q740 {yy + 95} 925 {yy}"}, "stroke": HEX_RED},
             at=bend_start, dur=bend_dur, ease="power2.inOut")

    s.from_to("strain", {"opacity": 0, "scale": 0.6, "svgOrigin": "540 880"},
              {"opacity": 0.85, "scale": 1.15, "fill": "rgba(239,68,68,0.28)", "svgOrigin": "540 880"},
              at=bend_start + 0.4, dur=bend_dur * 0.85)
    # Tense vibration at peak compression
    s.loop("strain", {"x": 5}, 0.1, at=bend_start + bend_dur * 0.7)
    s.loop("pushL", {"x": 14}, 0.5, at=bend_start + 0.3)
    s.loop("pushR", {"x": -14}, 0.5, at=bend_start + 0.3)
    return s.build()


def scene_5(p, d, a, sc):
    """23-29s THE_BIG_REVEAL
    VO: But here's the twist—the rock finally snaps. All that stored energy erupts outward as seismic waves.
    Direction: The locked fault teeth violently snap and slip, launching expanding concentric seismic wave rings from the underground focus to the surface.
    """
    s = Scene(p, d, a)
    # Ground surface + small buildings at y=540
    s.add('<line x1="80" y1="540" x2="1000" y2="540" stroke="#94a3b8" stroke-width="8"/>')
    s.group("surf", (
        '<rect x="260" y="450" width="70" height="90" rx="4" fill="#334155" stroke="#fff" stroke-width="3"/>'
        '<rect x="500" y="420" width="85" height="120" rx="4" fill="#334155" stroke="#fff" stroke-width="3"/>'
        '<rect x="730" y="460" width="65" height="80" rx="4" fill="#334155" stroke="#fff" stroke-width="3"/>'
    ))

    # Left & right rock plates around focus (540, 1020)
    s.group("snapL", (
        f'<polygon points="100,540 532,540 532,1340 100,1340" fill="{HEX_DARK}" stroke="rgba(255,255,255,0.28)" stroke-width="4"/>'
        f'<path id="{s.id("sbL")}" d="M130 920 Q330 830 522 920" fill="none" stroke="{HEX_RED}" stroke-width="9" stroke-linecap="round"/>'
    ))
    s.group("snapR", (
        f'<polygon points="548,540 980,540 980,1340 548,1340" fill="#1e293b" stroke="rgba(255,255,255,0.28)" stroke-width="4"/>'
        f'<path id="{s.id("sbR")}" d="M558 920 Q750 1010 950 920" fill="none" stroke="{HEX_RED}" stroke-width="9" stroke-linecap="round"/>'
    ))

    # Focus flash + 5 concentric seismic wave rings
    s.add(f'<circle id="{s.id("focus")}" cx="540" cy="1020" r="24" fill="{HEX_YEL}" {s.glow}/>')
    for i in range(5):
        col = HEX_YEL if i % 2 == 0 else HEX_RED
        s.add(f'<circle id="{s.id(f"w{i}")}" cx="540" cy="1020" r="90" fill="none" stroke="{col}" stroke-width="10" opacity="0"/>')

    snap_at = 0.65
    # Snap & slip
    s.to("snapL", {"y": -55, "x": -14}, at=snap_at, dur=0.22, ease="back.out(2)")
    s.to("snapR", {"y": 55, "x": 14}, at=snap_at, dur=0.22, ease="back.out(2)")
    s.to("sbL", {"attr": {"d": "M130 920 Q330 920 522 920"}, "stroke": HEX_BLUE}, at=snap_at, dur=0.28)
    s.to("sbR", {"attr": {"d": "M558 920 Q750 920 950 920"}, "stroke": HEX_BLUE}, at=snap_at, dur=0.28)
    s.from_to("focus", {"scale": 0.4, "svgOrigin": "540 1020"}, {"scale": 2.2, "svgOrigin": "540 1020"}, at=snap_at, dur=0.25)

    # Expanding concentric wave rings from underground focus to surface
    for i in range(5):
        wt = snap_at + 0.08 + i * 0.42
        s.from_to(f"w{i}", {"scale": 0.25, "opacity": 0.95, "svgOrigin": "540 1020"},
                  {"scale": 6.2, "opacity": 0, "svgOrigin": "540 1020"}, at=wt, dur=1.8, ease="power1.out")

    # Surface buildings shake when waves arrive
    s.loop("surf", {"x": 12, "y": -8}, 0.09, at=snap_at + 0.65, until=d)
    return s.build()


def scene_6(p, d, a, sc):
    """29-34s REAL_WORLD_APPLICATION
    VO: Fast P-waves hit first as a jolt, then slower surface waves roll the ground.
    Direction: Fast `6 km/s` P-wave pulses race ahead to jolt a building, followed by slower, larger surface waves rolling the ground beneath it.
    """
    s = Scene(p, d, a)
    # Epicenter origin on left, ground surface at y=920, building on right
    s.add(f'<path id="{s.id("ground")}" d="M80 920 Q280 920 480 920 T880 920 L1000 920" fill="none" stroke="#94a3b8" stroke-width="10" stroke-linecap="round"/>')
    s.add(f'<circle id="{s.id("src")}" cx="150" cy="920" r="24" fill="{HEX_YEL}" {s.glow}/>')
    s.group("bldg", (
        '<rect x="740" y="560" width="170" height="360" rx="10" fill="#1e293b" stroke="#fff" stroke-width="6"/>'
        '<rect x="772" y="605" width="38" height="44" fill="#38bdf8"/>'
        '<rect x="840" y="605" width="38" height="44" fill="#38bdf8"/>'
        '<rect x="772" y="685" width="38" height="44" fill="#38bdf8"/>'
        '<rect x="840" y="685" width="38" height="44" fill="#38bdf8"/>'
        '<rect x="772" y="765" width="38" height="44" fill="#38bdf8"/>'
        '<rect x="840" y="765" width="38" height="44" fill="#38bdf8"/>'
    ))

    # Fast P-wave pulse arcs (6 km/s)
    s.text("plbl", 340, 560, "P-WAVE 6 km/s", 44, BLUE, 900)
    s.add(f'<path id="{s.id("pw1")}" d="M180 790 Q225 920 180 1050" fill="none" stroke="{HEX_BLUE}" stroke-width="12" stroke-linecap="round" opacity="0"/>')
    s.add(f'<path id="{s.id("pw2")}" d="M220 760 Q275 920 220 1080" fill="none" stroke="{HEX_BLUE}" stroke-width="8" stroke-linecap="round" opacity="0"/>')

    # Slower surface wave label + rolling ground pulse
    s.text("slbl", 340, 1180, "SURFACE WAVE", 44, RED, 900)
    s.add(f'<path id="{s.id("swave")}" d="M150 920 Q230 810 310 920 T470 920" fill="none" stroke="{HEX_RED}" stroke-width="14" stroke-linecap="round" opacity="0" {s.glow}/>')

    s.enter("bldg", {"y": 30}, at=0.05, dur=0.35)
    s.enter("plbl", {"x": -30}, at=0.15, dur=0.35)
    # Fast P-wave races across in 0.85s
    s.from_to("pw1", {"x": 0, "opacity": 1}, {"x": 580, "opacity": 0.2}, at=0.3, dur=0.85, ease="power1.in")
    s.from_to("pw2", {"x": 0, "opacity": 0.9}, {"x": 580, "opacity": 0.1}, at=0.38, dur=0.85, ease="power1.in")
    # Sharp jolt when P-wave hits building
    s.from_to("bldg", {"y": 0}, {"y": -26, "repeat": 3, "yoyo": True}, at=1.1, dur=0.08, ease="none")

    # Slower, larger surface wave rolls across the ground
    sw_at = 1.45
    sw_dur = max(1.6, d - sw_at - 0.3)
    s.enter("slbl", {"y": 20}, at=sw_at, dur=0.4)
    s.from_to("swave", {"x": 0, "opacity": 0.95}, {"x": 450, "opacity": 0.95}, at=sw_at, dur=sw_dur, ease="sine.inOut")
    s.to("ground", {"attr": {"d": "M80 920 Q280 850 480 920 T880 920 L1000 920"}, "stroke": HEX_RED}, at=sw_at + 0.2, dur=0.5)
    s.loop("ground", {"attr": {"d": "M80 920 Q280 990 480 920 T880 920 L1000 920"}}, 0.45, at=sw_at + 0.7, until=d)
    # Building sways/rolls with the surface wave
    s.loop("bldg", {"rotation": 6, "y": -14, "svgOrigin": "825 920"}, 0.42, at=sw_at + 0.5, until=d)
    return s.build()


def scene_7(p, d, a, sc):
    """34-38s STRONG_CLOSING
    VO: Slow drift loads the fault; one snap shakes the ground. Next: tsunamis.
    Direction: Next-episode card.
    """
    s = Scene(p, d, a)
    s.add(f'<rect id="{s.id("card")}" x="140" y="540" width="800" height="660" rx="44" fill="rgba(15,23,42,0.88)" stroke="{HEX_BLUE}" stroke-width="8" {s.glow}/>')
    s.text("nxt", 540, 670, "NEXT EPISODE", 40, YEL, 800)
    s.text("ttl", 540, 790, "TSUNAMIS", 86, WHITE, 900)
    s.add(f'<path id="{s.id("wave")}" d="M210 1030 Q375 930 540 1030 T870 1030" fill="none" stroke="{HEX_BLUE}" stroke-width="18" stroke-linecap="round" {s.glow}/>')
    s.add(f'<path id="{s.id("wave2")}" d="M240 1095 Q390 1020 540 1095 T840 1095" fill="none" stroke="rgba(56,189,248,0.55)" stroke-width="12" stroke-linecap="round"/>')

    s.enter("card", {"scale": 0.9, "svgOrigin": "540 870"}, at=0.05, dur=0.45, ease="back.out(1.7)")
    s.enter("nxt", {"y": -20}, at=0.2, dur=0.35)
    s.enter("ttl", {"scale": 0.85, "svgOrigin": "540 790"}, at=0.3, dur=0.45, ease="back.out(2)")
    s.enter("wave", {"scaleX": 0.2, "svgOrigin": "540 1030"}, at=0.4, dur=0.5)
    s.enter("wave2", {"scaleX": 0.2, "svgOrigin": "540 1095"}, at=0.5, dur=0.5)
    s.loop("wave", {"attr": {"d": "M210 1030 Q375 1120 540 1030 T870 1030"}}, 0.85, at=0.9, until=d)
    s.loop("wave2", {"attr": {"d": "M240 1095 Q390 1165 540 1095 T840 1095"}}, 0.85, at=1.0, until=d)
    return s.build()
