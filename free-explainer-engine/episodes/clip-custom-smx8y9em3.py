"""Bespoke animations for clip-custom-smx8y9em3: What Is the Use of Flask Applications?

One function per scene, written from that scene's visual direction. Kit and rules: engine/visuals/kit.py
"""
from engine.visuals.kit import BLUE, GREEN, ORANGE, RED, WHITE, YEL, Scene, math  # noqa: F401

HEX_BLUE, HEX_GREEN, HEX_YEL, HEX_ORANGE, HEX_RED = "#60a5fa", "#34d399", "#facc15", "#fb923c", "#ef4444"


def _flask_mark(s: Scene, key: str, cx: float, cy: float, scale: float = 1.0, color: str = HEX_GREEN):
    """Stylized Erlenmeyer flask silhouette centered at (cx, cy)."""
    s.add(
        f'<g id="{s.id(key)}">'
        f'<g transform="translate({cx:.1f},{cy:.1f}) scale({scale:.2f})">'
        f'<path d="M-24 -68 H24 M-16 -68 V-28 L-58 46 Q-64 62 -46 66 H46 Q64 62 58 46 L16 -28 V-68" '
        f'fill="rgba(52,211,153,0.16)" stroke="{color}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round" {s.glow}/>'
        f'<path d="M-38 24 Q0 10 38 24 L48 46 Q52 54 40 56 H-40 Q-52 54 -48 46 Z" fill="{color}" opacity="0.65"/>'
        f'</g></g>'
    )


def scene_1(p, d, a, sc):
    """0-4s HOOK
    VO: You can turn 5 lines of Python into a live web server—without any bloat.
    Direction: Five glowing code lines snap into a compact `5 lines` Python block that unfolds into a pulsing server node.
    """
    s = Scene(p, d, a)
    line_specs = [
        (300, 520, 420, HEX_BLUE),
        (340, 575, 340, HEX_YEL),
        (300, 630, 460, HEX_GREEN),
        (340, 685, 290, "#e2e8f0"),
        (300, 740, 380, HEX_ORANGE),
    ]
    for i, (lx, ly, lw, col) in enumerate(line_specs):
        s.add(f'<rect id="{s.id(f"ln{i}")}" x="{lx}" y="{ly}" width="{lw}" height="24" rx="12" fill="{col}" {s.glow}/>')
        s.enter(f"ln{i}", {"x": -120 if i % 2 == 0 else 120, "scaleX": 0.3}, at=0.05 + i * 0.06, dur=0.35, ease="back.out(1.6)")

    # Compact "5 lines" Python block that appears as lines snap together
    s.add(
        f'<g id="{s.id("blk")}" opacity="0">'
        f'<rect x="330" y="555" width="420" height="170" rx="26" fill="rgba(15,23,42,0.92)" stroke="{HEX_GREEN}" stroke-width="6" {s.glow}/>'
        f'</g>'
    )
    s.text("five", 540, 658, "5 lines", 64, GREEN, 900)
    s.set("five", {"opacity": 0}, 0)

    snap_at = max(0.7, d * 0.32)
    for i, (_, ly, _, _) in enumerate(line_specs):
        s.to(f"ln{i}", {"y": 630 - ly, "opacity": 0, "scaleX": 0.5}, at=snap_at, dur=0.3, ease="power3.in")
    s.from_to("blk", {"opacity": 0, "scale": 1.15, "svgOrigin": "540 640"}, {"opacity": 1, "scale": 1}, at=snap_at + 0.18, dur=0.35, ease="back.out(2)")
    s.from_to("five", {"opacity": 0, "scale": 0.6, "svgOrigin": "540 640"}, {"opacity": 1, "scale": 1}, at=snap_at + 0.22, dur=0.35, ease="back.out(2)")

    # Unfold line down to pulsing server node
    s.add(f'<path id="{s.id("stem")}" d="M540 725 L540 930" fill="none" stroke="{HEX_GREEN}" stroke-width="8" stroke-linecap="round" stroke-dasharray="210" stroke-dashoffset="210" {s.glow}/>')
    unfold_at = max(1.2, d * 0.52)
    s.draw("stem", 210, at=unfold_at, dur=0.45)

    for r, rk in ((125, "r1"), (185, "r2")):
        s.add(f'<circle id="{s.id(rk)}" cx="540" cy="1080" r="{r}" fill="none" stroke="{HEX_GREEN}" stroke-width="4" opacity="0"/>')
    s.icon("server", "srv", 540, 1080, 190, GREEN)
    s.set("srv", {"opacity": 0}, 0)
    s.text("live", 540, 1310, "LIVE SERVER", 44, WHITE, 800)
    s.set("live", {"opacity": 0}, 0)

    srv_at = unfold_at + 0.25
    s.from_to("srv", {"opacity": 0, "scale": 0.3, "svgOrigin": "540 1080"}, {"opacity": 1, "scale": 1}, at=srv_at, dur=0.45, ease="back.out(2)")
    s.from_to("live", {"opacity": 0, "y": 20}, {"opacity": 1, "y": 0}, at=srv_at + 0.15, dur=0.35)
    s.from_to("r1", {"opacity": 0, "scale": 0.6, "svgOrigin": "540 1080"}, {"opacity": 0.65, "scale": 1}, at=srv_at + 0.1, dur=0.4)
    s.from_to("r2", {"opacity": 0, "scale": 0.5, "svgOrigin": "540 1080"}, {"opacity": 0.35, "scale": 1}, at=srv_at + 0.2, dur=0.4)
    s.loop("r1", {"scale": 1.15, "opacity": 0.15, "svgOrigin": "540 1080"}, 0.7, at=srv_at + 0.5)
    s.loop("r2", {"scale": 1.22, "opacity": 0.08, "svgOrigin": "540 1080"}, 0.9, at=srv_at + 0.6)
    return s.build()


