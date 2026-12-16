"""Bespoke animations for clip-custom-smx8z6q9j: Why the Continents Collide

One function per scene, written from that scene's visual direction. Kit and rules: engine/visuals/kit.py
"""
from engine.visuals.kit import BLUE, GREEN, ORANGE, RED, WHITE, YEL, Scene, math  # noqa: F401

SLATE = "#475569"
GRANITE = "#64748b"
CRUST_TOP = "#94a3b8"
MANTLE_ORG = "#ea580c"
MANTLE_RED = "#dc2626"
OCEAN_BLUE = "#38bdf8"
SLAB_BLUE = "#1e3a8a"
GOLD = "#facc15"


def scene_1(p, d, a, sc):
    """0-4s HOOK
    VO: Mount Everest is not done growing—two continents are still crashing right underneath it.
    Direction: Two continental crust blocks slide toward each other while the mountain peak between them pushes upward by `4 mm/year`.
    """
    s = Scene(p, d, a)
    # Subtle horizon / crust base line
    s.add('<line x1="80" y1="1260" x2="1000" y2="1260" stroke="rgba(255,255,255,0.18)" stroke-width="4"/>')

    # Central Mount Everest peak (grows upward as blocks crash)
    s.add(
        f'<g id="{s.id("everest")}">'
        f'<polygon points="340,1260 540,720 740,1260" fill="#475569" stroke="rgba(255,255,255,0.5)" stroke-width="6" stroke-linejoin="round"/>'
        f'<polygon points="460,936 540,720 620,936 585,910 540,948 495,910" fill="#f8fafc"/>'
        f'<polygon points="540,720 740,1260 540,1260" fill="rgba(15,23,42,0.28)"/>'
        f'</g>'
    )
    s.set("everest", {"scaleY": 0.48, "transformOrigin": "50% 100%"}, 0)

    # Left & right continental crust blocks sliding inward
    s.add(
        f'<g id="{s.id("crust-l")}">'
        f'<rect x="60" y="1090" width="380" height="170" rx="18" fill="{GRANITE}" stroke="#cbd5e1" stroke-width="6"/>'
        f'<rect x="60" y="1090" width="380" height="44" rx="14" fill="{CRUST_TOP}"/>'
        f'<line x1="90" y1="1185" x2="410" y2="1185" stroke="rgba(255,255,255,0.25)" stroke-width="5" stroke-dasharray="18 12"/>'
        f'</g>'
    )
    s.add(
        f'<g id="{s.id("crust-r")}">'
        f'<rect x="640" y="1090" width="380" height="170" rx="18" fill="{GRANITE}" stroke="#cbd5e1" stroke-width="6"/>'
        f'<rect x="640" y="1090" width="380" height="44" rx="14" fill="{CRUST_TOP}"/>'
        f'<line x1="670" y1="1185" x2="990" y2="1185" stroke="rgba(255,255,255,0.25)" stroke-width="5" stroke-dasharray="18 12"/>'
        f'</g>'
    )

    # Force arrows
    s.arrow("arr-l", 150, 1020, 340, 1020, YEL, width=10)
    s.arrow("arr-r", 930, 1020, 740, 1020, YEL, width=10)
    s.arrow("arr-up", 540, 700, 540, 580, ORANGE, width=10)

    # Labels & 4 mm/year counter
    s.text("lbl", 540, 495, "Everest Uplift", 42, WHITE, 800)
    s.counter("rate", 540, 565, 4, at=0.35, dur=max(1.2, d * 0.65), prefix="+", suffix=" mm/year", size=64, color=YEL)

    # Collision shock ring
    s.add(f'<circle id="{s.id("ring")}" cx="540" cy="1160" r="36" fill="none" stroke="{GOLD}" stroke-width="7" opacity="0"/>')

    # Animation timeline
    s.enter("crust-l", {"x": -90}, at=0.05, dur=0.5)
    s.enter("crust-r", {"x": 90}, at=0.05, dur=0.5)
    s.enter("arr-l", {"x": -40}, at=0.25, dur=0.4)
    s.enter("arr-r", {"x": 40}, at=0.25, dur=0.4)
    s.enter("arr-up", {"y": 30}, at=0.4, dur=0.4)
    s.enter("lbl", {"y": -20}, at=0.15, dur=0.4)

    # Continuous crushing inward + peak rising
    s.to("crust-l", {"x": 75}, at=0.55, dur=max(1.5, d - 0.7), ease="power1.inOut")
    s.to("crust-r", {"x": -75}, at=0.55, dur=max(1.5, d - 0.7), ease="power1.inOut")
    s.to("everest", {"scaleY": 1.06, "transformOrigin": "50% 100%"}, at=0.55, dur=max(1.5, d - 0.7), ease="power2.out")
    s.from_to("ring", {"scale": 0.4, "opacity": 0.9, "svgOrigin": "540 1160"}, {"scale": 3.0, "opacity": 0, "svgOrigin": "540 1160"}, at=0.8, dur=0.9, ease="power2.out")
    s.loop("arr-up", {"y": -14}, 0.55, at=0.9)
    return s.build()


