import math
from PIL import Image, ImageDraw, ImageFont


WIDTH = 1080
HEIGHT = 1920


def draw_stickman(
    draw: ImageDraw.ImageDraw,
    cx: int,
    cy: int,
    color: tuple[int, int, int],
    t_norm: float,
    is_speaking: bool,
    facing: int = 1,  # 1 = right, -1 = left
    scale: float = 1.0,
):
    """Draw an expressive animated stickman with blinking, nodding, and gesturing."""
    bob = int(6 * math.sin(t_norm * math.pi * (6 if is_speaking else 2)))
    head_y = cy - int(110 * scale) + bob
    head_r = int(34 * scale)

    # Head
    draw.ellipse(
        [cx - head_r, head_y - head_r, cx + head_r, head_y + head_r],
        fill=(255, 255, 255, 240),
        outline=color,
        width=6,
    )
    # Eyes (blink briefly)
    blink = (int(t_norm * 24) % 45) == 0
    eye_dx = int(10 * facing * scale)
    eye_y = head_y - int(4 * scale)
    if blink:
        draw.line([(cx + eye_dx - 10, eye_y), (cx + eye_dx + 2, eye_y)], fill=color, width=3)
        draw.line([(cx + eye_dx + 8, eye_y), (cx + eye_dx + 18, eye_y)], fill=color, width=3)
    else:
        draw.ellipse([cx + eye_dx - 8, eye_y - 4, cx + eye_dx, eye_y + 4], fill=color)
        draw.ellipse([cx + eye_dx + 8, eye_y - 4, cx + eye_dx + 16, eye_y + 4], fill=color)

    # Mouth (animated open/close when speaking)
    mouth_y = head_y + int(12 * scale)
    if is_speaking and int(t_norm * 18) % 2 == 0:
        draw.ellipse([cx + eye_dx - 4, mouth_y - 4, cx + eye_dx + 10, mouth_y + 6], fill=color)
    else:
        draw.arc([cx + eye_dx - 6, mouth_y - 6, cx + eye_dx + 12, mouth_y + 6], 10, 170, fill=color, width=3)

    # Torso
    neck_y = head_y + head_r
    hip_y = cy + int(20 * scale)
    draw.line([(cx, neck_y), (cx, hip_y)], fill=color, width=8)

    # Arms (gesturing toward center if speaking)
    shoulder_y = neck_y + int(22 * scale)
    wave = int(28 * math.sin(t_norm * math.pi * 6)) if is_speaking else int(6 * math.sin(t_norm * math.pi * 2))
    front_hand_x = cx + int(facing * 78 * scale)
    front_hand_y = shoulder_y - int(25 * scale) + wave
    back_hand_x = cx - int(facing * 52 * scale)
    back_hand_y = shoulder_y + int(35 * scale)
    draw.line([(cx, shoulder_y), (front_hand_x, front_hand_y)], fill=color, width=7)
    draw.line([(cx, shoulder_y), (back_hand_x, back_hand_y)], fill=color, width=7)

    # Legs
    foot_y = cy + int(115 * scale)
    draw.line([(cx, hip_y), (cx - int(32 * scale), foot_y)], fill=color, width=8)
    draw.line([(cx, hip_y), (cx + int(32 * scale), foot_y)], fill=color, width=8)