def scene_2(p, d, a, sc):
    """4-9s RELATABLE_CONNECTION
    VO: Every time your app fetches data or submits a form, a backend server answers.
    Direction: A smartphone screen sends a request packet across a network arc to a backend server that fires a response packet back.
    """
    s = Scene(p, d, a)
    # Smartphone on left
    s.add(
        f'<g id="{s.id("phone")}">'
        f'<rect x="130" y="770" width="210" height="380" rx="34" fill="rgba(15,23,42,0.92)" stroke="#e2e8f0" stroke-width="8"/>'
        f'<rect x="155" y="815" width="160" height="270" rx="14" fill="rgba(96,165,250,0.14)"/>'
        f'<rect x="175" y="850" width="120" height="32" rx="8" fill="rgba(255,255,255,0.2)"/>'
        f'<rect id="{s.id("btn")}" x="175" y="910" width="120" height="44" rx="12" fill="{HEX_BLUE}"/>'
        f'<rect id="{s.id("okbar")}" x="175" y="990" width="120" height="65" rx="10" fill="{HEX_GREEN}" opacity="0"/>'
        f'</g>'
    )
    s.text("app", 235, 1210, "YOUR APP", 40, WHITE, 800)

    # Server on right
    s.icon("server", "srv", 845, 955, 200, BLUE)
    s.text("bk", 845, 1210, "BACKEND", 40, BLUE, 800)

    # Top request arc & bottom response arc
    s.add(
        f'<path id="{s.id("arc1")}" d="M350 860 Q540 600 730 860" fill="none" stroke="{HEX_YEL}" stroke-width="6" '
        f'stroke-dasharray="540" stroke-dashoffset="540" stroke-linecap="round"/>'
        f'<path id="{s.id("arc2")}" d="M730 1050 Q540 1310 350 1050" fill="none" stroke="{HEX_GREEN}" stroke-width="6" '
        f'stroke-dasharray="540" stroke-dashoffset="540" stroke-linecap="round"/>'
    )
    s.add(f'<circle id="{s.id("req")}" cx="350" cy="860" r="22" fill="{HEX_YEL}" opacity="0" {s.glow}/>')
    s.add(f'<circle id="{s.id("res")}" cx="730" cy="1050" r="22" fill="{HEX_GREEN}" opacity="0" {s.glow}/>')
    s.text("reql", 540, 680, "REQUEST", 38, YEL, 800)
    s.text("resl", 540, 1270, "RESPONSE", 38, GREEN, 800)
    s.set("reql", {"opacity": 0}, 0).set("resl", {"opacity": 0}, 0)

    s.enter("phone", {"x": -80}, at=0.1, dur=0.5)
    s.enter("app", {"opacity": 0}, at=0.2, dur=0.4)
    s.enter("srv", {"x": 80}, at=0.15, dur=0.5)
    s.enter("bk", {"opacity": 0}, at=0.25, dur=0.4)

    # Tap button -> send request
    t_req = max(0.8, d * 0.22)
    s.to("btn", {"scale": 0.88, "svgOrigin": "235 932"}, at=t_req - 0.1, dur=0.12)
    s.to("btn", {"scale": 1, "svgOrigin": "235 932"}, at=t_req + 0.02, dur=0.15)
    s.draw("arc1", 540, at=t_req, dur=0.55)
    s.from_to("reql", {"opacity": 0, "y": 15}, {"opacity": 1, "y": 0}, at=t_req + 0.1, dur=0.3)
    s.set("req", {"opacity": 1}, at=t_req)
    s.to("req", {"x": 190, "y": -130}, at=t_req, dur=max(0.5, d * 0.15), ease="power1.in")
    s.to("req", {"x": 380, "y": 0}, at=t_req + max(0.5, d * 0.15), dur=max(0.5, d * 0.15), ease="power1.out")
    s.to("req", {"opacity": 0}, at=t_req + max(1.0, d * 0.3), dur=0.15)

    # Server processes & fires response
    t_res = max(2.1, d * 0.56)
    s.to("srv", {"scale": 1.12, "svgOrigin": "845 955"}, at=t_res - 0.15, dur=0.18)
    s.to("srv", {"scale": 1, "svgOrigin": "845 955"}, at=t_res + 0.03, dur=0.2)
    s.draw("arc2", 540, at=t_res, dur=0.55)
    s.from_to("resl", {"opacity": 0, "y": -15}, {"opacity": 1, "y": 0}, at=t_res + 0.1, dur=0.3)
    s.set("res", {"opacity": 1}, at=t_res)
    s.to("res", {"x": -190, "y": 130}, at=t_res, dur=max(0.5, d * 0.15), ease="power1.in")
    s.to("res", {"x": -380, "y": 0}, at=t_res + max(0.5, d * 0.15), dur=max(0.5, d * 0.15), ease="power1.out")
    s.to("okbar", {"opacity": 0.9}, at=t_res + max(0.9, d * 0.28), dur=0.3)
    s.loop("srv", {"y": -10}, 0.9, at=t_res + 0.4)
    return s.build()