def scene_2(p, d, a, sc):
    """4-9s RELATABLE_CONNECTION
    VO: Look at your fingernails. Continents drift across Earth at that exact same speed.
    Direction: A fingernail grows forward alongside a tectonic plate gliding at `3 cm/year` across a scale bar.
    """
    s = Scene(p, d, a)
    s.define(
        f'<clipPath id="{s.id("nail-clip")}"><rect x="290" y="575" width="550" height="150" rx="20"/></clipPath>'
    )

    # Top: Fingernail growing forward
    s.text("lbl-nail", 260, 520, "Fingernail", 40, WHITE, 800)
    s.add(
        # Finger silhouette
        '<rect x="120" y="555" width="380" height="190" rx="95" fill="#d6a584" stroke="rgba(255,255,255,0.45)" stroke-width="5"/>'
        # Nail bed
        '<rect x="290" y="580" width="170" height="140" rx="45" fill="#f3d5c0" stroke="#c08463" stroke-width="4"/>'
        # Growing nail tip (stays attached to nail bed and extends rightward)
        f'<g clip-path="url(#{s.id("nail-clip")})">'
        f'<rect id="{s.id("nail-tip")}" x="290" y="580" width="440" height="140" rx="45" fill="#fef3c7" stroke="#fde68a" stroke-width="4"/>'
        '</g>'
    )
    s.set("nail-tip", {"scaleX": 0.38, "transformOrigin": "0% 50%"}, 0)

    # Middle: Shared 3 cm/year scale bar
    s.add(
        '<rect x="240" y="895" width="600" height="18" rx="9" fill="rgba(255,255,255,0.14)"/>'
        f'<rect id="{s.id("scale-fill")}" x="240" y="895" width="600" height="18" rx="9" fill="{GOLD}" {s.glow}/>'
    )
    for idx, tx in enumerate((240, 440, 640, 840)):
        s.add(f'<line x1="{tx}" y1="875" x2="{tx}" y2="935" stroke="#fff" stroke-width="5"/>')
        s.text(f"tk{idx}", tx, 985, f"{idx} cm", 34, WHITE, 700)
    s.set("scale-fill", {"scaleX": 0.02, "transformOrigin": "0% 50%"}, 0)

    # Bottom: Tectonic plate gliding at the exact same speed
    s.text("lbl-plate", 260, 1085, "Tectonic Plate", 40, BLUE, 800)
    s.add(
        '<line x1="120" y1="1330" x2="960" y2="1330" stroke="rgba(234,88,12,0.45)" stroke-width="10" stroke-linecap="round"/>'
        f'<g id="{s.id("plate")}">'
        f'<polygon points="150,1150 450,1150 475,1235 445,1315 150,1315" fill="{SLATE}" stroke="#93c5fd" stroke-width="6" stroke-linejoin="round"/>'
        f'<rect x="150" y="1150" width="305" height="38" rx="8" fill="{CRUST_TOP}"/>'
        f'<path d="M190 1240 H410" stroke="rgba(255,255,255,0.28)" stroke-width="6" stroke-dasharray="16 12"/>'
        f'</g>'
    )

    s.counter("speed", 540, 825, 3, at=0.5, dur=max(1.8, d * 0.68), suffix=" cm/year", size=64, color=YEL)

    # Synchronized motion
    s.enter("lbl-nail", {"x": -30}, at=0.1, dur=0.4)
    s.enter("lbl-plate", {"x": -30}, at=0.2, dur=0.4)
    move_dur = max(1.8, d * 0.68)
    s.to("nail-tip", {"scaleX": 1.0, "transformOrigin": "0% 50%"}, at=0.5, dur=move_dur, ease="none")
    s.to("plate", {"x": 260}, at=0.5, dur=move_dur, ease="none")
    s.to("scale-fill", {"scaleX": 1.0, "transformOrigin": "0% 50%"}, at=0.5, dur=move_dur, ease="none")
    s.loop("lbl-plate", {"opacity": 0.75}, 0.8, at=0.8)
    return s.build()


