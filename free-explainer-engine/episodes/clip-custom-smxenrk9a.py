"""Bespoke animations for clip-custom-smxenrk9a: How WinRust Replaces the Windows Shell

One function per scene, written from that scene's visual direction. Kit and rules: engine/visuals/kit.py
"""
from engine.visuals.kit import BLUE, GREEN, ORANGE, RED, WHITE, YEL, Scene, math  # noqa: F401

HEX_RED = "#ef4444"
HEX_ORANGE = "#f97316"
HEX_GREEN = "#34d399"
HEX_BLUE = "#60a5fa"
HEX_YEL = "#facc15"


def scene_1(p, d, a, sc):
    """0-4s HOOK
    VO: Your Windows taskbar doesn't actually need hundreds of megabytes of memory.
    Direction: A desktop taskbar slides into view as a memory gauge climbs past `300 MB` and flashes red.
    """
    s = Scene(p, d, a)
    cx, cy, r = 540, 790, 230
    # Gauge background arc (-210 deg to +30 deg => 240 deg sweep)
    start_ang = math.radians(-210)
    end_ang = math.radians(30)
    x1, y1 = cx + r * math.cos(start_ang), cy + r * math.sin(start_ang)
    x2, y2 = cx + r * math.cos(end_ang), cy + r * math.sin(end_ang)
    arc_d = f"M {x1:.1f} {y1:.1f} A {r} {r} 0 1 1 {x2:.1f} {y2:.1f}"
    arc_len = 2 * math.pi * r * (240 / 360)

    s.add(f'<path d="{arc_d}" fill="none" stroke="rgba(255,255,255,0.12)" stroke-width="34" stroke-linecap="round"/>')
    s.add(
        f'<path id="{s.id("arc")}" d="{arc_d}" fill="none" stroke="{HEX_ORANGE}" '
        f'stroke-width="34" stroke-linecap="round" stroke-dasharray="{arc_len:.1f}" '
        f'stroke-dashoffset="{arc_len:.1f}" {s.glow}/>'
    )
    # 300 MB threshold tick at ~80% of arc
    t_ang = math.radians(-210 + 240 * 0.80)
    tx1, ty1 = cx + (r - 28) * math.cos(t_ang), cy + (r - 28) * math.sin(t_ang)
    tx2, ty2 = cx + (r + 28) * math.cos(t_ang), cy + (r + 28) * math.sin(t_ang)
    s.add(f'<line x1="{tx1:.1f}" y1="{ty1:.1f}" x2="{tx2:.1f}" y2="{ty2:.1f}" stroke="#fff" stroke-width="6" stroke-linecap="round"/>')

    # Needle
    s.add(
        f'<g id="{s.id("needle")}">'
        f'<line x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy - r + 40}" stroke="{HEX_YEL}" stroke-width="10" stroke-linecap="round"/>'
        f'<circle cx="{cx}" cy="{cy}" r="22" fill="#fff"/>'
        f'</g>'
    )
    s.set("needle", {"rotation": -120, "svgOrigin": f"{cx} {cy}"}, 0)

    # Counter
    s.counter("mb", cx, cy + 125, 340, at=0.25, dur=max(1.2, d * 0.55), suffix=" MB", size=74, color=WHITE, start=40)
    s.text("lbl", cx, cy + 185, "TASKBAR RAM", 32, (148, 163, 184), 700)

    # Desktop taskbar sliding up into view
    tb_inner = (
        f'<rect id="{s.id("tb-bg")}" x="120" y="1170" width="840" height="110" rx="22" '
        f'fill="rgba(15,23,42,0.92)" stroke="rgba(255,255,255,0.35)" stroke-width="5"/>'
        '<rect x="165" y="1202" width="20" height="20" rx="4" fill="#60a5fa"/>'
        '<rect x="191" y="1202" width="20" height="20" rx="4" fill="#60a5fa"/>'
        '<rect x="165" y="1228" width="20" height="20" rx="4" fill="#60a5fa"/>'
        '<rect x="191" y="1228" width="20" height="20" rx="4" fill="#60a5fa"/>'
        '<rect x="260" y="1200" width="52" height="52" rx="12" fill="rgba(255,255,255,0.16)"/>'
        '<rect x="332" y="1200" width="52" height="52" rx="12" fill="rgba(255,255,255,0.16)"/>'
        '<rect x="404" y="1200" width="52" height="52" rx="12" fill="rgba(255,255,255,0.16)"/>'
        '<rect x="476" y="1200" width="52" height="52" rx="12" fill="rgba(255,255,255,0.16)"/>'
        '<rect x="780" y="1206" width="140" height="40" rx="12" fill="rgba(255,255,255,0.12)"/>'
    )
    s.group("taskbar", tb_inner)
    s.enter("taskbar", {"y": 140}, at=0.1, dur=0.55, ease="power3.out")

    # Gauge climbs past 300 MB
    climb_dur = max(1.2, d * 0.55)
    s.from_to("arc", {"attr": {"stroke-dashoffset": arc_len}}, {"attr": {"stroke-dashoffset": arc_len * 0.08}}, at=0.25, dur=climb_dur, ease="power2.inOut")
    s.to("needle", {"rotation": 100, "svgOrigin": f"{cx} {cy}"}, at=0.25, dur=climb_dur, ease="power2.inOut")

    # Flash red once past 300 MB
    warn_at = 0.25 + climb_dur * 0.78
    s.to("arc", {"stroke": HEX_RED}, at=warn_at, dur=0.2)
    s.to("mb", {"fill": HEX_RED}, at=warn_at, dur=0.2)
    s.to("tb-bg", {"stroke": HEX_RED}, at=warn_at, dur=0.2)
    s.loop("arc", {"opacity": 0.35}, 0.28, at=warn_at + 0.15, ease="none")
    s.loop("tb-bg", {"strokeOpacity": 0.25}, 0.28, at=warn_at + 0.15, ease="none")
    return s.build()