def scene_3(p, d, a, sc):
    """9-14s CURIOSITY_BUILD_UP
    VO: So why do developers reach for Flask instead of a massive framework?
    Direction: A lightweight Flask icon balances high on a scale against a heavy, stacked multi-layer framework crate.
    """
    s = Scene(p, d, a)
    # Scale base & fulcrum
    s.add(
        '<polygon points="450,1310 630,1310 540,1230" fill="rgba(255,255,255,0.2)" stroke="#e2e8f0" stroke-width="6"/>'
        '<rect x="528" y="810" width="24" height="430" rx="12" fill="#94a3b8"/>'
        '<circle cx="540" cy="810" r="22" fill="#e2e8f0"/>'
    )
    # Tilting beam group pivoted at (540, 810)
    beam_inner = (
        '<rect x="190" y="798" width="700" height="24" rx="12" fill="#e2e8f0"/>'
        '<line x1="250" y1="810" x2="250" y2="910" stroke="rgba(255,255,255,0.5)" stroke-width="5"/>'
        '<rect x="150" y="910" width="200" height="18" rx="9" fill="#cbd5e1"/>'
        '<line x1="830" y1="810" x2="830" y2="910" stroke="rgba(255,255,255,0.5)" stroke-width="5"/>'
        '<rect x="730" y="910" width="200" height="18" rx="9" fill="#cbd5e1"/>'
    )
    s.group("beam", beam_inner)

    # Left: lightweight Flask icon
    _flask_mark(s, "flask", 250, 830, 1.15, HEX_GREEN)
    s.text("flbl", 250, 690, "FLASK", 42, GREEN, 800)

    # Right: heavy stacked multi-layer framework crate
    crate_layers = [
        (748, 845, 164, 58, HEX_RED, "AUTH"),
        (748, 780, 164, 58, HEX_ORANGE, "ADMIN"),
        (748, 715, 164, 58, HEX_RED, "ORM"),
        (748, 650, 164, 58, HEX_ORANGE, "FORMS"),
    ]
    for i, (cx, cy, cw, ch, col, lbl) in enumerate(crate_layers):
        s.add(f'<rect id="{s.id(f"cr{i}")}" x="{cx}" y="{cy}" width="{cw}" height="{ch}" rx="10" fill="{col}" opacity="0" stroke="#0f172a" stroke-width="4"/>')
        s.text(f"crl{i}", cx + cw / 2, cy + 40, lbl, 30, WHITE, 800)
        s.set(f"crl{i}", {"opacity": 0}, 0)

    s.enter("beam", {"scaleX": 0.2, "svgOrigin": "540 810"}, at=0.1, dur=0.5)
    s.enter("flask", {"y": -80}, at=0.25, dur=0.5, ease="back.out(1.8)")
    s.enter("flbl", {"opacity": 0}, at=0.35, dur=0.35)

    # Heavy layers drop onto the right pan and tip the scale
    drop_start = max(0.7, d * 0.22)
    for i in range(4):
        ti = drop_start + i * 0.22
        s.from_to(f"cr{i}", {"opacity": 0, "y": -140}, {"opacity": 1, "y": 0}, at=ti, dur=0.3, ease="power2.in")
        s.from_to(f"crl{i}", {"opacity": 0, "y": -140}, {"opacity": 1, "y": 0}, at=ti, dur=0.3, ease="power2.in")

    tilt_at = drop_start + 0.35
    s.to("beam", {"rotation": 17, "svgOrigin": "540 810"}, at=tilt_at, dur=0.8, ease="back.out(1.5)")
    # Left pan goes up (-95px), right pan goes down (+95px)
    s.to("flask", {"y": -95}, at=tilt_at, dur=0.8, ease="back.out(1.5)")
    s.to("flbl", {"y": -95}, at=tilt_at, dur=0.8, ease="back.out(1.5)")
    for i in range(4):
        s.to(f"cr{i}", {"y": 95}, at=tilt_at, dur=0.8, ease="back.out(1.5)")
        s.to(f"crl{i}", {"y": 95}, at=tilt_at, dur=0.8, ease="back.out(1.5)")

    s.icon("search", "qmark", 540, 560, 110, YEL)
    s.enter("qmark", {"scale": 0.2, "svgOrigin": "540 560"}, at=max(2.0, d * 0.65), dur=0.45, ease="back.out(2.5)")
    s.loop("beam", {"rotation": 14, "svgOrigin": "540 810"}, 1.1, at=tilt_at + 0.9)
    return s.build()