def scene_3(p, d, a, sc):
    """9-14s CURIOSITY_BUILD_UP
    VO: They seem like solid, unmoving rock. So what giant engine actually shoves whole continents together?
    Direction: A cutaway of Earth's upper layers shows rigid continental plates resting over glowing orange mantle convection currents.
    """
    s = Scene(p, d, a)
    s.define(
        f'<linearGradient id="{s.id("mantle-grad")}" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0%" stop-color="#f97316" stop-opacity="0.9"/>'
        f'<stop offset="100%" stop-color="#991b1b" stop-opacity="0.95"/>'
        f'</linearGradient>'
    )

    # Mantle cutaway chamber
    s.add(
        f'<rect id="{s.id("mantle")}" x="100" y="790" width="880" height="530" rx="28" fill="url(#{s.id("mantle-grad")})" '
        f'stroke="rgba(251,146,60,0.65)" stroke-width="6"/>'
    )

    # Rigid continental plates resting on top
    s.add(
        f'<g id="{s.id("pl-l")}">'
        f'<rect x="115" y="655" width="405" height="135" rx="14" fill="{SLATE}" stroke="#cbd5e1" stroke-width="6"/>'
        f'<rect x="115" y="655" width="405" height="36" rx="10" fill="{CRUST_TOP}"/>'
        f'</g>'
        f'<g id="{s.id("pl-r")}">'
        f'<rect x="560" y="655" width="405" height="135" rx="14" fill="{SLATE}" stroke="#cbd5e1" stroke-width="6"/>'
        f'<rect x="560" y="655" width="405" height="36" rx="10" fill="{CRUST_TOP}"/>'
        f'</g>'
    )

    # Glowing orange mantle convection loops (left clockwise, right counter-clockwise)
    s.add(
        f'<g id="{s.id("conv-l")}" {s.glow}>'
        f'<ellipse cx="320" cy="1055" rx="135" ry="155" fill="none" stroke="{GOLD}" stroke-width="14" stroke-dasharray="56 34"/>'
        f'<polygon points="320,882 356,900 320,918" fill="{GOLD}"/>'
        f'<polygon points="320,1228 284,1210 320,1192" fill="{GOLD}"/>'
        f'</g>'
        f'<g id="{s.id("conv-r")}" {s.glow}>'
        f'<ellipse cx="760" cy="1055" rx="135" ry="155" fill="none" stroke="{GOLD}" stroke-width="14" stroke-dasharray="56 34"/>'
        f'<polygon points="760,882 724,900 760,918" fill="{GOLD}"/>'
        f'<polygon points="760,1228 796,1210 760,1192" fill="{GOLD}"/>'
        f'</g>'
    )

    # Labels & curiosity icon
    s.text("lbl-crust", 540, 595, "Rigid Plates", 42, WHITE, 800)
    s.text("lbl-mantle", 540, 1385, "Mantle Convection", 42, ORANGE, 800)
    s.icon("search", "q", 540, 1055, 110, WHITE)

    s.enter("pl-l", {"y": -40}, at=0.1, dur=0.5)
    s.enter("pl-r", {"y": -40}, at=0.1, dur=0.5)
    s.enter("mantle", {"opacity": 0}, at=0.3, dur=0.5)
    s.enter("conv-l", {"scale": 0.4, "svgOrigin": "320 1055"}, at=0.7, dur=0.6)
    s.enter("conv-r", {"scale": 0.4, "svgOrigin": "760 1055"}, at=0.7, dur=0.6)
    s.enter("q", {"scale": 0.2, "svgOrigin": "540 1055"}, at=1.1, dur=0.45, ease="back.out(2.5)")

    # Convection currents spin and nudge the plates inward
    spin_dur = max(1.6, d - 1.0)
    s.to("conv-l", {"rotation": 180, "svgOrigin": "320 1055"}, at=0.9, dur=spin_dur, ease="none")
    s.to("conv-r", {"rotation": -180, "svgOrigin": "760 1055"}, at=0.9, dur=spin_dur, ease="none")
    s.to("pl-l", {"x": 28}, at=1.2, dur=max(1.2, d - 1.4), ease="power1.inOut")
    s.to("pl-r", {"x": -28}, at=1.2, dur=max(1.2, d - 1.4), ease="power1.inOut")
    s.loop("q", {"scale": 1.12, "svgOrigin": "540 1055"}, 0.7, at=1.6)
    return s.build()