def scene_2(p, d, a, sc):
    """4-9s RELATABLE_CONNECTION
    VO: Every time you open Explorer or search files, heavy frameworks slow your PC.
    Direction: A file folder window and search bar stutter while stacked framework blocks weigh them down.
    """
    s = Scene(p, d, a)
    # Search bar
    sb = (
        '<rect x="150" y="720" width="780" height="96" rx="48" fill="rgba(15,23,42,0.9)" stroke="rgba(255,255,255,0.55)" stroke-width="5"/>'
        '<circle cx="215" cy="768" r="22" fill="none" stroke="#94a3b8" stroke-width="6"/>'
        '<line x1="231" y1="784" x2="248" y2="801" stroke="#94a3b8" stroke-width="6" stroke-linecap="round"/>'
    )
    s.group("searchbar", sb)
    s.text("sb-txt", 420, 782, "Search files...", 36, (148, 163, 184), 600)

    # File Explorer window
    win = (
        '<rect x="150" y="860" width="780" height="430" rx="26" fill="rgba(15,23,42,0.88)" stroke="rgba(255,255,255,0.5)" stroke-width="5"/>'
        '<rect x="150" y="860" width="780" height="66" rx="26" fill="rgba(255,255,255,0.08)"/>'
        '<circle cx="195" cy="893" r="10" fill="#ef4444"/><circle cx="228" cy="893" r="10" fill="#facc15"/><circle cx="261" cy="893" r="10" fill="#34d399"/>'
        '<rect x="200" y="965" width="680" height="68" rx="14" fill="rgba(255,255,255,0.07)"/>'
        '<rect x="200" y="1055" width="680" height="68" rx="14" fill="rgba(255,255,255,0.07)"/>'
        '<rect x="200" y="1145" width="680" height="68" rx="14" fill="rgba(255,255,255,0.07)"/>'
        '<rect x="225" y="986" width="220" height="24" rx="8" fill="rgba(96,165,250,0.45)"/>'
        '<rect x="225" y="1076" width="310" height="24" rx="8" fill="rgba(96,165,250,0.35)"/>'
        '<rect x="225" y="1166" width="170" height="24" rx="8" fill="rgba(96,165,250,0.35)"/>'
    )
    s.group("explorer", win)
    s.enter("searchbar", {"y": 40}, at=0.1, dur=0.4)
    s.enter("sb-txt", {"opacity": 0}, at=0.2, dur=0.4)
    s.enter("explorer", {"y": 60}, at=0.2, dur=0.45)

    # Heavy stacked framework blocks dropping onto them
    blocks = [
        ("blk1", 610, "WebView", HEX_ORANGE),
        ("blk2", 505, ".NET Runtime", HEX_RED),
        ("blk3", 400, "Heavy Shell", "#b91c1c"),
    ]
    for i, (key, by, label, col) in enumerate(blocks):
        inner = (
            f'<rect x="300" y="{by}" width="480" height="88" rx="18" fill="{col}" stroke="rgba(255,255,255,0.4)" stroke-width="4"/>'
        )
        s.group(key, inner)
        s.text(key + "-t", 540, by + 58, label, 38, WHITE, 800)
        drop_at = 0.55 + i * 0.55
        s.enter(key, {"y": -260}, at=drop_at, dur=0.45, ease="bounce.out")
        s.enter(key + "-t", {"y": -260}, at=drop_at, dur=0.45, ease="bounce.out")
        # Each block weighs down the search bar and explorer
        sag = (i + 1) * 22
        s.to("searchbar", {"y": sag}, at=drop_at + 0.15, dur=0.25, ease="power2.out")
        s.to("sb-txt", {"y": sag}, at=drop_at + 0.15, dur=0.25, ease="power2.out")
        s.to("explorer", {"y": sag + 10}, at=drop_at + 0.15, dur=0.25, ease="power2.out")

    # Stutter/lag vibration once weighed down
    stutter_at = 2.1
    s.loop("searchbar", {"x": 8}, 0.11, at=stutter_at, ease="none")
    s.loop("explorer", {"x": -8}, 0.13, at=stutter_at, ease="none")
    return s.build()