def scene_4(p, d, a, sc):
    """14-23s CORE_EXPLANATION
    VO: Flask is a Python microframework. It handles web routes, requests, and responses out of the box. You only add databases or login tools when you need them.
    Direction: Incoming HTTP arrows hit a central Flask router and split along clean paths while optional database and auth modules snap onto outer ports.
    """
    s = Scene(p, d, a)
    # Central Flask router core
    s.add(f'<circle id="{s.id("hub")}" cx="540" cy="830" r="115" fill="rgba(52,211,153,0.14)" stroke="{HEX_GREEN}" stroke-width="8" {s.glow}/>')
    _flask_mark(s, "core", 540, 825, 0.95, HEX_GREEN)
    s.text("corelbl", 540, 995, "FLASK CORE", 36, GREEN, 800)

    # Incoming HTTP arrows on the left
    for i, (yy, lbl) in enumerate(((680, "GET"), (830, "POST"), (980, "PUT"))):
        s.arrow(f"in{i}", 120, yy, 395, 830 if i == 1 else (755 if i == 0 else 905), YEL, 8)
        s.text(f"inl{i}", 185, yy - 24, lbl, 30, YEL, 800)
        s.enter(f"in{i}", {"x": -120}, at=0.3 + i * 0.2, dur=0.5)
        s.enter(f"inl{i}", {"opacity": 0}, at=0.35 + i * 0.2, dur=0.4)

    # Clean routed output paths on the right
    routes = [
        ("M655 770 C740 700 810 660 910 660", "/home", 660),
        ("M655 830 L910 830", "/api", 830),
        ("M655 890 C740 960 810 1000 910 1000", "/app", 1000),
    ]
    route_at = max(1.6, d * 0.28)
    for i, (path_d, rlbl, ry) in enumerate(routes):
        s.add(f'<path id="{s.id(f"rt{i}")}" d="{path_d}" fill="none" stroke="{HEX_BLUE}" stroke-width="7" stroke-dasharray="360" stroke-dashoffset="360" stroke-linecap="round"/>')
        s.add(f'<rect id="{s.id(f"nd{i}")}" x="830" y="{ry - 32}" width="150" height="64" rx="16" fill="rgba(96,165,250,0.18)" stroke="{HEX_BLUE}" stroke-width="4" opacity="0"/>')
        s.text(f"ndl{i}", 905, ry + 11, rlbl, 34, WHITE, 800)
        s.set(f"ndl{i}", {"opacity": 0}, 0)
        s.draw(f"rt{i}", 360, at=route_at + i * 0.25, dur=0.55)
        s.from_to(f"nd{i}", {"opacity": 0, "scale": 0.6, "svgOrigin": f"905 {ry}"}, {"opacity": 1, "scale": 1}, at=route_at + 0.35 + i * 0.25, dur=0.35, ease="back.out(2)")
        s.from_to(f"ndl{i}", {"opacity": 0}, {"opacity": 1}, at=route_at + 0.4 + i * 0.25, dur=0.3)

    # Optional DB & Auth modules snapping onto bottom ports
    s.add(
        f'<path id="{s.id("p1")}" d="M460 935 L330 1130" fill="none" stroke="{HEX_BLUE}" stroke-width="6" stroke-dasharray="250" stroke-dashoffset="250"/>'
        f'<path id="{s.id("p2")}" d="M620 935 L750 1130" fill="none" stroke="{HEX_ORANGE}" stroke-width="6" stroke-dasharray="250" stroke-dashoffset="250"/>'
    )
    s.add(f'<rect id="{s.id("dbbox")}" x="200" y="1130" width="260" height="170" rx="24" fill="rgba(96,165,250,0.14)" stroke="{HEX_BLUE}" stroke-width="6"/>')
    s.icon("chip", "dbi", 330, 1195, 76, BLUE)
    s.text("dbl", 330, 1275, "+ DATABASE", 32, BLUE, 800)

    s.add(f'<rect id="{s.id("aubox")}" x="620" y="1130" width="260" height="170" rx="24" fill="rgba(251,146,60,0.14)" stroke="{HEX_ORANGE}" stroke-width="6"/>')
    s.icon("lock", "aui", 750, 1195, 76, ORANGE)
    s.text("aul", 750, 1275, "+ LOGIN AUTH", 32, ORANGE, 800)

    for k in ("dbbox", "dbi", "dbl", "aubox", "aui", "aul"):
        s.set(k, {"opacity": 0}, 0)

    opt_at = max(4.2, d * 0.58)
    s.draw("p1", 250, at=opt_at, dur=0.5)
    for k in ("dbbox", "dbi", "dbl"):
        s.from_to(k, {"opacity": 0, "y": 90}, {"opacity": 1, "y": 0}, at=opt_at + 0.2, dur=0.5, ease="back.out(1.8)")

    s.draw("p2", 250, at=opt_at + 0.5, dur=0.5)
    for k in ("aubox", "aui", "aul"):
        s.from_to(k, {"opacity": 0, "y": 90}, {"opacity": 1, "y": 0}, at=opt_at + 0.7, dur=0.5, ease="back.out(1.8)")

    s.loop("hub", {"scale": 1.05, "svgOrigin": "540 830"}, 1.0, at=1.0)
    return s.build()