def scene_4(p, d, a, sc):
    """14-23s CORE_EXPLANATION
    VO: Earth's crust is broken into giant plates resting on hot, slowly flowing rock. Cold ocean floor sinks at deep trenches, pulling the attached continents behind it.
    Direction: A dense oceanic plate bends downward into a deep trench at `60°`, pulling the trailing continental plate across the mantle.
    """
    s = Scene(p, d, a)
    s.define(
        f'<linearGradient id="{s.id("hot-rock")}" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0%" stop-color="#ea580c" stop-opacity="0.75"/>'
        f'<stop offset="100%" stop-color="#7f1d1d" stop-opacity="0.95"/>'
        f'</linearGradient>'
    )

    # Hot flowing mantle below
    s.add(f'<rect x="70" y="790" width="940" height="580" rx="28" fill="url(#{s.id("hot-rock")})"/>')
    # Ocean water above the oceanic crust & trench
    s.add(f'<path d="M290 660 H990 V770 L710 770 L640 855 L575 770 H290 Z" fill="rgba(56,189,248,0.28)"/>')

    # Right overriding plate (creates the deep trench)
    s.add(
        f'<polygon points="650,745 1000,745 1000,825 695,825" fill="{SLATE}" stroke="#cbd5e1" stroke-width="5" stroke-linejoin="round"/>'
    )

    # Moving plate assembly: trailing continent + dense oceanic plate + 60° sinking slab
    s.add(
        f'<g id="{s.id("plate-sys")}">'
        # Trailing continental crust
        f'<rect x="40" y="610" width="270" height="175" rx="16" fill="{GRANITE}" stroke="#e2e8f0" stroke-width="6"/>'
        f'<rect x="40" y="610" width="270" height="42" rx="12" fill="{CRUST_TOP}"/>'
        # Dense oceanic crust bending at 60° into the trench
        f'<path d="M300 730 H545 Q605 730 635 782 L820 1102 L752 1142 L578 840 Q555 795 510 795 H300 Z" '
        f'fill="{SLAB_BLUE}" stroke="#60a5fa" stroke-width="5" stroke-linejoin="round"/>'
        '</g>'
    )

    # 60° angle arc & label at the trench
    s.add(
        f'<line id="{s.id("ref-h")}" x1="600" y1="785" x2="770" y2="785" stroke="rgba(255,255,255,0.45)" stroke-width="4" stroke-dasharray="10 8"/>'
        f'<path id="{s.id("ang-arc")}" d="M720 785 A120 120 0 0 1 660 889" fill="none" stroke="{GOLD}" stroke-width="7" stroke-linecap="round"/>'
    )
    s.text("deg60", 815, 855, "60°", 58, YEL, 900)
    s.text("lbl-trench", 640, 610, "Deep Trench", 38, BLUE, 800)
    s.text("lbl-pull", 885, 1055, "Slab Pull", 38, YEL, 800)

    # Pull arrows along 60° slab + continental drag arrow
    s.arrow("pull-a", 725, 920, 815, 1075, YEL, width=9)
    s.arrow("drag-a", 130, 560, 310, 560, ORANGE, width=9)

    s.enter("lbl-trench", {"y": -20}, at=0.2, dur=0.5)
    s.enter("ref-h", {"opacity": 0}, at=0.6, dur=0.4)
    s.enter("ang-arc", {"scale": 0.4, "svgOrigin": "600 785"}, at=0.8, dur=0.5)
    s.enter("deg60", {"scale": 0.4, "svgOrigin": "775 865"}, at=1.0, dur=0.4, ease="back.out(2.5)")
    s.enter("pull-a", {"opacity": 0}, at=1.3, dur=0.4)
    s.enter("lbl-pull", {"x": 30}, at=1.4, dur=0.4)
    s.enter("drag-a", {"x": -40}, at=1.6, dur=0.4)

    # Continuous slab-pull slide: oceanic slab sinks along 60° vector, pulling continent right
    s.to("plate-sys", {"x": 85, "y": 55}, at=1.0, dur=max(2.5, d - 1.2), ease="power1.inOut")
    s.loop("pull-a", {"x": 18, "y": 31}, 0.7, at=1.8)
    s.loop("drag-a", {"x": 24}, 0.7, at=1.9)
    return s.build()