def draw_stickmen_scene(
    draw: ImageDraw.ImageDraw,
    t_norm: float,
    heading: str,
    caption: str,
    speaker: str,
    font_heading: ImageFont.ImageFont,
    font_small: ImageFont.ImageFont,
    wrap_fn,
):
    """2 Stickmen explaining a concept around a central whiteboard."""
    # Floor line
    draw.line([(80, 1270), (WIDTH - 80, 1270)], fill=(148, 163, 184, 160), width=4)

    # Central whiteboard / easel
    wb_x0, wb_y0, wb_x1, wb_y1 = 270, 560, 810, 950
    draw.rounded_rectangle(
        [wb_x0, wb_y0, wb_x1, wb_y1],
        radius=26,
        fill=(255, 255, 255, 240),
        outline=(51, 65, 85, 255),
        width=6,
    )
    # Whiteboard stand legs
    draw.line([(360, wb_y1), (320, 1270)], fill=(71, 85, 105, 220), width=8)
    draw.line([(720, wb_y1), (760, 1270)], fill=(71, 85, 105, 220), width=8)

    # Whiteboard content
    wy = wb_y0 + 34
    for line in wrap_fn(draw, heading, font_heading, 480)[:2]:
        draw.text((wb_x0 + 32, wy), line, font=font_heading, fill=(15, 23, 42, 255))
        wy += 56
    draw.line([(wb_x0 + 32, wy + 12), (wb_x1 - 32, wy + 12)], fill=(16, 185, 129, 220), width=5)
    wy += 34
    for line in wrap_fn(draw, caption, font_small, 470)[:4]:
        draw.text((wb_x0 + 32, wy), line, font=font_small, fill=(51, 65, 85, 255))
        wy += 40

    # Left stickman (Alex - Teal) & Right stickman (Sam - Amber)
    left_speaking = speaker != "right"
    draw_stickman(draw, 175, 1155, (13, 148, 136), t_norm, is_speaking=left_speaking, facing=1, scale=0.95)
    draw_stickman(draw, 905, 1155, (217, 119, 6), t_norm, is_speaking=not left_speaking, facing=-1, scale=0.95)

    # Speech bubble over active speaker
    bx0, by0, bx1, by1 = (70, 910, 320, 1005) if left_speaking else (760, 910, 1010, 1005)
    draw.rounded_rectangle(
        [bx0, by0, bx1, by1],
        radius=20,
        fill=(15, 23, 42, 235),
        outline=(16, 185, 129) if left_speaking else (245, 158, 11),
        width=3,
    )
    label = "Alex: Look!" if left_speaking else "Sam: Got it!"
    draw.text((bx0 + 24, by0 + 28), label, font=font_small, fill=(255, 255, 255, 255))


def draw_car_aero(draw: ImageDraw.ImageDraw, t_norm: float, accent: tuple[int, int, int], font_small: ImageFont.ImageFont):
    """Animated F1 car silhouette with airflow streamlines & downforce arrows."""
    track_y = 1090
    draw.line([(60, track_y), (WIDTH - 60, track_y)], fill=(255, 255, 255, 160), width=5)
    # Moving road dashes
    offset = int((t_norm * 900) % 140)
    for x in range(80 - offset, WIDTH - 60, 140):
        draw.rectangle([x, track_y + 18, x + 70, track_y + 26], fill=(*accent, 180))

    # F1 Car silhouette
    car_pts = [
        (170, track_y - 25), (270, track_y - 25), (340, track_y - 80),
        (540, track_y - 95), (620, track_y - 135), (780, track_y - 110),
        (860, track_y - 175), (910, track_y - 175), (900, track_y - 30),
        (170, track_y - 25),
    ]
    draw.polygon(car_pts, fill=(220, 38, 38, 230), outline=(255, 255, 255, 220), width=3)

    # Wheels
    for wx in (300, 770):
        wy = track_y - 42
        draw.ellipse([wx - 48, wy - 48, wx + 48, wy + 48], fill=(20, 20, 24, 255), outline=(200, 200, 210, 255), width=6)
        ang = t_norm * math.pi * 8
        draw.line([(wx - int(28 * math.cos(ang)), wy - int(28 * math.sin(ang))), (wx + int(28 * math.cos(ang)), wy + int(28 * math.sin(ang)))], fill=(160, 160, 175), width=4)

    # Animated airflow streamlines
    for lane, base_y in enumerate([740, 800, 860]):
        pts = []
        for x in range(80, WIDTH - 80, 30):
            bump = -70 * math.exp(-((x - 580) ** 2) / 38000.0)
            wave = 8 * math.sin(x * 0.02 - t_norm * math.pi * 8 + lane)
            pts.append((x, int(base_y + bump + wave)))
        draw.line(pts, fill=(56, 189, 248, 200), width=4)

    # Downforce arrows pushing car down
    pulse = int(14 * math.sin(t_norm * math.pi * 4))
    for ax in (380, 600, 820):
        ay0 = 640 + pulse
        ay1 = 830 + pulse
        draw.line([(ax, ay0), (ax, ay1)], fill=(250, 204, 21, 240), width=6)
        draw.polygon([(ax - 16, ay1 - 18), (ax + 16, ay1 - 18), (ax, ay1 + 8)], fill=(250, 204, 21, 240))
    draw.text((340, 575), "DOWNFORCE > CAR WEIGHT", font=font_small, fill=(250, 204, 21, 255))