def scene_5(p, d, a, sc):
    """23-29s THE_BIG_REVEAL
    VO: Here's the twist: being tiny doesn't limit Flask—it makes it the go-to glue for modern backends.
    Direction: The compact Flask core extends glowing connector cables that link a mobile client, a browser, and a data service together.
    """
    s = Scene(p, d, a)
    # Compact Flask core at center
    s.add(f'<circle id="{s.id("ring")}" cx="540" cy="930" r="105" fill="rgba(52,211,153,0.16)" stroke="{HEX_GREEN}" stroke-width="8" {s.glow}/>')
    _flask_mark(s, "core", 540, 926, 0.9, HEX_GREEN)
    s.text("glue", 540, 1070, "BACKEND GLUE", 36, GREEN, 800)

    # Three outer endpoints: Mobile (top-left), Browser (top-right), Data Service (bottom)
    nodes = [
        ("mob", "phone", 250, 580, "MOBILE", BLUE, "M475 845 L295 660"),
        ("web", "globe", 830, 580, "BROWSER", YEL, "M605 845 L785 660"),
        ("dat", "server", 540, 1300, "DATA SERVICE", ORANGE, "M540 1095 L540 1205"),
    ]
    for i, (nk, ic, nx, ny, lbl, col, cable_d) in enumerate(nodes):
        s.add(f'<path id="{s.id("cab" + nk)}" d="{cable_d}" fill="none" stroke="{s.rgb(col)}" stroke-width="8" stroke-dasharray="320" stroke-dashoffset="320" stroke-linecap="round" {s.glow}/>')
        s.add(f'<circle id="{s.id("bg" + nk)}" cx="{nx}" cy="{ny}" r="92" fill="rgba(255,255,255,0.06)" stroke="{s.rgb(col)}" stroke-width="5"/>')
        s.icon(ic, nk, nx, ny, 105, col)
        s.text("l" + nk, nx, ny + 125, lbl, 34, col, 800)
        s.set("bg" + nk, {"opacity": 0.35}, 0)
        s.set(nk, {"opacity": 0.45}, 0)

    s.enter("ring", {"scale": 0.3, "svgOrigin": "540 930"}, at=0.1, dur=0.5, ease="back.out(2)")
    s.enter("core", {"scale": 0.3, "svgOrigin": "540 926"}, at=0.1, dur=0.5, ease="back.out(2)")
    s.enter("glue", {"opacity": 0}, at=0.4, dur=0.4)

    cab_at = max(1.0, d * 0.28)
    for i, (nk, _, nx, ny, _, _, _) in enumerate(nodes):
        ti = cab_at + i * 0.45
        s.draw("cab" + nk, 320, at=ti, dur=0.55)
        s.to("bg" + nk, {"opacity": 1, "scale": 1.08, "svgOrigin": f"{nx} {ny}"}, at=ti + 0.45, dur=0.3, ease="back.out(2)")
        s.to(nk, {"opacity": 1, "scale": 1.08, "svgOrigin": f"{nx} {ny}"}, at=ti + 0.45, dur=0.3, ease="back.out(2)")

    s.loop("ring", {"scale": 1.08, "svgOrigin": "540 930"}, 0.85, at=cab_at + 1.2)
    return s.build()