def scene_5(p, d, a, sc):
    """23-29s THE_BIG_REVEAL
    VO: But here's the twist—once the ocean vanishes, two light continents cannot sink. They crumple upward into mountains.
    Direction: Two buoyant continental blocks collide head-on as the ocean basin closes, folding rock layers upward into jagged peaks.
    """
    s = Scene(p, d, a)
    # Mantle floor
    s.add('<rect x="80" y="1210" width="920" height="170" rx="20" fill="rgba(234,88,12,0.5)"/>')

    # Shrinking ocean basin in the middle
    s.add(f'<rect id="{s.id("ocean")}" x="370" y="1030" width="340" height="120" rx="12" fill="{OCEAN_BLUE}" opacity="0.65"/>')

    # Folded mountain strata that buckle upward upon collision
    s.add(
        f'<g id="{s.id("peaks")}">'
        f'<polygon points="340,1210 445,870 530,1040 595,730 690,1020 755,890 830,1210" '
        f'fill="#64748b" stroke="#f8fafc" stroke-width="6" stroke-linejoin="round"/>'
        f'<path d="M390 1150 Q450 960 520 1110 Q595 830 675 1100 Q730 980 790 1150" '
        f'fill="none" stroke="{GOLD}" stroke-width="8" stroke-linecap="round"/>'
        f'<polygon points="545,850 595,730 645,850 595,825" fill="#f8fafc"/>'
        f'</g>'
    )
    s.set("peaks", {"scaleY": 0.04, "opacity": 0, "transformOrigin": "50% 100%"}, 0)

    # Two buoyant continental blocks
    s.add(
        f'<g id="{s.id("blk-l")}">'
        f'<rect x="70" y="1020" width="310" height="190" rx="18" fill="{GRANITE}" stroke="#e2e8f0" stroke-width="6"/>'
        f'<rect x="70" y="1020" width="310" height="44" rx="14" fill="{CRUST_TOP}"/>'
        f'</g>'
        f'<g id="{s.id("blk-r")}">'
        f'<rect x="700" y="1020" width="310" height="190" rx="18" fill="{GRANITE}" stroke="#e2e8f0" stroke-width="6"/>'
        f'<rect x="700" y="1020" width="310" height="44" rx="14" fill="{CRUST_TOP}"/>'
        f'</g>'
    )

    # Buoyancy arrows + impact ring
    s.arrow("buoy-l", 225, 995, 225, 875, GREEN, width=9)
    s.arrow("buoy-r", 855, 995, 855, 875, GREEN, width=9)
    s.text("lbl-buoy", 540, 560, "Too Buoyant", 46, YEL, 900)
    s.add(f'<circle id="{s.id("impact")}" cx="540" cy="1080" r="45" fill="none" stroke="{GOLD}" stroke-width="8" opacity="0"/>')

    # Phase 1: Ocean closes as continents rush together
    collide_t = max(1.3, d * 0.42)
    s.to("ocean", {"scaleX": 0.01, "opacity": 0, "transformOrigin": "50% 50%"}, at=0.25, dur=collide_t, ease="power2.in")
    s.to("blk-l", {"x": 145}, at=0.25, dur=collide_t, ease="power2.in")
    s.to("blk-r", {"x": -145}, at=0.25, dur=collide_t, ease="power2.in")

    # Phase 2: Collision & upward crumple
    hit = 0.25 + collide_t
    s.enter("lbl-buoy", {"y": 30}, at=hit * 0.7, dur=0.4)
    s.enter("buoy-l", {"y": 30}, at=hit * 0.8, dur=0.4)
    s.enter("buoy-r", {"y": 30}, at=hit * 0.8, dur=0.4)
    s.from_to("impact", {"scale": 0.4, "opacity": 1, "svgOrigin": "540 1080"}, {"scale": 3.4, "opacity": 0, "svgOrigin": "540 1080"}, at=hit, dur=0.7)
    s.from_to("peaks", {"scaleY": 0.08, "opacity": 1, "transformOrigin": "50% 100%"}, {"scaleY": 1.0, "opacity": 1, "transformOrigin": "50% 100%"}, at=hit, dur=max(1.2, d - hit - 0.2), ease="back.out(1.3)")
    s.loop("buoy-l", {"y": -14}, 0.55, at=hit + 0.3)
    s.loop("buoy-r", {"y": -14}, 0.55, at=hit + 0.3)
    return s.build()