def scene_3(p, d, a, sc):
    """9-14s CURIOSITY_BUILD_UP
    VO: What if you replaced those core Windows tools with native Rust code?
    Direction: A glowing Rust gear sweeps across the screen, lifting away the heavy framework blocks.
    """
    s = Scene(p, d, a)
    blocks = [
        ("blk1", 920, "WebView", HEX_ORANGE),
        ("blk2", 790, ".NET Runtime", HEX_RED),
        ("blk3", 660, "Heavy Shell", "#b91c1c"),
    ]
    for key, by, label, col in blocks:
        s.group(key, f'<rect x="300" y="{by}" width="480" height="96" rx="18" fill="{col}" stroke="rgba(255,255,255,0.4)" stroke-width="4"/>')
        s.text(key + "-t", 540, by + 62, label, 38, WHITE, 800)

    # Glowing Rust gear
    s.add(f'<circle id="{s.id("aura")}" cx="540" cy="830" r="180" fill="{s.rgba(ORANGE, 0.22)}" {s.glow}/>')
    s.icon("gear", "gear", 540, 830, 260, ORANGE)
    s.text("rust", 540, 1020, "NATIVE RUST", 46, ORANGE, 900)

    s.set("aura", {"x": -650, "opacity": 0}, 0)
    s.set("rust", {"opacity": 0, "y": 30}, 0)

    # Gear sweeps from left across the stack
    sweep_dur = max(1.6, d * 0.55)
    s.from_to(
        "gear",
        {"x": -650, "rotation": 0, "svgOrigin": "540 830"},
        {"x": 0, "rotation": 360, "svgOrigin": "540 830"},
        at=0.25,
        dur=sweep_dur,
        ease="power2.out",
    )
    s.to("aura", {"x": 0, "opacity": 1}, at=0.25, dur=sweep_dur * 0.8)

    # Blocks get lifted away and off-screen as the gear sweeps in
    for i, (key, _, _, _) in enumerate(blocks):
        hit = 0.55 + i * 0.35
        dir_x = -220 if i % 2 == 0 else 240
        rot = -18 if i % 2 == 0 else 18
        s.to(key, {"y": -780, "x": dir_x, "rotation": rot, "opacity": 0}, at=hit, dur=0.75, ease="power2.in")
        s.to(key + "-t", {"y": -780, "x": dir_x, "rotation": rot, "opacity": 0}, at=hit, dur=0.75, ease="power2.in")

    # Label appears and gear keeps spinning + aura pulsing until end
    settle = 0.25 + sweep_dur
    s.to("rust", {"opacity": 1, "y": 0}, at=settle - 0.2, dur=0.45)
    s.to("gear", {"rotation": 720, "svgOrigin": "540 830"}, at=settle, dur=max(0.8, d - settle), ease="none")
    s.loop("aura", {"scale": 1.15, "svgOrigin": "540 830"}, 0.7, at=settle)
    return s.build()