def scene_6(p, d, a, sc):
    """29-34s REAL_WORLD_APPLICATION
    VO: Teams use Flask to power REST APIs, serve AI models, and ship quick web prototypes.
    Direction: Three parallel pipelines light up in sequence: a JSON API stream, an AI model endpoint, and a rapid prototype browser window.
    """
    s = Scene(p, d, a)
    rows = [
        ("r1", 590, "code", "REST API", "{ JSON }", BLUE),
        ("r2", 890, "brain", "AI MODEL", "PREDICT", YEL),
        ("r3", 1190, "screen", "PROTOTYPE", "SHIP FAST", GREEN),
    ]
    for i, (rk, yy, ic, title, sub, col) in enumerate(rows):
        hx = s.rgb(col)
        s.add(f'<rect id="{s.id(rk + "card")}" x="110" y="{yy - 95}" width="860" height="190" rx="28" fill="rgba(255,255,255,0.05)" stroke="{hx}" stroke-width="5" opacity="0.25"/>')
        s.icon(ic, rk + "ic", 210, yy, 110, col)
        s.add(
            f'<line x1="305" y1="{yy}" x2="645" y2="{yy}" stroke="rgba(255,255,255,0.16)" stroke-width="10" stroke-linecap="round"/>'
            f'<line id="{s.id(rk + "bar")}" x1="305" y1="{yy}" x2="645" y2="{yy}" stroke="{hx}" stroke-width="10" stroke-linecap="round" stroke-dasharray="345" stroke-dashoffset="345" {s.glow}/>'
            f'<circle id="{s.id(rk + "dot")}" cx="305" cy="{yy}" r="14" fill="{hx}" opacity="0" {s.glow}/>'
        )
        s.text(rk + "t", 475, yy - 34, title, 40, col, 900)
        s.add(f'<rect id="{s.id(rk + "bg")}" x="685" y="{yy - 44}" width="245" height="88" rx="18" fill="rgba(15,23,42,0.85)" stroke="{hx}" stroke-width="4" opacity="0.3"/>')
        s.text(rk + "s", 807, yy + 13, sub, 34, WHITE, 800)

        ti = 0.25 + i * max(0.8, d * 0.24)
        s.to(rk + "card", {"opacity": 1}, at=ti, dur=0.35)
        s.draw(rk + "bar", 345, at=ti + 0.1, dur=0.55)
        s.set(rk + "dot", {"opacity": 1}, at=ti + 0.1)
        s.loop(rk + "dot", {"x": 340}, 0.75, at=ti + 0.2)
        s.to(rk + "bg", {"opacity": 1, "scale": 1.05, "svgOrigin": f"807 {yy}"}, at=ti + 0.55, dur=0.3, ease="back.out(2)")
    return s.build()