def scene_6(p, d, a, sc):
    """29-34s REAL_WORLD_APPLICATION
    VO: Fifty million years ago, India slammed into Asia at five centimeters a year—and never stopped.
    Direction: A top-down map of the Indian plate sweeps northward into Eurasia over `50 million years`, raising the Himalayan arc.
    """
    s = Scene(p, d, a)

    # Top-down Eurasia landmass
    s.add(
        f'<path id="{s.id("eurasia")}" d="M100 500 Q340 460 560 510 Q800 470 980 540 L980 830 '
        f'Q770 905 550 885 Q320 910 100 815 Z" fill="{SLATE}" stroke="#cbd5e1" stroke-width="6"/>'
    )
    s.text("lbl-asia", 540, 670, "EURASIA", 48, WHITE, 900)

    # Indian plate starting south and sweeping northward
    s.add(
        f'<g id="{s.id("india")}">'
        f'<path d="M405 1100 Q540 1045 675 1100 L605 1355 Q540 1390 475 1355 Z" '
        f'fill="#3b82f6" stroke="#bfdbfe" stroke-width="6" stroke-linejoin="round"/>'
        f'<text x="540" y="1245" text-anchor="middle" fill="#fff" font-size="40" font-weight="900">INDIA</text>'
        f'</g>'
    )

    # Himalayan arc along the suture zone (revealed on impact)
    s.add(
        f'<path id="{s.id("him-arc")}" d="M335 845 Q540 935 745 845" fill="none" stroke="{GOLD}" '
        f'stroke-width="18" stroke-linecap="round" stroke-dasharray="480" stroke-dashoffset="480" {s.glow}/>'
    )
    s.text("lbl-him", 540, 795, "Himalayas", 40, YEL, 900)
    s.set("lbl-him", {"opacity": 0}, 0)

    # 50 million years counter & speed badge
    s.counter("mya", 260, 465, 50, at=0.2, dur=max(1.8, d * 0.65), suffix="M yrs", size=54, color=YEL)
    s.text("spd", 805, 465, "5 cm/year", 44, ORANGE, 800)
    s.arrow("north", 540, 1410, 540, 1290, YEL, width=10)

    # Sweep India northward into Eurasia
    impact_t = max(1.6, d * 0.55)
    s.enter("spd", {"opacity": 0}, at=0.2, dur=0.4)
    s.to("india", {"y": -205}, at=0.25, dur=impact_t, ease="power2.out")
    s.to("india", {"y": -230}, at=0.25 + impact_t, dur=max(0.8, d - 0.25 - impact_t), ease="none")
    s.draw("him-arc", 480, at=0.25 + impact_t * 0.65, dur=0.9)
    s.enter("lbl-him", {"scale": 0.6, "svgOrigin": "540 795"}, at=0.25 + impact_t * 0.75, dur=0.4, ease="back.out(2)")
    s.loop("north", {"y": -16}, 0.55, at=0.4)
    return s.build()