def draw_space_orbit(draw: ImageDraw.ImageDraw, t_norm: float, accent: tuple[int, int, int], font_small: ImageFont.ImageFont):
    """Animated starfield, curved Earth, and orbiting spacecraft in free fall."""
    # Twinkling stars
    for i in range(45):
        sx = (i * 193 + 47) % WIDTH
        sy = 260 + (i * 271) % 920
        r = 2 + (i % 3)
        alpha = 120 + int(120 * abs(math.sin(t_norm * math.pi * 3 + i)))
        draw.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(255, 255, 255, alpha))

    # Curved Earth at bottom of stage
    earth_cx, earth_cy, earth_r = 540, 1580, 560
    draw.ellipse([earth_cx - earth_r, earth_cy - earth_r, earth_cx + earth_r, earth_cy + earth_r], fill=(29, 78, 216, 230), outline=(56, 189, 248, 255), width=6)

    # Orbit arc
    orbit_r = 760
    draw.arc([earth_cx - orbit_r, earth_cy - orbit_r, earth_cx + orbit_r, earth_cy + orbit_r], 210, 330, fill=(255, 255, 255, 90), width=3)

    # Moving satellite / astronaut
    angle = math.radians(225 + 90 * t_norm)
    sat_x = int(earth_cx + orbit_r * math.cos(angle))
    sat_y = int(earth_cy + orbit_r * math.sin(angle))
    draw.rounded_rectangle([sat_x - 24, sat_y - 16, sat_x + 24, sat_y + 16], radius=8, fill=(248, 250, 252, 255), outline=accent, width=3)
    draw.rectangle([sat_x - 56, sat_y - 8, sat_x - 26, sat_y + 8], fill=(56, 189, 248, 230))
    draw.rectangle([sat_x + 26, sat_y - 8, sat_x + 56, sat_y + 8], fill=(56, 189, 248, 230))

    # Gravity arrow toward Earth center
    gx = int(sat_x + (earth_cx - sat_x) * 0.2)
    gy = int(sat_y + (earth_cy - sat_y) * 0.2)
    draw.line([(sat_x, sat_y), (gx, gy)], fill=(251, 191, 36, 240), width=5)
    draw.text((250, 620), "CONTINUOUS FREE FALL = WEIGHTLESSNESS", font=font_small, fill=(147, 197, 253, 255))


def draw_undersea_cables(draw: ImageDraw.ImageDraw, t_norm: float, accent: tuple[int, int, int], font_small: ImageFont.ImageFont):
    """Animated ocean surface, seabed, and glowing fiber-optic light pulses."""
    # Ocean water band
    draw.rectangle([60, 660, WIDTH - 60, 1140], fill=(12, 74, 110, 130), outline=(56, 189, 248, 150), width=2)
    # Continents
    draw.rounded_rectangle([60, 620, 230, 820], radius=16, fill=(217, 119, 6, 200))
    draw.rounded_rectangle([WIDTH - 230, 620, WIDTH - 60, 820], radius=16, fill=(217, 119, 6, 200))

    # Fiber cable curve on seabed
    pts = []
    for x in range(180, WIDTH - 170, 20):
        t = (x - 180) / float(WIDTH - 360)
        y = int(780 + 290 * math.sin(math.pi * t))
        pts.append((x, y))
    draw.line(pts, fill=(34, 211, 238, 220), width=7)

    # Light packets racing along cable
    for k in range(3):
        p = (t_norm * 1.6 + k * 0.33) % 1.0
        px = int(180 + (WIDTH - 360) * p)
        py = int(780 + 290 * math.sin(math.pi * p))
        draw.ellipse([px - 14, py - 14, px + 14, py + 14], fill=(255, 255, 255, 255), outline=(34, 211, 238, 255), width=4)

    draw.text((220, 585), "99% OF INTERNET DATA = UNDERSEA FIBER", font=font_small, fill=(165, 243, 252, 255))