def scene_7(p, d, a, sc):
    """34-38s STRONG_CLOSING
    VO: Small core, zero bloat—Flask turns Python code into live web apps.
    Direction: Next-episode card.
    """
    s = Scene(p, d, a)
    # Top payoff emblem
    _flask_mark(s, "fl", 540, 585, 1.2, HEX_GREEN)
    s.text("zb", 540, 745, "ZERO BLOAT", 44, GREEN, 900)

    # Next-episode card
    s.add(
        f'<rect id="{s.id("card")}" x="140" y="840" width="800" height="440" rx="34" fill="rgba(15,23,42,0.9)" stroke="{HEX_BLUE}" stroke-width="6" {s.glow}/>'
    )
    s.text("nxt", 540, 925, "NEXT EPISODE", 34, BLUE, 800)
    s.text("ttl", 540, 1020, "FLASK VS DJANGO", 56, WHITE, 900)
    s.icon("bolt", "b1", 390, 1160, 105, GREEN)
    s.text("vs", 540, 1175, "VS", 42, YEL, 900)
    s.icon("gear", "g1", 690, 1160, 105, ORANGE)

    s.enter("fl", {"scale": 0.4, "svgOrigin": "540 585"}, at=0.1, dur=0.45, ease="back.out(2)")
    s.enter("zb", {"y": 20}, at=0.25, dur=0.35)
    s.enter("card", {"y": 60, "scale": 0.94, "svgOrigin": "540 1060"}, at=0.4, dur=0.5, ease="back.out(1.6)")
    s.enter("nxt", {"opacity": 0}, at=0.6, dur=0.3)
    s.enter("ttl", {"scale": 0.85, "svgOrigin": "540 1020"}, at=0.7, dur=0.4)
    s.enter("b1", {"x": -40}, at=0.85, dur=0.4)
    s.enter("g1", {"x": 40}, at=0.85, dur=0.4)
    s.loop("fl", {"y": -10}, 0.9, at=0.7)
    s.loop("g1", {"rotation": 30, "svgOrigin": "690 1160"}, 1.4, at=1.2)
    return s.build()