def scene_7(p, d, a, sc):
    """34-38s STRONG_CLOSING
    VO: Every Himalayan quake is continents still crashing. Next up: how volcanoes form.
    Direction: Next-episode card.
    """
    s = Scene(p, d, a)

    # Top: Himalayan seismic fault line & quake waves
    s.add(
        f'<path id="{s.id("fault")}" d="M220 640 L410 610 L540 655 L680 605 L860 640" '
        f'fill="none" stroke="{GOLD}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'
        f'<circle id="{s.id("q1")}" cx="540" cy="640" r="35" fill="none" stroke="{GOLD}" stroke-width="6" opacity="0"/>'
        f'<circle id="{s.id("q2")}" cx="540" cy="640" r="35" fill="none" stroke="{s.rgb(ORANGE)}" stroke-width="5" opacity="0"/>'
    )
    s.from_to("q1", {"scale": 0.4, "opacity": 0.9, "svgOrigin": "540 640"}, {"scale": 3.2, "opacity": 0, "svgOrigin": "540 640"}, at=0.15, dur=1.1)
    s.from_to("q2", {"scale": 0.4, "opacity": 0.8, "svgOrigin": "540 640"}, {"scale": 4.0, "opacity": 0, "svgOrigin": "540 640"}, at=0.55, dur=1.2)
    s.loop("fault", {"x": 5}, 0.14, at=0.1, until=min(d, 1.8), ease="none")

    # Next-episode card
    s.add(
        f'<g id="{s.id("card")}">'
        f'<rect x="130" y="790" width="820" height="540" rx="36" fill="rgba(15,23,42,0.85)" stroke="{s.rgb(ORANGE)}" stroke-width="6" {s.glow}/>'
        # Stylized volcano teaser inside the card
        f'<polygon points="390,1180 495,970 585,970 690,1180" fill="#475569" stroke="#cbd5e1" stroke-width="5" stroke-linejoin="round"/>'
        f'<path d="M515 970 Q540 995 565 970" fill="none" stroke="#ef4444" stroke-width="10" stroke-linecap="round"/>'
        f'<circle id="{s.id("plume")}" cx="540" cy="925" r="26" fill="{s.rgb(ORANGE)}" opacity="0.85"/>'
        f'</g>'
    )
    s.text("next-tag", 540, 865, "NEXT UP", 36, YEL, 900)
    s.text("next-title", 540, 1270, "How Volcanoes Form", 52, WHITE, 900)

    s.enter("card", {"scale": 0.85, "y": 40, "svgOrigin": "540 1060"}, at=0.45, dur=0.55, ease="back.out(1.6)")
    s.enter("next-tag", {"y": 20}, at=0.65, dur=0.4)
    s.enter("next-title", {"y": 20}, at=0.8, dur=0.4)
    s.loop("plume", {"y": -28, "scale": 1.35, "opacity": 0.25, "svgOrigin": "540 925"}, 0.8, at=0.9)
    return s.build()