def draw_math_paradox(draw: ImageDraw.ImageDraw, t_norm: float, accent: tuple[int, int, int], font_small: ImageFont.ImageFont):
    """Animated 23-person grid lighting up a matching pair + 50.7% meter."""
    lit_count = max(2, int(t_norm * 23))
    cols, rows = 6, 4
    start_x, start_y = 190, 640
    for i in range(23):
        c, r = i % cols, i // cols
        px = start_x + c * 135
        py = start_y + r * 105
        is_match = i in (4, 17) and lit_count >= 18
        is_lit = i < lit_count
        fill = (250, 204, 21, 255) if is_match else ((*accent, 220) if is_lit else (255, 255, 255, 35))
        draw.ellipse([px - 24, py - 24, px + 24, py + 24], fill=fill, outline=(255, 255, 255, 180), width=2)

    # Probability meter
    pct = min(50.7, 50.7 * min(1.0, t_norm * 1.2))
    draw.rounded_rectangle([160, 1080, WIDTH - 160, 1140], radius=24, fill=(255, 255, 255, 25), outline=(255, 255, 255, 90), width=2)
    fill_w = int((WIDTH - 320) * (pct / 100.0))
    draw.rounded_rectangle([160, 1080, 160 + max(24, fill_w), 1140], radius=24, fill=(*accent, 230))
    draw.text((260, 1165), f"23 PEOPLE -> {pct:.1f}% MATCH CHANCE", font=font_small, fill=(255, 255, 255, 255))


def draw_code_pointers(draw: ImageDraw.ImageDraw, t_norm: float, accent: tuple[int, int, int], font_small: ImageFont.ImageFont):
    """Animated IDE card showing variable labels pointing to memory values."""
    draw.rounded_rectangle([120, 600, WIDTH - 120, 1130], radius=28, fill=(15, 23, 42, 235), outline=(56, 189, 248, 180), width=3)
    draw.ellipse([160, 635, 180, 655], fill=(239, 68, 68))
    draw.ellipse([195, 635, 215, 655], fill=(245, 158, 11))
    draw.ellipse([230, 635, 250, 655], fill=(34, 197, 94))

    # Label boxes on left, Value boxes on right
    draw.rounded_rectangle([190, 730, 360, 810], radius=16, fill=(56, 189, 248, 60), outline=(56, 189, 248), width=3)
    draw.text((240, 750), "x", font=font_small, fill=(255, 255, 255))

    draw.rounded_rectangle([190, 910, 360, 990], radius=16, fill=(16, 185, 129, 60), outline=(16, 185, 129), width=3)
    draw.text((240, 930), "y", font=font_small, fill=(255, 255, 255))

    draw.rounded_rectangle([690, 730, 880, 810], radius=16, fill=(255, 255, 255, 25), outline=(255, 255, 255, 160), width=2)
    draw.text((755, 750), "10", font=font_small, fill=(255, 255, 255))

    draw.rounded_rectangle([690, 910, 880, 990], radius=16, fill=(255, 255, 255, 25), outline=(255, 255, 255, 160), width=2)
    draw.text((755, 930), "20", font=font_small, fill=(255, 255, 255))

    # Animated pointer from x: moves from 10 to 20 halfway through
    target_y = 770 if t_norm < 0.5 else 950
    draw.line([(365, 770), (685, target_y)], fill=(56, 189, 248, 255), width=6)
    draw.line([(365, 950), (685, 770)], fill=(16, 185, 129, 255), width=6)