def scene_4(p, d, a, sc):
    """14-23s CORE_EXPLANATION
    VO: That is WinRust—an open-source suite of native Windows utilities built in Rust. It swaps the taskbar, file manager, task manager, and disk cleaner.
    Direction: Four modular tool icons—taskbar, file explorer, task manager, and disk cleaner—snap cleanly into a single native dock.
    """
    s = Scene(p, d, a)
    # Single native dock at the bottom
    dock = (
        f'<rect id="{s.id("dock-bg")}" x="100" y="1130" width="880" height="200" rx="34" '
        f'fill="rgba(15,23,42,0.92)" stroke="{HEX_ORANGE}" stroke-width="6" {s.glow}/>'
        + "".join(
            f'<rect x="{145 + k * 210}" y="1165" width="160" height="130" rx="22" '
            f'fill="rgba(255,255,255,0.06)" stroke="rgba(255,255,255,0.2)" stroke-width="3"/>'
            for k in range(4)
        )
    )
    s.group("dock", dock)
    s.text("title", 540, 480, "WINRUST SUITE", 48, ORANGE, 900)
    s.enter("dock", {"y": 100}, at=0.15, dur=0.55)
    s.enter("title", {"y": -30}, at=0.15, dur=0.45)

    # Four modular tools starting above and snapping into dock slots
    tools = [
        ("t1", "screen", "Taskbar", 260, 650, 225, 1230, BLUE),
        ("t2", "doc", "Explorer", 820, 650, 435, 1230, YEL),
        ("t3", "gauge", "Task Mgr", 260, 910, 645, 1230, GREEN),
        ("t4", "chart", "Disk Clean", 820, 910, 855, 1230, ORANGE),
    ]
    for idx, (key, ico, lbl, sx, sy, tx, ty, col) in enumerate(tools):
        s.add(f'<rect id="{s.id(key + "-card")}" x="{sx - 120}" y="{sy - 85}" width="240" height="170" rx="26" '
              f'fill="rgba(255,255,255,0.08)" stroke="{s.rgb(col)}" stroke-width="5"/>')
        s.icon(ico, key + "-ico", sx, sy - 15, 90, col)
        s.text(key + "-lbl", sx, sy + 62, lbl, 30, WHITE, 800)

        appear_at = 0.4 + idx * 0.22
        s.enter(key + "-card", {"scale": 0.4, "svgOrigin": f"{sx} {sy}"}, at=appear_at, dur=0.4, ease="back.out(2)")
        s.enter(key + "-ico", {"scale": 0.4, "svgOrigin": f"{sx} {sy}"}, at=appear_at, dur=0.4, ease="back.out(2)")
        s.enter(key + "-lbl", {"opacity": 0}, at=appear_at + 0.05, dur=0.3)

        # Snap cleanly into the native dock in sequence
        snap_at = d * (0.34 + idx * 0.14)
        dx, dy = tx - sx, ty - sy
        s.to(key + "-card", {"opacity": 0, "scale": 0.6, "svgOrigin": f"{sx} {sy}"}, at=snap_at, dur=0.3)
        s.to(key + "-ico", {"x": dx, "y": dy - 4, "scale": 0.9}, at=snap_at, dur=0.55, ease="back.out(1.7)")
        s.to(key + "-lbl", {"x": dx, "y": dy - 16, "scale": 0.85}, at=snap_at, dur=0.55, ease="back.out(1.7)")

    s.loop("dock-bg", {"strokeOpacity": 0.45}, 0.65, at=d * 0.82)
    return s.build()