def draw_art_gallery(draw: ImageDraw.ImageDraw, t_norm: float, accent: tuple[int, int, int], font_small: ImageFont.ImageFont):
    """Animated museum gallery frame with sweeping spotlight & color swatches."""
    # Ornate gold frame
    draw.rounded_rectangle([240, 560, WIDTH - 240, 1070], radius=12, fill=(30, 27, 24, 240), outline=(217, 179, 92, 255), width=14)
    draw.rectangle([280, 600, WIDTH - 280, 1030], fill=(45, 55, 72, 255), outline=(180, 145, 70, 220), width=4)

    # Stylized canvas landscape inside frame
    draw.ellipse([360, 660, 540, 840], fill=(245, 158, 11, 210))
    draw.polygon([(280, 1030), (480, 820), (680, 1030)], fill=(16, 185, 129, 170))
    draw.polygon([(460, 1030), (660, 780), (800, 1030)], fill=(20, 83, 45, 200))

    # Sweeping spotlight circle
    spot_x = int(400 + 280 * (0.5 + 0.5 * math.sin(t_norm * math.pi * 2)))
    draw.ellipse([spot_x - 130, 670, spot_x + 130, 930], outline=(254, 240, 138, 180), width=4)

    # 60-30-10 swatches below frame
    swatches = [((24, 24, 27), "60%"), ((71, 85, 105), "30%"), (accent, "10%")]
    for i, (col, lbl) in enumerate(swatches):
        sx = 250 + i * 210
        draw.rounded_rectangle([sx, 1110, sx + 160, 1175], radius=16, fill=(*col, 255), outline=(255, 255, 255, 180), width=2)
        draw.text((sx + 50, 1126), lbl, font=font_small, fill=(255, 255, 255))


def draw_history_timeline(draw: ImageDraw.ImageDraw, t_norm: float, accent: tuple[int, int, int], font_small: ImageFont.ImageFont):
    """Animated historical era timeline comparing Pyramids, Cleopatra, and iPhone."""
    y_line = 860
    draw.line([(120, y_line), (WIDTH - 120, y_line)], fill=(217, 179, 92, 110), width=6)
    prog_x = int(120 + (WIDTH - 240) * min(1.0, t_norm * 1.15))
    draw.line([(120, y_line), (prog_x, y_line)], fill=(245, 158, 11, 255), width=8)

    eras = [
        (180, "2560 BCE", "Great Pyramid"),
        (760, "69 BCE", "Cleopatra"),
        (920, "2007 CE", "iPhone"),
    ]
    for ex, yr, lbl in eras:
        lit = prog_x >= ex - 10
        r = 20 if lit else 12
        draw.ellipse([ex - r, y_line - r, ex + r, y_line + r], fill=(245, 158, 11, 255 if lit else 100), outline=(255, 255, 255, 220), width=3)
        draw.text((ex - 70, y_line - 80), yr, font=font_small, fill=(253, 224, 71, 255 if lit else 130))
        draw.text((ex - 80, y_line + 45), lbl, font=font_small, fill=(255, 255, 255, 240 if lit else 130))


def draw_finance_chart(draw: ImageDraw.ImageDraw, t_norm: float, accent: tuple[int, int, int], font_small: ImageFont.ImageFont):
    """Animated compounding exponential curve & milestone bars."""
    x0, y0, x1, y1 = 140, 1080, WIDTH - 140, 600
    draw.line([(x0, y0), (x1, y0)], fill=(255, 255, 255, 160), width=4)
    draw.line([(x0, y0), (x0, y1)], fill=(255, 255, 255, 160), width=4)

    pts = []
    steps = max(2, int(30 * min(1.0, t_norm * 1.15)))
    for i in range(steps):
        u = i / 29.0
        px = int(x0 + (x1 - x0) * u)
        py = int(y0 - (y0 - y1) * (u ** 2.3))
        pts.append((px, py))
    if len(pts) >= 2:
        draw.line(pts, fill=(*accent, 255), width=8)
        lx, ly = pts[-1]
        draw.ellipse([lx - 14, ly - 14, lx + 14, ly + 14], fill=(255, 255, 255, 255), outline=accent, width=4)
    draw.text((230, 1125), "COMPOUNDING ACCELERATES OVER TIME", font=font_small, fill=(167, 243, 208, 255))