def scene_5(p, d, a, sc):
    """23-29s THE_BIG_REVEAL
    VO: Here's the secret: its search reads the NTFS Master File Table directly in memory.
    Direction: A search beam scans an in-memory NTFS Master File Table grid, lighting up matching file nodes in milliseconds.
    """
    s = Scene(p, d, a)
    # In-memory NTFS MFT frame
    s.add('<rect x="150" y="510" width="780" height="650" rx="28" fill="rgba(15,23,42,0.9)" stroke="rgba(96,165,250,0.55)" stroke-width="5"/>')
    s.text("mft", 540, 480, "NTFS MFT", 42, BLUE, 900)
    s.enter("mft", {"opacity": 0}, at=0.1, dur=0.4)

    cols, rows = 6, 5
    matches = {(1, 1), (2, 3), (3, 0), (4, 2), (4, 4), (5, 1)}
    gx0, gy0, cw, ch = 225, 585, 114, 110

    for c in range(cols):
        for r_idx in range(rows):
            nx, ny = gx0 + c * cw, gy0 + r_idx * ch
            nid = f"n_{c}_{r_idx}"
            s.add(f'<rect id="{s.id(nid)}" x="{nx - 36}" y="{ny - 36}" width="72" height="72" rx="14" '
                  f'fill="rgba(148,163,184,0.22)" stroke="rgba(255,255,255,0.2)" stroke-width="3"/>')
            s.enter(nid, {"scale": 0.5, "svgOrigin": f"{nx} {ny}"}, at=0.15 + c * 0.04, dur=0.3)

    # Vertical search beam sweeping across the MFT grid
    s.add(f'<rect id="{s.id("beam")}" x="170" y="530" width="46" height="610" rx="16" fill="{s.rgba(YEL, 0.55)}" {s.glow}/>')
    scan_start = 0.55
    scan_dur = max(1.6, d * 0.48)
    s.enter("beam", {"opacity": 0}, at=scan_start - 0.1, dur=0.15)
    s.to("beam", {"x": 690}, at=scan_start, dur=scan_dur, ease="power1.inOut")
    s.to("beam", {"opacity": 0}, at=scan_start + scan_dur, dur=0.25)

    # Light up matching file nodes as the beam crosses each column
    for c, r_idx in sorted(matches):
        nx, ny = gx0 + c * cw, gy0 + r_idx * ch
        nid = f"n_{c}_{r_idx}"
        hit_t = scan_start + scan_dur * (c / max(1, cols - 1)) * 0.92
        s.to(nid, {"fill": HEX_GREEN, "stroke": "#ffffff", "scale": 1.18, "svgOrigin": f"{nx} {ny}"}, at=hit_t, dur=0.22, ease="back.out(2)")
        s.loop(nid, {"opacity": 0.6}, 0.55, at=scan_start + scan_dur + 0.1)

    s.counter("ms", 540, 1285, 4, at=scan_start + 0.3, dur=scan_dur * 0.8, suffix=" ms", size=72, color=GREEN, start=0)
    return s.build()


def scene_6(p, d, a, sc):
    """29-34s REAL_WORLD_APPLICATION
    VO: The suite runs on roughly 46 megabytes of RAM, best tested inside a VM.
    Direction: A RAM bar drops down to `46 MB` inside a protective virtual machine window frame.
    """
    s = Scene(p, d, a)
    # Protective VM window frame
    vm = (
        f'<rect id="{s.id("vmbox")}" x="120" y="510" width="840" height="760" rx="30" '
        f'fill="rgba(15,23,42,0.88)" stroke="{HEX_BLUE}" stroke-width="7" stroke-dasharray="22 12"/>'
        '<rect x="120" y="510" width="840" height="84" rx="30" fill="rgba(96,165,250,0.16)"/>'
    )
    s.group("vm", vm)
    s.text("vmlbl", 450, 566, "VIRTUAL MACHINE", 38, BLUE, 900)
    s.icon("shield", "shield", 865, 552, 66, BLUE)
    s.enter("vm", {"scale": 0.9, "svgOrigin": "540 890"}, at=0.1, dur=0.5)
    s.enter("vmlbl", {"opacity": 0}, at=0.2, dur=0.4)
    s.enter("shield", {"scale": 0.3, "svgOrigin": "865 552"}, at=0.25, dur=0.4, ease="back.out(2.5)")

    # RAM bar inside the VM frame dropping from 340 MB to 46 MB
    s.text("ramlbl", 540, 740, "MEMORY USAGE", 36, (148, 163, 184), 800)
    s.add('<rect x="210" y="800" width="660" height="92" rx="24" fill="rgba(255,255,255,0.1)"/>')
    s.add(f'<rect id="{s.id("rambar")}" x="210" y="800" width="660" height="92" rx="24" style="fill:{HEX_RED}" {s.glow}/>')
    s.set("rambar", {"scaleX": 1.0, "transformOrigin": "0% 50%"}, 0)

    drop_at = 0.5
    drop_dur = max(1.4, d * 0.55)
    s.to("rambar", {"scaleX": 0.14, "fill": HEX_GREEN, "transformOrigin": "0% 50%"}, at=drop_at, dur=drop_dur, ease="power2.out")
    s.counter("mb", 540, 1050, 46, at=drop_at, dur=drop_dur, suffix=" MB", size=88, color=GREEN, start=340)
    s.loop("shield", {"scale": 1.15, "svgOrigin": "865 552"}, 0.7, at=drop_at + drop_dur * 0.6)
    return s.build()


def scene_7(p, d, a, sc):
    """34-38s STRONG_CLOSING
    VO: Native Rust strips the bloat—leaving your Windows taskbar fast and light.
    Direction: Next-episode card.
    """
    s = Scene(p, d, a)
    card = (
        f'<rect id="{s.id("card")}" x="140" y="560" width="800" height="680" rx="34" '
        f'fill="rgba(15,23,42,0.92)" stroke="{HEX_ORANGE}" stroke-width="6" {s.glow}/>'
        f'<rect x="390" y="615" width="300" height="58" rx="29" fill="{s.rgba(ORANGE, 0.2)}" stroke="{HEX_ORANGE}" stroke-width="3"/>'
    )
    s.group("next-card", card)
    s.text("badge", 540, 656, "UP NEXT", 32, ORANGE, 900)
    s.icon("shield", "ico", 540, 825, 160, BLUE)
    s.text("t1", 540, 995, "Rust Memory Safety", 48, WHITE, 900)
    s.arrow("arr", 460, 1125, 620, 1125, ORANGE, 10)

    s.enter("next-card", {"y": 60, "scale": 0.94, "svgOrigin": "540 900"}, at=0.1, dur=0.5)
    s.enter("badge", {"opacity": 0}, at=0.25, dur=0.35)
    s.enter("ico", {"scale": 0.4, "svgOrigin": "540 825"}, at=0.3, dur=0.45, ease="back.out(2)")
    s.enter("t1", {"y": 25}, at=0.4, dur=0.45)
    s.enter("arr", {"x": -40}, at=0.55, dur=0.4)
    s.loop("arr", {"x": 28}, 0.55, at=0.95)
    return s.build()
