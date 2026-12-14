import math
import os
from random import Random
from PIL import Image, ImageDraw, ImageFont, ImageFilter

BASE = os.path.dirname(os.path.abspath(__file__))
OUT  = os.path.join(BASE, "articles", "2026", "03")
W, H = 1200, 630
TH   = 96
rng  = Random(42)   # deterministic


# ── Helper functions ────────────────────────────────────────────────────────

def fnt(size, bold=False, mono=False):
    candidates = []
    if mono:
        candidates = ["consolab.ttf", "consola.ttf", "cour.ttf", "DejaVuSansMono.ttf"]
    elif bold:
        candidates = ["segoeuib.ttf", "arialbd.ttf", "DejaVuSans-Bold.ttf"]
    else:
        candidates = ["segoeui.ttf", "arial.ttf", "DejaVuSans.ttf"]
    for name in candidates:
        try:
            return ImageFont.truetype(name, size)
        except (IOError, OSError):
            pass
    return ImageFont.load_default()


def layer():
    return Image.new("RGBA", (W, H), (0, 0, 0, 0))


def comp(base, over):
    return Image.alpha_composite(base.convert("RGBA"), over.convert("RGBA")).convert("RGB")


def make_thumb(img):
    """Center-crop to square, resize to TH×TH with LANCZOS."""
    w, h = img.size
    side = min(w, h)
    left = (w - side) // 2
    top  = (h - side) // 2
    cropped = img.crop((left, top, left + side, top + side))
    return cropped.resize((TH, TH), Image.LANCZOS)


def add_badge(img, date, keyword, artist):
    """Add date/keyword/artist badge overlay."""
    draw = ImageDraw.Draw(img, "RGBA")

    # Dark semi-transparent rectangle covering x=0..700, y=H-150..H
    draw.rectangle([(0, H - 150), (700, H)], fill=(0, 0, 0, 160))

    # Coral rounded-rectangle badge
    coral = (232, 115, 74)
    bx0, by0, bx1, by1 = 40, H - 138, 255, H - 96
    draw.rounded_rectangle([(bx0, by0), (bx1, by1)], radius=9, fill=coral)

    # White mono text on badge (date)
    f_date = fnt(26, mono=True)
    draw.text((bx0 + 10, by0 + 6), date, fill=(255, 255, 255), font=f_date)

    # White bold keyword
    f_kw = fnt(46, bold=True)
    draw.text((40, H - 86), keyword, fill=(255, 255, 255), font=f_kw)

    # Cream italic-look small text
    f_artist = fnt(18)
    draw.text((40, H - 34), f"in the style of {artist}", fill=(253, 240, 235, 180), font=f_artist)

    return img


# ── Eight motif functions ────────────────────────────────────────────────────

def img_kandinsky():
    """Wassily Kandinsky 'Composition VIII' style."""
    base = Image.new("RGB", (W, H), (18, 34, 72))

    # 1. Diagonal grid lines
    grid_layer = layer()
    gd = ImageDraw.Draw(grid_layer)
    step = 60
    line_color = (255, 255, 255, 25)
    # Top-left to bottom-right diagonals
    for offset in range(-H, W + H, step):
        gd.line([(offset, 0), (offset + H, H)], fill=line_color, width=1)
    # Orthogonal (top-right to bottom-left)
    for offset in range(0, W + H + step, step):
        gd.line([(offset, 0), (offset - H, H)], fill=line_color, width=1)
    base = comp(base, grid_layer)

    # 2. Large yellow circle
    c_layer = layer()
    cd = ImageDraw.Draw(c_layer)
    cd.ellipse([(640, -60), (1100, 400)], fill=(255, 215, 0, 230), outline=(0, 0, 0, 255), width=6)
    base = comp(base, c_layer)

    # 3. Red triangle (pointing up)
    t_layer = layer()
    td = ImageDraw.Draw(t_layer)
    td.polygon([(200, 520), (460, 520), (330, 180)], fill=(220, 30, 50, 220), outline=(0, 0, 0, 255))
    base = comp(base, t_layer)

    # 4. Blue pie-slice
    p_layer = layer()
    pd = ImageDraw.Draw(p_layer)
    pd.pieslice([(820, 280), (1180, 580)], start=190, end=350, fill=(30, 90, 220, 200), outline=(0, 0, 0, 255), width=5)
    base = comp(base, p_layer)

    # 5. Large black arc
    a_layer = layer()
    ad = ImageDraw.Draw(a_layer)
    ad.arc([(50, 50), (550, 550)], start=260, end=70, fill=(0, 0, 0, 255), width=8)
    base = comp(base, a_layer)

    # 6. Orange circle
    oc_layer = layer()
    ocd = ImageDraw.Draw(oc_layer)
    ocd.ellipse([(100, 80), (260, 240)], fill=(255, 120, 20, 220), outline=(0, 0, 0, 255), width=5)
    base = comp(base, oc_layer)

    # 7. Purple circle
    pc_layer = layer()
    pcd = ImageDraw.Draw(pc_layer)
    pcd.ellipse([(380, 30), (520, 170)], fill=(150, 50, 200, 200), outline=(0, 0, 0, 255), width=4)
    base = comp(base, pc_layer)

    # 8. Green diamond
    gm_layer = layer()
    gmd = ImageDraw.Draw(gm_layer)
    gmd.polygon([(550, 350), (640, 250), (730, 350), (640, 450)], fill=(40, 180, 90, 200), outline=(0, 0, 0, 255), width=4)
    base = comp(base, gm_layer)

    # 9. 10 small scatter circles
    scatter = layer()
    sd = ImageDraw.Draw(scatter)
    positions = [
        (150, 320), (320, 400), (490, 140), (700, 60), (850, 500),
        (950, 200), (1050, 80), (1100, 450), (60, 480), (420, 300),
    ]
    colors = [
        (255, 215, 0, 220), (220, 30, 50, 220), (255, 255, 255, 200),
        (0, 240, 255, 200), (255, 120, 20, 220), (150, 50, 200, 200),
        (50, 220, 50, 220), (255, 215, 0, 200), (0, 240, 255, 200), (220, 30, 50, 220),
    ]
    radii = [18, 14, 11, 20, 9, 16, 13, 15, 12, 17]
    for (px, py), col, r in zip(positions, colors, radii):
        sd.ellipse([(px - r, py - r), (px + r, py + r)], fill=col, outline=(0, 0, 0, 255), width=2)
    base = comp(base, scatter)

    # 10. 3 bold lines
    lines_layer = layer()
    ld = ImageDraw.Draw(lines_layer)
    ld.line([(0, 400), (400, 100)], fill=(0, 0, 0, 255), width=4)
    ld.line([(500, 600), (900, 200)], fill=(0, 0, 0, 255), width=3)
    ld.line([(800, 600), (1100, 300)], fill=(255, 255, 255, 255), width=2)
    base = comp(base, lines_layer)

    return base


def img_mondrian():
    """Piet Mondrian 'Broadway Boogie Woogie' style."""
    base = Image.new("RGB", (W, H), (245, 240, 225))
    draw = ImageDraw.Draw(base)

    YELLOW = (255, 215, 0)
    RED    = (220, 40, 40)
    BLUE   = (30, 80, 200)
    BLACK  = (20, 20, 20)

    grid_x = [0, 120, 230, 340, 460, 560, 680, 790, 910, 1010, 1120, W]
    grid_y = [0, 80, 160, 250, 340, 420, 510, 600, H]
    band_w = 16

    # 1. Yellow bands
    for gx in grid_x[1:-1]:
        draw.rectangle([(gx - band_w // 2, 0), (gx + band_w // 2, H)], fill=YELLOW)
    for gy in grid_y[1:-1]:
        draw.rectangle([(0, gy - band_w // 2), (W, gy + band_w // 2)], fill=YELLOW)

    # 2. Intersection blocks
    cycle_colors = [RED, BLUE, YELLOW, (245, 240, 225), RED, BLUE, RED, (245, 240, 225), BLUE, RED, BLUE, (245, 240, 225)]
    idx = 0
    for i, gx in enumerate(grid_x[1:-1]):
        for j, gy in enumerate(grid_y[1:-1]):
            col = cycle_colors[idx % len(cycle_colors)]
            idx += 1
            cx = gx - band_w // 2
            cy = gy - band_w // 2
            draw.rectangle([(cx - 5, cy - 5), (cx + 15, cy + 15)], fill=col)

    # 3. Filled grid cells (big coloured rectangles)
    inset = band_w // 2 + 2
    colored_cells = [
        (0, 0, RED),   (2, 1, BLUE),  (5, 0, RED),
        (1, 3, BLUE),  (4, 2, RED),   (7, 1, BLUE),
        (3, 5, RED),   (6, 3, BLUE),  (9, 4, RED),
        (8, 6, BLUE),  (10, 2, RED),
    ]
    for ci, cj, col in colored_cells:
        if ci < len(grid_x) - 1 and cj < len(grid_y) - 1:
            x0 = grid_x[ci] + inset
            y0 = grid_y[cj] + inset
            x1 = grid_x[ci + 1] - inset
            y1 = grid_y[cj + 1] - inset
            if x1 > x0 and y1 > y0:
                draw.rectangle([(x0, y0), (x1, y1)], fill=col)

    # 4. Grid lines on top
    for gx in grid_x:
        draw.line([(gx, 0), (gx, H)], fill=BLACK, width=2)
    for gy in grid_y:
        draw.line([(0, gy), (W, gy)], fill=BLACK, width=2)

    return base


def img_futurism():
    """Giacomo Balla / Italian Futurism speed style."""
    base = Image.new("RGBA", (W, H), (5, 5, 20, 255))

    VP = (1100, 315)

    colors_list = [
        (0, 240, 255),   # cyan
        (255, 0, 200),   # magenta
        (255, 220, 0),   # yellow
        (0, 255, 80),    # lime
        (255, 80, 0),    # orange
        (160, 0, 255),   # violet
        (255, 255, 255), # white
        (0, 160, 255),   # sky
        (255, 40, 80),   # hotpink
        (120, 255, 0),   # yelgreen
    ]

    # 1. 18 radiating planes from VP
    fan_half = math.radians(130)
    base_angle = math.pi  # pointing left
    planes_layer = layer()
    pd = ImageDraw.Draw(planes_layer)
    for i in range(18):
        t1 = base_angle - fan_half + (2 * fan_half * i / 18)
        t2 = base_angle - fan_half + (2 * fan_half * (i + 1) / 18)
        dist = 1300
        fp1 = (VP[0] + dist * math.cos(t1), VP[1] + dist * math.sin(t1))
        fp2 = (VP[0] + dist * math.cos(t2), VP[1] + dist * math.sin(t2))
        col = colors_list[i % len(colors_list)]
        alpha = 120 + (i * 4) % 61
        draw_col = col + (alpha,)
        pd.polygon([VP, fp1, fp2], fill=draw_col)
    base = Image.alpha_composite(base, planes_layer)

    # 2. Horizontal motion lines
    ml_layer = layer()
    mld = ImageDraw.Draw(ml_layer)
    center_y = H // 2
    for k in range(15):
        ly = 30 + k * 42
        dist_from_center = abs(ly - center_y)
        intensity = max(60, 220 - dist_from_center)
        col = (min(255, intensity + 50), min(255, intensity + 20), 80, intensity)
        mld.line([(0, ly), (900, ly)], fill=col, width=1)
    base = Image.alpha_composite(base, ml_layer)

    # 3. Glow burst at VP
    glow_layer = layer()
    gd = ImageDraw.Draw(glow_layer)
    glow_radii = [(200, 40), (150, 60), (100, 80), (60, 110), (30, 150)]
    for r, a in glow_radii:
        gd.ellipse([(VP[0] - r, VP[1] - r), (VP[0] + r, VP[1] + r)], fill=(255, 255, 255, a))
    base = Image.alpha_composite(base, glow_layer)

    return base.convert("RGB")


def img_klimt():
    """Gustav Klimt 'The Kiss / Tree of Life' gold mosaic style."""
    base = Image.new("RGB", (W, H), (10, 10, 30))
    draw = ImageDraw.Draw(base)

    GOLD  = (212, 175, 55)
    GOLD2 = (255, 215, 80)
    TEAL  = (30, 150, 140)
    RUST  = (150, 50, 30)
    CREAM = (240, 220, 170)

    # 1. Background texture (20x20 patches)
    patch = 20
    for py in range(0, H, patch):
        for px in range(0, W, patch):
            r_val = rng.random()
            if r_val < 0.25:
                r = rng.randint(5, 20)
                g = rng.randint(5, 25)
                b = rng.randint(30, 60)
            elif r_val < 0.40:
                r = rng.randint(20, 40)
                g = rng.randint(100, 140)
                b = rng.randint(110, 150)
            else:
                r = rng.randint(5, 15)
                g = rng.randint(5, 15)
                b = rng.randint(20, 40)
            draw.rectangle([(px, py), (px + patch, py + patch)], fill=(r, g, b))

    # 2. Golden spiral
    spiral_layer = layer()
    sd = ImageDraw.Draw(spiral_layer)
    cx, cy = 600, 400
    for deg in range(0, 721, 3):
        angle = math.radians(deg)
        r = deg * 0.4
        rx = cx + r * math.cos(angle)
        ry = cy + r * 0.5 * math.sin(angle)
        sd.ellipse([(rx - 2, ry - 2), (rx + 2, ry + 2)], fill=GOLD + (200,))
    base = comp(base, spiral_layer)

    # 3. 6 branch spirals
    branch_layer = layer()
    bd = ImageDraw.Draw(branch_layer)
    for branch in range(6):
        ba = math.radians(branch * 60)
        bx = cx + 150 * math.cos(ba)
        by = cy + 150 * math.sin(ba)
        for deg in range(0, 361, 3):
            angle = math.radians(deg)
            r = deg * 0.2
            rx = bx + r * math.cos(angle)
            ry = by + r * math.sin(angle)
            bd.ellipse([(rx - 1, ry - 1), (rx + 1, ry + 1)], fill=GOLD + (180,))
    base = comp(base, branch_layer)

    # 4. 200 mosaic elements
    mosaic_layer = layer()
    md = ImageDraw.Draw(mosaic_layer)
    for _ in range(200):
        mx = rng.randint(0, W)
        my = rng.randint(0, H)
        sz = rng.randint(6, 18)
        shape_type = rng.choice(["rect", "ellipse", "tri", "eye"])
        col_r = rng.random()
        if col_r < 0.50:
            col = GOLD
        elif col_r < 0.70:
            col = TEAL
        elif col_r < 0.85:
            col = RUST
        else:
            col = CREAM
        alpha = rng.randint(160, 220)
        col_a = col + (alpha,)
        if shape_type == "rect":
            md.rectangle([(mx, my), (mx + sz, my + sz)], fill=col_a)
        elif shape_type == "ellipse":
            md.ellipse([(mx - sz // 2, my - sz // 2), (mx + sz // 2, my + sz // 2)], fill=col_a)
        elif shape_type == "tri":
            md.polygon([(mx, my + sz), (mx + sz, my + sz), (mx + sz // 2, my)], fill=col_a)
        else:  # eye
            md.ellipse([(mx - sz, my - sz // 2), (mx + sz, my + sz // 2)], fill=col_a)
            inner = sz // 3
            md.ellipse([(mx - inner, my - inner), (mx + inner, my + inner)], fill=(10, 10, 30, alpha))
    base = comp(base, mosaic_layer)

    # 5. 3 large gold circle outlines
    circle_layer = layer()
    cd = ImageDraw.Draw(circle_layer)
    circles = [(800, 150, 120), (400, 480, 90), (1050, 400, 100)]
    for gcx, gcy, gr in circles:
        cd.ellipse([(gcx - gr, gcy - gr), (gcx + gr, gcy + gr)],
                   fill=GOLD + (80,), outline=GOLD2 + (150,), width=3)
    base = comp(base, circle_layer)

    return base


def img_klee():
    """Paul Klee 'Fire in the Evening' / Magic Squares style."""
    base = Image.new("RGB", (W, H), (20, 20, 30))
    draw = ImageDraw.Draw(base)

    cell_w, cell_h = 72, 52
    cols = math.ceil(W / cell_w) + 1
    rows = math.ceil(H / cell_h) + 1

    warm_palette  = [(180,40,20),(200,80,30),(220,120,40),(240,160,60),(200,60,80),(180,100,40),(220,80,50),(200,140,60)]
    mid_palette   = [(150,80,150),(180,100,160),(120,80,120),(200,120,180),(140,120,60),(160,140,80),(120,160,100),(100,140,80)]
    cool_palette  = [(40,80,160),(60,100,180),(80,120,200),(40,60,140),(60,140,180),(80,160,200),(40,100,160),(60,80,140)]

    for row in range(rows):
        y0 = row * cell_h
        y_center = y0 + cell_h // 2
        # Determine zone
        if y_center > H * 2 // 3:
            palette = warm_palette
        elif y_center > H // 3:
            palette = mid_palette
        else:
            palette = cool_palette

        for col in range(cols):
            x0 = col * cell_w
            idx = (row * 3 + col * 2) % len(palette)
            base_col = palette[idx]
            r = max(0, min(255, base_col[0] + rng.randint(-15, 15)))
            g = max(0, min(255, base_col[1] + rng.randint(-15, 15)))
            b = max(0, min(255, base_col[2] + rng.randint(-15, 15)))
            draw.rectangle([(x0, y0), (x0 + cell_w, y0 + cell_h)], fill=(r, g, b))

    # Grid lines
    for col in range(cols + 1):
        x = col * cell_w
        draw.line([(x, 0), (x, H)], fill=(10, 10, 15), width=2)
    for row in range(rows + 1):
        y = row * cell_h
        draw.line([(0, y), (W, y)], fill=(10, 10, 15), width=2)

    # Node highlights
    nodes = [(3,2),(6,4),(9,2),(12,5),(5,6),(10,7),(8,3),(4,5),(11,1)]
    node_centers = []
    for (nc, nr) in nodes:
        nx = nc * cell_w + cell_w // 2
        ny = nr * cell_h + cell_h // 2
        node_centers.append((nx, ny))
        r_n = 16
        draw.ellipse([(nx - r_n, ny - r_n), (nx + r_n, ny + r_n)],
                     fill=(255, 255, 255), outline=(180, 180, 180), width=2)

    # Node connections
    conn_layer = layer()
    cld = ImageDraw.Draw(conn_layer)
    for i in range(len(node_centers) - 1):
        nx1, ny1 = node_centers[i]
        nx2, ny2 = node_centers[i + 1]
        cld.line([(nx1, ny1), (nx2, ny2)], fill=(255, 255, 255, 120), width=2)
    base = comp(base, conn_layer)

    return base


def img_delaunay():
    """Robert Delaunay 'Simultaneous Discs' / Orphism style."""
    base = Image.new("RGB", (W, H), (15, 15, 25))

    spectral = [
        (255, 255, 255),  # white (innermost)
        (200, 30, 180),   # magenta
        (100, 30, 220),   # violet
        (30, 120, 255),   # blue
        (50, 200, 60),    # green
        (255, 220, 0),    # yellow
        (255, 100, 0),    # orange
        (220, 30, 50),    # red (outermost)
    ]

    main_discs = [(300, 200, 220), (800, 380, 280), (130, 500, 180)]

    for dcx, dcy, max_r in main_discs:
        disc_layer = layer()
        dd = ImageDraw.Draw(disc_layer)
        ring_w = max_r // 8
        for ring_idx in range(7, -1, -1):
            r = max_r - ring_idx * ring_w
            col = spectral[ring_idx]
            dd.ellipse([(dcx - r, dcy - r), (dcx + r, dcy + r)], fill=col + (210,))
        base = comp(base, disc_layer)

    # Accent discs
    accent_discs = [(950, 120, 120), (550, 100, 90), (1100, 500, 150)]
    accent_spectral = [
        (255, 255, 255),
        (255, 220, 0),
        (30, 120, 255),
        (220, 30, 50),
    ]
    for dcx, dcy, max_r in accent_discs:
        acc_layer = layer()
        ad = ImageDraw.Draw(acc_layer)
        ring_w = max_r // 4
        for ring_idx in range(3, -1, -1):
            r = max_r - ring_idx * ring_w
            col = accent_spectral[ring_idx]
            ad.ellipse([(dcx - r, dcy - r), (dcx + r, dcy + r)], fill=col + (180,))
        base = comp(base, acc_layer)

    return base


def img_miro():
    """Joan Miro abstract biomorphic style."""
    base = Image.new("RGB", (W, H), (20, 20, 60))

    # 1. Background blobs
    blob_layer = layer()
    bd = ImageDraw.Draw(blob_layer)
    bd.ellipse([(0, 100), (800, H)], fill=(30, 30, 80, 100))
    bd.ellipse([(200, 0), (W, 500)], fill=(25, 25, 70, 80))
    base = comp(base, blob_layer)

    # 2. Biomorphic shapes
    shapes = [
        ([(200,100),(320,80),(380,150),(350,280),(250,310),(160,240),(140,160)], (220,50,50,220)),
        ([(550,200),(680,160),(760,240),(740,380),(620,420),(520,350),(480,270)], (255,215,0,220)),
        ([(850,80),(980,100),(1040,200),(990,330),(880,360),(800,280),(790,170)], (40,120,220,220)),
        ([(100,400),(220,380),(280,460),(230,560),(130,570),(80,490)], (50,180,80,220)),
        ([(700,430),(820,400),(880,480),(840,570),(730,590),(660,510)], (255,100,30,220)),
    ]
    for pts, col in shapes:
        sh_layer = layer()
        shd = ImageDraw.Draw(sh_layer)
        shd.polygon(pts, fill=col)
        base = comp(base, sh_layer)
        # Black outline as closed polyline
        outline_layer = layer()
        od = ImageDraw.Draw(outline_layer)
        od.line(pts + [pts[0]], fill=(0, 0, 0, 220), width=5)
        base = comp(base, outline_layer)

    # 3. Stars
    def make_star(cx, cy, r_o, r_i, n):
        pts = []
        for k in range(n * 2):
            angle = math.radians(-90 + k * 180 / n)
            r = r_o if k % 2 == 0 else r_i
            pts.append((cx + r * math.cos(angle), cy + r * math.sin(angle)))
        return pts

    stars = [
        (1060, 200, 60, 25, 5, (255,255,255,220)),
        (440,  100, 45, 18, 6, (255,215,0,220)),
        (900,  500, 50, 22, 4, (220,30,50,220)),
        (1150, 420, 35, 14, 5, (255,255,255,220)),
        (320,  510, 40, 16, 6, (40,120,220,220)),
    ]
    for scx, scy, ro, ri, n, col in stars:
        star_pts = make_star(scx, scy, ro, ri, n)
        sl = layer()
        sld = ImageDraw.Draw(sl)
        sld.polygon(star_pts, fill=col)
        base = comp(base, sl)

    # 4. Connecting lines between shape centroids
    def centroid(pts):
        return (sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts))

    centroids = [centroid(pts) for pts, _ in shapes]
    lines_layer = layer()
    ld = ImageDraw.Draw(lines_layer)
    for i in range(len(centroids) - 1):
        ld.line([centroids[i], centroids[i+1]], fill=(255, 255, 255, 150), width=2)
    base = comp(base, lines_layer)

    # 5. Scatter dots
    dots = [
        (470, 480, 18, (255,255,255,220)),
        (750, 150, 14, (220,30,50,220)),
        (1000,350, 20, (255,215,0,220)),
        (150, 300, 12, (255,255,255,220)),
        (1100, 80, 16, (40,120,220,220)),
        (640, 540, 14, (255,255,255,220)),
    ]
    dot_layer = layer()
    dd = ImageDraw.Draw(dot_layer)
    for dx, dy, dr, col in dots:
        dd.ellipse([(dx-dr, dy-dr), (dx+dr, dy+dr)], fill=col, outline=(0,0,0,220), width=2)
    base = comp(base, dot_layer)

    return base


def img_malevich():
    """Kazimir Malevich 'Suprematism' pure geometry."""
    base = Image.new("RGBA", (W, H), (240, 235, 220, 255))

    def rotated_rect_pts(x0, y0, x1, y1, angle_deg):
        cx = (x0 + x1) / 2
        cy = (y0 + y1) / 2
        hw = (x1 - x0) / 2
        hh = (y1 - y0) / 2
        angle = math.radians(angle_deg)
        corners = [(-hw, -hh), (hw, -hh), (hw, hh), (-hw, hh)]
        rotated = []
        for rx, ry in corners:
            nx = cx + rx * math.cos(angle) - ry * math.sin(angle)
            ny = cy + rx * math.sin(angle) + ry * math.cos(angle)
            rotated.append((nx, ny))
        return rotated

    shapes = [
        # (type, params, fill)
        ("poly", rotated_rect_pts(480, 180, 920, 460, -12), (20, 15, 10, 255)),
        ("ellipse", (370, 110, 600, 340), (210, 30, 30, 255)),
        ("poly", rotated_rect_pts(180, 345, 870, 425, 8),   (25, 45, 155, 255)),
        ("poly", rotated_rect_pts(745, 70, 875, 195, 22),   (235, 205, 0, 255)),
        ("poly", rotated_rect_pts(80, 132, 1120, 162, -3),  (20, 15, 10, 255)),
        ("poly", rotated_rect_pts(945, 295, 1065, 420, 17), (210, 30, 30, 255)),
        ("poly", rotated_rect_pts(140, 425, 410, 565, -6),  (25, 135, 125, 255)),
    ]

    for stype, sparams, col in shapes:
        sl = layer()
        sld = ImageDraw.Draw(sl)
        if stype == "poly":
            sld.polygon(sparams, fill=col)
        else:
            sld.ellipse(sparams, fill=col)
        base = Image.alpha_composite(base, sl)

    return base.convert("RGB")


def img_seurat_20260321():
    """Georges Seurat pointillist style — messaging/channels network theme."""
    base = Image.new("RGB", (W, H), (12, 18, 45))   # deep navy

    draw = ImageDraw.Draw(base)

    # 1. Background dot field — faint, low-saturation scatter
    for _ in range(3000):
        x = rng.randint(0, W)
        y = rng.randint(0, H)
        r = rng.randint(1, 3)
        val = rng.randint(30, 80)
        draw.ellipse([(x-r, y-r), (x+r, y+r)], fill=(val, val+10, val+30))

    # 2. Three glowing node circles representing network hubs
    nodes = [(280, 200), (620, 340), (960, 180)]
    halo_colours = [
        [(255,80,40), (255,140,60), (255,200,120), (255,240,200)],
        [(40,120,255), (80,180,255), (140,220,255), (210,240,255)],
        [(60,200,80), (100,230,100), (160,250,140), (220,255,200)],
    ]
    for (nx, ny), hcols in zip(nodes, halo_colours):
        for radius, col in zip([120, 80, 45, 20], hcols):
            nl = layer()
            nd = ImageDraw.Draw(nl)
            # Fill halo with tiny dots
            for _ in range(600):
                angle = rng.uniform(0, 2 * math.pi)
                dist = rng.uniform(0, radius)
                dx = int(nx + dist * math.cos(angle))
                dy = int(ny + dist * math.sin(angle))
                dr = rng.randint(1, 4)
                alpha = int(180 * (1 - dist / radius))
                nd.ellipse([(dx-dr, dy-dr), (dx+dr, dy+dr)],
                           fill=(col[0], col[1], col[2], alpha))
            base = comp(base, nl)

    # 3. Connection arcs between nodes — dense dot trails
    arc_pairs = [(nodes[0], nodes[1]), (nodes[1], nodes[2]), (nodes[0], nodes[2])]
    arc_colours = [(255, 160, 60), (100, 180, 255), (140, 255, 140)]
    for (ax, ay), (bx, by) in arc_pairs:
        al = layer()
        ad = ImageDraw.Draw(al)
        for t_i in range(200):
            t = t_i / 199
            mx = ax + (bx - ax) * t
            my = ay + (by - ay) * t - 60 * math.sin(math.pi * t)   # arc bow
            dr = rng.randint(2, 5)
            col = arc_colours[arc_pairs.index(((ax, ay), (bx, by)))]
            alpha = int(200 * math.sin(math.pi * t))
            ad.ellipse([(mx-dr, my-dr), (mx+dr, my+dr)],
                       fill=(col[0], col[1], col[2], alpha))
        base = comp(base, al)

    # 4. Foreground spectral scatter — bright dots across full canvas
    spectral = [
        (255, 50, 50), (255, 140, 0), (255, 230, 0),
        (50, 220, 80), (50, 150, 255), (180, 80, 255),
    ]
    fl = layer()
    fd = ImageDraw.Draw(fl)
    for _ in range(1200):
        x = rng.randint(0, W)
        y = rng.randint(0, H)
        r = rng.randint(1, 4)
        col = rng.choice(spectral)
        fd.ellipse([(x-r, y-r), (x+r, y+r)],
                   fill=(col[0], col[1], col[2], rng.randint(60, 180)))
    base = comp(base, fl)

    return base


def img_leger_20260322():
    """Fernand Leger mechanical/industrial style — architecture & policy theme."""
    base = Image.new("RGB", (W, H), (28, 28, 32))   # near-black charcoal

    # 1. Bold flat background bands
    bl = layer()
    bd = ImageDraw.Draw(bl)
    bd.rectangle([(0, 0), (W, 210)], fill=(50, 50, 58, 255))
    bd.rectangle([(0, 420), (W, H)], fill=(42, 42, 50, 255))
    base = comp(base, bl)

    # 2. Large mechanical circles — Leger's signature tubular forms
    circles = [
        (160, 315, 200, (210, 30, 30, 220)),    # big red
        (560, 180, 160, (235, 200, 0, 200)),     # yellow
        (920, 380, 180, (30, 90, 200, 220)),     # blue
        (760, 120, 90,  (210, 30, 30, 180)),     # small red
        (340, 490, 110, (235, 200, 0, 160)),     # small yellow
        (1080, 200, 120,(30, 90, 200, 180)),     # small blue
    ]
    for cx, cy, r, col in circles:
        cl = layer()
        cd = ImageDraw.Draw(cl)
        # Thick outline ring — Leger's bold black contour
        cd.ellipse([(cx-r, cy-r), (cx+r, cy+r)], fill=col, outline=(0,0,0,255), width=8)
        # Inner highlight
        cd.ellipse([(cx-r//3, cy-r//2), (cx+r//5, cy-r//4)],
                   fill=(255, 255, 255, 80))
        base = comp(base, cl)

    # 3. Mechanical cylinders / pipe shapes (rectangles with rounded caps)
    pipes = [
        (380, 100, 480, 560, (28, 28, 32, 255), 12),   # dark vertical bar
        (700, 260, 1150, 320, (210, 30, 30, 200), 8),   # red horizontal bar
        (50,  380, 600,  430, (30, 90, 200, 200), 8),   # blue horizontal bar
        (820, 50,  870,  580, (235, 200, 0, 180), 8),   # yellow vertical
    ]
    for x0, y0, x1, y1, col, w in pipes:
        pl = layer()
        pd = ImageDraw.Draw(pl)
        pd.rectangle([(x0, y0), (x1, y1)], fill=col, outline=(0,0,0,255), width=w)
        base = comp(base, pl)

    # 4. Grid of small machine-bolt dots — Leger's industrial texture
    dl = layer()
    dd = ImageDraw.Draw(dl)
    for gx in range(60, W, 120):
        for gy in range(60, H, 120):
            r = 10
            dd.ellipse([(gx-r, gy-r), (gx+r, gy+r)],
                       fill=(200, 195, 185, 140), outline=(0,0,0,200), width=3)
    base = comp(base, dl)

    return base


def img_franz_marc_20260310():
    """Franz Marc — jewel-toned, stylised organic forms — APAC expansion / new territory."""
    # Rich cobalt background
    base = Image.new("RGB", (W, H), (18, 42, 105))

    # 1. Large stylised animal/landscape shape — Franz Marc's signature
    # Rolling hills / organic forms in emerald and gold
    fl = layer()
    fd = ImageDraw.Draw(fl)
    # Sweeping cobalt-to-emerald hill form across lower half
    fd.polygon([(0, 420), (300, 280), (600, 350), (900, 240), (1200, 320), (1200, 630), (0, 630)],
               fill=(22, 140, 90, 230))
    base = comp(base, fl)

    # 2. Second organic hill in teal — depth layer
    sl = layer()
    sd = ImageDraw.Draw(sl)
    sd.polygon([(0, 500), (200, 380), (500, 440), (800, 360), (1100, 430), (1200, 400),
                (1200, 630), (0, 630)], fill=(18, 110, 130, 200))
    base = comp(base, sl)

    # 3. Large stylised sun/moon disc — warm amber
    ol = layer()
    od = ImageDraw.Draw(ol)
    od.ellipse([(820, 30), (1100, 310)], fill=(220, 160, 20, 200))
    # Inner highlight
    od.ellipse([(870, 70), (1050, 250)], fill=(240, 200, 60, 120))
    base = comp(base, ol)

    # 4. Abstract animal forms — Marc's horses/deer as geometric colour masses
    al = layer()
    ad = ImageDraw.Draw(al)
    # Blue stylised horse body (left)
    ad.ellipse([(60, 180), (320, 400)], fill=(40, 80, 200, 180))
    ad.polygon([(60, 300), (0, 200), (100, 160)], fill=(40, 80, 200, 160))  # head
    # Red-orange form (right foreground)
    ad.ellipse([(280, 300), (520, 500)], fill=(200, 70, 30, 190))
    base = comp(base, al)

    # 5. Jewel-tone scatter — Marc's characteristic gem-like colour accents
    jl = layer()
    jd = ImageDraw.Draw(jl)
    jewels = [(160, 60, (180, 30, 120, 180)),   # magenta
              (500, 120, (220, 180, 20, 180)),   # gold
              (700, 200, (30, 160, 200, 170)),   # cyan
              (1050, 380, (140, 30, 180, 170)),  # purple
              (350, 480, (220, 100, 20, 160)),   # amber
              (900, 500, (30, 140, 80, 160))]    # green
    for jx, jy, jcol in jewels:
        jr = rng.randint(28, 52)
        jd.ellipse([(jx-jr, jy-jr), (jx+jr, jy+jr)], fill=jcol)
    base = comp(base, jl)

    return base


def img_calder_20260311():
    """Alexander Calder — primary shapes on thin lines, mobile balance — mixed/flexible day."""
    # White background
    base = Image.new("RGB", (W, H), (250, 250, 250))

    # 1. Thin black structural lines — Calder's mobile wires
    wl = layer()
    wd = ImageDraw.Draw(wl)
    # Main horizontal spine
    wd.line([(100, 180), (1100, 180)], fill=(15, 15, 15, 255), width=3)
    # Drooping sub-arms
    wd.line([(250, 180), (250, 320)], fill=(15, 15, 15, 255), width=2)
    wd.line([(550, 180), (480, 400)], fill=(15, 15, 15, 255), width=2)
    wd.line([(550, 180), (640, 380)], fill=(15, 15, 15, 255), width=2)
    wd.line([(850, 180), (800, 340)], fill=(15, 15, 15, 255), width=2)
    wd.line([(850, 180), (950, 420)], fill=(15, 15, 15, 255), width=2)
    wd.line([(1050, 180), (1050, 300)], fill=(15, 15, 15, 255), width=2)
    # Lower sub-arms
    wd.line([(480, 400), (380, 520)], fill=(15, 15, 15, 255), width=2)
    wd.line([(480, 400), (560, 500)], fill=(15, 15, 15, 255), width=2)
    wd.line([(950, 420), (880, 540)], fill=(15, 15, 15, 255), width=2)
    wd.line([(950, 420), (1040, 540)], fill=(15, 15, 15, 255), width=2)
    # Vertical anchor line from top
    wd.line([(600, 0), (600, 180)], fill=(15, 15, 15, 255), width=3)
    base = comp(base, wl)

    # 2. Calder's flat primary colour shapes hanging from the wires
    shapes = [
        # (x, y, size, shape, colour)
        (250, 355, 50, 'circle', (220, 30, 30, 255)),     # red circle
        (800, 355, 55, 'circle', (30, 80, 200, 255)),     # blue circle
        (1050, 320, 40, 'rect',  (220, 185, 0, 255)),     # yellow rect
        (380, 545, 48, 'circle', (220, 30, 30, 255)),     # red circle lower
        (560, 520, 44, 'rect',   (30, 80, 200, 255)),     # blue rect
        (880, 560, 46, 'circle', (220, 185, 0, 255)),     # yellow circle
        (1040, 560, 42, 'rect',  (220, 30, 30, 255)),     # red rect
        (640, 400, 38, 'circle', (15, 140, 70, 255)),     # green circle
    ]
    for sx, sy, sz, stype, scol in shapes:
        pl = layer()
        pd = ImageDraw.Draw(pl)
        if stype == 'circle':
            pd.ellipse([(sx-sz, sy-sz), (sx+sz, sy+sz)], fill=scol)
        else:
            pd.rectangle([(sx-sz, sy-sz//2), (sx+sz, sy+sz//2)], fill=scol)
        base = comp(base, pl)

    # 3. Small black pivot dots at wire junctions
    dl = layer()
    dd = ImageDraw.Draw(dl)
    pivots = [(250, 180), (550, 180), (850, 180), (1050, 180),
              (480, 400), (640, 380), (800, 340), (950, 420), (600, 180)]
    for px, py in pivots:
        dd.ellipse([(px-6, py-6), (px+6, py+6)], fill=(15, 15, 15, 255))
    base = comp(base, dl)

    return base


def img_rothko_20260312():
    """Mark Rothko colour field — luminous bands — certification/launch day reflective quality."""
    # Deep charcoal background
    base = Image.new("RGB", (W, H), (28, 22, 18))

    def soft_band(img, y0, y1, colour, feather=60):
        """Draw a soft-edged Rothko colour band."""
        bl = layer()
        bd = ImageDraw.Draw(bl)
        r, g, b = colour
        # Core solid band
        bd.rectangle([(80, y0 + feather), (W - 80, y1 - feather)], fill=(r, g, b, 220))
        # Feathered edges — top
        for i in range(feather):
            alpha = int(180 * (i / feather))
            bd.rectangle([(80 + i, y0 + i), (W - 80 - i, y0 + i + 1)], fill=(r, g, b, alpha))
        # Feathered edges — bottom
        for i in range(feather):
            alpha = int(180 * ((feather - i) / feather))
            bd.rectangle([(80 + i, y1 - i - 1), (W - 80 - i, y1 - i)], fill=(r, g, b, alpha))
        return comp(img, bl)

    # Three luminous Rothko bands
    # Top — deep burgundy-crimson
    base = soft_band(base, 40, 240, (140, 28, 42), feather=55)
    # Middle — warm amber-gold (widest, most luminous)
    base = soft_band(base, 220, 430, (195, 120, 30), feather=65)
    # Bottom — muted terracotta-rust
    base = soft_band(base, 400, 590, (160, 65, 40), feather=55)

    # Luminous inner glow on middle band
    gl = layer()
    gd = ImageDraw.Draw(gl)
    for i in range(40):
        alpha = int(60 * (1 - i / 40))
        gd.rectangle([(200 + i, 260 + i), (W - 200 - i, 390 - i)], fill=(240, 200, 80, alpha))
    base = comp(base, gl)

    return base


def img_rothko_20260327():
    """Mark Rothko colour field — deep mystery of a leaked model, legal weight, financial horizon."""
    # Very deep near-black background — sense of depth and revelation
    base = Image.new("RGB", (W, H), (18, 14, 22))

    def soft_band(img, y0, y1, colour, feather=70):
        bl = layer()
        bd = ImageDraw.Draw(bl)
        r, g, b = colour
        bd.rectangle([(60, y0 + feather), (W - 60, y1 - feather)], fill=(r, g, b, 210))
        for i in range(feather):
            alpha = int(180 * (i / feather))
            bd.rectangle([(60 + i, y0 + i), (W - 60 - i, y0 + i + 1)], fill=(r, g, b, alpha))
        for i in range(feather):
            alpha = int(180 * ((feather - i) / feather))
            bd.rectangle([(60 + i, y1 - i - 1), (W - 60 - i, y1 - i)], fill=(r, g, b, alpha))
        return comp(img, bl)

    # Top band — deep violet-indigo: mystery of Mythos
    base = soft_band(base, 30, 230, (68, 28, 110), feather=65)
    # Middle band — warm gold: legal victory, the turning point
    base = soft_band(base, 210, 430, (185, 130, 25), feather=75)
    # Bottom band — cool steel-blue: the financial horizon of an IPO
    base = soft_band(base, 405, 600, (28, 72, 120), feather=60)

    # Inner luminous glow on the gold band — the moment of revelation
    gl = layer()
    gd = ImageDraw.Draw(gl)
    for i in range(50):
        alpha = int(70 * (1 - i / 50))
        gd.rectangle([(180 + i, 265 + i), (W - 180 - i, 375 - i)], fill=(255, 215, 80, alpha))
    base = comp(base, gl)

    # Subtle violet bloom at the top — the leak emerging from darkness
    bl2 = layer()
    bd2 = ImageDraw.Draw(bl2)
    for i in range(80):
        alpha = int(40 * (1 - i / 80))
        bd2.ellipse([(W//2 - 200 - i*2, 20 - i), (W//2 + 200 + i*2, 180 + i)],
                    fill=(140, 60, 200, alpha))
    base = comp(base, bl2)

    return base


def img_lissitzky_20260323():
    """El Lissitzky Constructivism — computer use / tooling theme."""
    # Cream/white background
    base = Image.new("RGB", (W, H), (245, 242, 232))

    # 1. Large bold diagonal red bar — Lissitzky's signature red wedge
    rl = layer()
    rd = ImageDraw.Draw(rl)
    rd.polygon([(0, 420), (580, 0), (680, 0), (100, 420)], fill=(210, 25, 25, 240))
    base = comp(base, rl)

    # 2. Heavy black horizontal bar — constructivist structure
    bl = layer()
    bd = ImageDraw.Draw(bl)
    bd.rectangle([(0, 280), (1200, 330)], fill=(15, 15, 15, 255))
    base = comp(base, bl)

    # 3. Bold black vertical bar — right side anchor
    vl = layer()
    vd = ImageDraw.Draw(vl)
    vd.rectangle([(880, 0), (940, 630)], fill=(15, 15, 15, 255))
    base = comp(base, vl)

    # 4. Red circle — Lissitzky's focal point element
    cl = layer()
    cd = ImageDraw.Draw(cl)
    cd.ellipse([(980, 60), (1160, 240)], fill=(210, 25, 25, 230))
    base = comp(base, cl)

    # 5. Thin diagonal black lines — constructivist grid tension
    ll = layer()
    ld = ImageDraw.Draw(ll)
    for i in range(6):
        x_off = i * 60
        ld.line([(700 + x_off, 0), (700 + x_off - 180, 280)], fill=(15, 15, 15, 200), width=4)
    base = comp(base, ll)

    # 6. Small black filled square — geometric punctuation
    sl = layer()
    sd = ImageDraw.Draw(sl)
    sd.rectangle([(60, 60), (200, 200)], fill=(15, 15, 15, 255))
    # White inner square — negative space
    sd.rectangle([(90, 90), (170, 170)], fill=(245, 242, 232, 255))
    base = comp(base, sl)

    # 7. Red thin diagonal accent lines — lower right
    al = layer()
    ad = ImageDraw.Draw(al)
    for i in range(5):
        y_off = i * 30
        ad.line([(950, 380 + y_off), (1190, 460 + y_off)], fill=(210, 25, 25, 180), width=3)
    base = comp(base, al)

    return base


def img_moholy_20260324():
    """László Moholy-Nagy Bauhaus — transparency, IPO, court theme."""
    # White background
    base = Image.new("RGB", (W, H), (252, 252, 252))

    # 1. Large transparent overlapping circles — Moholy-Nagy's core motif
    circles = [
        (300, 220, 220, (220, 40, 40, 90)),    # red
        (520, 300, 200, (30, 80, 200, 80)),    # blue
        (420, 180, 180, (240, 200, 0, 70)),    # yellow
        (680, 260, 160, (30, 80, 200, 70)),    # blue smaller
        (260, 380, 140, (220, 40, 40, 60)),    # red smaller
    ]
    for cx, cy, r, col in circles:
        cl = layer()
        cd = ImageDraw.Draw(cl)
        cd.ellipse([(cx-r, cy-r), (cx+r, cy+r)], fill=col, outline=(0, 0, 0, 120), width=3)
        base = comp(base, cl)

    # 2. Overlapping semi-transparent rectangles — Bauhaus geometry
    rects = [
        (700, 80, 1100, 380, (30, 80, 200, 50)),   # large blue rect
        (820, 180, 1180, 500, (220, 40, 40, 45)),   # large red rect
        (750, 300, 1050, 580, (240, 200, 0, 55)),   # yellow rect
    ]
    for x0, y0, x1, y1, col in rects:
        rl = layer()
        rd = ImageDraw.Draw(rl)
        rd.rectangle([(x0, y0), (x1, y1)], fill=col, outline=(0, 0, 0, 100), width=2)
        base = comp(base, rl)

    # 3. Thin black structural lines — Bauhaus grid
    gl = layer()
    gd = ImageDraw.Draw(gl)
    # Horizontal
    for y in [160, 315, 470]:
        gd.line([(0, y), (1200, y)], fill=(20, 20, 20, 180), width=2)
    # Vertical
    for x in [420, 700, 950]:
        gd.line([(x, 0), (x, 630)], fill=(20, 20, 20, 180), width=2)
    base = comp(base, gl)

    # 4. Solid primary accent shapes — small anchors
    al = layer()
    ad = ImageDraw.Draw(al)
    # Black filled circle top-right
    ad.ellipse([(1050, 30), (1150, 130)], fill=(15, 15, 15, 255))
    # Red small square bottom-left
    ad.rectangle([(40, 490), (160, 590)], fill=(210, 25, 25, 255))
    # Yellow triangle lower centre
    ad.polygon([(560, 580), (640, 420), (720, 580)], fill=(220, 185, 0, 220))
    base = comp(base, al)

    # 5. Scatter of tiny primary dots — photogram texture
    dl = layer()
    dd = ImageDraw.Draw(dl)
    dot_cols = [(210, 25, 25, 160), (30, 80, 200, 160), (220, 185, 0, 160), (15, 15, 15, 140)]
    for _ in range(120):
        dx = rng.randint(0, W)
        dy = rng.randint(0, H)
        dr = rng.randint(3, 9)
        col = dot_cols[rng.randint(0, 3)]
        dd.ellipse([(dx-dr, dy-dr), (dx+dr, dy+dr)], fill=col)
    base = comp(base, dl)

    return base


def img_klimt_20260301():
    """Gustav Klimt — App Store No.1 viral surge + API best practices."""
    base = Image.new("RGB", (W, H), (12, 8, 20))

    # 1. Dense gold spiral field — Klimt's mosaic-gold background
    sl = layer()
    sd = ImageDraw.Draw(sl)
    for _ in range(320):
        sx = rng.randint(0, W)
        sy = rng.randint(0, H)
        sr = rng.randint(2, 7)
        alpha = rng.randint(80, 200)
        sd.ellipse([(sx-sr, sy-sr), (sx+sr, sy+sr)], fill=(218, 165, 32, alpha))
    base = comp(base, sl)

    # 2. Large Klimt-style portrait oval — central composition
    ol = layer()
    od = ImageDraw.Draw(ol)
    od.ellipse([(350, 60), (850, 420)], fill=(44, 28, 12, 210), outline=(218, 165, 32, 255), width=6)
    base = comp(base, ol)

    # 3. Mosaic fragments — gold/teal/rust geometric patches
    ml = layer()
    md = ImageDraw.Draw(ml)
    patches = [
        (120, 80,  220, 160, (218, 165, 32, 160)),
        (940, 100, 1060, 200, (30, 130, 120, 160)),
        (80,  440, 200, 540, (180, 80, 20, 150)),
        (1000, 380, 1150, 500, (218, 165, 32, 140)),
        (200, 540, 360, 620, (30, 130, 120, 140)),
        (860, 520, 1060, 610, (180, 80, 20, 130)),
    ]
    for px0, py0, px1, py1, col in patches:
        md.rectangle([(px0, py0), (px1, py1)], fill=col)
    base = comp(base, ml)

    # 4. Gold spiral arcs on the oval — Klimt's decorative layering
    al = layer()
    ad = ImageDraw.Draw(al)
    for i in range(8):
        angle_start = i * 45
        r_var = 60 + i * 15
        ad.arc([(600 - r_var, 200 - r_var), (600 + r_var, 200 + r_var)],
               start=angle_start, end=angle_start + 120,
               fill=(218, 165, 32, 160 - i * 12), width=4)
    base = comp(base, al)

    # 5. Teal/rust accent dots — mosaic tesserae
    dl = layer()
    dd = ImageDraw.Draw(dl)
    accent_colors = [(30, 130, 120, 200), (180, 80, 20, 200), (218, 165, 32, 220)]
    for _ in range(80):
        dx = rng.randint(0, W)
        dy = rng.randint(0, H)
        dr = rng.randint(4, 10)
        col = accent_colors[rng.randint(0, 2)]
        dd.ellipse([(dx-dr, dy-dr), (dx+dr, dy+dr)], fill=col)
    base = comp(base, dl)

    return base


def img_mondrian_20260302():
    """Piet Mondrian — outage / memory / migration grid."""
    base = Image.new("RGB", (W, H), (245, 241, 228))
    draw = ImageDraw.Draw(base)

    YELLOW = (255, 210, 0)
    RED    = (218, 38, 38)
    BLUE   = (28, 76, 196)
    BLACK  = (18, 18, 18)
    BW     = 14

    # Grid coordinates
    vx = [0, 180, 340, 520, 700, 870, 1050, W]
    hy = [0, 100, 220, 360, 480, H]

    # 1. Vertical black lines
    for x in vx[1:-1]:
        draw.rectangle([(x - BW//2, 0), (x + BW//2, H)], fill=BLACK)

    # 2. Horizontal black lines
    for y in hy[1:-1]:
        draw.rectangle([(0, y - BW//2), (W, y + BW//2)], fill=BLACK)

    # 3. Coloured rectangles in selected cells
    inset = BW // 2 + 2
    coloured = [
        (0, 0, RED),   (3, 2, BLUE),  (5, 0, RED),
        (1, 3, YELLOW),(4, 1, BLUE),  (2, 4, RED),
        (6, 2, YELLOW),(0, 4, BLUE),  (5, 3, YELLOW),
    ]
    for ci, ri, col in coloured:
        x0 = vx[ci] + inset
        y0 = hy[ri] + inset
        x1 = vx[ci + 1] - inset
        y1 = hy[ri + 1] - inset
        draw.rectangle([(x0, y0), (x1, y1)], fill=col)

    return base


def img_rothko_20260303():
    """Mark Rothko Colour Field — AI governance / deep context."""
    # Three hazy stacked colour bands
    base = Image.new("RGB", (W, H), (28, 18, 48))

    # 1. Top band — deep indigo/violet
    tl = layer()
    td = ImageDraw.Draw(tl)
    td.rectangle([(0, 0), (W, 240)], fill=(55, 30, 110, 230))
    base = comp(base, tl)

    # 2. Middle band — rich burnt sienna
    ml = layer()
    md = ImageDraw.Draw(ml)
    md.rectangle([(0, 210), (W, 440)], fill=(168, 62, 28, 220))
    base = comp(base, ml)

    # 3. Lower band — muted warm gold
    ll = layer()
    ld = ImageDraw.Draw(ll)
    ld.rectangle([(0, 410), (W, H)], fill=(192, 138, 38, 200))
    base = comp(base, ll)

    # 4. Luminous soft edge — blur simulation via thin translucent strips
    for i in range(20):
        el = layer()
        ed = ImageDraw.Draw(el)
        alpha = 30 - i
        ed.rectangle([(0, 230 + i * 2), (W, 232 + i * 2)], fill=(255, 140, 60, alpha))
        ed.rectangle([(0, 406 - i * 2), (W, 408 - i * 2)], fill=(255, 200, 60, alpha))
        base = comp(base, el)

    # 5. Warm centre glow
    gl = layer()
    gd = ImageDraw.Draw(gl)
    gd.ellipse([(200, 180), (1000, 460)], fill=(220, 100, 40, 40))
    base = comp(base, gl)

    return base


def img_malevich_20260304():
    """Kazimir Malevich — Pentagon supply chain designation — safety absolutes."""
    base = Image.new("RGB", (W, H), (238, 234, 218))

    # 1. Large tilted black square — Suprematist anchor
    bl = layer()
    bd = ImageDraw.Draw(bl)
    cx, cy, s = 580, 270, 220
    angle_pts = [
        (cx - s, cy - 30), (cx + 30, cy - s),
        (cx + s, cy + 30), (cx - 30, cy + s),
    ]
    bd.polygon(angle_pts, fill=(18, 18, 18, 255))
    base = comp(base, bl)

    # 2. Bold red rectangle — Malevich's primary accent
    rl = layer()
    rd = ImageDraw.Draw(rl)
    rd.rectangle([(820, 80), (1130, 210)], fill=(210, 28, 28, 240))
    base = comp(base, rl)

    # 3. Navy elongated shape — tilted
    nl = layer()
    nd = ImageDraw.Draw(nl)
    nd.polygon([(80, 480), (340, 420), (420, 580), (160, 620)], fill=(28, 40, 120, 230))
    base = comp(base, nl)

    # 4. Yellow thin bar — diagonal
    yl = layer()
    yd = ImageDraw.Draw(yl)
    yd.polygon([(700, 460), (1180, 400), (1185, 440), (705, 500)], fill=(235, 195, 0, 220))
    base = comp(base, yl)

    # 5. Small white circle — Suprematist floating element
    wl = layer()
    wd = ImageDraw.Draw(wl)
    wd.ellipse([(160, 80), (290, 210)], fill=(238, 234, 218, 240), outline=(18, 18, 18, 200), width=3)
    base = comp(base, wl)

    return base


def img_lissitzky_20260305():
    """El Lissitzky — Anthropic public statement / labour market research."""
    base = Image.new("RGB", (W, H), (244, 241, 230))

    # 1. Red diagonal wedge — Lissitzky 'Beat the Whites' motif
    rl = layer()
    rd = ImageDraw.Draw(rl)
    rd.polygon([(0, 540), (620, 0), (730, 0), (115, 540)], fill=(208, 22, 22, 240))
    base = comp(base, rl)

    # 2. Bold black vertical bar — right anchor
    vl = layer()
    vd = ImageDraw.Draw(vl)
    vd.rectangle([(860, 0), (920, H)], fill=(15, 15, 15, 255))
    base = comp(base, vl)

    # 3. Heavy black horizontal bar — structural rule
    hl = layer()
    hd = ImageDraw.Draw(hl)
    hd.rectangle([(0, 300), (W, 348)], fill=(15, 15, 15, 255))
    base = comp(base, hl)

    # 4. Red circle — upper right focal point
    cl = layer()
    cd = ImageDraw.Draw(cl)
    cd.ellipse([(960, 50), (1150, 240)], fill=(208, 22, 22, 220))
    base = comp(base, cl)

    # 5. Parallel thin black lines — upper right hatching
    ll = layer()
    ld = ImageDraw.Draw(ll)
    for i in range(7):
        ox = i * 50
        ld.line([(720 + ox, 0), (720 + ox - 160, 298)], fill=(15, 15, 15, 180), width=3)
    base = comp(base, ll)

    # 6. Black framed square — lower left logo element
    sql = layer()
    sqd = ImageDraw.Draw(sql)
    sqd.rectangle([(50, 50), (200, 200)], fill=(15, 15, 15, 255))
    sqd.rectangle([(78, 78), (172, 172)], fill=(244, 241, 230, 255))
    base = comp(base, sql)

    return base


def img_balla_20260306():
    """Giacomo Balla Futurism — 1M daily sign-ups, viral growth speed."""
    base = Image.new("RGB", (W, H), (10, 10, 18))

    # Vanishing point at center-left
    vp = (180, 315)

    # 1. Radiating coloured planes from VP — Balla's speed vectors
    colours = [
        (230, 60, 40, 200), (240, 180, 0, 190), (40, 120, 220, 190),
        (180, 40, 200, 160), (40, 200, 100, 160), (230, 60, 40, 140),
        (240, 180, 0, 140), (40, 120, 220, 140),
    ]
    angles = [i * (360 / len(colours)) for i in range(len(colours))]
    for i, (col, ang) in enumerate(zip(colours, angles)):
        rad = math.radians(ang)
        ex = int(vp[0] + 1400 * math.cos(rad))
        ey = int(vp[1] + 1400 * math.sin(rad))
        rad2 = math.radians(ang + 360 / len(colours))
        ex2 = int(vp[0] + 1400 * math.cos(rad2))
        ey2 = int(vp[1] + 1400 * math.sin(rad2))
        pl = layer()
        pd = ImageDraw.Draw(pl)
        pd.polygon([vp, (ex, ey), (ex2, ey2)], fill=col)
        base = comp(base, pl)

    # 2. Motion lines radiating outward
    ll = layer()
    ld = ImageDraw.Draw(ll)
    for i in range(24):
        ang = i * 15
        rad = math.radians(ang)
        lx = int(vp[0] + 900 * math.cos(rad))
        ly = int(vp[1] + 900 * math.sin(rad))
        ld.line([vp, (lx, ly)], fill=(255, 255, 255, 50), width=2)
    base = comp(base, ll)

    # 3. Bright white flash at VP
    fl = layer()
    fd = ImageDraw.Draw(fl)
    fd.ellipse([(vp[0]-50, vp[1]-50), (vp[0]+50, vp[1]+50)], fill=(255, 255, 255, 220))
    base = comp(base, fl)

    # 4. Speed arc streaks — concentric arcs from VP
    al = layer()
    ad = ImageDraw.Draw(al)
    for r in [120, 200, 310, 450]:
        ad.arc([(vp[0]-r, vp[1]-r), (vp[0]+r, vp[1]+r)],
               start=340, end=200, fill=(255, 255, 255, 100), width=3)
    base = comp(base, al)

    return base


def img_klee_20260307():
    """Paul Klee — multi-agent architecture / whoa moment."""
    base = Image.new("RGB", (W, H), (22, 18, 28))

    GRID_W = 10
    GRID_H = 7
    cw = W // GRID_W
    ch = H // GRID_H

    # 1. Warm-to-cool colour grid cells
    warm = [(200, 90, 20), (210, 130, 10), (180, 60, 40)]
    cool = [(20, 80, 170), (40, 130, 140), (60, 40, 120)]
    cell_colors = []
    for row in range(GRID_H):
        for col in range(GRID_W):
            t = col / (GRID_W - 1)
            r_blend = (1 - t)
            if row % 2 == 0:
                src = warm[row % len(warm)]
                dst = cool[col % len(cool)]
            else:
                src = cool[row % len(cool)]
                dst = warm[col % len(warm)]
            col_rgb = tuple(int(src[k] * (1-t) + dst[k] * t) for k in range(3))
            alpha = rng.randint(160, 220)
            cell_colors.append(col_rgb + (alpha,))

    for idx, col in enumerate(cell_colors):
        row = idx // GRID_W
        ci  = idx % GRID_W
        x0, y0 = ci * cw, row * ch
        cl = layer()
        cd = ImageDraw.Draw(cl)
        cd.rectangle([(x0 + 3, y0 + 3), (x0 + cw - 3, y0 + ch - 3)], fill=col)
        base = comp(base, cl)

    # 2. Dark grid lines
    gl = layer()
    gd = ImageDraw.Draw(gl)
    for c in range(GRID_W + 1):
        gd.line([(c * cw, 0), (c * cw, H)], fill=(18, 15, 25, 255), width=4)
    for r in range(GRID_H + 1):
        gd.line([(0, r * ch), (W, r * ch)], fill=(18, 15, 25, 255), width=4)
    base = comp(base, gl)

    # 3. White node circles at grid intersections
    nl = layer()
    nd = ImageDraw.Draw(nl)
    for ci in range(GRID_W + 1):
        for ri in range(GRID_H + 1):
            r = 7
            nd.ellipse([(ci*cw - r, ri*ch - r), (ci*cw + r, ri*ch + r)],
                       fill=(255, 255, 255, 200), outline=(18, 15, 25, 255), width=2)
    base = comp(base, nl)

    # 4. Connector lines between select nodes — "agent network"
    al = layer()
    ad = ImageDraw.Draw(al)
    connections = [(0,0,3,2),(1,1,4,0),(2,2,5,3),(3,0,6,2),(5,1,8,3),(6,0,9,1),(2,4,7,5),(4,3,7,4)]
    for c1, r1, c2, r2 in connections:
        ad.line([(c1*cw, r1*ch), (c2*cw, r2*ch)], fill=(255, 230, 80, 120), width=3)
    base = comp(base, al)

    return base


def img_delaunay_20260308():
    """Robert Delaunay — prompt caching / cross-platform signals / spectral rings."""
    base = Image.new("RGB", (W, H), (14, 12, 32))

    # 1. Large overlapping spectral ring discs
    discs = [
        (300, 260, 260),
        (700, 200, 220),
        (520, 400, 190),
        (950, 350, 240),
        (150, 450, 180),
    ]
    spectrum = [
        (220, 30, 30), (220, 120, 0), (200, 200, 0),
        (30, 180, 30), (0, 100, 210), (100, 0, 200),
    ]
    for cx, cy, max_r in discs:
        for i, col in enumerate(reversed(spectrum)):
            r = max_r - i * (max_r // len(spectrum))
            if r <= 0:
                continue
            rl = layer()
            rd = ImageDraw.Draw(rl)
            alpha = 180 - i * 18
            rd.ellipse([(cx-r, cy-r), (cx+r, cy+r)], fill=col + (alpha,))
            base = comp(base, rl)

    # 2. White centre sparks at each disc centre
    wl = layer()
    wd = ImageDraw.Draw(wl)
    for cx, cy, _ in discs:
        wd.ellipse([(cx-10, cy-10), (cx+10, cy+10)], fill=(255, 255, 255, 220))
    base = comp(base, wl)

    # 3. Thin white radiating lines from largest disc
    ll = layer()
    ld = ImageDraw.Draw(ll)
    for i in range(16):
        ang = i * (360 / 16)
        rad = math.radians(ang)
        lx = int(300 + 320 * math.cos(rad))
        ly = int(260 + 320 * math.sin(rad))
        ld.line([(300, 260), (lx, ly)], fill=(255, 255, 255, 60), width=1)
    base = comp(base, ll)

    # 4. Small scattered spectrum dots — signal noise
    dl = layer()
    dd = ImageDraw.Draw(dl)
    for i in range(100):
        dx = rng.randint(0, W)
        dy = rng.randint(0, H)
        dr = rng.randint(3, 8)
        col = spectrum[rng.randint(0, len(spectrum)-1)]
        dd.ellipse([(dx-dr, dy-dr), (dx+dr, dy+dr)], fill=col + (140,))
    base = comp(base, dl)

    return base


def img_miro_20260309():
    """Joan Miró — Anthropic files lawsuit + M365 E7 bundle — bold biomorphic."""
    base = Image.new("RGB", (W, H), (22, 18, 72))

    # 1. Large biomorphic blob — red primary
    b1 = layer()
    b1d = ImageDraw.Draw(b1)
    b1d.ellipse([(80, 120), (420, 440)], fill=(218, 32, 32, 210))
    base = comp(base, b1)

    # 2. Yellow irregular blob — middle
    b2 = layer()
    b2d = ImageDraw.Draw(b2)
    b2d.polygon([(520, 60), (720, 40), (780, 180), (690, 320), (510, 280), (440, 140)],
                fill=(238, 200, 0, 200))
    base = comp(base, b2)

    # 3. Blue large rounded shape — right
    b3 = layer()
    b3d = ImageDraw.Draw(b3)
    b3d.ellipse([(820, 200), (1140, 520)], fill=(30, 80, 210, 190))
    base = comp(base, b3)

    # 4. Black bold outlines / contour lines
    ol = layer()
    od = ImageDraw.Draw(ol)
    od.ellipse([(80, 120), (420, 440)], outline=(10, 8, 18, 255), width=8)
    od.polygon([(520, 60), (720, 40), (780, 180), (690, 320), (510, 280), (440, 140)],
               outline=(10, 8, 18, 255), width=6)
    od.ellipse([(820, 200), (1140, 520)], outline=(10, 8, 18, 255), width=8)
    base = comp(base, ol)

    # 5. Miró stars — scattered asterisk stars
    stl = layer()
    std = ImageDraw.Draw(stl)
    stars = [(250, 80), (600, 520), (950, 100), (1100, 420), (400, 560), (730, 350)]
    for sx, sy in stars:
        for ang in range(0, 360, 60):
            rad = math.radians(ang)
            ex = int(sx + 28 * math.cos(rad))
            ey = int(sy + 28 * math.sin(rad))
            std.line([(sx, sy), (ex, ey)], fill=(255, 255, 255, 230), width=4)
        std.ellipse([(sx-7, sy-7), (sx+7, sy+7)], fill=(255, 255, 255, 255))
    base = comp(base, stl)

    # 6. Fine black line connecting blobs — Miró's characteristic thin connector
    ll = layer()
    ld = ImageDraw.Draw(ll)
    ld.line([(250, 280), (520, 180), (820, 360)], fill=(10, 8, 18, 200), width=5)
    base = comp(base, ll)

    return base


def img_franz_marc_20260325():
    """Franz Marc — rich jewel tones, stylised figures — 81k voices / human diversity theme."""
    # Deep cobalt background — Franz Marc's signature jewel-tone richness
    base = Image.new("RGB", (W, H), (18, 38, 108))

    # 1. Large emerald green organic form — lower left (earth / grounding)
    g1 = layer()
    g1d = ImageDraw.Draw(g1)
    g1d.ellipse([(-60, 280), (420, 680)], fill=(20, 160, 80, 200))
    base = comp(base, g1)

    # 2. Crimson curved shape — upper right (passion / energy)
    r1 = layer()
    r1d = ImageDraw.Draw(r1)
    r1d.ellipse([(780, -60), (1280, 380)], fill=(200, 30, 50, 190))
    base = comp(base, r1)

    # 3. Amber/gold diagonal wedge — centre sweep (light / aspiration)
    a1 = layer()
    a1d = ImageDraw.Draw(a1)
    a1d.polygon([(300, 580), (700, 80), (900, 120), (500, 630)], fill=(220, 170, 20, 170))
    base = comp(base, a1)

    # 4. Deep violet arc shape — upper left (mystery / concern)
    v1 = layer()
    v1d = ImageDraw.Draw(v1)
    v1d.pieslice([(-100, -100), (500, 400)], start=0, end=80, fill=(100, 20, 180, 160))
    base = comp(base, v1)

    # 5. Teal overlapping ellipse — mid-right (balance / connection)
    t1 = layer()
    t1d = ImageDraw.Draw(t1)
    t1d.ellipse([(680, 280), (1100, 620)], fill=(0, 160, 180, 150))
    base = comp(base, t1)

    # 6. Bold black contour outlines — Franz Marc's defining outline language
    ol = layer()
    od = ImageDraw.Draw(ol)
    od.ellipse([(-60, 280), (420, 680)], outline=(8, 8, 20, 255), width=7)
    od.ellipse([(780, -60), (1280, 380)], outline=(8, 8, 20, 255), width=7)
    od.ellipse([(680, 280), (1100, 620)], outline=(8, 8, 20, 255), width=5)
    od.pieslice([(-100, -100), (500, 400)], start=0, end=80, outline=(8, 8, 20, 255), width=5)
    base = comp(base, ol)

    # 7. Scattered small jewel circles — representing 159 countries / 81k voices
    dots = layer()
    dd = ImageDraw.Draw(dots)
    jewel_cols = [
        (220, 60, 60, 210), (30, 200, 100, 200), (240, 190, 10, 210),
        (60, 80, 220, 200), (200, 80, 180, 200), (0, 200, 200, 190),
        (240, 130, 30, 210), (80, 40, 200, 200),
    ]
    dot_positions = [
        (160, 140), (340, 220), (520, 340), (640, 480), (820, 180),
        (980, 400), (1100, 140), (200, 520), (460, 160), (760, 540),
        (1040, 520), (580, 80), (880, 350), (300, 390), (700, 260),
        (1150, 300), (100, 400), (440, 550), (960, 80),
    ]
    radii_dots = [22, 16, 28, 18, 24, 14, 20, 26, 12, 18, 22, 16, 20, 14, 24, 18, 12, 16, 20]
    for i, (px, py) in enumerate(dot_positions):
        col = jewel_cols[i % len(jewel_cols)]
        r = radii_dots[i % len(radii_dots)]
        dl2 = layer()
        dd2 = ImageDraw.Draw(dl2)
        dd2.ellipse([(px-r, py-r), (px+r, py+r)], fill=col, outline=(8, 8, 20, 200), width=2)
        base = comp(base, dl2)

    # 8. White highlight strokes — Franz Marc's luminous edge detail
    hl = layer()
    hd = ImageDraw.Draw(hl)
    hd.line([(320, 80), (520, 240)], fill=(255, 255, 255, 100), width=3)
    hd.line([(700, 100), (820, 280)], fill=(255, 255, 255, 80), width=2)
    hd.line([(200, 300), (380, 440)], fill=(255, 255, 255, 70), width=2)
    hd.line([(900, 200), (1050, 360)], fill=(255, 255, 255, 90), width=3)
    base = comp(base, hl)

    return base


def img_klee_20260326():
    """Paul Klee 'Polyphony' style — global network, India expansion, infrastructure cells."""
    base = Image.new("RGB", (W, H), (18, 22, 38))
    draw = ImageDraw.Draw(base)

    # 1. Irregular Klee-style colour grid — warm/cool zones suggesting global reach
    cell_w, cell_h = 80, 58
    cols = math.ceil(W / cell_w) + 1
    rows = math.ceil(H / cell_h) + 1

    india_palette   = [(200, 80, 30),  (220, 130, 40), (240, 160, 60), (210, 60, 80),
                       (190, 100, 40), (230, 90, 50),  (200, 150, 70), (215, 45, 55)]
    ocean_palette   = [(30, 80, 160),  (50, 110, 190), (70, 140, 210), (30, 60, 140),
                       (55, 130, 175), (75, 160, 200), (35, 95, 155),  (60, 75, 145)]
    infra_palette   = [(60, 140, 90),  (80, 160, 110), (100, 180, 130),(55, 120, 80),
                       (90, 150, 100), (70, 170, 120), (50, 130, 95),  (110, 165, 115)]

    for row in range(rows):
        y0 = row * cell_h
        y_center = y0 + cell_h // 2
        for col in range(cols):
            x0 = col * cell_w
            x_center = x0 + cell_w // 2
            # Zone by position: right=India warmth, left=infra green, centre=ocean blue
            if x_center > W * 0.65:
                palette = india_palette
            elif x_center < W * 0.30:
                palette = infra_palette
            else:
                palette = ocean_palette
            idx = (row * 3 + col * 2) % len(palette)
            bc = palette[idx]
            r = max(0, min(255, bc[0] + rng.randint(-18, 18)))
            g = max(0, min(255, bc[1] + rng.randint(-18, 18)))
            b = max(0, min(255, bc[2] + rng.randint(-18, 18)))
            draw.rectangle([(x0, y0), (x0 + cell_w, y0 + cell_h)], fill=(r, g, b))

    # 2. Dark grid lines
    for col in range(cols + 1):
        draw.line([(col * cell_w, 0), (col * cell_w, H)], fill=(8, 8, 16), width=2)
    for row in range(rows + 1):
        draw.line([(0, row * cell_h), (W, row * cell_h)], fill=(8, 8, 16), width=2)

    # 3. Node circles — key network/infrastructure nodes
    node_positions = [
        (120, 90),   # infrastructure hub (west)
        (240, 200),  # data centre node
        (380, 130),  # mid-Atlantic connection
        (520, 270),  # central network
        (660, 160),  # relay node
        (800, 310),  # east hub
        (960, 140),  # India gateway
        (1080, 250), # Bengaluru terminus
        (450, 400),  # south connection
        (700, 480),  # lower data path
        (280, 470),  # western anchor
    ]
    for nx, ny in node_positions:
        r_n = rng.randint(14, 22)
        nl = layer()
        nd = ImageDraw.Draw(nl)
        nd.ellipse([(nx - r_n, ny - r_n), (nx + r_n, ny + r_n)],
                   fill=(255, 255, 255, 220), outline=(200, 200, 200, 180), width=2)
        base = comp(base, nl)

    # 4. Connection lines between nodes (Klee's network motif)
    connections = [
        (0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7),
        (3, 8), (8, 9), (9, 5), (1, 10), (10, 8),
    ]
    cl = layer()
    cd = ImageDraw.Draw(cl)
    for (i, j) in connections:
        nx1, ny1 = node_positions[i]
        nx2, ny2 = node_positions[j]
        cd.line([(nx1, ny1), (nx2, ny2)], fill=(255, 255, 255, 100), width=2)
    base = comp(base, cl)

    # 5. Larger accent circles (Klee's layered disc motifs)
    accent_specs = [
        (580, 220, 90, (255, 200, 80, 60)),
        (150, 350, 70, (80, 200, 140, 50)),
        (960, 300, 80, (240, 100, 60, 55)),
    ]
    for ax, ay, ar, acol in accent_specs:
        al = layer()
        ad = ImageDraw.Draw(al)
        ad.ellipse([(ax - ar, ay - ar), (ax + ar, ay + ar)], fill=acol)
        base = comp(base, al)

    # 6. Fine dot scatter — Klee's texture
    scatter_l = layer()
    scatter_d = ImageDraw.Draw(scatter_l)
    for _ in range(300):
        sx = rng.randint(0, W)
        sy = rng.randint(0, H)
        sr = rng.randint(2, 5)
        alpha = rng.randint(40, 100)
        scatter_d.ellipse([(sx - sr, sy - sr), (sx + sr, sy + sr)],
                          fill=(255, 255, 255, alpha))
    base = comp(base, scatter_l)

    return base


# ── February 2026 retrospective motif functions ───────────────────────────────

def img_klee_20260407():
    """Paul Klee colour-cell grid — TPU compute arrays, revenue milestones, enterprise infrastructure."""
    base = Image.new("RGB", (W, H), (14, 18, 36))
    draw = ImageDraw.Draw(base)

    # 1. Klee-style grid — two colour zones: compute-gold (left) and silicon-blue (right)
    cell_w, cell_h = 75, 60
    cols_n = math.ceil(W / cell_w) + 1
    rows_n = math.ceil(H / cell_h) + 1

    gold_palette  = [(180, 130, 30),  (210, 160, 50),  (230, 180, 70),  (195, 145, 40),
                     (220, 155, 55),  (200, 120, 35),  (215, 170, 65),  (190, 140, 45)]
    blue_palette  = [(30,  80, 160),  (45,  110, 195), (60,  135, 215), (35,  70,  145),
                     (50,  120, 180), (70,  150, 210), (40,  95,  165), (55,  130, 200)]
    green_palette = [(50,  130, 80),  (65,  150, 100), (80,  170, 120), (45,  115, 70),
                     (70,  145, 95),  (55,  160, 110), (85,  175, 130), (60,  135, 88)]

    for row in range(rows_n):
        y0 = row * cell_h
        for col in range(cols_n):
            x0 = col * cell_w
            x_frac = (x0 + cell_w / 2) / W
            if x_frac < 0.33:
                palette = gold_palette
            elif x_frac < 0.66:
                palette = green_palette
            else:
                palette = blue_palette
            idx = (row * 3 + col * 5) % len(palette)
            bc = palette[idx]
            r = max(0, min(255, bc[0] + rng.randint(-20, 20)))
            g = max(0, min(255, bc[1] + rng.randint(-20, 20)))
            b = max(0, min(255, bc[2] + rng.randint(-20, 20)))
            draw.rectangle([(x0, y0), (x0 + cell_w - 1, y0 + cell_h - 1)], fill=(r, g, b))

    # 2. Dark grid lines (Klee's characteristic structure)
    for col in range(cols_n + 1):
        draw.line([(col * cell_w, 0), (col * cell_w, H)], fill=(6, 8, 18), width=2)
    for row in range(rows_n + 1):
        draw.line([(0, row * cell_h), (W, row * cell_h)], fill=(6, 8, 18), width=2)

    # 3. TPU pod node circles — bright white at key grid intersections
    node_positions = [
        (75,  60),   (225, 60),   (375, 60),   (525, 60),   (675, 60),   (900, 60),  (1125, 60),
        (150, 180),  (300, 180),  (450, 180),  (600, 180),  (750, 180),  (975, 180), (1050, 180),
        (75,  300),  (225, 300),  (525, 300),  (750, 300),  (900, 300),  (1125, 300),
        (150, 420),  (375, 420),  (600, 420),  (825, 420),  (1050, 420),
        (300, 540),  (600, 540),  (900, 540),
    ]
    for nx, ny in node_positions:
        r_n = rng.randint(10, 18)
        nl = layer()
        nd = ImageDraw.Draw(nl)
        nd.ellipse([(nx - r_n, ny - r_n), (nx + r_n, ny + r_n)],
                   fill=(255, 255, 255, 210), outline=(230, 230, 230, 160), width=2)
        base = comp(base, nl)

    # 4. Connection lines between nodes (representing TPU pod interconnects)
    connections = [
        (0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6),
        (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13),
        (0, 7), (1, 8), (2, 9), (3, 10), (4, 11), (5, 12),
        (14, 15), (15, 16), (16, 17), (17, 18), (18, 19),
        (7, 14), (8, 15), (10, 16), (11, 17), (12, 18),
        (20, 21), (21, 22), (22, 23), (23, 24),
        (14, 20), (16, 21), (17, 22), (18, 23), (19, 24),
        (25, 26), (26, 27),
        (20, 25), (22, 26), (24, 27),
    ]
    cl = layer()
    cd = ImageDraw.Draw(cl)
    for a, b_i in connections:
        if a < len(node_positions) and b_i < len(node_positions):
            cd.line([node_positions[a], node_positions[b_i]],
                    fill=(255, 255, 255, 55), width=1)
    base = comp(base, cl)

    return base


def img_moholy_20260408():
    """László Moholy-Nagy Bauhaus — transparency, trust, memory theme (Project Glasswing / Compaction / Partner Network)."""
    # White background — Moholy-Nagy's signature light-drenched canvas
    base = Image.new("RGB", (W, H), (250, 250, 248))

    # 1. Large transparent overlapping circles — Moholy's core photogram motif
    circles = [
        (280, 200, 210, (220, 35, 35, 85)),     # red — security / Glasswing
        (500, 270, 190, (25, 75, 205, 78)),      # blue — trust / partner network
        (390, 160, 165, (230, 195, 0, 68)),      # yellow — memory / compaction
        (660, 240, 175, (25, 75, 205, 65)),      # blue smaller
        (240, 370, 130, (220, 35, 35, 55)),      # red smaller
        (580, 380, 145, (230, 195, 0, 58)),      # yellow lower
        (750, 160, 120, (220, 35, 35, 50)),      # red top-right
    ]
    for cx, cy, r, col in circles:
        cl = layer()
        cd = ImageDraw.Draw(cl)
        cd.ellipse([(cx - r, cy - r), (cx + r, cy + r)],
                   fill=col, outline=(0, 0, 0, 110), width=3)
        base = comp(base, cl)

    # 2. Semi-transparent rectangles on right half — Bauhaus geometry
    rects = [
        (680,  60, 1100, 360, (25, 75, 205, 48)),    # large blue
        (820, 160, 1180, 490, (220, 35, 35, 42)),     # large red
        (740, 310, 1060, 570, (230, 195, 0, 52)),     # yellow lower-right
        (900,  50, 1160, 220, (0, 0, 0, 22)),         # dark accent top-right
    ]
    for x0, y0, x1, y1, col in rects:
        rl = layer()
        rd = ImageDraw.Draw(rl)
        rd.rectangle([(x0, y0), (x1, y1)], fill=col, outline=(0, 0, 0, 90), width=2)
        base = comp(base, rl)

    # 3. Thin black structural grid — Bauhaus engineering lines
    gl = layer()
    gd = ImageDraw.Draw(gl)
    for y in [155, 310, 465]:
        gd.line([(0, y), (1200, y)], fill=(20, 20, 20, 165), width=2)
    for x in [390, 660, 930]:
        gd.line([(x, 0), (x, 630)], fill=(20, 20, 20, 165), width=2)
    base = comp(base, gl)

    # 4. Solid primary anchors — small bold shapes that ground the composition
    al = layer()
    ad = ImageDraw.Draw(al)
    # Black filled circle — top-right anchor
    ad.ellipse([(1030, 28), (1140, 138)], fill=(12, 12, 12, 255))
    # Red square — bottom-left anchor
    ad.rectangle([(38, 488), (148, 598)], fill=(205, 20, 20, 255))
    # Yellow triangle — lower-centre
    ad.polygon([(550, 598), (630, 435), (710, 598)], fill=(215, 180, 0, 215))
    # Blue thin bar — horizontal accent across mid-left
    ad.rectangle([(0, 308), (375, 316)], fill=(25, 75, 205, 220))
    base = comp(base, al)

    # 5. Photogram scatter — tiny primary dots suggesting data transmission / trust signals
    dl = layer()
    dd = ImageDraw.Draw(dl)
    dot_cols = [
        (205, 20, 20, 150), (25, 75, 205, 150),
        (215, 180, 0, 150), (12, 12, 12, 130),
    ]
    for _ in range(130):
        dx = rng.randint(0, W)
        dy = rng.randint(0, H)
        dr = rng.randint(2, 6)
        dc = dot_cols[rng.randint(0, len(dot_cols) - 1)]
        dd.ellipse([(dx - dr, dy - dr), (dx + dr, dy + dr)], fill=dc)
    base = comp(base, dl)

    return base


def img_calder_20260409():
    """Alexander Calder mobile style — Claude Managed Agents / brain-hands-session decoupling theme."""
    base = Image.new("RGB", (W, H), (248, 246, 240))  # warm off-white Calder canvas

    # 1. Three-tier mobile armature representing brain / session / hands decoupling
    arm = layer(); adraw = ImageDraw.Draw(arm)
    # Top horizontal spine (the session event log — the connective tissue)
    adraw.line([(80, 160), (1120, 160)], fill=(18, 18, 18, 235), width=5)
    # Central vertical drop from session to brain node
    adraw.line([(600, 160), (600, 310)], fill=(18, 18, 18, 220), width=4)
    # Brain sub-arm (inference layer — balanced at centre)
    adraw.line([(340, 310), (860, 310)], fill=(18, 18, 18, 215), width=4)
    # Left drop: hand A
    adraw.line([(340, 310), (340, 480)], fill=(18, 18, 18, 200), width=3)
    # Right drop: hand B
    adraw.line([(860, 310), (860, 480)], fill=(18, 18, 18, 200), width=3)
    # Far-left arm: environment container sub-branch
    adraw.line([(80, 160), (80, 280)], fill=(18, 18, 18, 190), width=3)
    adraw.line([(30, 280), (190, 280)], fill=(18, 18, 18, 190), width=3)
    adraw.line([(30, 280), (30, 430)], fill=(18, 18, 18, 180), width=2)
    adraw.line([(190, 280), (190, 410)], fill=(18, 18, 18, 180), width=2)
    # Far-right arm: SSE event stream branch
    adraw.line([(1120, 160), (1120, 270)], fill=(18, 18, 18, 190), width=3)
    adraw.line([(1010, 270), (1120, 270)], fill=(18, 18, 18, 185), width=3)
    adraw.line([(1010, 270), (1010, 420)], fill=(18, 18, 18, 175), width=2)
    base = comp(base, arm)

    # 2. Bold primary-coloured shapes — each representing a Managed Agents concept
    shapes_data = [
        # Brain disc — large red circle, centre-top (the inference core)
        ("ellipse", [(490, 60), (710, 170)],   (210, 28, 38, 245),  (18, 18, 18, 255), 4),
        # Session disc — blue elongated oval at top-left (the event log)
        ("ellipse", [(155, 100), (380, 225)],  (26, 80, 200, 235),  (18, 18, 18, 255), 4),
        # Session right — yellow disc top-right
        ("ellipse", [(840, 90), (1080, 215)],  (245, 195, 0, 235),  (18, 18, 18, 255), 4),
        # Hand A — large blue teardrop shape (left execution sandbox)
        ("ellipse", [(230, 370), (470, 560)],  (26, 80, 200, 230),  (18, 18, 18, 255), 4),
        # Hand B — red large disc (right execution sandbox)
        ("ellipse", [(740, 375), (990, 575)],  (210, 28, 38, 228),  (18, 18, 18, 255), 4),
        # Container A — small yellow disc far-left
        ("ellipse", [(10, 345), (115, 450)],   (245, 195, 0, 220),  (18, 18, 18, 255), 3),
        # Container B — small red disc far-left lower
        ("ellipse", [(140, 325), (245, 425)],  (210, 28, 38, 210),  (18, 18, 18, 255), 3),
        # SSE stream — blue small disc far-right
        ("ellipse", [(960, 330), (1090, 435)], (26, 80, 200, 215),  (18, 18, 18, 255), 3),
    ]
    for kind, bbox, fill, outline, lw in shapes_data:
        sl = layer(); sd = ImageDraw.Draw(sl)
        sd.ellipse(bbox, fill=fill, outline=outline, width=lw)
        base = comp(base, sl)

    # 3. Black pivot dots at every balance/junction point
    dots = layer(); ddraw = ImageDraw.Draw(dots)
    pivots = [
        (80, 160), (600, 160), (1120, 160),
        (340, 310), (600, 310), (860, 310),
        (80, 280), (30, 280), (190, 280),
        (1120, 270), (1010, 270),
    ]
    for px, py in pivots:
        ddraw.ellipse([(px - 9, py - 9), (px + 9, py + 9)],
                      fill=(18, 18, 18, 240), outline=(18, 18, 18, 255), width=2)
    base = comp(base, dots)

    # 4. Warm canvas texture (Calder studio feel)
    tex = layer(); tdraw = ImageDraw.Draw(tex)
    for _ in range(800):
        tx = rng.randint(0, W); ty = rng.randint(0, H)
        tdraw.ellipse([(tx - 1, ty - 1), (tx + 1, ty + 1)], fill=(170, 148, 108, 16))
    base = comp(base, tex)

    return base


def img_klee_20260201():
    """Paul Klee colour-cell grid — Cowork Launch / agent networks."""
    base = Image.new("RGB", (W, H), (28, 22, 18))
    draw = ImageDraw.Draw(base)
    cols = [
        (210, 90, 40), (240, 160, 60), (60, 130, 200), (80, 180, 100),
        (200, 60, 90), (130, 200, 220), (220, 200, 80), (100, 60, 180),
    ]
    cw, ch = W // 8, H // 5
    for row in range(5):
        for col in range(8):
            c = cols[(row * 3 + col) % len(cols)]
            r, g, b = c
            alpha = rng.randint(170, 240)
            cell_layer = layer()
            cd = ImageDraw.Draw(cell_layer)
            cd.rectangle([(col * cw + 3, row * ch + 3), ((col + 1) * cw - 3, (row + 1) * ch - 3)], fill=(r, g, b, alpha))
            base = comp(base, cell_layer)
    node_layer = layer()
    nd = ImageDraw.Draw(node_layer)
    for row in range(6):
        for col in range(9):
            nx, ny = col * cw, row * ch
            nd.ellipse([(nx - 7, ny - 7), (nx + 7, ny + 7)], fill=(255, 255, 255, 200), outline=(0, 0, 0, 220), width=2)
    base = comp(base, node_layer)
    line_layer = layer()
    ld = ImageDraw.Draw(line_layer)
    connections = [(0,0,1,1),(1,0,2,1),(3,1,4,2),(5,2,6,1),(7,0,6,2),(2,3,3,2),(4,3,5,4)]
    for (c1,r1,c2,r2) in connections:
        ld.line([(c1*cw, r1*ch),(c2*cw, r2*ch)], fill=(255,255,255,120), width=2)
    base = comp(base, line_layer)
    return base


def img_leger_20260202():
    """Fernand Léger mechanical style — Data Residency / infrastructure."""
    base = Image.new("RGB", (W, H), (18, 18, 24))
    draw = ImageDraw.Draw(base)
    shapes = [
        ("rect", (80, 60, 380, 200), (220, 50, 30)),
        ("rect", (420, 80, 700, 260), (30, 100, 200)),
        ("rect", (740, 50, 1100, 220), (220, 180, 20)),
        ("rect", (100, 300, 500, 480), (40, 180, 100)),
        ("rect", (540, 320, 880, 500), (180, 50, 200)),
        ("rect", (900, 280, 1160, 460), (220, 120, 30)),
        ("rect", (200, 520, 600, 610), (30, 160, 220)),
        ("rect", (640, 540, 1000, 625), (200, 50, 60)),
    ]
    for kind, coords, col in shapes:
        outline_layer = layer()
        od = ImageDraw.Draw(outline_layer)
        od.rectangle(coords, fill=(*col, 200), outline=(255, 255, 255, 255), width=4)
        base = comp(base, outline_layer)
    gear_layer = layer()
    gd = ImageDraw.Draw(gear_layer)
    gd.ellipse([(300, 200), (560, 460)], outline=(255, 255, 255, 200), width=8)
    gd.ellipse([(320, 220), (540, 440)], outline=(220, 180, 20, 160), width=4)
    for angle in range(0, 360, 30):
        rad = math.radians(angle)
        cx, cy = 430, 330
        gd.line([(cx, cy), (cx + int(120 * math.cos(rad)), cy + int(120 * math.sin(rad)))], fill=(255, 255, 255, 100), width=3)
    base = comp(base, gear_layer)
    pipe_layer = layer()
    pd = ImageDraw.Draw(pipe_layer)
    pd.line([(0, 315), (W, 315)], fill=(255, 255, 255, 80), width=6)
    pd.line([(600, 0), (600, H)], fill=(255, 255, 255, 80), width=6)
    base = comp(base, pipe_layer)
    return base


def img_mondrian_20260203():
    """Piet Mondrian grid style — Haiku Sunset / structured transitions."""
    base = Image.new("RGB", (W, H), (245, 240, 225))
    draw = ImageDraw.Draw(base)
    YELLOW = (255, 215, 0)
    RED    = (200, 40, 40)
    BLUE   = (30, 70, 180)
    BLACK  = (20, 20, 20)
    verticals   = [180, 360, 580, 800, 980]
    horizontals = [120, 280, 420, 540]
    bw = 14
    for x in verticals:
        draw.rectangle([(x - bw//2, 0), (x + bw//2, H)], fill=BLACK)
    for y in horizontals:
        draw.rectangle([(0, y - bw//2), (W, y + bw//2)], fill=BLACK)
    cells = [(0, 0, 180, 120, RED), (360, 280, 580, 420, BLUE), (800, 0, 980, 280, YELLOW),
             (980, 540, W, H, RED), (0, 420, 180, H, BLUE), (580, 420, 800, H, YELLOW)]
    for x0, y0, x1, y1, c in cells:
        draw.rectangle([(x0 + bw, y0 + bw), (x1 - bw, y1 - bw)], fill=c)
    return base


def img_lissitzky_20260204():
    """El Lissitzky Constructivism — EU Expansion / developer platform."""
    base = Image.new("RGB", (W, H), (240, 235, 220))
    draw = ImageDraw.Draw(base)
    RED   = (210, 30, 30)
    BLACK = (20, 20, 20)
    bars = [
        (40, 80, 560, 150, RED),
        (640, 200, 1180, 270, BLACK),
        (100, 350, 480, 400, BLACK),
        (520, 460, 1100, 520, RED),
        (80, 540, 400, 580, RED),
    ]
    for x0, y0, x1, y1, c in bars:
        bar_layer = layer()
        bd = ImageDraw.Draw(bar_layer)
        bd.rectangle([(x0, y0), (x1, y1)], fill=(*c, 240))
        base = comp(base, bar_layer)
    circle_layer = layer()
    cd = ImageDraw.Draw(circle_layer)
    cd.ellipse([(800, 60), (1100, 360)], outline=RED, width=14)
    cd.ellipse([(820, 80), (1080, 340)], outline=BLACK, width=6)
    base = comp(base, circle_layer)
    tri_layer = layer()
    td = ImageDraw.Draw(tri_layer)
    td.polygon([(200, 480), (500, 180), (500, 480)], fill=(*RED, 200))
    base = comp(base, tri_layer)
    return base


def img_klimt_20260205():
    """Gustav Klimt gold spirals — Opus 4.6 / models and craftsmanship."""
    base = Image.new("RGB", (W, H), (10, 8, 14))
    gold_layer = layer()
    gd = ImageDraw.Draw(gold_layer)
    for i in range(80):
        cx = rng.randint(0, W)
        cy = rng.randint(0, H)
        r  = rng.randint(8, 60)
        gd.arc([(cx-r, cy-r), (cx+r, cy+r)], start=rng.randint(0,360), end=rng.randint(10,340),
               fill=(212, 175, 55, rng.randint(80, 200)), width=rng.randint(1, 5))
    base = comp(base, gold_layer)
    mosaic_layer = layer()
    md = ImageDraw.Draw(mosaic_layer)
    for _ in range(200):
        mx = rng.randint(0, W-20)
        my = rng.randint(0, H-20)
        sz = rng.randint(4, 18)
        mc = [(212,175,55), (0,128,128), (160,60,30), (200,180,80), (80,40,120)][rng.randint(0,4)]
        md.rectangle([(mx, my), (mx+sz, my+sz)], fill=(*mc, rng.randint(120, 220)))
    base = comp(base, mosaic_layer)
    face_layer = layer()
    fd = ImageDraw.Draw(face_layer)
    fd.ellipse([(440, 80), (760, 460)], fill=(212, 175, 55, 60), outline=(212, 175, 55, 180), width=6)
    fd.ellipse([(480, 120), (720, 420)], fill=(0, 0, 0, 0), outline=(160, 120, 20, 150), width=3)
    base = comp(base, face_layer)
    return base


def img_kandinsky_20260206():
    """Wassily Kandinsky Composition — Agent Teams / multi-agent coordination."""
    base = Image.new("RGB", (W, H), (22, 40, 80))
    grid_layer = layer()
    gd = ImageDraw.Draw(grid_layer)
    for off in range(-H, W+H, 55):
        gd.line([(off,0),(off+H,H)], fill=(255,255,255,18), width=1)
        gd.line([(off,0),(off-H,H)], fill=(255,255,255,18), width=1)
    base = comp(base, grid_layer)
    shapes = [
        ("circle", (800, 30, 1100, 330), (255, 200, 0, 220)),
        ("triangle", [(100, 540), (380, 540), (240, 200)], (220, 30, 50, 220)),
        ("circle", (60, 60), 90, (255, 120, 20, 200)),
        ("rect", (550, 200, 750, 420), (30, 100, 220, 200)),
    ]
    s1 = layer(); ImageDraw.Draw(s1).ellipse([(800,30),(1100,330)], fill=(255,200,0,220)); base = comp(base, s1)
    s2 = layer(); ImageDraw.Draw(s2).polygon([(100,540),(380,540),(240,200)], fill=(220,30,50,220)); base = comp(base, s2)
    s3 = layer(); ImageDraw.Draw(s3).ellipse([(60-90,60-90),(60+90,60+90)], fill=(255,120,20,200)); base = comp(base, s3)
    s4 = layer(); ImageDraw.Draw(s4).rectangle([(550,200),(750,420)], fill=(30,100,220,200)); base = comp(base, s4)
    s5 = layer(); ImageDraw.Draw(s5).pieslice([(850,380),(1160,600)], 200, 360, fill=(60,200,80,200)); base = comp(base, s5)
    lines = layer(); ld = ImageDraw.Draw(lines)
    ld.line([(0,400),(500,100)], fill=(0,0,0,255), width=5)
    ld.line([(400,600),(900,200)], fill=(255,255,255,200), width=3)
    base = comp(base, lines)
    return base


def img_calder_20260207():
    """Alexander Calder mobile — Scientific AI / balanced flexible agents."""
    base = Image.new("RGB", (W, H), (248, 245, 240))
    arm_layer = layer()
    ad = ImageDraw.Draw(arm_layer)
    ad.line([(200, 80), (1000, 80)], fill=(20,20,20,255), width=4)
    ad.line([(600, 80), (600, 220)], fill=(20,20,20,255), width=3)
    ad.line([(200, 80), (200, 200)], fill=(20,20,20,255), width=3)
    ad.line([(1000, 80), (1000, 200)], fill=(20,20,20,255), width=3)
    ad.line([(300, 300), (800, 300)], fill=(20,20,20,255), width=3)
    ad.line([(300, 300), (300, 440)], fill=(20,20,20,255), width=2)
    ad.line([(800, 300), (800, 440)], fill=(20,20,20,255), width=2)
    ad.line([(200, 200), (500, 200)], fill=(20,20,20,255), width=2)
    ad.line([(350, 200), (350, 370)], fill=(20,20,20,255), width=2)
    base = comp(base, arm_layer)
    shapes_data = [
        ((140,160,260,270), (220,40,40)),
        ((560,60,720,220), (20,80,200)),
        ((940,160,1080,290), (220,200,0)),
        ((250,400,390,530), (220,100,20)),
        ((730,395,880,530), (40,160,80)),
        ((300,320,420,430), (160,20,180)),
        ((160,200,280,310), (0,160,200)),
    ]
    for bounds, col in shapes_data:
        sl = layer(); ImageDraw.Draw(sl).ellipse(bounds, fill=(*col, 230)); base = comp(base, sl)
    return base


def img_seurat_20260208():
    """Georges Seurat pointillism — Agent Teams rollout / data density."""
    base = Image.new("RGB", (W, H), (14, 20, 50))
    dot_layer = layer()
    dd = ImageDraw.Draw(dot_layer)
    for _ in range(4000):
        dx = rng.randint(0, W)
        dy = rng.randint(0, H)
        cx, cy = W * 0.55, H * 0.45
        dist = math.hypot(dx - cx, dy - cy)
        brightness = max(0, 1 - dist / 500)
        r_base = int(20 + brightness * 235)
        g_base = int(40 + brightness * 180)
        b_base = int(100 + brightness * 155)
        hue_shift = rng.randint(-30, 30)
        dr = rng.randint(2, 6)
        dd.ellipse([(dx-dr, dy-dr), (dx+dr, dy+dr)],
                   fill=(min(255,r_base+hue_shift), min(255,g_base), min(255,b_base), rng.randint(160,240)))
    base = comp(base, dot_layer)
    ring_layer = layer()
    rd = ImageDraw.Draw(ring_layer)
    for radius in [80, 160, 240, 340]:
        rd.arc([(W//2-radius-300, H//2-radius), (W//2+radius-300, H//2+radius)],
               0, 360, fill=(255,220,100,60), width=3)
    base = comp(base, ring_layer)
    return base


def img_franz_marc_20260209():
    """Franz Marc jewel tones — Interpretability / AI wellbeing."""
    base = Image.new("RGB", (W, H), (10, 40, 80))
    for col, bounds in [
        ((0,120,160), [(0,0),(400,H)]),
        ((20,80,40), [(300,0),(750,H)]),
        ((100,20,120), [(650,0),(W,H)]),
    ]:
        sl = layer(); ImageDraw.Draw(sl).rectangle(bounds, fill=(*col, 120)); base = comp(base, sl)
    curves = [([(100,400),(300,200),(500,350),(700,150),(900,300),(1100,100)], (255,200,80)),
              ([(50,300),(250,500),(450,280),(650,480),(850,200),(1100,400)], (100,220,255)),]
    for pts, col in curves:
        cl = layer(); ImageDraw.Draw(cl).line(pts, fill=(*col, 180), width=6); base = comp(base, cl)
    for cx, cy, r, c in [(300,250,80,(255,200,80)),(700,380,100,(100,220,255)),(1000,200,70,(220,100,200))]:
        el = layer(); ImageDraw.Draw(el).ellipse([(cx-r,cy-r),(cx+r,cy+r)], fill=(*c, 160), outline=(255,255,255,100), width=3); base = comp(base, el)
    return base


def img_balla_20260210():
    """Giacomo Balla Futurism — Cowork Windows launch / speed and motion."""
    base = Image.new("RGB", (W, H), (8, 8, 12))
    vp_x, vp_y = 600, 315
    for i in range(24):
        angle = math.radians(i * 15)
        length = rng.randint(300, 700)
        ex = int(vp_x + length * math.cos(angle))
        ey = int(vp_y + length * math.sin(angle))
        colors = [(220,60,20),(255,140,0),(200,200,0),(60,200,220),(100,60,200),(220,20,100)]
        col = colors[i % len(colors)]
        pl = layer(); ImageDraw.Draw(pl).line([(vp_x, vp_y),(ex, ey)], fill=(*col, 140), width=rng.randint(2,8)); base = comp(base, pl)
    for i in range(12):
        angle = math.radians(i * 30 + 7)
        length = rng.randint(200, 500)
        end_x = int(vp_x + length * math.cos(angle))
        end_y = int(vp_y + length * math.sin(angle))
        pw = rng.randint(20, 80)
        ph = rng.randint(10, 40)
        colors2 = [(220,60,20),(255,140,0),(60,200,220),(200,200,0)]
        col2 = colors2[i % len(colors2)]
        sx = (vp_x + end_x) // 2
        sy = (vp_y + end_y) // 2
        pl2 = layer(); ImageDraw.Draw(pl2).ellipse([(sx-pw//2, sy-ph//2),(sx+pw//2, sy+ph//2)], fill=(*col2, 180)); base = comp(base, pl2)
    core = layer(); ImageDraw.Draw(core).ellipse([(vp_x-30, vp_y-30),(vp_x+30, vp_y+30)], fill=(255,255,255,240)); base = comp(base, core)
    return base


def img_delaunay_20260211():
    """Robert Delaunay spectral rings — Web Fetch / signals and dispatch."""
    base = Image.new("RGB", (W, H), (8, 8, 14))
    spectral = [(220,20,60),(255,80,0),(255,200,0),(40,220,40),(0,180,255),(80,0,255),(160,0,200)]
    for i, col in enumerate(spectral):
        r = 80 + i * 60
        cx1, cy1 = W // 3, H // 2
        ring1 = layer(); ImageDraw.Draw(ring1).arc([(cx1-r, cy1-r),(cx1+r, cy1+r)], 0, 360, fill=(*col, 130), width=22); base = comp(base, ring1)
    for i, col in enumerate(spectral):
        r = 60 + i * 50
        cx2, cy2 = 2 * W // 3, H // 2
        ring2 = layer(); ImageDraw.Draw(ring2).arc([(cx2-r, cy2-r),(cx2+r, cy2+r)], 0, 360, fill=(*col, 100), width=18); base = comp(base, ring2)
    overlap = layer(); ImageDraw.Draw(overlap).ellipse([(W//2-80, H//2-80),(W//2+80, H//2+80)], fill=(255,255,255,40)); base = comp(base, overlap)
    return base


def img_mondrian_20260212():
    """Piet Mondrian grid — MCP 10K servers / structured ecosystem."""
    base = Image.new("RGB", (W, H), (248, 242, 228))
    draw = ImageDraw.Draw(base)
    BLACK = (15, 15, 15)
    RED   = (210, 35, 35)
    BLUE  = (25, 65, 190)
    YELLOW= (255, 210, 0)
    verts = [90, 250, 430, 620, 820, 1020, 1150]
    horizs = [90, 210, 350, 480, 580]
    bw = 12
    for x in verts:
        draw.rectangle([(x-bw//2,0),(x+bw//2,H)], fill=BLACK)
    for y in horizs:
        draw.rectangle([(0,y-bw//2),(W,y+bw//2)], fill=BLACK)
    fills = [(0,0,90,210,RED),(250,210,430,350,BLUE),(620,0,820,210,YELLOW),
             (820,480,1020,H,RED),(0,350,90,H,BLUE),(1020,0,1150,350,YELLOW),
             (430,350,620,H,RED)]
    for x0,y0,x1,y1,c in fills:
        draw.rectangle([(x0+bw,y0+bw),(x1-bw,y1-bw)], fill=c)
    return base


def img_moholy_20260213():
    """László Moholy-Nagy Bauhaus — Analytics API / transparency and data."""
    base = Image.new("RGB", (W, H), (252, 250, 245))
    circles = [(300,315,240,(220,80,30)),(700,315,200,(30,80,200)),(1000,200,160,(220,180,20)),(500,450,140,(40,160,100))]
    for cx, cy, r, col in circles:
        for opacity in [40, 80, 150]:
            cl = layer(); ImageDraw.Draw(cl).ellipse([(cx-r,cy-r),(cx+r,cy+r)], fill=(*col,opacity), outline=(*col,220), width=4); base = comp(base, cl)
    rects = [(50,100,300,350,(30,80,200)),(800,200,1100,500,(220,80,30))]
    for x0,y0,x1,y1,col in rects:
        rl = layer(); ImageDraw.Draw(rl).rectangle([(x0,y0),(x1,y1)], fill=(*col,60), outline=(*col,200), width=5); base = comp(base, rl)
    ll = layer(); ld = ImageDraw.Draw(ll)
    ld.line([(0,315),(W,315)], fill=(0,0,0,180), width=3)
    ld.line([(600,0),(600,H)], fill=(0,0,0,180), width=3)
    base = comp(base, ll)
    return base


def img_malevich_20260214():
    """Kazimir Malevich geometric — Safety Research / absolutes."""
    base = Image.new("RGB", (W, H), (235, 228, 210))
    draw = ImageDraw.Draw(base)
    shapes = [
        ((150, 80, 520, 300), (20, 20, 20), 0),
        ((600, 150, 1050, 420), (200, 30, 30), -12),
        ((50, 380, 350, 600), (30, 50, 180), 8),
        ((800, 400, 1100, 590), (220, 180, 20), -5),
    ]
    for (x0,y0,x1,y1), col, angle in shapes:
        sl = layer()
        sd = ImageDraw.Draw(sl)
        cx, cy = (x0+x1)//2, (y0+y1)//2
        hw, hh = (x1-x0)//2, (y1-y0)//2
        pts = [(-hw,-hh),(hw,-hh),(hw,hh),(-hw,hh)]
        rad = math.radians(angle)
        rotated = [(int(cx + p[0]*math.cos(rad) - p[1]*math.sin(rad)),
                    int(cy + p[0]*math.sin(rad) + p[1]*math.cos(rad))) for p in pts]
        sd.polygon(rotated, fill=(*col, 240))
        base = comp(base, sl)
    return base


def img_klee_20260215():
    """Paul Klee grid — Risk Report / structured analysis cells."""
    base = Image.new("RGB", (W, H), (24, 18, 28))
    warm = [(200,80,40),(240,150,50),(180,100,60),(220,60,80)]
    cool = [(40,100,200),(60,160,220),(80,180,140),(100,80,200)]
    cw, ch = W // 10, H // 6
    for row in range(6):
        for col in range(10):
            palette = warm if (row + col) % 2 == 0 else cool
            c = palette[(row * 7 + col * 3) % len(palette)]
            alpha = rng.randint(160, 230)
            cl = layer(); ImageDraw.Draw(cl).rectangle([(col*cw+2,row*ch+2),((col+1)*cw-2,(row+1)*ch-2)], fill=(*c, alpha)); base = comp(base, cl)
    node_l = layer(); nd = ImageDraw.Draw(node_l)
    for row in range(7):
        for col in range(11):
            nd.ellipse([(col*cw-5, row*ch-5),(col*cw+5, row*ch+5)], fill=(255,255,255,180))
    base = comp(base, node_l)
    return base


def img_kandinsky_20260216():
    """Wassily Kandinsky — Economic Primitives / composition and reasoning."""
    base = Image.new("RGB", (W, H), (20, 35, 75))
    gl = layer(); gd = ImageDraw.Draw(gl)
    for off in range(-H, W+H, 50):
        gd.line([(off,0),(off+H,H)], fill=(255,255,255,15), width=1)
    base = comp(base, gl)
    el = layer(); ImageDraw.Draw(el).ellipse([(700,20),(1150,470)], fill=(255,210,0,210), outline=(0,0,0,255), width=6); base = comp(base, el)
    tl = layer(); ImageDraw.Draw(tl).polygon([(50,560),(350,560),(200,180)], fill=(60,180,220,210)); base = comp(base, tl)
    pl = layer(); ImageDraw.Draw(pl).pieslice([(880,350),(1180,580)], 180,340, fill=(30,100,220,190)); base = comp(base, pl)
    sl = layer(); sd = ImageDraw.Draw(sl)
    for px,py,c,r in [(120,100,(255,120,20,200),35),(400,60,(140,50,200,190),28),(550,300,(40,200,80,200),22),(700,500,(220,30,50,200),30)]:
        sd.ellipse([(px-r,py-r),(px+r,py+r)], fill=c, outline=(0,0,0,255), width=2)
    base = comp(base, sl)
    ll = layer(); ld = ImageDraw.Draw(ll)
    ld.line([(0,400),(450,90)], fill=(0,0,0,255), width=4)
    ld.line([(500,590),(950,200)], fill=(255,255,255,200), width=3)
    base = comp(base, ll)
    return base


def img_klimt_20260217():
    """Gustav Klimt — Sonnet 4.6 launch / model craftsmanship."""
    base = Image.new("RGB", (W, H), (12, 8, 18))
    for _ in range(100):
        cx = rng.randint(0, W); cy = rng.randint(0, H); r = rng.randint(6,50)
        al = layer(); ImageDraw.Draw(al).arc([(cx-r,cy-r),(cx+r,cy+r)], rng.randint(0,360), rng.randint(10,350), fill=(212,175,55,rng.randint(60,180)), width=rng.randint(1,4)); base = comp(base, al)
    for _ in range(250):
        mx = rng.randint(0,W-16); my = rng.randint(0,H-16); sz = rng.randint(3,14)
        mc = [(212,175,55),(0,140,140),(170,70,30),(210,190,90)][rng.randint(0,3)]
        ml = layer(); ImageDraw.Draw(ml).rectangle([(mx,my),(mx+sz,my+sz)], fill=(*mc, rng.randint(100,210))); base = comp(base, ml)
    fl = layer(); fd = ImageDraw.Draw(fl)
    fd.ellipse([(460,60),(780,440)], fill=(212,175,55,50), outline=(212,175,55,200), width=8)
    fd.ellipse([(500,100),(740,400)], outline=(100,80,20,120), width=3)
    base = comp(base, fl)
    return base


def img_calder_20260218():
    """Alexander Calder mobile — Opus Webinar / balanced adaptive thinking."""
    base = Image.new("RGB", (W, H), (250, 246, 240))
    al = layer(); ad = ImageDraw.Draw(al)
    ad.line([(100,100),(1100,100)], fill=(20,20,20,255), width=4)
    ad.line([(600,100),(600,260)], fill=(20,20,20,255), width=3)
    ad.line([(100,100),(100,220)], fill=(20,20,20,255), width=3)
    ad.line([(1100,100),(1100,220)], fill=(20,20,20,255), width=3)
    ad.line([(250,360),(750,360)], fill=(20,20,20,255), width=3)
    ad.line([(250,360),(250,490)], fill=(20,20,20,255), width=2)
    ad.line([(750,360),(750,490)], fill=(20,20,20,255), width=2)
    ad.line([(850,260),(1050,260)], fill=(20,20,20,255), width=2)
    ad.line([(850,260),(850,400)], fill=(20,20,20,255), width=2)
    ad.line([(1050,260),(1050,400)], fill=(20,20,20,255), width=2)
    base = comp(base, al)
    for bounds, col in [
        ((40,160,200,300),(220,40,40)), ((540,60,720,240),(20,80,200)),
        ((1040,160,1180,300),(220,200,0)), ((170,400,320,540),(220,100,20)),
        ((680,400,840,540),(40,160,80)), ((780,220,940,360),(160,20,180)),
        ((980,320,1120,460),(0,150,200)),
    ]:
        bl = layer(); ImageDraw.Draw(bl).ellipse(bounds, fill=(*col, 225)); base = comp(base, bl)
    return base


def img_lissitzky_20260219():
    """El Lissitzky — Model Sunset / CLI structured outputs."""
    base = Image.new("RGB", (W, H), (238, 232, 218))
    RED   = (215, 25, 25)
    BLACK = (18, 18, 18)
    for (x0,y0,x1,y1,c) in [(30,60,620,140,RED),(640,180,1180,260,BLACK),(80,320,520,385,BLACK),(560,440,1150,510,RED),(60,530,420,580,RED)]:
        bl = layer(); ImageDraw.Draw(bl).rectangle([(x0,y0),(x1,y1)], fill=(*c,240)); base = comp(base, bl)
    cl = layer(); cd = ImageDraw.Draw(cl)
    cd.ellipse([(820,40),(1100,320)], outline=RED, width=12)
    cd.ellipse([(835,55),(1085,305)], outline=BLACK, width=5)
    base = comp(base, cl)
    tl = layer(); ImageDraw.Draw(tl).polygon([(180,500),(460,220),(460,500)], fill=(*RED,190)); base = comp(base, tl)
    return base


def img_franz_marc_20260220():
    """Franz Marc — Transparency Hub / AI wellbeing and openness."""
    base = Image.new("RGB", (W, H), (8, 38, 76))
    for col, pts in [((0,110,150),[(0,0),(420,H)]),(( 15,72,36),[(310,0),(760,H)]),((95,15,115),[(660,0),(W,H)])]:
        sl = layer(); ImageDraw.Draw(sl).rectangle(pts, fill=(*col,115)); base = comp(base, sl)
    for pts, col in [([(80,420),(290,200),(510,360),(730,140),(960,290),(1160,80)],(255,210,80)),([(40,310),(260,510),(470,270),(680,470),(890,180),(1140,400)],(90,220,255))]:
        cl = layer(); ImageDraw.Draw(cl).line(pts, fill=(*col,175), width=6); base = comp(base, cl)
    for cx,cy,r,c in [(280,260,75,(255,210,80)),(680,370,95,(90,220,255)),(980,210,65,(210,95,195)),(180,460,50,(100,255,180))]:
        el = layer(); ImageDraw.Draw(el).ellipse([(cx-r,cy-r),(cx+r,cy+r)], fill=(*c,155), outline=(255,255,255,95), width=3); base = comp(base, el)
    return base


def img_rothko_20260221():
    """Mark Rothko colour field — Responsible Disclosure / depth and weight."""
    base = Image.new("RGB", (W, H), (30, 10, 10))
    bands = [
        (0,   0,   W, 160, (60, 10, 10)),
        (0, 140,   W, 340, (140, 30, 20)),
        (0, 310,   W, 490, (80, 20, 60)),
        (0, 460,   W, H,   (20, 10, 40)),
    ]
    for x0,y0,x1,y1,col in bands:
        for edge in range(20):
            fade = max(0, 255 - edge * 12)
            bl = layer(); ImageDraw.Draw(bl).rectangle([(x0, y0+edge),(x1, y0+edge+1)], fill=(*col, fade)); base = comp(base, bl)
        solid = layer(); ImageDraw.Draw(solid).rectangle([(x0,y0+20),(x1,y1-20)], fill=(*col,220)); base = comp(base, solid)
    lum_layer = layer(); ld = ImageDraw.Draw(lum_layer)
    for i in range(30):
        alpha = int(20 - i * 0.5)
        if alpha > 0:
            ld.rectangle([(80+i,150+i),(W-80-i,340-i)], fill=(200,80,40,alpha))
    base = comp(base, lum_layer)
    return base


def img_seurat_20260222():
    """Georges Seurat pointillism — Code Security / data density."""
    base = Image.new("RGB", (W, H), (10, 20, 45))
    dl = layer(); dd = ImageDraw.Draw(dl)
    for _ in range(5000):
        dx = rng.randint(0, W); dy = rng.randint(0, H)
        cx2, cy2 = W*0.6, H*0.4
        dist = math.hypot(dx-cx2, dy-cy2)
        bright = max(0, 1 - dist/480)
        rb = int(15+bright*240); gb = int(30+bright*200); bb = int(80+bright*175)
        dr2 = rng.randint(1,5)
        dd.ellipse([(dx-dr2,dy-dr2),(dx+dr2,dy+dr2)], fill=(min(255,rb+rng.randint(-20,20)), min(255,gb), min(255,bb), rng.randint(150,230)))
    base = comp(base, dl)
    rl = layer(); rd2 = ImageDraw.Draw(rl)
    for radius in [60,130,210,310,430]:
        rd2.arc([(W//2+100-radius,H//2-radius),(W//2+100+radius,H//2+radius)], 0,360, fill=(255,220,80,50), width=2)
    base = comp(base, rl)
    return base


def img_malevich_20260223():
    """Kazimir Malevich — IP Defence / security and absolutes."""
    base = Image.new("RGB", (W, H), (230, 224, 206))
    draw = ImageDraw.Draw(base)
    shapes2 = [
        ((100,60,500,280),(18,18,18),0),
        ((580,100,1080,380),(205,25,25),10),
        ((60,360,380,580),(25,45,170),-8),
        ((820,380,1140,580),(215,175,15),5),
        ((240,180,520,400),(80,80,80),18),
    ]
    for (x0,y0,x1,y1),col,angle in shapes2:
        sl = layer(); sd2 = ImageDraw.Draw(sl)
        cx2, cy2 = (x0+x1)//2,(y0+y1)//2; hw=(x1-x0)//2; hh=(y1-y0)//2
        rad2 = math.radians(angle)
        pts2 = [(int(cx2+p[0]*math.cos(rad2)-p[1]*math.sin(rad2)),int(cy2+p[0]*math.sin(rad2)+p[1]*math.cos(rad2))) for p in [(-hw,-hh),(hw,-hh),(hw,hh),(-hw,hh)]]
        sd2.polygon(pts2, fill=(*col,235))
        base = comp(base, sl)
    return base


def img_delaunay_20260224():
    """Robert Delaunay spectral rings — RSP v3.0 / signals and governance."""
    base = Image.new("RGB", (W, H), (6, 6, 12))
    spectral2 = [(220,20,60),(255,80,0),(255,200,0),(40,220,40),(0,180,255),(80,0,255),(160,0,200)]
    for i,col in enumerate(spectral2):
        r2 = 70+i*55
        cx3 = W//4
        rl2 = layer(); ImageDraw.Draw(rl2).arc([(cx3-r2,H//2-r2),(cx3+r2,H//2+r2)],0,360,fill=(*col,120),width=20); base=comp(base,rl2)
    for i,col in enumerate(spectral2):
        r3 = 55+i*45
        cx4 = 3*W//4
        rl3 = layer(); ImageDraw.Draw(rl3).arc([(cx4-r3,H//2-r3),(cx4+r3,H//2+r3)],0,360,fill=(*col,90),width=16); base=comp(base,rl3)
    ml = layer(); ImageDraw.Draw(ml).ellipse([(W//2-60,H//2-60),(W//2+60,H//2+60)],fill=(255,255,255,35)); base=comp(base,ml)
    gl = layer(); gd2 = ImageDraw.Draw(gl)
    gd2.line([(0,H//2),(W,H//2)], fill=(255,255,255,30), width=2)
    base=comp(base,gl)
    return base


def img_balla_20260225():
    """Giacomo Balla Futurism — Series G valuation / momentum and speed."""
    base = Image.new("RGB", (W, H), (6, 6, 10))
    vp2_x, vp2_y = 580, 310
    for i in range(28):
        angle2 = math.radians(i * (360/28))
        length2 = rng.randint(280, 650)
        ex2 = int(vp2_x + length2 * math.cos(angle2))
        ey2 = int(vp2_y + length2 * math.sin(angle2))
        cols3 = [(210,55,15),(250,135,0),(195,195,0),(55,195,215),(95,55,195),(215,15,95),(0,195,95)]
        col3 = cols3[i % len(cols3)]
        pl3 = layer(); ImageDraw.Draw(pl3).line([(vp2_x,vp2_y),(ex2,ey2)], fill=(*col3,135), width=rng.randint(2,9)); base=comp(base,pl3)
    for i in range(14):
        angle3 = math.radians(i * (360/14) + 13)
        length3 = rng.randint(180, 480)
        end_x3 = int(vp2_x + length3 * math.cos(angle3))
        end_y3 = int(vp2_y + length3 * math.sin(angle3))
        pw2 = rng.randint(18, 75); ph2 = rng.randint(9, 38)
        cols4 = [(210,55,15),(250,135,0),(55,195,215),(195,195,0)]
        col4 = cols4[i % len(cols4)]
        sx2 = (vp2_x+end_x3)//2; sy2 = (vp2_y+end_y3)//2
        pl4 = layer(); ImageDraw.Draw(pl4).ellipse([(sx2-pw2//2,sy2-ph2//2),(sx2+pw2//2,sy2+ph2//2)],fill=(*col4,175)); base=comp(base,pl4)
    core2 = layer(); ImageDraw.Draw(core2).ellipse([(vp2_x-28,vp2_y-28),(vp2_x+28,vp2_y+28)],fill=(255,255,255,235)); base=comp(base,core2)
    return base


def img_moholy_20260226():
    """László Moholy-Nagy Bauhaus — Open Letter / transparency and openness."""
    base = Image.new("RGB", (W, H), (252, 248, 243))
    circles2 = [(280,300,250,(215,75,25)),(720,300,210,(25,75,195)),(1020,190,165,(215,175,15)),(490,455,145,(35,155,95)),(900,430,120,(160,20,175))]
    for cx5,cy5,r5,col5 in circles2:
        for opacity2 in [38,78,145]:
            cl5 = layer(); ImageDraw.Draw(cl5).ellipse([(cx5-r5,cy5-r5),(cx5+r5,cy5+r5)],fill=(*col5,opacity2),outline=(*col5,215),width=4); base=comp(base,cl5)
    for x0b,y0b,x1b,y1b,col6 in [(45,90,290,345,(25,75,195)),(810,195,1115,495,(215,75,25))]:
        rl4 = layer(); ImageDraw.Draw(rl4).rectangle([(x0b,y0b),(x1b,y1b)],fill=(*col6,55),outline=(*col6,195),width=5); base=comp(base,rl4)
    ll2 = layer(); ld2 = ImageDraw.Draw(ll2)
    ld2.line([(0,300),(W,300)],fill=(0,0,0,175),width=3); ld2.line([(600,0),(600,H)],fill=(0,0,0,175),width=3)
    base=comp(base,ll2)
    return base


def img_kandinsky_20260227():
    """Wassily Kandinsky — Federal Access / structured composition."""
    base = Image.new("RGB", (W, H), (18, 32, 70))
    gl2 = layer(); gd3 = ImageDraw.Draw(gl2)
    for off2 in range(-H, W+H, 48):
        gd3.line([(off2,0),(off2+H,H)],fill=(255,255,255,12),width=1)
        gd3.line([(off2,0),(off2-H,H)],fill=(255,255,255,12),width=1)
    base=comp(base,gl2)
    e2 = layer(); ImageDraw.Draw(e2).ellipse([(780,10),(1160,390)],fill=(255,205,0,215),outline=(0,0,0,255),width=6); base=comp(base,e2)
    t2 = layer(); ImageDraw.Draw(t2).polygon([(60,550),(360,550),(210,170)],fill=(220,30,50,215)); base=comp(base,t2)
    p2 = layer(); ImageDraw.Draw(p2).pieslice([(860,360),(1180,590)],175,340,fill=(30,95,215,185)); base=comp(base,p2)
    s2 = layer(); sd3 = ImageDraw.Draw(s2)
    for px3,py3,c3,r6 in [(100,90,(255,115,15,195),32),(380,50,(135,45,195,185),25),(530,290,(35,195,75,195),20),(690,480,(215,25,45,195),27)]:
        sd3.ellipse([(px3-r6,py3-r6),(px3+r6,py3+r6)],fill=c3,outline=(0,0,0,255),width=2)
    base=comp(base,s2)
    l2 = layer(); ld3 = ImageDraw.Draw(l2)
    ld3.line([(0,380),(430,80)],fill=(0,0,0,255),width=4); ld3.line([(480,580),(930,190)],fill=(255,255,255,195),width=3)
    base=comp(base,l2)
    return base


def img_miro_20260228():
    """Joan Miró biomorphic — Market Share / cycles and consumer momentum."""
    base = Image.new("RGB", (W, H), (20, 18, 60))
    blobs = [(250,200,100,80,(220,50,50)),(650,300,130,90,(255,200,0)),(1000,180,90,70,(50,180,220)),(150,450,80,60,(50,200,80)),(800,450,110,80,(220,100,200)),(500,130,70,55,(255,140,0))]
    for cx7,cy7,rw,rh,col7 in blobs:
        bl2 = layer(); ImageDraw.Draw(bl2).ellipse([(cx7-rw,cy7-rh),(cx7+rw,cy7+rh)],fill=(*col7,230),outline=(0,0,0,255),width=5); base=comp(base,bl2)
    stars = [(350,100),(750,200),(1050,350),(200,320),(900,120),(600,480)]
    for sx3,sy3 in stars:
        stl = layer(); std = ImageDraw.Draw(stl)
        for angle4 in range(0,360,60):
            rad4 = math.radians(angle4)
            std.ellipse([(sx3+int(22*math.cos(rad4))-5,sy3+int(22*math.sin(rad4))-5),(sx3+int(22*math.cos(rad4))+5,sy3+int(22*math.sin(rad4))+5)],fill=(255,255,255,220))
        base=comp(base,stl)
    ll3 = layer(); ld4 = ImageDraw.Draw(ll3)
    ld4.line([(100,350),(400,150),(700,400),(1000,200),(1150,450)],fill=(0,0,0,255),width=4)
    base=comp(base,ll3)
    return base


# ── January 2026 retrospective motif functions ───────────────────────────────

def img_rothko_20260101():
    """Mark Rothko Colour Field — year in review, long contemplation."""
    base = Image.new("RGB", (W, H), (18, 10, 8))
    bands = [(30, 14, 6), (110, 35, 20), (180, 70, 30), (220, 120, 50), (160, 55, 25)]
    band_h = H // len(bands)
    for i, col in enumerate(bands):
        bl = layer(); ImageDraw.Draw(bl).rectangle([(0, i*band_h), (W, (i+1)*band_h+20)], fill=(*col, 200))
        base = comp(base, bl)
    glow = layer()
    for r in [200, 150, 100]:
        gl = layer(); ImageDraw.Draw(gl).ellipse([(W//2-r*3, H//2-r), (W//2+r*3, H//2+r)], fill=(220, 120, 50, 30)); base = comp(base, gl)
    edge = layer(); ed = ImageDraw.Draw(edge)
    for y in range(0, H, 4):
        alpha = int(30 * abs(math.sin(y / 40)))
        ed.line([(0, y), (W, y)], fill=(255, 200, 120, alpha), width=1)
    base = comp(base, edge)
    return base


def img_mondrian_20260102():
    """Piet Mondrian grid — SDK structured outputs."""
    base = Image.new("RGB", (W, H), (242, 238, 220))
    draw = ImageDraw.Draw(base)
    YELLOW, RED, BLUE, BLACK = (255, 210, 0), (215, 35, 35), (25, 75, 195), (15, 15, 15)
    gx = [0, 100, 220, 350, 480, 610, 730, 860, 980, 1100, W]
    gy = [0, 90, 180, 270, 360, 450, 540, H]
    bw = 14
    for x in gx[1:-1]: draw.rectangle([(x-bw//2,0),(x+bw//2,H)], fill=YELLOW)
    for y in gy[1:-1]: draw.rectangle([(0,y-bw//2),(W,y+bw//2)], fill=YELLOW)
    cells = [(0,0,RED),(2,2,BLUE),(4,1,RED),(6,3,BLUE),(1,4,RED),(5,0,BLUE),(3,5,RED),(7,2,BLUE),(1,1,YELLOW),(5,4,YELLOW)]
    for ci, cj, col in cells:
        x0 = gx[ci]+bw//2+2; y0 = gy[cj]+bw//2+2
        x1 = gx[ci+1]-bw//2-2; y1 = gy[cj+1]-bw//2-2
        if x1>x0 and y1>y0: draw.rectangle([(x0,y0),(x1,y1)], fill=col)
    for x in gx[1:-1]:
        for y in gy[1:-1]: draw.rectangle([(x-bw//2,y-bw//2),(x+bw//2,y+bw//2)], fill=BLACK)
    return base


def img_klimt_20260103():
    """Gustav Klimt mosaic — Haiku 4.5 launch, craftsmanship."""
    base = Image.new("RGB", (W, H), (12, 8, 6))
    spiral = layer(); sd = ImageDraw.Draw(spiral)
    for i in range(60):
        a = math.radians(i * 22)
        r2 = 20 + i * 8
        cx2 = int(600 + r2 * math.cos(a)); cy2 = int(315 + r2 * math.sin(a))
        sd.arc([(cx2-r2//2,cy2-r2//2),(cx2+r2//2,cy2+r2//2)], a*10, a*10+180, fill=(212,175,55,rng.randint(80,200)), width=rng.randint(1,4))
    base = comp(base, spiral)
    mosaic = layer(); md = ImageDraw.Draw(mosaic)
    for _ in range(300):
        mx = rng.randint(0,W-16); my = rng.randint(0,H-16); sz = rng.randint(4,16)
        mc = [(212,175,55),(0,120,120),(150,55,25),(190,170,70),(75,35,110)][rng.randint(0,4)]
        md.rectangle([(mx,my),(mx+sz,my+sz)], fill=(*mc, rng.randint(110,210)))
    base = comp(base, mosaic)
    face = layer(); fd = ImageDraw.Draw(face)
    fd.ellipse([(420,60),(780,450)], fill=(212,175,55,50), outline=(212,175,55,170), width=5)
    base = comp(base, face)
    glow2 = layer(); gd2 = ImageDraw.Draw(glow2)
    for _ in range(80):
        cx3=rng.randint(0,W); cy3=rng.randint(0,H); r3=rng.randint(6,50)
        gd2.arc([(cx3-r3,cy3-r3),(cx3+r3,cy3+r3)], rng.randint(0,360), rng.randint(10,340), fill=(212,175,55,rng.randint(60,180)), width=rng.randint(1,4))
    base = comp(base, glow2)
    return base


def img_miro_20260104():
    """Joan Miró biomorphic — team collaboration / Projects."""
    base = Image.new("RGB", (W, H), (18, 16, 55))
    blobs = [(220,180,90,70,(215,45,45)),(560,280,120,85,(255,195,0)),(950,170,85,65,(45,175,215)),(130,410,75,55,(45,195,75)),(750,420,105,75,(215,95,195)),(460,120,65,50,(255,135,0)),(1080,340,70,55,(255,90,90))]
    for cx,cy,rw,rh,col in blobs:
        bl = layer(); ImageDraw.Draw(bl).ellipse([(cx-rw,cy-rh),(cx+rw,cy+rh)], fill=(*col,225), outline=(0,0,0,255), width=4)
        base = comp(base, bl)
    for sx,sy in [(300,90),(720,190),(1000,340),(185,310),(870,115),(580,470),(420,350)]:
        stl = layer(); std = ImageDraw.Draw(stl)
        for ang in range(0,360,60):
            rad = math.radians(ang); std.ellipse([(sx+int(20*math.cos(rad))-4,sy+int(20*math.sin(rad))-4),(sx+int(20*math.cos(rad))+4,sy+int(20*math.sin(rad))+4)], fill=(255,255,255,215))
        base = comp(base, stl)
    ll = layer(); ld = ImageDraw.Draw(ll)
    ld.line([(80,340),(380,140),(680,390),(980,190),(1130,440)], fill=(0,0,0,255), width=4)
    base = comp(base, ll)
    return base


def img_delaunay_20260105():
    """Robert Delaunay rings — voice / webhooks / signals."""
    base = Image.new("RGB", (W, H), (12, 10, 28))
    centres = [(350, 300), (750, 280), (1050, 320), (180, 200)]
    spectrum = [(220,30,50),(255,120,0),(255,215,0),(40,200,80),(0,160,255),(120,40,220)]
    for cx, cy in centres:
        for i, col in enumerate(spectrum):
            r4 = 60 + i * 55
            rl = layer(); ImageDraw.Draw(rl).ellipse([(cx-r4,cy-r4),(cx+r4,cy+r4)], fill=(*col, 40), outline=(*col, 160), width=3)
            base = comp(base, rl)
    cross = layer(); cd = ImageDraw.Draw(cross)
    for cx,cy in centres:
        cd.line([(cx-90,cy),(cx+90,cy)], fill=(255,255,255,60), width=1)
        cd.line([(cx,cy-90),(cx,cy+90)], fill=(255,255,255,60), width=1)
    base = comp(base, cross)
    return base


def img_malevich_20260106():
    """Kazimir Malevich geometric — responsible use / security."""
    base = Image.new("RGB", (W, H), (235, 228, 210))
    shapes = [
        ([(150,100),(450,100),(480,350),(120,350)], (20,20,20)),
        ([(700,80),(950,80),(980,280),(670,280)], (200,30,30)),
        ([(550,350),(800,350),(820,530),(530,530)], (20,60,180)),
        ([(900,380),(1150,380),(1170,550),(880,550)], (220,190,0)),
        ([(100,420),(300,420),(320,580),(80,580)], (20,20,20)),
    ]
    for pts, col in shapes:
        sl = layer(); ImageDraw.Draw(sl).polygon(pts, fill=(*col,220), outline=(0,0,0,255)); base = comp(base, sl)
    return base


def img_seurat_20260107():
    """Georges Seurat pointillism — token analytics / developer data."""
    base = Image.new("RGB", (W, H), (16, 22, 52))
    dot_layer = layer(); dd = ImageDraw.Draw(dot_layer)
    for _ in range(5000):
        dx = rng.randint(0,W); dy = rng.randint(0,H)
        cx5,cy5 = W*0.5, H*0.5
        dist = math.hypot(dx-cx5, dy-cy5)
        bright = max(0, 1-dist/480)
        r5 = int(15+bright*240); g5 = int(30+bright*190); b5 = int(90+bright*165)
        hs = rng.randint(-25,25); dr5 = rng.randint(2,5)
        dd.ellipse([(dx-dr5,dy-dr5),(dx+dr5,dy+dr5)], fill=(min(255,r5+hs),min(255,g5),min(255,b5),rng.randint(150,235)))
    base = comp(base, dot_layer)
    rings = layer(); rd5 = ImageDraw.Draw(rings)
    for rad5 in [70,150,230,320,420]:
        rd5.arc([(W//2-rad5,H//2-rad5),(W//2+rad5,H//2+rad5)], 0, 360, fill=(255,210,90,50), width=2)
    base = comp(base, rings)
    return base


def img_calder_20260108():
    """Alexander Calder mobile — Azure / balanced infrastructure."""
    base = Image.new("RGB", (W, H), (246,243,238))
    arms = layer(); ad = ImageDraw.Draw(arms)
    ad.line([(180,70),(1020,70)], fill=(18,18,18,255), width=4)
    ad.line([(600,70),(600,210)], fill=(18,18,18,255), width=3)
    ad.line([(180,70),(180,190)], fill=(18,18,18,255), width=3)
    ad.line([(1020,70),(1020,190)], fill=(18,18,18,255), width=3)
    ad.line([(290,290),(810,290)], fill=(18,18,18,255), width=3)
    ad.line([(290,290),(290,430)], fill=(18,18,18,255), width=2)
    ad.line([(810,290),(810,430)], fill=(18,18,18,255), width=2)
    ad.line([(180,190),(480,190)], fill=(18,18,18,255), width=2)
    ad.line([(330,190),(330,360)], fill=(18,18,18,255), width=2)
    base = comp(base, arms)
    ellipses = [
        ((120,150,260,260),(215,40,40)),((560,50,720,210),(18,75,195)),((960,150,1080,280),(215,195,0)),
        ((240,390,380,520),(215,95,18)),((740,385,880,520),(38,155,75)),((290,310,410,420),(155,18,175)),
        ((155,190,275,300),(0,155,195)),
    ]
    for bounds,col in ellipses:
        el = layer(); ImageDraw.Draw(el).ellipse(bounds, fill=(*col,225)); base = comp(base, el)
    return base


def img_lissitzky_20260109():
    """El Lissitzky constructivist — Claude Code CLI / developer tooling."""
    base = Image.new("RGB", (W, H), (238, 232, 215))
    bars = [
        ((60,40,280,130), (185,20,20)),
        ((340,80,700,180), (20,20,20)),
        ((80,200,500,280), (185,20,20)),
        ((560,160,900,240), (20,20,20)),
        ((200,320,600,400), (185,20,20)),
        ((650,300,1100,380), (20,20,20)),
        ((100,440,420,510), (185,20,20)),
        ((480,420,850,500), (20,20,20)),
    ]
    for (x0,y0,x1,y1), col in bars:
        sl = layer(); ImageDraw.Draw(sl).rectangle([(x0,y0),(x1,y1)], fill=(*col,210)); base = comp(base, sl)
    circles = [(320,220,40,(185,20,20)),(800,120,55,(20,20,20)),(550,460,35,(185,20,20))]
    for cx,cy,r,col in circles:
        cl = layer(); ImageDraw.Draw(cl).ellipse([(cx-r,cy-r),(cx+r,cy+r)], fill=(*col,180), outline=(0,0,0,255), width=3); base = comp(base, cl)
    return base


def img_franz_marc_20260110():
    """Franz Marc jewel tones — model welfare / interpretability."""
    base = Image.new("RGB", (W, H), (8, 35, 75))
    panels = [((0,0,380,H),(0,115,155,115)),((350,0,730,H),(18,75,35,115)),((700,0,W,H),(95,18,115,115))]
    for r,c in [(b,col) for b,col in panels]:
        pl = layer(); ImageDraw.Draw(pl).rectangle(r, fill=c); base = comp(base, pl)
    for pts,col in [([(90,380),(280,190),(480,340),(680,140),(880,290),(1100,90)],(250,195,75)),
                    ([(40,280),(240,490),(440,265),(640,465),(840,185),(1100,380)],(90,215,255))]:
        ll = layer(); ImageDraw.Draw(ll).line(pts, fill=(*col,175), width=6); base = comp(base, ll)
    for cx,cy,r,col in [(290,240,75,(250,195,75)),(680,360,95,(90,215,255)),(980,185,65,(215,95,195))]:
        el = layer(); ImageDraw.Draw(el).ellipse([(cx-r,cy-r),(cx+r,cy+r)], fill=(*col,155), outline=(255,255,255,95), width=3); base = comp(base, el)
    return base


def img_balla_20260111():
    """Giacomo Balla Futurism — Cowork macOS launch / speed."""
    base = Image.new("RGB", (W, H), (7, 7, 11))
    vx, vy = 580, 310
    cols6 = [(215,55,18),(255,135,0),(195,195,0),(55,195,215),(95,55,195),(215,18,95)]
    for i in range(24):
        ang = math.radians(i*15); L = rng.randint(280,680)
        ex = int(vx+L*math.cos(ang)); ey = int(vy+L*math.sin(ang))
        pl = layer(); ImageDraw.Draw(pl).line([(vx,vy),(ex,ey)], fill=(*cols6[i%6],135), width=rng.randint(2,8)); base = comp(base, pl)
    for i in range(12):
        ang = math.radians(i*30+8); L2 = rng.randint(180,480)
        ex2 = int(vx+L2*math.cos(ang)); ey2 = int(vy+L2*math.sin(ang))
        pw = rng.randint(18,75); ph = rng.randint(9,38)
        sx5 = (vx+ex2)//2; sy5 = (vy+ey2)//2
        pl2 = layer(); ImageDraw.Draw(pl2).ellipse([(sx5-pw,sy5-ph),(sx5+pw,sy5+ph)], fill=(*cols6[i%4],95)); base = comp(base, pl2)
    core = layer(); ImageDraw.Draw(core).ellipse([(vx-18,vy-18),(vx+18,vy+18)], fill=(255,255,255,235)); base = comp(base, core)
    return base


def img_moholy_20260112():
    """László Moholy-Nagy Bauhaus — open source evals / transparency."""
    base = Image.new("RGB", (W, H), (250, 247, 242))
    circles_data = [(350,300,200,(255,80,20)),(700,280,180,(20,100,220)),(550,320,160,(220,200,0)),(900,250,140,(20,180,100)),(200,200,120,(180,20,180))]
    for cx,cy,r,col in circles_data:
        cl = layer(); ImageDraw.Draw(cl).ellipse([(cx-r,cy-r),(cx+r,cy+r)], fill=(*col,55), outline=(*col,180), width=4); base = comp(base, cl)
    rects = [(100,50,320,180,(20,100,220)),(750,100,970,250,(255,80,20)),(400,400,650,570,(20,180,100)),(900,380,1150,540,(220,200,0))]
    for x0,y0,x1,y1,col in rects:
        rl = layer(); ImageDraw.Draw(rl).rectangle([(x0,y0),(x1,y1)], fill=(*col,40), outline=(*col,160), width=3); base = comp(base, rl)
    ll = layer(); ld = ImageDraw.Draw(ll)
    ld.line([(0,H//2),(W,H//2)], fill=(20,20,20,100), width=2)
    ld.line([(W//2,0),(W//2,H)], fill=(20,20,20,100), width=2)
    base = comp(base, ll)
    return base


def img_kandinsky_20260113():
    """Wassily Kandinsky — extended thinking GA / prompting guide."""
    base = Image.new("RGB", (W, H), (16, 32, 68))
    grid = layer(); gd = ImageDraw.Draw(grid)
    for off in range(-H,W+H,58):
        gd.line([(off,0),(off+H,H)], fill=(255,255,255,22), width=1)
        gd.line([(off,0),(off-H,H)], fill=(255,255,255,22), width=1)
    base = comp(base, grid)
    s1 = layer(); ImageDraw.Draw(s1).ellipse([(610,10),(1080,380)], fill=(255,210,0,225)); base = comp(base, s1)
    s2 = layer(); ImageDraw.Draw(s2).polygon([(190,510),(460,510),(325,170)], fill=(215,28,48,215)); base = comp(base, s2)
    s3 = layer(); ImageDraw.Draw(s3).pieslice([(820,270),(1175,570)], 195, 355, fill=(28,88,215,195)); base = comp(base, s3)
    s4 = layer(); ImageDraw.Draw(s4).ellipse([(95,75),(255,235)], fill=(255,115,18,215)); base = comp(base, s4)
    s5 = layer(); ImageDraw.Draw(s5).polygon([(530,340),(625,245),(720,340),(625,435)], fill=(38,175,88,195)); base = comp(base, s5)
    ll = layer(); ld = ImageDraw.Draw(ll)
    ld.line([(0,395),(395,95)], fill=(0,0,0,255), width=4)
    ld.line([(495,595),(895,195)], fill=(255,255,255,195), width=3)
    base = comp(base, ll)
    return base


def img_leger_20260114():
    """Fernand Léger mechanical — Bedrock cross-region / infrastructure."""
    base = Image.new("RGB", (W, H), (20, 20, 25))
    outlines = [
        ((80,60,280,220), (220,50,50)),
        ((320,100,600,280), (255,160,0)),
        ((650,60,850,200), (50,180,220)),
        ((900,120,1150,300), (220,220,50)),
        ((100,320,380,520), (255,160,0)),
        ((420,360,700,560), (50,220,100)),
        ((750,340,1000,530), (220,50,50)),
    ]
    for (x0,y0,x1,y1), col in outlines:
        sl = layer(); ImageDraw.Draw(sl).rectangle([(x0,y0),(x1,y1)], fill=(*col,35), outline=(*col,220), width=5); base = comp(base, sl)
    circles2 = [(180,320,50,(255,160,0)),(550,190,60,(220,50,50)),(870,220,45,(50,220,100)),(1050,440,55,(50,180,220))]
    for cx,cy,r,col in circles2:
        cl = layer(); ImageDraw.Draw(cl).ellipse([(cx-r,cy-r),(cx+r,cy+r)], fill=(*col,55), outline=(*col,220), width=5); base = comp(base, cl)
    return base


def img_rothko_20260115():
    """Mark Rothko Colour Field — long context faithfulness / depth."""
    base = Image.new("RGB", (W, H), (10, 6, 14))
    bands2 = [(40,18,55), (90,40,120), (140,70,170), (80,30,110), (30,10,45)]
    bh2 = H//len(bands2)
    for i,col in enumerate(bands2):
        bl2 = layer(); ImageDraw.Draw(bl2).rectangle([(0,i*bh2),(W,(i+1)*bh2+18)], fill=(*col,205)); base = comp(base, bl2)
    for r6 in [180,130,80]:
        gl2 = layer(); ImageDraw.Draw(gl2).ellipse([(W//2-r6*3,H//2-r6),(W//2+r6*3,H//2+r6)], fill=(170,100,220,28)); base = comp(base, gl2)
    edge2 = layer(); ed2 = ImageDraw.Draw(edge2)
    for y2 in range(0,H,4):
        a2 = int(25*abs(math.sin(y2/38))); ed2.line([(0,y2),(W,y2)], fill=(200,150,255,a2), width=1)
    base = comp(base, edge2)
    return base


def img_klimt_20260116():
    """Gustav Klimt gold mosaic — Sonnet 4.5 update / refinement."""
    base = Image.new("RGB", (W, H), (10, 6, 4))
    spiral2 = layer(); sd2 = ImageDraw.Draw(spiral2)
    for i in range(55):
        a7 = math.radians(i*24); r7 = 18+i*9
        cx7 = int(550+r7*math.cos(a7)); cy7 = int(280+r7*math.sin(a7))
        sd2.arc([(cx7-r7//2,cy7-r7//2),(cx7+r7//2,cy7+r7//2)], a7*8, a7*8+200, fill=(200,165,45,rng.randint(75,195)), width=rng.randint(1,4))
    base = comp(base, spiral2)
    mos2 = layer(); md2 = ImageDraw.Draw(mos2)
    for _ in range(280):
        mx2=rng.randint(0,W-14); my2=rng.randint(0,H-14); sz2=rng.randint(4,15)
        mc2 = [(200,165,45),(0,110,110),(145,50,22),(185,165,65),(70,32,105)][rng.randint(0,4)]
        md2.rectangle([(mx2,my2),(mx2+sz2,my2+sz2)], fill=(*mc2,rng.randint(105,205)))
    base = comp(base, mos2)
    face2 = layer(); fd2 = ImageDraw.Draw(face2)
    fd2.ellipse([(900,60),(1160,400)], fill=(200,165,45,45), outline=(200,165,45,165), width=5)
    base = comp(base, face2)
    return base


def img_mondrian_20260117():
    """Piet Mondrian grid — structured outputs / JSON schema."""
    base = Image.new("RGB", (W, H), (240, 235, 218))
    draw17 = ImageDraw.Draw(base)
    Y2,R2,B2,BK2 = (255,205,0),(210,30,30),(20,70,190),(12,12,12)
    gx2 = [0,90,210,340,470,610,740,870,1000,1110,W]
    gy2 = [0,85,175,265,355,445,535,H]
    bw2 = 15
    for x in gx2[1:-1]: draw17.rectangle([(x-bw2//2,0),(x+bw2//2,H)], fill=Y2)
    for y in gy2[1:-1]: draw17.rectangle([(0,y-bw2//2),(W,y+bw2//2)], fill=Y2)
    cells2 = [(1,0,R2),(3,2,B2),(5,1,R2),(7,3,B2),(0,4,R2),(4,5,B2),(8,2,R2),(2,4,B2),(6,0,Y2)]
    for ci2,cj2,col17 in cells2:
        x02=gx2[ci2]+bw2//2+2; y02=gy2[cj2]+bw2//2+2; x12=gx2[ci2+1]-bw2//2-2; y12=gy2[cj2+1]-bw2//2-2
        if x12>x02 and y12>y02: draw17.rectangle([(x02,y02),(x12,y12)], fill=col17)
    for x in gx2[1:-1]:
        for y in gy2[1:-1]: draw17.rectangle([(x-bw2//2,y-bw2//2),(x+bw2//2,y+bw2//2)], fill=BK2)
    return base


def img_miro_20260118():
    """Joan Miró — chained automations / computer use multi-screen."""
    base = Image.new("RGB", (W, H), (16, 14, 52))
    blobs18 = [(200,190,85,68,(210,42,42)),(540,270,118,82,(255,190,0)),(920,165,82,62,(42,170,210)),(120,405,72,52,(42,190,72)),(720,415,102,72,(210,92,192)),(440,115,62,48,(255,130,0)),(1060,330,68,52,(255,85,85)),(330,450,58,44,(0,205,205))]
    for cx,cy,rw,rh,col in blobs18:
        bl = layer(); ImageDraw.Draw(bl).ellipse([(cx-rw,cy-rh),(cx+rw,cy+rh)], fill=(*col,222), outline=(0,0,0,255), width=4); base = comp(base, bl)
    for sx,sy in [(280,85),(700,185),(980,330),(175,305),(850,108),(560,465),(410,345),(900,430)]:
        stl = layer(); std = ImageDraw.Draw(stl)
        for ang in range(0,360,60):
            rad=math.radians(ang); std.ellipse([(sx+int(18*math.cos(rad))-4,sy+int(18*math.sin(rad))-4),(sx+int(18*math.cos(rad))+4,sy+int(18*math.sin(rad))+4)], fill=(255,255,255,212))
        base = comp(base, stl)
    ll18 = layer(); ld18 = ImageDraw.Draw(ll18)
    ld18.line([(75,325),(375,135),(675,380),(975,180),(1125,435)], fill=(0,0,0,255), width=4)
    base = comp(base, ll18)
    return base


def img_seurat_20260119():
    """Georges Seurat — 1M developers / data density."""
    base = Image.new("RGB", (W, H), (12, 18, 48))
    dl19 = layer(); dd19 = ImageDraw.Draw(dl19)
    for _ in range(5500):
        dx=rng.randint(0,W); dy=rng.randint(0,H)
        cx19,cy19 = W*0.45, H*0.5; dist19=math.hypot(dx-cx19,dy-cy19)
        bright19=max(0,1-dist19/460)
        r19=int(18+bright19*237); g19=int(35+bright19*195); b19=int(85+bright19*170)
        hs19=rng.randint(-28,28); dr19=rng.randint(2,5)
        dd19.ellipse([(dx-dr19,dy-dr19),(dx+dr19,dy+dr19)], fill=(min(255,r19+hs19),min(255,g19),min(255,b19),rng.randint(145,232)))
    base = comp(base, dl19)
    rl19 = layer(); rd19 = ImageDraw.Draw(rl19)
    for rad19 in [65,140,220,310,410]:
        rd19.arc([(W//2-rad19-80,H//2-rad19),(W//2+rad19-80,H//2+rad19)], 0, 360, fill=(255,205,85,48), width=2)
    base = comp(base, rl19)
    return base


def img_malevich_20260120():
    """Kazimir Malevich — prompt injection eval / safety."""
    base = Image.new("RGB", (W, H), (232, 225, 208))
    shapes20 = [
        ([(130,90),(430,90),(460,340),(100,340)], (18,18,18)),
        ([(680,70),(930,70),(960,270),(650,270)], (195,28,28)),
        ([(540,340),(790,340),(810,520),(520,520)], (18,58,178)),
        ([(890,370),(1140,370),(1160,540),(870,540)], (215,185,0)),
        ([(90,410),(290,410),(310,570),(70,570)], (195,28,28)),
    ]
    for pts,col in shapes20:
        sl = layer(); ImageDraw.Draw(sl).polygon(pts, fill=(*col,215), outline=(0,0,0,255)); base = comp(base, sl)
    return base


def img_delaunay_20260121():
    """Robert Delaunay rings — MCP 500 servers / signals."""
    base = Image.new("RGB", (W, H), (10, 8, 26))
    centres21 = [(320,295),(720,275),(1030,315),(165,195),(880,420)]
    spec21 = [(215,28,48),(255,115,0),(255,210,0),(38,195,78),(0,155,250),(115,38,215)]
    for cx,cy in centres21:
        for i,col in enumerate(spec21):
            r21=55+i*50; rl=layer(); ImageDraw.Draw(rl).ellipse([(cx-r21,cy-r21),(cx+r21,cy+r21)], fill=(*col,38), outline=(*col,155), width=3); base=comp(base,rl)
    return base


def img_balla_20260122():
    """Giacomo Balla Futurism — streaming TTFT / speed."""
    base = Image.new("RGB", (W, H), (6, 6, 10))
    vx2,vy2 = 620,305
    cols22 = [(210,52,16),(250,130,0),(190,190,0),(52,190,210),(92,52,190),(210,16,92)]
    for i in range(26):
        ang2=math.radians(i*13.8); L22=rng.randint(260,720)
        ex22=int(vx2+L22*math.cos(ang2)); ey22=int(vy2+L22*math.sin(ang2))
        pl22=layer(); ImageDraw.Draw(pl22).line([(vx2,vy2),(ex22,ey22)], fill=(*cols22[i%6],128), width=rng.randint(2,9)); base=comp(base,pl22)
    for i in range(14):
        ang3=math.radians(i*25.7+5); L23=rng.randint(160,460)
        ex23=int(vx2+L23*math.cos(ang3)); ey23=int(vy2+L23*math.sin(ang3))
        pw2=rng.randint(16,72); ph2=rng.randint(8,36)
        sx6=(vx2+ex23)//2; sy6=(vy2+ey23)//2
        pl23=layer(); ImageDraw.Draw(pl23).ellipse([(sx6-pw2,sy6-ph2),(sx6+pw2,sy6+ph2)], fill=(*cols22[i%4],88)); base=comp(base,pl23)
    core2=layer(); ImageDraw.Draw(core2).ellipse([(vx2-16,vy2-16),(vx2+16,vy2+16)], fill=(255,255,255,228)); base=comp(base,core2)
    return base


def img_klee_20260123():
    """Paul Klee colour grid — agent teams preview / multi-agent cells."""
    base = Image.new("RGB", (W, H), (30, 25, 18))
    WARM = [(220,120,40),(215,90,30),(200,150,50),(185,75,25),(230,170,60)]
    COOL = [(40,120,185),(30,90,160),(55,155,195),(25,75,145),(60,175,215)]
    gw, gh = W//10, H//7
    for ci in range(10):
        for cj in range(7):
            palette = WARM if (ci+cj)%2==0 else COOL
            col23 = palette[(ci*3+cj*2)%5]
            x0=ci*gw; y0=cj*gh; x1=x0+gw; y1=y0+gh
            cl23=layer(); ImageDraw.Draw(cl23).rectangle([(x0,y0),(x1,y1)], fill=(*col23, 185)); base=comp(base,cl23)
    nodes=layer(); nd=ImageDraw.Draw(nodes)
    for ci in range(1,10):
        for cj in range(1,7):
            r8=8; nd.ellipse([(ci*gw-r8,cj*gh-r8),(ci*gw+r8,cj*gh+r8)], fill=(255,255,255,200), outline=(40,40,40,255), width=2)
    base=comp(base,nodes)
    dark=layer(); dd2=ImageDraw.Draw(dark)
    for ci in range(11): dd2.line([(ci*gw,0),(ci*gw,H)], fill=(20,15,10,180), width=2)
    for cj in range(8): dd2.line([(0,cj*gh),(W,cj*gh)], fill=(20,15,10,180), width=2)
    base=comp(base,dark)
    return base


def img_leger_20260124():
    """Fernand Léger — Vertex AI expansion / cloud infrastructure."""
    base = Image.new("RGB", (W, H), (18, 18, 22))
    outlines24 = [
        ((70,55,270,215), (215,45,45)),
        ((310,95,590,275), (250,155,0)),
        ((640,55,840,195), (45,175,215)),
        ((890,115,1140,295), (215,215,45)),
        ((90,315,370,515), (250,155,0)),
        ((410,355,690,555), (45,215,95)),
        ((740,335,990,525), (215,45,45)),
        ((1010,310,1170,490), (45,175,215)),
    ]
    for (x0,y0,x1,y1),col in outlines24:
        sl=layer(); ImageDraw.Draw(sl).rectangle([(x0,y0),(x1,y1)], fill=(*col,32), outline=(*col,215), width=5); base=comp(base,sl)
    for cx,cy,r,col in [(165,315,48,(250,155,0)),(540,185,58,(215,45,45)),(860,215,43,(45,215,95)),(1040,435,52,(45,175,215))]:
        cl=layer(); ImageDraw.Draw(cl).ellipse([(cx-r,cy-r),(cx+r,cy+r)], fill=(*col,52), outline=(*col,215), width=5); base=comp(base,cl)
    return base


def img_moholy_20260125():
    """László Moholy-Nagy — Trust Center / open transparency."""
    base = Image.new("RGB", (W, H), (248,244,240))
    for cx,cy,r,col in [(340,295,195,(255,75,18)),(690,275,175,(18,95,215)),(540,315,158,(215,195,0)),(890,245,138,(18,175,95)),(195,195,118,(175,18,175))]:
        cl=layer(); ImageDraw.Draw(cl).ellipse([(cx-r,cy-r),(cx+r,cy+r)], fill=(*col,52), outline=(*col,178), width=4); base=comp(base,cl)
    for x0,y0,x1,y1,col in [(95,45,315,175,(18,95,215)),(740,95,960,245,(255,75,18)),(390,395,640,565,(18,175,95)),(890,375,1140,535,(215,195,0))]:
        rl=layer(); ImageDraw.Draw(rl).rectangle([(x0,y0),(x1,y1)], fill=(*col,38), outline=(*col,155), width=3); base=comp(base,rl)
    ll25=layer(); ld25=ImageDraw.Draw(ll25)
    ld25.line([(0,H//2),(W,H//2)], fill=(18,18,18,95), width=2)
    ld25.line([(W//2,0),(W//2,H)], fill=(18,18,18,95), width=2)
    base=comp(base,ll25)
    return base


def img_lissitzky_20260126():
    """El Lissitzky — CLAUDE.md v2 / permission management."""
    base = Image.new("RGB", (W, H), (235,228,212))
    bars26 = [
        ((55,38,275,128), (180,18,18)),
        ((335,78,695,178), (18,18,18)),
        ((75,198,495,278), (180,18,18)),
        ((555,158,895,238), (18,18,18)),
        ((195,318,595,398), (180,18,18)),
        ((645,298,1095,378), (18,18,18)),
        ((95,438,415,508), (18,18,18)),
        ((475,418,845,498), (180,18,18)),
    ]
    for (x0,y0,x1,y1),col in bars26:
        sl=layer(); ImageDraw.Draw(sl).rectangle([(x0,y0),(x1,y1)], fill=(*col,205)); base=comp(base,sl)
    for cx,cy,r,col in [(315,218,38,(180,18,18)),(790,118,52,(18,18,18)),(545,458,32,(180,18,18))]:
        cl=layer(); ImageDraw.Draw(cl).ellipse([(cx-r,cy-r),(cx+r,cy+r)], fill=(*col,175), outline=(0,0,0,255), width=3); base=comp(base,cl)
    return base


def img_klimt_20260127():
    """Gustav Klimt — character consistency / ethics update."""
    base = Image.new("RGB", (W, H), (8, 4, 2))
    spiral27=layer(); sd27=ImageDraw.Draw(spiral27)
    for i in range(65):
        a27=math.radians(i*20); r27=22+i*7
        cx27=int(500+r27*math.cos(a27)); cy27=int(320+r27*math.sin(a27))
        sd27.arc([(cx27-r27//2,cy27-r27//2),(cx27+r27//2,cy27+r27//2)], a27*9, a27*9+185, fill=(205,168,48,rng.randint(72,188)), width=rng.randint(1,4))
    base=comp(base,spiral27)
    mos27=layer(); md27=ImageDraw.Draw(mos27)
    for _ in range(320):
        mx27=rng.randint(0,W-15); my27=rng.randint(0,H-15); sz27=rng.randint(3,14)
        mc27=[(205,168,48),(0,105,105),(142,48,20),(182,162,62),(68,30,102)][rng.randint(0,4)]
        md27.rectangle([(mx27,my27),(mx27+sz27,my27+sz27)], fill=(*mc27,rng.randint(100,202)))
    base=comp(base,mos27)
    face27=layer(); fd27=ImageDraw.Draw(face27)
    fd27.ellipse([(100,50),(420,420)], fill=(205,168,48,42), outline=(205,168,48,162), width=5)
    base=comp(base,face27)
    return base


def img_kandinsky_20260128():
    """Wassily Kandinsky — budget_tokens / reasoning guide."""
    base = Image.new("RGB", (W, H), (14, 30, 64))
    grid28=layer(); gd28=ImageDraw.Draw(grid28)
    for off in range(-H,W+H,55):
        gd28.line([(off,0),(off+H,H)], fill=(255,255,255,20), width=1)
        gd28.line([(off,0),(off-H,H)], fill=(255,255,255,20), width=1)
    base=comp(base,grid28)
    s1=layer(); ImageDraw.Draw(s1).ellipse([(580,15),(1060,385)], fill=(255,205,0,222)); base=comp(base,s1)
    s2=layer(); ImageDraw.Draw(s2).polygon([(180,505),(455,505),(318,165)], fill=(212,26,46,212)); base=comp(base,s2)
    s3=layer(); ImageDraw.Draw(s3).pieslice([(815,265),(1170,565)], 192, 352, fill=(26,85,212,192)); base=comp(base,s3)
    s4=layer(); ImageDraw.Draw(s4).ellipse([(88,72),(248,232)], fill=(255,112,16,212)); base=comp(base,s4)
    s5=layer(); ImageDraw.Draw(s5).arc([(48,48),(548,548)], 255, 68, fill=(0,0,0,255), width=8); base=comp(base,s5)
    ll28=layer(); ld28=ImageDraw.Draw(ll28)
    ld28.line([(0,392),(392,92)], fill=(0,0,0,255), width=4)
    ld28.line([(492,592),(892,192)], fill=(255,255,255,192), width=3)
    base=comp(base,ll28)
    return base


def img_calder_20260129():
    """Alexander Calder mobile — JetBrains IDE beta / adaptive tools."""
    base = Image.new("RGB", (W, H), (244,241,236))
    arms29=layer(); ad29=ImageDraw.Draw(arms29)
    ad29.line([(160,65),(1040,65)], fill=(16,16,16,255), width=4)
    ad29.line([(600,65),(600,205)], fill=(16,16,16,255), width=3)
    ad29.line([(160,65),(160,185)], fill=(16,16,16,255), width=3)
    ad29.line([(1040,65),(1040,185)], fill=(16,16,16,255), width=3)
    ad29.line([(270,285),(820,285)], fill=(16,16,16,255), width=3)
    ad29.line([(270,285),(270,425)], fill=(16,16,16,255), width=2)
    ad29.line([(820,285),(820,425)], fill=(16,16,16,255), width=2)
    ad29.line([(160,185),(460,185)], fill=(16,16,16,255), width=2)
    ad29.line([(310,185),(310,355)], fill=(16,16,16,255), width=2)
    base=comp(base,arms29)
    ellipses29 = [
        ((100,145,240,255),(212,38,38)),((560,45,720,205),(16,72,192)),((980,145,1100,275),(212,192,0)),
        ((230,385,370,515),(212,92,16)),((750,380,890,515),(36,152,72)),((270,305,390,415),(152,16,172)),
        ((145,185,265,295),(0,152,192)),
    ]
    for bounds,col in ellipses29:
        el=layer(); ImageDraw.Draw(el).ellipse(bounds, fill=(*col,222)); base=comp(base,el)
    return base


def img_kandinsky_20260328():
    """Wassily Kandinsky — subscriber growth / partner network theme."""
    base = Image.new("RGB", (W, H), (18, 34, 72))
    # 1. Diagonal grid (Kandinsky signature)
    grid28b = layer(); gd28b = ImageDraw.Draw(grid28b)
    for off in range(-H, W + H, 58):
        gd28b.line([(off, 0), (off + H, H)], fill=(255, 255, 255, 18), width=1)
        gd28b.line([(off, 0), (off - H, H)], fill=(255, 255, 255, 18), width=1)
    base = comp(base, grid28b)
    # 2. Concentric growth rings (subscriber expansion)
    rings28 = layer(); rd28 = ImageDraw.Draw(rings28)
    cx28, cy28 = 820, 210
    for i, (r28, alpha28) in enumerate([(260, 180), (200, 140), (148, 110), (98, 80), (52, 60)]):
        col28 = [(255, 210, 0), (255, 160, 30), (255, 100, 40), (220, 60, 20), (180, 30, 10)][i]
        rd28.arc([(cx28 - r28, cy28 - r28), (cx28 + r28, cy28 + r28)],
                 0, 360, fill=(*col28, alpha28), width=4)
    base = comp(base, rings28)
    # 3. Large bold circle (main growth symbol)
    c28 = layer(); ImageDraw.Draw(c28).ellipse([(580, 30), (1080, 420)],
        fill=(255, 205, 0, 48), outline=(255, 205, 0, 210), width=7)
    base = comp(base, c28)
    # 4. Red upward triangle (growth arrow / momentum)
    t28 = layer(); ImageDraw.Draw(t28).polygon(
        [(160, 520), (420, 520), (290, 175)],
        fill=(215, 28, 48, 215), outline=(0, 0, 0, 255))
    base = comp(base, t28)
    # 5. Network nodes + connector lines (partner network)
    net28 = layer(); nd28 = ImageDraw.Draw(net28)
    nodes28 = [(110, 155), (310, 80), (510, 190), (680, 95), (460, 360), (250, 430)]
    for i28, (nx28, ny28) in enumerate(nodes28):
        for j28 in range(i28 + 1, len(nodes28)):
            if abs(i28 - j28) <= 2:
                nd28.line([(nx28, ny28), nodes28[j28]], fill=(0, 220, 255, 80), width=2)
    for nx28, ny28 in nodes28:
        nd28.ellipse([(nx28 - 10, ny28 - 10), (nx28 + 10, ny28 + 10)],
                     fill=(0, 220, 255, 200), outline=(255, 255, 255, 180), width=2)
    base = comp(base, net28)
    # 6. Blue pie slice (Kandinsky structural element)
    p28 = layer(); ImageDraw.Draw(p28).pieslice(
        [(820, 310), (1160, 595)], start=195, end=345,
        fill=(30, 90, 215, 185), outline=(0, 0, 0, 220), width=4)
    base = comp(base, p28)
    # 7. Scatter primaries (Kandinsky scatter dots)
    sc28 = layer(); scd28 = ImageDraw.Draw(sc28)
    positions28 = [(155, 330), (325, 415), (495, 150), (705, 65), (860, 510),
                   (960, 195), (1055, 85), (1110, 460), (65, 490), (430, 310)]
    colors28 = [(255, 215, 0), (220, 30, 50), (255, 255, 255), (0, 240, 255),
                (255, 120, 20), (150, 50, 200), (50, 220, 50), (255, 215, 0),
                (0, 240, 255), (220, 30, 50)]
    for (px28, py28), pc28 in zip(positions28, colors28):
        r28s = rng.randint(8, 18)
        scd28.ellipse([(px28 - r28s, py28 - r28s), (px28 + r28s, py28 + r28s)],
                      fill=(*pc28, 210), outline=(0, 0, 0, 180), width=2)
    base = comp(base, sc28)
    return base


def img_calder_20260330():
    """Alexander Calder mobile style — API resilience / developer balance theme."""
    base = Image.new("RGB", (W, H), (248, 246, 240))

    # 1. Thin black structural lines radiating from two pivot points (Calder mobile armatures)
    arm = layer(); adraw = ImageDraw.Draw(arm)
    # Primary horizontal spine
    adraw.line([(60, 220), (1140, 220)], fill=(18, 18, 18, 230), width=4)
    # Secondary arm hanging from centre
    adraw.line([(600, 220), (600, 420)], fill=(18, 18, 18, 230), width=3)
    # Tertiary arms
    adraw.line([(200, 220), (200, 380)], fill=(18, 18, 18, 230), width=3)
    adraw.line([(940, 220), (940, 100)], fill=(18, 18, 18, 230), width=3)
    adraw.line([(350, 380), (750, 380)], fill=(18, 18, 18, 230), width=3)
    adraw.line([(350, 380), (350, 530)], fill=(18, 18, 18, 230), width=2)
    adraw.line([(750, 380), (750, 510)], fill=(18, 18, 18, 230), width=2)
    adraw.line([(100, 100), (450, 100)], fill=(18, 18, 18, 230), width=3)
    adraw.line([(270, 100), (270, 220)], fill=(18, 18, 18, 230), width=2)
    base = comp(base, arm)

    # 2. Bold primary-coloured flat shapes (Calder signature discs and teardrops)
    shapes = [
        # (shape, bbox, fill_rgba, outline_rgba)
        ("ellipse",  [(50, 50), (200, 155)],    (214, 30, 40, 240),   (18, 18, 18, 255)),   # red disc top-left
        ("ellipse",  [(360, 50), (530, 155)],   (255, 210, 0, 240),   (18, 18, 18, 255)),   # yellow disc
        ("ellipse",  [(820, 30), (1010, 185)],  (26, 80, 200, 235),   (18, 18, 18, 255)),   # blue disc top-right
        ("ellipse",  [(130, 330), (290, 440)],  (214, 30, 40, 235),   (18, 18, 18, 255)),   # red oval left
        ("ellipse",  [(500, 390), (720, 490)],  (26, 80, 200, 235),   (18, 18, 18, 255)),   # blue oval centre
        ("ellipse",  [(280, 475), (440, 590)],  (255, 210, 0, 230),   (18, 18, 18, 255)),   # yellow low-left
        ("ellipse",  [(670, 455), (850, 575)],  (214, 30, 40, 230),   (18, 18, 18, 255)),   # red low-right
        ("ellipse",  [(880, 130), (1050, 225)], (255, 210, 0, 225),   (18, 18, 18, 255)),   # yellow right
        ("ellipse",  [(1020, 320), (1160, 430)],(26, 80, 200, 220),   (18, 18, 18, 255)),   # blue far-right
    ]
    for kind, bbox, fill, outline in shapes:
        sl = layer(); sd = ImageDraw.Draw(sl)
        if kind == "ellipse":
            sd.ellipse(bbox, fill=fill, outline=outline, width=4)
        base = comp(base, sl)

    # 3. Small accent dots at pivot/balance points
    dots = layer(); ddraw = ImageDraw.Draw(dots)
    pivots = [(60, 220), (600, 220), (940, 220), (200, 220), (350, 380),
              (750, 380), (270, 100), (350, 530), (750, 510), (1140, 220)]
    for px, py in pivots:
        ddraw.ellipse([(px - 8, py - 8), (px + 8, py + 8)],
                      fill=(18, 18, 18, 230), outline=(18, 18, 18, 255), width=2)
    base = comp(base, dots)

    # 4. Subtle warm cream texture wash (Calder canvas feel)
    tex = layer(); tdraw = ImageDraw.Draw(tex)
    for _ in range(900):
        tx = rng.randint(0, W); ty = rng.randint(0, H)
        tdraw.ellipse([(tx - 1, ty - 1), (tx + 1, ty + 1)], fill=(180, 160, 120, 18))
    base = comp(base, tex)

    return base


def img_malevich_20260331():
    """Kazimir Malevich Suprematist style — source map leak / security theme."""
    base = Image.new("RGB", (W, H), (238, 234, 222))   # cream/off-white Suprematist ground

    # 1. Large dominant black rectangle (bold Suprematist anchor — the leaked "black box")
    r1 = layer(); ImageDraw.Draw(r1).rectangle(
        [(80, 80), (560, 420)], fill=(18, 18, 18, 245))
    base = comp(base, r1)

    # 2. Bold red tilted rectangle (danger / alert — the disclosure event)
    r2 = layer(); r2d = ImageDraw.Draw(r2)
    pts2 = [(620, 40), (1140, 110), (1100, 310), (580, 240)]
    r2d.polygon(pts2, fill=(210, 28, 38, 230), outline=(18, 18, 18, 255))
    base = comp(base, r2)

    # 3. Navy blue square (the secure / patched state)
    r3 = layer(); ImageDraw.Draw(r3).rectangle(
        [(700, 370), (1050, 590)], fill=(22, 48, 140, 220))
    base = comp(base, r3)

    # 4. Yellow tilted bar (the Microsoft/partnership signal cutting across)
    r4 = layer(); r4d = ImageDraw.Draw(r4)
    pts4 = [(0, 460), (480, 420), (500, 500), (0, 545)]
    r4d.polygon(pts4, fill=(240, 195, 0, 210), outline=(18, 18, 18, 180))
    base = comp(base, r4)

    # 5. Small white rectangle (the fix / patch — floating free in Suprematist space)
    r5 = layer(); ImageDraw.Draw(r5).rectangle(
        [(880, 440), (1140, 520)], fill=(255, 255, 255, 230), outline=(18, 18, 18, 200))
    base = comp(base, r5)

    # 6. Thin black diagonal line (tension / leakage vector)
    r6 = layer(); ImageDraw.Draw(r6).line(
        [(560, 80), (700, 370)], fill=(18, 18, 18, 200), width=6)
    base = comp(base, r6)

    # 7. Small floating red square (residual vulnerability)
    r7 = layer(); ImageDraw.Draw(r7).rectangle(
        [(1060, 140), (1160, 240)], fill=(210, 28, 38, 200))
    base = comp(base, r7)

    # 8. Faint pencil-sketch texture (Suprematist canvas grain)
    tex = layer(); tdraw = ImageDraw.Draw(tex)
    for _ in range(600):
        tx = rng.randint(0, W); ty = rng.randint(0, H)
        tdraw.ellipse([(tx, ty), (tx + 1, ty + 1)], fill=(100, 90, 70, 14))
    base = comp(base, tex)

    return base


def img_delaunay_20260401():
    """Robert Delaunay Orphist style — Proactive Mode & Australia global reach theme."""
    base = Image.new("RGB", (W, H), (8, 12, 38))   # deep indigo-black bg

    # 1. Large overlapping spectral-ring discs — Delaunay's signature simultanism
    discs = [
        # (cx, cy, r_outer, r_inner, colour_outer, colour_inner)
        (300,  310, 280, 180, (220, 50,  20, 180), (255, 140,  0, 140)),
        (750,  200, 240, 150, (20,  90, 210, 170), (80, 180, 255, 120)),
        (980,  440, 200, 120, (30, 165,  60, 180), (120, 240, 100, 120)),
        (520,  500, 170, 100, (200, 20, 160, 160), (255, 100, 220, 110)),
        (1100, 140, 150,  80, (240, 200,   0, 160), (255, 240, 120, 110)),
        (100,   80, 130,  70, (0,  200, 200, 150), (80, 255, 240, 100)),
    ]
    for cx, cy, ro, ri, co, ci in discs:
        # Outer ring
        ol = layer(); od = ImageDraw.Draw(ol)
        od.ellipse([(cx-ro, cy-ro), (cx+ro, cy+ro)], fill=co)
        base = comp(base, ol)
        # Inner ring (lighter)
        il = layer(); id2 = ImageDraw.Draw(il)
        id2.ellipse([(cx-ri, cy-ri), (cx+ri, cy+ri)], fill=ci)
        base = comp(base, il)
        # Core highlight
        cl2 = layer(); cd2 = ImageDraw.Draw(cl2)
        cr = ri // 3
        cd2.ellipse([(cx-cr, cy-cr), (cx+cr, cy+cr)], fill=(255, 255, 255, 80))
        base = comp(base, cl2)

    # 2. Rainbow arc bands — Delaunay's colour-wheel rhythm
    arc_layer = layer()
    ad = ImageDraw.Draw(arc_layer)
    rainbow = [
        (220, 20,  20,  200),   # red
        (255, 100,  0,  180),   # orange
        (240, 210,  0,  170),   # yellow
        (40,  180, 50,  180),   # green
        (20,  90, 220,  180),   # blue
        (140, 30, 200,  170),   # violet
    ]
    for i, col in enumerate(rainbow):
        r = 380 + i * 28
        ad.arc([(W//2 - r, H//2 - r), (W//2 + r, H//2 + r)],
               start=210 + i*10, end=330 + i*10, fill=col, width=14)
    base = comp(base, arc_layer)

    # 3. Scatter of small luminous dots — the "signal" texture
    dot_layer = layer()
    dd = ImageDraw.Draw(dot_layer)
    spectral_cols = [(255,60,60,180),(255,160,0,160),(240,240,0,160),
                     (60,220,60,160),(60,120,255,160),(200,60,255,160)]
    for _ in range(320):
        dx = rng.randint(0, W); dy = rng.randint(0, H)
        dr = rng.randint(2, 6)
        col = rng.choice(spectral_cols)
        dd.ellipse([(dx-dr, dy-dr), (dx+dr, dy+dr)], fill=col)
    base = comp(base, dot_layer)

    # 4. Thin radial lines from canvas centre — Delaunay's light-ray emanations
    ray_layer = layer()
    rd = ImageDraw.Draw(ray_layer)
    cx0, cy0 = W // 2, H // 2
    for angle_deg in range(0, 360, 18):
        angle = math.radians(angle_deg)
        x1 = int(cx0 + math.cos(angle) * 480)
        y1 = int(cy0 + math.sin(angle) * 480)
        rd.line([(cx0, cy0), (x1, y1)], fill=(255, 255, 255, 18), width=1)
    base = comp(base, ray_layer)

    return base


def img_mondrian_20260329():
    """Piet Mondrian Broadway Boogie Woogie style — Economic Index / learning curves theme."""
    base = Image.new("RGB", (W, H), (245, 241, 228))
    draw = ImageDraw.Draw(base)

    YELLOW = (255, 210, 0)
    RED    = (214, 36, 36)
    BLUE   = (26, 72, 192)
    BLACK  = (18, 18, 18)
    BW     = 14

    # 1. Vertical grid lines (representing data columns / time axis)
    vx = [0, 150, 310, 470, 620, 790, 950, 1100, W]
    for x in vx[1:-1]:
        draw.rectangle([(x - BW // 2, 0), (x + BW // 2, H)], fill=YELLOW)

    # 2. Horizontal grid lines (representing metric bands)
    hy = [0, 105, 220, 335, 445, 550, H]
    for y in hy[1:-1]:
        draw.rectangle([(0, y - BW // 2), (W, y + BW // 2)], fill=YELLOW)

    # 3. Coloured rectangles in selected cells (ascending pattern = learning curve)
    inset = BW // 2 + 2
    coloured = [
        (0, 4, RED),    (0, 3, BLUE),
        (1, 4, BLUE),   (1, 2, RED),
        (2, 3, RED),    (3, 1, BLUE),
        (3, 3, RED),    (4, 0, YELLOW),
        (4, 2, BLUE),   (5, 0, RED),
        (5, 1, BLUE),   (6, 0, BLUE),
        (6, 2, RED),    (7, 0, RED),
        (7, 1, YELLOW),
    ]
    for ci, ri, col in coloured:
        if ci < len(vx) - 1 and ri < len(hy) - 1:
            x0 = vx[ci] + inset
            y0 = hy[ri] + inset
            x1 = vx[ci + 1] - inset
            y1 = hy[ri + 1] - inset
            draw.rectangle([(x0, y0), (x1, y1)], fill=col)

    # 4. Intersection dots — small coloured squares at grid crossings (Broadway Boogie detail)
    dot_cycle = [RED, BLUE, YELLOW, RED, BLUE, YELLOW, RED]
    dot_size = 6
    for i, x in enumerate(vx[1:-1]):
        for j, y in enumerate(hy[1:-1]):
            col = dot_cycle[(i + j) % len(dot_cycle)]
            draw.rectangle(
                [(x - dot_size, y - dot_size), (x + dot_size, y + dot_size)],
                fill=col
            )

    # 5. Bold black grid overlay lines (Mondrian structural frame)
    for x in vx[1:-1]:
        draw.line([(x, 0), (x, H)], fill=BLACK, width=2)
    for y in hy[1:-1]:
        draw.line([(0, y), (W, y)], fill=BLACK, width=2)

    return base


def img_seurat_20260130():
    """Georges Seurat — January performance report / caching analytics."""
    base = Image.new("RGB", (W, H), (14, 20, 50))
    dl30=layer(); dd30=ImageDraw.Draw(dl30)
    for _ in range(5200):
        dx=rng.randint(0,W); dy=rng.randint(0,H)
        cx30,cy30=W*0.6,H*0.42; dist30=math.hypot(dx-cx30,dy-cy30)
        bright30=max(0,1-dist30/490)
        r30=int(16+bright30*239); g30=int(32+bright30*188); b30=int(88+bright30*167)
        hs30=rng.randint(-27,27); dr30=rng.randint(2,5)
        dd30.ellipse([(dx-dr30,dy-dr30),(dx+dr30,dy+dr30)], fill=(min(255,r30+hs30),min(255,g30),min(255,b30),rng.randint(148,236)))
    base=comp(base,dl30)
    rl30=layer(); rd30=ImageDraw.Draw(rl30)
    for rad30 in [68,148,228,318,418]:
        rd30.arc([(W//2-rad30+100,H//2-rad30),(W//2+rad30+100,H//2+rad30)], 0, 360, fill=(255,205,88,46), width=2)
    base=comp(base,rl30)
    return base


def img_franz_marc_20260131():
    """Franz Marc jewel tones — January safety summary / welfare."""
    base = Image.new("RGB", (W, H), (6, 32, 72))
    panels31 = [((0,0,370,H),(0,112,148,112)),((340,0,720,H),(16,72,32,112)),((690,0,W,H),(92,16,112,112))]
    for r,c in panels31:
        pl=layer(); ImageDraw.Draw(pl).rectangle(r, fill=c); base=comp(base,pl)
    for pts,col in [([(85,375),(275,185),(475,330),(675,130),(875,280),(1095,82)],(245,188,68)),
                    ([(35,272),(235,482),(435,258),(635,458),(835,178),(1095,372)],(82,208,248))]:
        ll=layer(); ImageDraw.Draw(ll).line(pts, fill=(*col,172), width=6); base=comp(base,ll)
    for cx,cy,r,col in [(278,232,72,(245,188,68)),(668,352,92,(82,208,248)),(968,178,62,(208,92,188))]:
        el=layer(); ImageDraw.Draw(el).ellipse([(cx-r,cy-r),(cx+r,cy+r)], fill=(*col,148), outline=(255,255,255,92), width=3); base=comp(base,el)
    return base


def img_franz_marc_20251225():
    """Franz Marc jewel tones — DOE science partnership / safety compliance."""
    base = Image.new("RGB", (W, H), (6, 28, 68))
    # 1. Three rich jewel-tone background panels
    panels = [((0,0,380,H),(0,108,142,112)),((350,0,730,H),(14,68,28,112)),((700,0,W,H),(88,14,108,112))]
    for r, c in panels:
        pl = layer(); ImageDraw.Draw(pl).rectangle(r, fill=c); base = comp(base, pl)
    # 2. Stylised mountain / landscape shapes (Franz Marc nature)
    mtn = layer(); md = ImageDraw.Draw(mtn)
    md.polygon([(0,H),(200,250),(400,H)], fill=(0,168,198,148))
    md.polygon([(250,H),(520,160),(790,H)], fill=(22,148,42,130))
    md.polygon([(600,H),(880,200),(W,H)], fill=(168,28,128,120))
    base = comp(base, mtn)
    # 3. Gold spiral / sun-disc
    sun = layer(); sd = ImageDraw.Draw(sun)
    for r25 in range(90,8,-12):
        sd.arc([(820-r25,80-r25),(820+r25,80+r25)], 0, 360, fill=(218,178,48,int(210*(1-r25/90))), width=3)
    sd.ellipse([(800,60),(840,100)], fill=(218,178,48,220))
    base = comp(base, sun)
    # 4. Stylised animal silhouette (deer / reindeer — Christmas touch)
    deer = layer(); dd = ImageDraw.Draw(deer)
    dd.ellipse([(140,180),(260,260)], fill=(218,148,28,180))  # body
    dd.ellipse([(238,148),(288,198)], fill=(218,148,28,180))  # head
    dd.line([(260,148),(278,108),(298,88)], fill=(218,148,28,160), width=5)   # antler left
    dd.line([(278,108),(300,98)], fill=(218,148,28,140), width=4)
    dd.line([(260,148),(242,108),(222,88)], fill=(218,148,28,160), width=5)   # antler right
    for lx, ly in [(152,260),(172,260),(210,260),(228,260)]:
        dd.line([(lx,260),(lx-4,310)], fill=(218,148,28,150), width=4)
    base = comp(base, deer)
    # 5. Jewel mosaic scatter
    mos = layer(); mosd = ImageDraw.Draw(mos)
    for _ in range(280):
        mx = rng.randint(0,W-12); my = rng.randint(0,H-12); sz = rng.randint(2,10)
        mc = [(218,178,48),(0,168,198),(142,28,168),(22,148,42),(168,88,28)][rng.randint(0,4)]
        mosd.rectangle([(mx,my),(mx+sz,my+sz)], fill=(*mc,rng.randint(90,188)))
    base = comp(base, mos)
    return base


def img_klee_20251226():
    """Paul Klee warm/cool grid — model migration / Haiku deprecation."""
    base = Image.new("RGB", (W, H), (24, 20, 32))
    # 1. Grid of coloured cells
    cols26 = [(188,88,28),(28,128,188),(188,168,28),(88,28,168),(28,168,88),(168,28,88),(28,88,168),(168,128,28)]
    cw, ch = W // 10, H // 7
    cl = layer(); cd = ImageDraw.Draw(cl)
    for row in range(8):
        for col in range(11):
            cx26 = col * cw; cy26 = row * ch
            base_col = cols26[(row * 3 + col * 2) % len(cols26)]
            alpha26 = rng.randint(120, 195)
            cd.rectangle([(cx26, cy26), (cx26+cw-2, cy26+ch-2)], fill=(*base_col, alpha26))
    base = comp(base, cl)
    # 2. Dark grid lines
    gl = layer(); gd = ImageDraw.Draw(gl)
    for col in range(12):
        gd.line([(col*cw, 0), (col*cw, H)], fill=(0,0,0,180), width=2)
    for row in range(9):
        gd.line([(0, row*ch), (W, row*ch)], fill=(0,0,0,180), width=2)
    base = comp(base, gl)
    # 3. White node circles at grid intersections
    nl = layer(); nd = ImageDraw.Draw(nl)
    for row in range(1, 8):
        for col in range(1, 11):
            if rng.random() > 0.55:
                nd.ellipse([(col*cw-8,row*ch-8),(col*cw+8,row*ch+8)],
                           fill=(255,255,255,200), outline=(0,0,0,180), width=2)
    base = comp(base, nl)
    # 4. Larger accent circles (model nodes)
    al = layer(); ad = ImageDraw.Draw(al)
    for cx26, cy26, r26, col26 in [(cw*3,ch*2,28,(255,220,60)),(cw*7,ch*4,22,(60,200,255)),(cw*5,ch*6,18,(255,80,120))]:
        ad.ellipse([(cx26-r26,cy26-r26),(cx26+r26,cy26+r26)],
                   fill=(*col26,220), outline=(255,255,255,200), width=3)
    base = comp(base, al)
    return base


def img_moholy_20251227():
    """László Moholy-Nagy Bauhaus — transparency / year-end tips."""
    base = Image.new("RGB", (W, H), (248, 245, 238))
    # 1. Large overlapping translucent circles
    circles27 = [(280,220,190,(220,40,40)),(580,180,160,(40,100,200)),(820,300,140,(40,180,80)),(420,420,170,(180,40,180))]
    for cx27, cy27, r27, col27 in circles27:
        cl = layer(); ImageDraw.Draw(cl).ellipse([(cx27-r27,cy27-r27),(cx27+r27,cy27+r27)],
                                                  fill=(*col27,70), outline=(*col27,160), width=4)
        base = comp(base, cl)
    # 2. Overlapping rectangles (Bauhaus geometry)
    rects27 = [((100,80,400,320),(40,100,200,80)),((700,180,1000,480),(220,40,40,70)),((350,350,750,580),(40,180,80,60))]
    for bounds27, col27 in rects27:
        rl = layer(); ImageDraw.Draw(rl).rectangle(bounds27, fill=col27, outline=(col27[0],col27[1],col27[2],200), width=3)
        base = comp(base, rl)
    # 3. Thin black structural lines
    ll = layer(); ld = ImageDraw.Draw(ll)
    for pts27 in [[(150,0),(150,H)],[(0,180),(W,180)],[(900,0),(900,H)],[(0,450),(W,450)],[(500,0),(500,H)]]:
        ld.line(pts27, fill=(20,20,20,120), width=2)
    base = comp(base, ll)
    # 4. Small primary-colour squares scatter
    sl = layer(); sd27 = ImageDraw.Draw(sl)
    for _ in range(40):
        sx27 = rng.randint(0,W-20); sy27 = rng.randint(0,H-20); ssz27 = rng.randint(8,22)
        sc27 = [(220,40,40),(40,100,200),(240,190,0),(40,180,80)][rng.randint(0,3)]
        sd27.rectangle([(sx27,sy27),(sx27+ssz27,sy27+ssz27)], fill=(*sc27,160))
    base = comp(base, sl)
    return base


def img_lissitzky_20251228():
    """El Lissitzky Constructivism — API patterns / developer tooling."""
    base = Image.new("RGB", (W, H), (245, 240, 228))
    # 1. Bold red diagonal bar
    rb = layer(); ImageDraw.Draw(rb).polygon([(80,0),(320,0),(240,H),(0,H)], fill=(188,28,28,230))
    base = comp(base, rb)
    # 2. Large black circle
    bc = layer(); ImageDraw.Draw(bc).ellipse([(550,40),(950,440)], fill=(0,0,0,0), outline=(20,20,20,220), width=18)
    base = comp(base, bc)
    # 3. Solid black rectangle (Lissitzky structure)
    br = layer(); ImageDraw.Draw(br).rectangle([(680,280),(1060,580)], fill=(20,20,20,210))
    base = comp(base, br)
    # 4. Red rectangle accent
    rr = layer(); ImageDraw.Draw(rr).rectangle([(380,200),(580,360)], fill=(188,28,28,200))
    base = comp(base, rr)
    # 5. Diagonal black bars
    db = layer(); dbd = ImageDraw.Draw(db)
    dbd.line([(380,H),(W,120)], fill=(20,20,20,200), width=12)
    dbd.line([(0,380),(420,80)], fill=(20,20,20,120), width=6)
    base = comp(base, db)
    # 6. Small white squares (Constructivist detail)
    ws = layer(); wsd = ImageDraw.Draw(ws)
    for wx28, wy28, wsz28 in [(440,420,32),(820,480,24),(950,120,20),(180,320,18),(600,500,28)]:
        wsd.rectangle([(wx28,wy28),(wx28+wsz28,wy28+wsz28)], fill=(245,240,228,220))
    base = comp(base, ws)
    return base


def img_leger_20251229():
    """Fernand Léger — APIs / MCP / infrastructure year review."""
    base = Image.new("RGB", (W, H), (20, 18, 28))
    # 1. Bold mechanical cylinder shapes
    cyl = layer(); cd29 = ImageDraw.Draw(cyl)
    for cx29, cy29, cw29, ch29, col29 in [(80,60,160,300,(212,38,38)),(320,20,140,260,(28,100,212)),(560,100,180,320,(212,168,0)),(820,40,160,280,(28,168,68))]:
        cd29.rounded_rectangle([(cx29,cy29),(cx29+cw29,cy29+ch29)], radius=cw29//2, fill=(*col29,210), outline=(255,255,255,60), width=3)
    base = comp(base, cyl)
    # 2. Black mechanical outlines / bolts
    ol = layer(); od29 = ImageDraw.Draw(ol)
    od29.arc([(60,40),(280,260)], 0, 360, fill=(0,0,0,200), width=6)
    od29.arc([(300,0),(500,200)], 0, 360, fill=(0,0,0,180), width=5)
    od29.rectangle([(820,300),(1100,550)], fill=(0,0,0,0), outline=(0,0,0,180), width=6)
    base = comp(base, ol)
    # 3. Flat primary colour blocks (Léger flat areas)
    blocks29 = [((1040,0,W,180),(212,38,38)),((0,420,160,H),(28,100,212)),((1040,400,W,H),(212,168,0))]
    for b29, c29 in blocks29:
        bl = layer(); ImageDraw.Draw(bl).rectangle(b29, fill=(*c29,190)); base = comp(base, bl)
    # 4. White bold horizontal lines (industrial grid)
    hl = layer(); hd29 = ImageDraw.Draw(hl)
    for y29 in [150, 300, 450]:
        hd29.line([(0,y29),(W,y29)], fill=(255,255,255,40), width=2)
    base = comp(base, hl)
    # 5. Small gear-like circles
    gl29 = layer(); gd29 = ImageDraw.Draw(gl29)
    for gx29, gy29, gr29 in [(700,520,30),(140,520,24),(480,430,20),(960,460,18)]:
        for angle29 in range(0,360,45):
            rad29 = math.radians(angle29)
            tx29 = gx29 + int((gr29+8)*math.cos(rad29)); ty29 = gy29 + int((gr29+8)*math.sin(rad29))
            gd29.ellipse([(tx29-5,ty29-5),(tx29+5,ty29+5)], fill=(255,255,255,140))
        gd29.arc([(gx29-gr29,gy29-gr29),(gx29+gr29,gy29+gr29)], 0, 360, fill=(255,255,255,160), width=3)
    base = comp(base, gl29)
    return base


def img_balla_20251230():
    """Giacomo Balla Futurism — streaming speed / batch throughput."""
    base = Image.new("RGB", (W, H), (12, 10, 20))
    # 1. Radiating speed lines from vanishing point
    vp30 = (W * 0.72, H * 0.38)
    sl30 = layer(); sd30 = ImageDraw.Draw(sl30)
    speed_cols30 = [(212,38,38),(38,100,212),(212,168,0),(38,168,68),(168,68,212),(68,188,212)]
    for angle30 in range(0, 360, 14):
        rad30 = math.radians(angle30)
        ex30 = vp30[0] + math.cos(rad30)*W; ey30 = vp30[1] + math.sin(rad30)*W
        col30 = speed_cols30[angle30 // 60 % len(speed_cols30)]
        sd30.line([(vp30[0], vp30[1]), (ex30, ey30)], fill=(*col30, rng.randint(40,120)), width=rng.randint(2,8))
    base = comp(base, sl30)
    # 2. Overlapping speed planes (futurist motion)
    for pts30, col30 in [
        ([(0,0),(350,0),(vp30[0],vp30[1])], (212,38,38,130)),
        ([(W,0),(650,0),(vp30[0],vp30[1])], (38,100,212,110)),
        ([(0,H),(300,H),(vp30[0],vp30[1])], (212,168,0,100)),
        ([(W,H),(900,H),(vp30[0],vp30[1])], (38,168,68,90)),
    ]:
        pl30 = layer(); ImageDraw.Draw(pl30).polygon(pts30, fill=col30); base = comp(base, pl30)
    # 3. Motion blur ellipses
    ml30 = layer(); md30 = ImageDraw.Draw(ml30)
    for _ in range(18):
        mx30 = rng.randint(100,W-100); my30 = rng.randint(80,H-80)
        mw30 = rng.randint(60,200); mh30 = rng.randint(12,35)
        mc30 = speed_cols30[rng.randint(0,len(speed_cols30)-1)]
        md30.ellipse([(mx30-mw30,my30-mh30),(mx30+mw30,my30+mh30)], fill=(*mc30,rng.randint(60,130)))
    base = comp(base, ml30)
    # 4. Bright core at vanishing point
    core30 = layer(); ImageDraw.Draw(core30).ellipse(
        [(vp30[0]-40,vp30[1]-40),(vp30[0]+40,vp30[1]+40)], fill=(255,240,200,230))
    base = comp(base, core30)
    return base


def img_kandinsky_20251231():
    """Wassily Kandinsky — year in review / agents / composition."""
    base = Image.new("RGB", (W, H), (16, 32, 68))
    # 1. Double diagonal grid (Kandinsky signature)
    grid31 = layer(); gd31 = ImageDraw.Draw(grid31)
    for off in range(-H, W+H, 52):
        gd31.line([(off,0),(off+H,H)], fill=(255,255,255,16), width=1)
        gd31.line([(off,0),(off-H,H)], fill=(255,255,255,16), width=1)
    base = comp(base, grid31)
    # 2. Large gold year-circle
    yc31 = layer(); ImageDraw.Draw(yc31).ellipse([(580,20),(1100,440)], fill=(255,208,0,52), outline=(255,208,0,215), width=8)
    base = comp(base, yc31)
    # 3. Red upward triangle (achievement / growth)
    tr31 = layer(); ImageDraw.Draw(tr31).polygon([(155,525),(435,525),(295,170)], fill=(212,28,48,215), outline=(0,0,0,255))
    base = comp(base, tr31)
    # 4. Blue arc (horizon / future)
    arc31 = layer(); ImageDraw.Draw(arc31).arc([(40,40),(560,560)], start=250, end=72, fill=(0,0,0,255), width=9)
    base = comp(base, arc31)
    # 5. Green diamond (balance / insight)
    dm31 = layer(); ImageDraw.Draw(dm31).polygon([(545,355),(638,252),(728,355),(638,458)], fill=(38,178,88,200), outline=(0,0,0,255), width=4)
    base = comp(base, dm31)
    # 6. Orange circle (the year / the cycle)
    oc31 = layer(); ImageDraw.Draw(oc31).ellipse([(92,75),(258,241)], fill=(255,115,18,215), outline=(0,0,0,255), width=5)
    base = comp(base, oc31)
    # 7. Scatter constellation of small circles
    sc31 = layer(); scd31 = ImageDraw.Draw(sc31)
    pos31 = [(148,328),(318,412),(492,148),(708,62),(862,508),(958,192),(1052,82),(1108,458),(62,492),(428,308)]
    cols31 = [(255,208,0),(212,28,48),(255,255,255),(0,238,255),(255,115,18),(148,48,198),(48,218,48),(255,208,0),(0,238,255),(212,28,48)]
    for (px31,py31),pc31 in zip(pos31,cols31):
        rs31 = rng.randint(8,18)
        scd31.ellipse([(px31-rs31,py31-rs31),(px31+rs31,py31+rs31)], fill=(*pc31,208), outline=(0,0,0,172), width=2)
    base = comp(base, sc31)
    return base


def img_miro_20251218():
    """Joan Miró — Agent Skills enterprise / open standard / marketplace."""
    base = Image.new("RGB", (W, H), (28, 24, 68))
    # 1. Deep-indigo background wash
    wash = layer(); ImageDraw.Draw(wash).rectangle([(0,0),(W,H)], fill=(28,24,68,255)); base = comp(base, wash)
    # 2. Bold biomorphic blobs (agent skill shapes)
    blobs = [
        ([(180,120),(380,120),(440,220),(380,340),(180,340),(120,220)], (212,38,38,210)),
        ([(680,80),(820,80),(880,180),(820,300),(680,300),(620,180)], (38,130,212,200)),
        ([(900,280),(1060,280),(1120,390),(1060,510),(900,510),(840,390)], (212,192,0,200)),
        ([(300,380),(460,380),(520,470),(460,570),(300,570),(240,470)], (38,192,88,190)),
        ([(100,400),(220,400),(260,490),(220,570),(100,570),(60,490)], (192,38,192,180)),
    ]
    for pts18, col18 in blobs:
        bl = layer(); ImageDraw.Draw(bl).polygon(pts18, fill=col18, outline=(0,0,0,200)); base = comp(base, bl)
    # 3. Black outlines / connecting lines (network of skills)
    nl = layer(); nd = ImageDraw.Draw(nl)
    nd.line([(280,230),(680,180)], fill=(0,0,0,200), width=3)
    nd.line([(820,190),(900,390)], fill=(0,0,0,180), width=3)
    nd.line([(380,460),(460,470)], fill=(0,0,0,160), width=2)
    base = comp(base, nl)
    # 4. Stars (Miró signature stars)
    sl18 = layer(); sd18 = ImageDraw.Draw(sl18)
    for sx18, sy18, sr18 in [(550,150,12),(750,500,10),(200,300,8),(1050,180,10),(440,80,8)]:
        for a18 in range(0,360,72):
            r18 = math.radians(a18)
            x18 = sx18+int(sr18*math.cos(r18)); y18 = sy18+int(sr18*math.sin(r18))
            sd18.line([(sx18,sy18),(x18,y18)], fill=(255,240,80,220), width=2)
        sd18.ellipse([(sx18-4,sy18-4),(sx18+4,sy18+4)], fill=(255,240,80,230))
    base = comp(base, sl18)
    # 5. White dot nodes
    dn18 = layer(); dnd18 = ImageDraw.Draw(dn18)
    for dx18, dy18 in [(280,230),(680,180),(820,190),(900,390),(380,460),(460,470),(160,490)]:
        dnd18.ellipse([(dx18-9,dy18-9),(dx18+9,dy18+9)], fill=(255,255,255,210), outline=(0,0,0,180), width=2)
    base = comp(base, dn18)
    return base


def img_delaunay_20251219():
    """Robert Delaunay — Claude in Chrome / cross-device / signals."""
    base = Image.new("RGB", (W, H), (16, 14, 28))
    # 1. Large overlapping spectral disc rings
    discs19 = [
        (380, 290, 260, [(255,0,0),(255,120,0),(255,220,0),(0,200,80),(0,150,255),(120,0,255)]),
        (780, 200, 210, [(255,80,0),(255,200,0),(80,220,0),(0,180,200),(60,0,240),(200,0,180)]),
        (1000, 420, 190, [(220,0,0),(255,160,0),(200,240,0),(0,240,120),(0,100,255),(140,0,220)]),
    ]
    for dcx19, dcy19, dr19, colors19 in discs19:
        for i19, col19 in enumerate(colors19):
            r19 = dr19 - i19 * (dr19 // len(colors19))
            if r19 > 0:
                dl = layer(); ImageDraw.Draw(dl).ellipse([(dcx19-r19,dcy19-r19),(dcx19+r19,dcy19+r19)],
                    fill=(*col19, 90), outline=(*col19,140), width=2)
                base = comp(base, dl)
    # 2. Bright centre dots
    for dcx19, dcy19, _ in [(380,290,0),(780,200,0),(1000,420,0)]:
        cl = layer(); ImageDraw.Draw(cl).ellipse([(dcx19-18,dcy19-18),(dcx19+18,dcy19+18)], fill=(255,255,255,220))
        base = comp(base, cl)
    # 3. Radiating signal arcs
    rl = layer(); rd19 = ImageDraw.Draw(rl)
    for rad19 in [60, 110, 170, 230]:
        rd19.arc([(180-rad19,290-rad19),(180+rad19,290+rad19)], 270, 450, fill=(255,255,255,30), width=2)
    base = comp(base, rl)
    # 4. Dark separator bands
    bl19 = layer(); bd19 = ImageDraw.Draw(bl19)
    for y19 in [H//3, 2*H//3]:
        bd19.line([(0,y19),(W,y19)], fill=(0,0,0,60), width=1)
    base = comp(base, bl19)
    return base


def img_calder_20251220():
    """Alexander Calder mobile — CLAUDE.md / adaptive context / flexible memory."""
    base = Image.new("RGB", (W, H), (242, 238, 230))
    # 1. Mobile arm structure
    arms20 = layer(); ad20 = ImageDraw.Draw(arms20)
    ad20.line([(120,60),(1080,60)], fill=(16,16,16,255), width=5)
    ad20.line([(600,60),(600,210)], fill=(16,16,16,255), width=4)
    ad20.line([(120,60),(120,190)], fill=(16,16,16,255), width=4)
    ad20.line([(1080,60),(1080,190)], fill=(16,16,16,255), width=4)
    ad20.line([(260,310),(840,310)], fill=(16,16,16,255), width=3)
    ad20.line([(260,310),(260,450)], fill=(16,16,16,255), width=3)
    ad20.line([(840,310),(840,450)], fill=(16,16,16,255), width=3)
    ad20.line([(160,190),(460,190)], fill=(16,16,16,255), width=3)
    ad20.line([(310,190),(310,370)], fill=(16,16,16,255), width=2)
    ad20.line([(460,190),(680,190)], fill=(16,16,16,255), width=2)
    ad20.line([(570,190),(570,440)], fill=(16,16,16,255), width=2)
    base = comp(base, arms20)
    # 2. Primary coloured shapes
    shapes20 = [
        ((60,148,200,268),(212,38,38)),((540,45,700,205),(16,72,196)),
        ((1018,148,1140,278),(212,192,0)),((228,385,368,525),(212,92,16)),
        ((760,395,900,535),(36,152,72)),((270,320,390,430),(152,16,172)),
        ((148,190,268,298),(0,156,198)),((380,185,498,305),(212,38,38)),
        ((510,182,628,302),(212,192,0)),((736,370,856,490),(16,72,196)),
    ]
    for bounds20, col20 in shapes20:
        el = layer(); ImageDraw.Draw(el).ellipse(bounds20, fill=(*col20,222)); base = comp(base, el)
    return base


def img_mondrian_20251221():
    """Piet Mondrian — multimodal document grids / structured analysis."""
    base = Image.new("RGB", (W, H), (245, 242, 230))
    # 1. Yellow band
    yb = layer(); ImageDraw.Draw(yb).rectangle([(0,0),(W,110)], fill=(255,210,0,240)); base = comp(base, yb)
    # 2. Bold black grid lines
    gl = layer(); gd21 = ImageDraw.Draw(gl)
    for x21 in [0, 200, 440, 700, 920, W]:
        gd21.line([(x21,0),(x21,H)], fill=(10,10,10,255), width=8)
    for y21 in [0, 110, 260, 420, H]:
        gd21.line([(0,y21),(W,y21)], fill=(10,10,10,255), width=8)
    base = comp(base, gl)
    # 3. Red and blue rectangles
    rects21 = [
        ((0,110,200,260),(195,30,30,230)),((440,260,700,420),(30,60,195,220)),
        ((920,0,W,260),(195,30,30,210)),((0,420,440,H),(30,60,195,200)),
        ((700,0,920,110),(30,60,195,190)),((200,420,440,H),(195,160,0,180)),
    ]
    for r21, c21 in rects21:
        rl = layer(); ImageDraw.Draw(rl).rectangle(r21, fill=c21); base = comp(base, rl)
    # 4. Re-draw grid lines on top to keep clean
    gl2 = layer(); gd21b = ImageDraw.Draw(gl2)
    for x21 in [0, 200, 440, 700, 920, W]:
        gd21b.line([(x21,0),(x21,H)], fill=(10,10,10,255), width=8)
    for y21 in [0, 110, 260, 420, H]:
        gd21b.line([(0,y21),(W,y21)], fill=(10,10,10,255), width=8)
    base = comp(base, gl2)
    return base


def img_seurat_20251222():
    """Georges Seurat pointillist — evaluation pipelines / data density / analytics."""
    base = Image.new("RGB", (W, H), (14, 20, 44))
    # 1. Dense pointillist dots building a quality-metric graph shape
    dl22 = layer(); dd22 = ImageDraw.Draw(dl22)
    for _ in range(6000):
        dx22 = rng.randint(0, W); dy22 = rng.randint(0, H)
        # Curve shape: quality line from lower-left to upper-right
        cx22 = dx22 / W; cy22 = dy22 / H
        on_curve = abs(cy22 - (1 - cx22 * 0.7)) < 0.25
        bright22 = 0.8 if on_curve else max(0, 0.3 - abs(cy22 - 0.6) * 0.4)
        r22 = int(20 + bright22 * 235); g22 = int(40 + bright22 * 180); b22 = int(100 + bright22 * 155)
        hs22 = rng.randint(-20, 20); dr22 = rng.randint(2, 5)
        dd22.ellipse([(dx22-dr22,dy22-dr22),(dx22+dr22,dy22+dr22)],
                     fill=(min(255,r22+hs22),min(255,g22),min(255,b22),rng.randint(140,230)))
    base = comp(base, dl22)
    # 2. Bright data-point clusters (eval scores)
    for cx22, cy22, cr22 in [(960,120,35),(760,200,28),(540,310,22),(320,440,18)]:
        cl = layer(); ImageDraw.Draw(cl).ellipse([(cx22-cr22,cy22-cr22),(cx22+cr22,cy22+cr22)],
                                                  fill=(255,220,60,200))
        base = comp(base, cl)
    # 3. Faint grid (eval axis)
    gl22 = layer(); gd22b = ImageDraw.Draw(gl22)
    for x22 in range(0, W, W//6):
        gd22b.line([(x22,0),(x22,H)], fill=(255,255,255,18), width=1)
    for y22 in range(0, H, H//5):
        gd22b.line([(0,y22),(W,y22)], fill=(255,255,255,18), width=1)
    base = comp(base, gl22)
    return base


def img_klimt_20251223():
    """Gustav Klimt — copyright / ethics / AI craftsmanship and IP."""
    base = Image.new("RGB", (W, H), (12, 8, 18))
    # 1. Gold spiral background
    gs23 = layer(); gsd23 = ImageDraw.Draw(gs23)
    for _ in range(220):
        gx23 = rng.randint(0, W); gy23 = rng.randint(0, H)
        gr23 = rng.randint(6, 28)
        gsd23.arc([(gx23-gr23,gy23-gr23),(gx23+gr23,gy23+gr23)],
                  rng.randint(0,360), rng.randint(180,540),
                  fill=(205,168,48,rng.randint(60,180)), width=rng.randint(1,3))
    base = comp(base, gs23)
    # 2. Mosaic tile scatter
    ms23 = layer(); msd23 = ImageDraw.Draw(ms23)
    for _ in range(360):
        mx23 = rng.randint(0, W-16); my23 = rng.randint(0, H-16); sz23 = rng.randint(3, 14)
        mc23 = [(205,168,48),(0,108,108),(142,48,20),(185,162,62),(68,28,105)][rng.randint(0,4)]
        msd23.rectangle([(mx23,my23),(mx23+sz23,my23+sz23)], fill=(*mc23,rng.randint(100,200)))
    base = comp(base, ms23)
    # 3. Large teal/rust accent panels
    pl23 = layer(); pd23 = ImageDraw.Draw(pl23)
    pd23.rectangle([(0,0),(320,H)], fill=(0,88,100,88))
    pd23.rectangle([(880,0),(W,H)], fill=(148,44,18,78))
    base = comp(base, pl23)
    # 4. Gold face oval / medallion
    face23 = layer(); fd23 = ImageDraw.Draw(face23)
    fd23.ellipse([(440,60),(760,420)], fill=(205,168,48,35), outline=(205,168,48,160), width=6)
    for rc23 in [50,90,130,175]:
        fd23.arc([(600-rc23,240-rc23),(600+rc23,240+rc23)], 0, 360, fill=(205,168,48,40), width=2)
    base = comp(base, face23)
    return base


def img_malevich_20251224():
    """Kazimir Malevich — Christmas Eve / prompt library / structure and safety."""
    base = Image.new("RGB", (W, H), (242, 238, 224))
    # 1. Large bold black tilted square (Suprematist anchor)
    bs24 = layer()
    angle24 = 18
    cx24, cy24, s24 = W//2-50, H//2-30, 220
    pts24 = []
    for ax24, ay24 in [(-s24//2,-s24//2),(s24//2,-s24//2),(s24//2,s24//2),(-s24//2,s24//2)]:
        r24 = math.radians(angle24)
        pts24.append((cx24 + int(ax24*math.cos(r24)-ay24*math.sin(r24)),
                      cy24 + int(ax24*math.sin(r24)+ay24*math.cos(r24))))
    ImageDraw.Draw(bs24).polygon(pts24, fill=(18,18,18,235))
    base = comp(base, bs24)
    # 2. Red rectangle (diagonal)
    rr24 = layer(); rrd24 = ImageDraw.Draw(rr24)
    rr24_pts = [(80,80),(340,80),(440,260),(180,260)]
    rrd24.polygon(rr24_pts, fill=(188,28,28,220))
    base = comp(base, rr24)
    # 3. Navy bar
    nb24 = layer(); nbd24 = ImageDraw.Draw(nb24)
    nb24_pts = [(820,60),(1100,60),(1140,220),(860,220)]
    nbd24.polygon(nb24_pts, fill=(28,28,142,210))
    base = comp(base, nb24)
    # 4. Yellow accent
    ya24 = layer(); yad24 = ImageDraw.Draw(ya24)
    yad24.polygon([(140,500),(360,500),(400,580),(180,580)], fill=(220,188,0,200))
    base = comp(base, ya24)
    # 5. Small circle (Christmas star / prompt origin)
    sc24 = layer(); ImageDraw.Draw(sc24).ellipse([(320,80),(400,160)], fill=(18,18,18,220))
    base = comp(base, sc24)
    return base


def img_miro_20251201():
    """Joan Miró biomorphic style — Agent Skills / playful automation / discovery theme."""
    rng2 = Random(42)
    base = Image.new("RGB", (W, H), (22, 18, 58))  # deep indigo
    draw = ImageDraw.Draw(base)
    # 1. Bold biomorphic blobs (Miró's signature organic shapes)
    blobs = [
        (160, 180, 110, 90, (220, 40, 40, 210)),
        (420, 320, 140, 110, (40, 120, 220, 210)),
        (700, 180, 100, 80,  (240, 200, 20, 210)),
        (900, 360, 120, 95,  (220, 40, 40, 200)),
        (600, 480, 90,  70,  (40, 200, 80, 200)),
        (1060, 160, 80, 65,  (240, 200, 20, 200)),
        (280, 500, 75,  60,  (40, 120, 220, 200)),
        (820, 540, 85,  65,  (220, 40, 40, 190)),
    ]
    for cx, cy, rx, ry, col in blobs:
        bl = layer(); ImageDraw.Draw(bl).ellipse([(cx-rx,cy-ry),(cx+rx,cy+ry)], fill=col)
        base = comp(base, bl)
    # 2. Black outlines on blobs (Miró's bold black contours)
    draw2 = ImageDraw.Draw(base)
    for cx, cy, rx, ry, _ in blobs:
        draw2.arc([(cx-rx,cy-ry),(cx+rx,cy+ry)], start=0, end=360, fill=(10,10,10), width=4)
    # 3. Scattered stars (Miró's celestial dots)
    star_layer = layer(); sd = ImageDraw.Draw(star_layer)
    star_pos = [(80,80),(350,120),(550,60),(750,100),(980,80),(140,380),(460,440),
                (680,400),(1050,440),(310,300),(840,240),(1100,320)]
    for sx, sy in star_pos:
        r = rng2.randint(4, 10)
        sd.ellipse([(sx-r,sy-r),(sx+r,sy+r)], fill=(255,255,255,220))
    base = comp(base, star_layer)
    # 4. Thin connecting lines (agent skill graph)
    line_layer = layer(); ld = ImageDraw.Draw(line_layer)
    connections = [(160,180,420,320),(420,320,700,180),(700,180,900,360),
                   (280,500,600,480),(600,480,820,540),(420,320,600,480)]
    for x1,y1,x2,y2 in connections:
        ld.line([(x1,y1),(x2,y2)], fill=(255,255,255,60), width=2)
    base = comp(base, line_layer)
    return base


def img_klee_20251202():
    """Paul Klee colour-grid style — internal research survey / nuanced data theme."""
    rng2 = Random(42)
    base = Image.new("RGB", (W, H), (24, 20, 30))
    draw = ImageDraw.Draw(base)
    CELL_W, CELL_H = 75, 65
    cols_n = W // CELL_W + 1
    rows_n = H // CELL_H + 1
    warm_cool = [
        (210,75,38),(195,125,28),(75,175,58),(38,155,195),(115,55,175),
        (195,55,115),(235,195,38),(28,135,155),(175,75,155),(55,195,135),
        (215,155,58),(38,75,195),(195,95,75),(75,215,175),(155,38,115),
        (230,210,80),(50,185,220),(180,60,80),(100,220,160),(140,180,60),
    ]
    # 1. Coloured grid cells
    for row in range(rows_n):
        for col in range(cols_n):
            idx = (row * cols_n + col) % len(warm_cool)
            shade = rng2.randint(-18, 18)
            base_col = warm_cool[idx]
            c = tuple(max(0, min(255, v + shade)) for v in base_col)
            x0 = col * CELL_W; y0 = row * CELL_H
            draw.rectangle([(x0, y0), (x0 + CELL_W, y0 + CELL_H)], fill=c)
    # 2. Dark grid lines
    for x in range(0, W, CELL_W):
        draw.line([(x, 0), (x, H)], fill=(18, 14, 24), width=2)
    for y in range(0, H, CELL_H):
        draw.line([(0, y), (W, y)], fill=(18, 14, 24), width=2)
    # 3. White node circles at intersections (Klee's signature nodes)
    node_layer = layer(); nd = ImageDraw.Draw(node_layer)
    for row in range(0, rows_n, 2):
        for col in range(0, cols_n, 2):
            nx = col * CELL_W; ny = row * CELL_H
            r = rng2.randint(6, 11)
            nd.ellipse([(nx-r, ny-r), (nx+r, ny+r)], fill=(255,255,255,210))
    base = comp(base, node_layer)
    # 4. Survey data bar overlay (data research motif)
    bar_layer = layer(); bd = ImageDraw.Draw(bar_layer)
    bars_data = [(100,300,600,340,180),(100,360,450,400,130),(100,420,720,460,200)]
    for x0,y0,x1,y1,_ in bars_data:
        bd.rectangle([(x0,y0),(x1,y1)], fill=(255,255,255,45))
    base = comp(base, bar_layer)
    return base


def img_rothko_20251203():
    """Mark Rothko colour-field style — financial depth / long-form reasoning theme."""
    base = Image.new("RGB", (W, H), (16, 10, 6))
    draw = ImageDraw.Draw(base, "RGBA")
    # 1. Three hazy colour bands (classic Rothko — financial colour palette)
    bands = [
        (0,        0,        H//3+40,  (28,  62,  120)),   # deep navy top
        (H//3-40,  H//3-40,  2*H//3+40,(80,  40,  18)),    # warm amber middle
        (2*H//3-40,2*H//3-40,H,        (18,  50,  40)),    # deep teal base
    ]
    for y0, fy0, y1, col in bands:
        lb = layer()
        ImageDraw.Draw(lb).rectangle([(0, fy0),(W, y1)], fill=col+(210,))
        base = comp(base, lb)
    # 2. Luminous soft horizontal glow edges (Rothko's signature luminosity)
    for cx, cy, rw, rh, col in [
        (W//2, H//3,    540, 65, (60,  120, 220, 90)),
        (W//2, 2*H//3,  500, 60, (200, 140, 30,  90)),
        (W//2, H//2,    460, 55, (30,  140, 100, 60)),
    ]:
        for spread in [1.8, 1.4, 1.0]:
            le = layer()
            rws = int(rw * spread); rhs = int(rh * spread)
            alpha = int(45 / spread)
            ImageDraw.Draw(le).ellipse([(cx-rws, cy-rhs),(cx+rws, cy+rhs)], fill=col[:3]+(alpha,))
            base = comp(base, le)
    # 3. Fine horizontal texture lines
    for y in range(0, H, 5):
        alpha = 18 + (y % 38)
        draw.line([(0,y),(W,y)], fill=(255,255,255,alpha), width=1)
    # 4. Dark separating lines between bands
    for y in [H//3, 2*H//3]:
        ld = layer(); ImageDraw.Draw(ld).rectangle([(0, y-4),(W, y+4)], fill=(8,6,4,210))
        base = comp(base, ld)
    return base


def img_seurat_20251204():
    """Georges Seurat pointillist style — enterprise data / AWS re:Invent analytics theme."""
    rng2 = Random(42)
    base = Image.new("RGB", (W, H), (12, 16, 42))  # deep navy
    # 1. Dense pointillist dot field (thousands of tiny dots)
    dot_layer = layer()
    dd = ImageDraw.Draw(dot_layer)
    palette = [
        (255, 215, 80), (80, 180, 255), (255, 100, 60),
        (100, 230, 140), (220, 80, 200), (255, 255, 180),
        (60, 210, 210), (255, 160, 60),
    ]
    for _ in range(3200):
        x = rng2.randint(0, W)
        y = rng2.randint(0, H)
        r = rng2.randint(2, 5)
        col = rng2.choice(palette)
        alpha = rng2.randint(90, 200)
        dd.ellipse([(x-r, y-r), (x+r, y+r)], fill=col+(alpha,))
    base = comp(base, dot_layer)
    # 2. Luminous central band (enterprise spotlight)
    band = layer()
    for spread in [260, 200, 140, 80]:
        alpha = int(30 + (260 - spread) * 0.15)
        ImageDraw.Draw(band).ellipse([(W//2 - spread*2, H//2 - spread//2),
                                      (W//2 + spread*2, H//2 + spread//2)],
                                     fill=(220, 200, 120, alpha))
    base = comp(base, band)
    # 3. Bar chart silhouette (analytics motif)
    chart = layer()
    cd = ImageDraw.Draw(chart)
    bars = [(80, 480, 180, 580), (220, 400, 320, 580), (360, 320, 460, 580),
            (500, 260, 600, 580), (640, 340, 740, 580), (780, 200, 880, 580),
            (920, 280, 1020, 580), (1060, 360, 1140, 580)]
    bar_colors = [(255,215,80,120),(80,180,255,120),(255,100,60,120),(100,230,140,120),
                  (220,80,200,120),(255,215,80,120),(80,180,255,120),(255,100,60,120)]
    for (x0,y0,x1,y1), col in zip(bars, bar_colors):
        cd.rectangle([(x0,y0),(x1,y1)], fill=col)
    base = comp(base, chart)
    # 4. Pointillist border clusters
    border = layer()
    bd = ImageDraw.Draw(border)
    for _ in range(600):
        side = rng2.choice(['top', 'bottom', 'left', 'right'])
        if side == 'top':
            x, y = rng2.randint(0, W), rng2.randint(0, 60)
        elif side == 'bottom':
            x, y = rng2.randint(0, W), rng2.randint(H-60, H)
        elif side == 'left':
            x, y = rng2.randint(0, 60), rng2.randint(0, H)
        else:
            x, y = rng2.randint(W-60, W), rng2.randint(0, H)
        r = rng2.randint(2, 4)
        col = rng2.choice(palette)
        bd.ellipse([(x-r, y-r), (x+r, y+r)], fill=col+(180,))
    base = comp(base, border)
    return base


def img_calder_20251205():
    """Alexander Calder mobile style — life sciences / balance / adaptive AI theme."""
    rng2 = Random(42)
    base = Image.new("RGB", (W, H), (248, 246, 238))  # warm white
    draw = ImageDraw.Draw(base)
    RED    = (210, 40, 40)
    BLUE   = (30, 80, 200)
    YELLOW = (240, 200, 20)
    BLACK  = (20, 20, 20)
    # 1. Thin black structural arms (mobile armature)
    arms = [
        [(100, 80), (1100, 80)],
        [(200, 80), (200, 220)],
        [(600, 80), (600, 300)],
        [(1000, 80), (1000, 180)],
        [(200, 220), (500, 220)],
        [(300, 220), (300, 380)],
        [(470, 220), (470, 360)],
        [(600, 300), (850, 300)],
        [(700, 300), (700, 460)],
        [(820, 300), (820, 430)],
    ]
    for arm in arms:
        draw.line(arm, fill=BLACK, width=3)
    # 2. Primary-coloured flat shapes (Calder's signature)
    shapes = [
        ('ellipse', (130, 90), (210, 170), RED),
        ('ellipse', (940, 90), (1060, 170), BLUE),
        ('polygon', [(180, 230), (240, 230), (210, 290)], YELLOW),
        ('ellipse', (430, 220), (520, 290), RED),
        ('polygon', [(270, 390), (340, 390), (305, 455)], BLUE),
        ('ellipse', (430, 360), (510, 430), YELLOW),
        ('ellipse', (660, 460), (750, 540), RED),
        ('polygon', [(790, 430), (860, 430), (825, 500)], BLUE),
        ('ellipse', (560, 460), (640, 520), YELLOW),
    ]
    for shape in shapes:
        sl = layer()
        sd = ImageDraw.Draw(sl)
        if shape[0] == 'ellipse':
            sd.ellipse([shape[1], shape[2]], fill=shape[3]+(230,))
        elif shape[0] == 'polygon':
            sd.polygon(shape[1], fill=shape[2]+(230,))
        base = comp(base, sl)
    # 3. Faint grid lines (balance / grid reference)
    for x in range(0, W, 120):
        draw.line([(x, 0), (x, H)], fill=(200, 195, 185), width=1)
    for y in range(0, H, 100):
        draw.line([(0, y), (W, y)], fill=(200, 195, 185), width=1)
    # 4. Small accent circles (scientific data points)
    for cx, cy, r, col in [(380, 480, 18, RED), (900, 540, 14, YELLOW), (120, 520, 16, BLUE)]:
        sl = layer(); ImageDraw.Draw(sl).ellipse([(cx-r,cy-r),(cx+r,cy+r)], fill=col+(200,))
        base = comp(base, sl)
    return base


def img_mondrian_20251206():
    """Piet Mondrian grid style — Amazon Bedrock setup / structured cloud architecture theme."""
    rng2 = Random(42)
    base = Image.new("RGB", (W, H), (242, 238, 220))
    draw = ImageDraw.Draw(base)
    YELLOW = (255, 210, 0)
    RED    = (215, 38, 38)
    BLUE   = (28, 76, 196)
    BLACK  = (18, 18, 18)
    GREY   = (180, 175, 162)
    # 1. Yellow horizontal and vertical grid bands
    grid_x = [0, 90, 200, 320, 460, 580, 700, 830, 960, 1080, W]
    grid_y = [0, 70, 160, 260, 360, 450, 540, H]
    bw = 18
    for gx in grid_x[1:-1]:
        draw.rectangle([(gx-bw//2, 0), (gx+bw//2, H)], fill=YELLOW)
    for gy in grid_y[1:-1]:
        draw.rectangle([(0, gy-bw//2), (W, gy+bw//2)], fill=YELLOW)
    # 2. Coloured grid cells — architectural layout
    colored = [
        (0, 0, RED), (3, 0, BLUE), (7, 0, RED),
        (1, 2, BLUE), (5, 1, RED), (8, 2, BLUE),
        (2, 4, RED), (6, 3, GREY), (9, 1, RED),
        (4, 5, BLUE), (7, 4, RED),
    ]
    inset = bw // 2 + 2
    for ci, cj, col in colored:
        if ci < len(grid_x)-1 and cj < len(grid_y)-1:
            x0 = grid_x[ci] + inset; y0 = grid_y[cj] + inset
            x1 = grid_x[ci+1] - inset; y1 = grid_y[cj+1] - inset
            if x1 > x0 and y1 > y0:
                draw.rectangle([(x0,y0),(x1,y1)], fill=col)
    # 3. Black grid lines on top
    for gx in grid_x:
        draw.line([(gx, 0), (gx, H)], fill=BLACK, width=3)
    for gy in grid_y:
        draw.line([(0, gy), (W, gy)], fill=BLACK, width=3)
    # 4. Bold black border
    draw.rectangle([(0, 0), (W-1, H-1)], outline=BLACK, width=6)
    return base


def img_klimt_20251207():
    """Gustav Klimt gold mosaic style — regulated industries / compliance / craftsmanship theme."""
    rng2 = Random(42)
    base = Image.new("RGB", (W, H), (8, 8, 26))
    draw = ImageDraw.Draw(base)
    GOLD  = (212, 175, 55)
    GOLD2 = (255, 210, 70)
    TEAL  = (28, 145, 135)
    RUST  = (145, 48, 28)
    CREAM = (238, 218, 165)
    # 1. Background mosaic patches
    patch = 22
    for py in range(0, H, patch):
        for px in range(0, W, patch):
            v = rng2.random()
            if v < 0.22:
                c = (rng2.randint(4, 18), rng2.randint(4, 22), rng2.randint(28, 58))
            elif v < 0.38:
                c = (rng2.randint(18, 38), rng2.randint(95, 135), rng2.randint(105, 145))
            else:
                c = (rng2.randint(4, 12), rng2.randint(4, 12), rng2.randint(18, 38))
            draw.rectangle([(px, py), (px+patch, py+patch)], fill=c)
    # 2. Golden spiral
    sl = layer(); sd = ImageDraw.Draw(sl)
    cx, cy = 580, 380
    for deg in range(0, 720, 3):
        ang = math.radians(deg); r = deg * 0.42
        rx = cx + r * math.cos(ang); ry = cy + r * 0.52 * math.sin(ang)
        sd.ellipse([(rx-2, ry-2), (rx+2, ry+2)], fill=GOLD+(195,))
    base = comp(base, sl)
    # 3. Gold mosaic fragment tiles
    for _ in range(80):
        mx = rng2.randint(0, W-30); my = rng2.randint(0, H-20)
        mw = rng2.randint(12, 28); mh = rng2.randint(8, 18)
        col = rng2.choice([GOLD, GOLD2, CREAM, TEAL, RUST])
        ml = layer(); ImageDraw.Draw(ml).rectangle([(mx,my),(mx+mw,my+mh)], fill=col+(160,))
        base = comp(base, ml)
    # 4. Teal compliance-shield polygon
    shield = layer(); shd = ImageDraw.Draw(shield)
    shd.polygon([(900,80),(1100,80),(1140,240),(1000,360),(860,240)], fill=TEAL+(130,))
    base = comp(base, shield)
    # 5. Fine gold dot border
    for _ in range(300):
        bx = rng2.randint(0, W); by = rng2.choice([rng2.randint(0,30), rng2.randint(H-30,H)])
        draw.ellipse([(bx-2,by-2),(bx+2,by+2)], fill=GOLD)
    return base


def img_delaunay_20251208():
    """Robert Delaunay spectral disc style — developer tools / IDE / signal theme."""
    rng2 = Random(42)
    base = Image.new("RGB", (W, H), (10, 12, 32))  # deep dark bg
    # 1. Large overlapping spectral-ring discs
    discs = [
        (280, 280, 240, (220, 40,  40,  80)),
        (560, 200, 200, (255, 160, 20,  80)),
        (820, 300, 220, (220, 220, 20,  80)),
        (440, 440, 180, (40,  200, 80,  80)),
        (720, 460, 190, (30,  160, 220, 80)),
        (960, 180, 160, (180, 40,  220, 75)),
        (160, 500, 140, (255, 80,  120, 70)),
        (1060, 420, 150,(60,  220, 220, 70)),
    ]
    for cx, cy, r, col in discs:
        for spread in [1.0, 0.75, 0.5, 0.3]:
            rs = int(r * spread)
            alpha = int(col[3] * (1.4 - spread))
            dc = layer()
            ImageDraw.Draw(dc).ellipse([(cx-rs,cy-rs),(cx+rs,cy+rs)], fill=col[:3]+(min(255,alpha),))
            base = comp(base, dc)
    # 2. Rainbow arc (Delaunay's circular colour sequences)
    arc_layer = layer()
    ad = ImageDraw.Draw(arc_layer)
    rainbow = [(220,40,40,160),(255,140,20,160),(220,220,20,160),
               (40,200,80,160),(30,160,220,160),(180,40,220,160)]
    for i, col in enumerate(rainbow):
        rr = 320 + i*28
        ad.arc([(W//2-rr, H//2-rr), (W//2+rr, H//2+rr)],
               start=220+i*10, end=340+i*10, fill=col, width=14)
    base = comp(base, arc_layer)
    # 3. Fine radial lines from centre (signal burst)
    rl = layer(); rd = ImageDraw.Draw(rl)
    for angle_deg in range(0, 360, 20):
        ang = math.radians(angle_deg)
        x2 = W//2 + 500 * math.cos(ang)
        y2 = H//2 + 500 * math.sin(ang)
        rd.line([(W//2, H//2), (x2, y2)], fill=(255,255,255,18), width=1)
    base = comp(base, rl)
    # 4. Small white node dots (IDE connection points)
    nl = layer(); nd = ImageDraw.Draw(nl)
    nodes = [(240,200),(580,340),(820,200),(420,480),(760,460),(1000,300),(160,380),(1060,500)]
    for nx, ny in nodes:
        nd.ellipse([(nx-8,ny-8),(nx+8,ny+8)], fill=(255,255,255,200))
    base = comp(base, nl)
    return base


def img_franz_marc_20251209():
    """Franz Marc jewel-tone style — production safety / resilience / careful engineering theme."""
    rng2 = Random(42)
    base = Image.new("RGB", (W, H), (12, 36, 72))  # deep cobalt bg
    draw = ImageDraw.Draw(base)
    COBALT  = (30, 80, 180)
    EMERALD = (28, 140, 90)
    AMBER   = (220, 150, 20)
    CRIMSON = (180, 30, 45)
    VIOLET  = (100, 40, 160)
    CREAM   = (240, 225, 180)
    # 1. Jewel-toned background layer patches
    patches = [
        (0, 0, 400, 320, COBALT),
        (380, 0, 800, 260, EMERALD),
        (780, 0, W, 300, VIOLET),
        (0, 300, 350, H, EMERALD),
        (330, 250, 750, H, COBALT),
        (720, 280, W, H, AMBER),
    ]
    for x0,y0,x1,y1,col in patches:
        pl = layer()
        ImageDraw.Draw(pl).rectangle([(x0,y0),(x1,y1)], fill=col+(140,))
        base = comp(base, pl)
    # 2. Stylised animal silhouette — a leaping deer (safety / care motif)
    body = layer(); bd = ImageDraw.Draw(body)
    bd.ellipse([(500, 200), (780, 380)], fill=AMBER+(200,))  # body
    bd.ellipse([(740, 150), (820, 240)], fill=AMBER+(200,))  # head
    bd.line([(756, 152), (780, 100)], fill=AMBER+(220,), width=8)   # ear
    bd.line([(800, 152), (824, 100)], fill=AMBER+(220,), width=8)   # ear
    # legs
    for lx in [(520, 380, 490, 490), (600, 375, 575, 490),
                (680, 375, 700, 490), (760, 370, 790, 480)]:
        bd.line([(lx[0],lx[1]),(lx[2],lx[3])], fill=AMBER+(200,), width=10)
    base = comp(base, body)
    # 3. Circuit-board lines (production engineering motif)
    cl = layer(); cd = ImageDraw.Draw(cl)
    circuit_pts = [
        [(50,50),(200,50),(200,120),(380,120)],
        [(50,200),(100,200),(100,320),(260,320)],
        [(1000,80),(1100,80),(1100,200),(950,200)],
        [(900,400),(1050,400),(1050,520),(920,520)],
    ]
    for pts in circuit_pts:
        for i in range(len(pts)-1):
            cd.line([pts[i], pts[i+1]], fill=CREAM+(120,), width=2)
        for pt in pts:
            cd.ellipse([(pt[0]-5,pt[1]-5),(pt[0]+5,pt[1]+5)], fill=CREAM+(180,))
    base = comp(base, cl)
    # 4. Bold black outlines (Franz Marc's strong contour lines)
    draw.arc([(490, 190), (790, 390)], start=0, end=360, fill=(20,20,20), width=4)
    draw.arc([(730, 140), (830, 250)], start=0, end=360, fill=(20,20,20), width=4)
    return base


def img_malevich_20251210():
    """Kazimir Malevich Suprematist style — API permission model / operators / structure theme."""
    rng2 = Random(42)
    base = Image.new("RGB", (W, H), (236, 232, 218))  # cream bg
    draw = ImageDraw.Draw(base)
    BLACK = (18, 18, 18)
    RED   = (205, 32, 32)
    NAVY  = (22, 48, 130)
    GOLD  = (220, 170, 20)
    GREY  = (110, 110, 110)
    # 1. Large bold black rectangle (dominant structure)
    bl = layer(); ImageDraw.Draw(bl).rectangle([(80, 100), (480, 420)], fill=BLACK+(230,))
    base = comp(base, bl)
    # 2. Bold red tilted rectangle (operator layer)
    rl = layer(); rd = ImageDraw.Draw(rl)
    pts_r = [(420, 60), (820, 120), (780, 340), (380, 280)]
    rd.polygon(pts_r, fill=RED+(210,))
    base = comp(base, rl)
    # 3. Navy tilted rectangle (user layer)
    nl = layer(); nd = ImageDraw.Draw(nl)
    pts_n = [(700, 200), (1100, 260), (1060, 500), (660, 440)]
    nd.polygon(pts_n, fill=NAVY+(200,))
    base = comp(base, nl)
    # 4. Gold horizontal bar (Anthropic base / foundation)
    gl = layer(); ImageDraw.Draw(gl).rectangle([(0, 520), (W, 590)], fill=GOLD+(210,))
    base = comp(base, gl)
    # 5. Small grey rectangle (permission intersect zone)
    grl = layer(); ImageDraw.Draw(grl).rectangle([(550, 280), (740, 400)], fill=GREY+(180,))
    base = comp(base, grl)
    # 6. White circle (user trust token)
    wc = layer(); ImageDraw.Draw(wc).ellipse([(940, 80), (1060, 200)], fill=(255,255,255,230))
    base = comp(base, wc)
    return base


def img_leger_20251211():
    """Fernand Léger industrial style — MCP infrastructure & Accenture partnership theme."""
    rng2 = Random(42)
    base = Image.new("RGB", (W, H), (14, 16, 22))
    draw = ImageDraw.Draw(base)
    # 1. Industrial pipe horizontals
    for y in [120, 220, 360, 470, 560]:
        col = rng2.choice([(220,60,40),(40,120,220),(30,190,80),(220,180,30)])
        draw.rectangle([(0, y-16), (W, y+16)], fill=col)
        draw.rectangle([(0, y-18), (W, y-14)], fill=(0,0,0))
        draw.rectangle([(0, y+14), (W, y+18)], fill=(0,0,0))
    # 2. Bold vertical columns
    for x in [180, 480, 780, 1040]:
        col = rng2.choice([(200,50,30),(30,100,200),(180,160,20)])
        lv = layer(); ImageDraw.Draw(lv).rectangle([(x-28,0),(x+28,H)], fill=col+(200,))
        base = comp(base, lv)
    # 3. Bold mechanical circle joints
    for cx, cy, r in [(180,120,44),(480,360,52),(780,220,38),(1040,470,46),(600,560,34)]:
        lc = layer(); d = ImageDraw.Draw(lc)
        d.ellipse([(cx-r,cy-r),(cx+r,cy+r)], fill=(240,240,240,230))
        d.ellipse([(cx-r//2,cy-r//2),(cx+r//2,cy+r//2)], fill=(14,16,22,230))
        base = comp(base, lc)
    # 4. Gear-like notched rectangle (flat mechanical)
    gx, gy = 860, 80
    lg = layer(); dg = ImageDraw.Draw(lg)
    dg.rectangle([(gx, gy),(gx+280, gy+180)], fill=(220,60,40,210))
    for nx in range(gx, gx+280, 40):
        dg.rectangle([(nx, gy-18),(nx+20, gy+8)], fill=(220,60,40,200))
        dg.rectangle([(nx, gy+172),(nx+20, gy+198)], fill=(220,60,40,200))
    base = comp(base, lg)
    # 5. Black outline grid overlay (Léger's bold outlines)
    for x in range(0, W, 80):
        draw.line([(x,0),(x,H)], fill=(0,0,0), width=2)
    for y in range(0, H, 80):
        draw.line([(0,y),(W,y)], fill=(0,0,0), width=2)
    return base


def img_lissitzky_20251212():
    """El Lissitzky Constructivist style — MCP developer guide / tooling theme."""
    rng2 = Random(42)
    base = Image.new("RGB", (W, H), (245, 240, 228))
    draw = ImageDraw.Draw(base)
    # 1. Bold diagonal red bars
    for i in range(5):
        x0 = rng2.randint(-100, 800)
        y0 = rng2.randint(-80, 400)
        lr = layer(); dr = ImageDraw.Draw(lr)
        pts = [(x0,y0),(x0+260,y0),(x0+340,y0+90),(x0+80,y0+90)]
        dr.polygon(pts, fill=(200,28,28,220))
        base = comp(base, lr)
    # 2. Black geometric bars (vertical + horizontal)
    for x in [120, 420, 740, 1050]:
        draw.rectangle([(x-12, 0),(x+12, H)], fill=(20,20,20))
    for y in [80, 240, 440]:
        draw.rectangle([(0, y-10),(W, y+10)], fill=(20,20,20))
    # 3. Large red circle (Lissitzky's proun circle)
    lcirc = layer(); ImageDraw.Draw(lcirc).ellipse([(820,80),(1100,360)], fill=(200,28,28,180))
    base = comp(base, lcirc)
    # 4. White rectangle cutting through red
    lw = layer(); ImageDraw.Draw(lw).rectangle([(870,160),(1050,280)], fill=(245,240,228,240))
    base = comp(base, lw)
    # 5. Small black squares (constructivist nodes)
    for sx, sy in [(160,300),(460,480),(780,520),(1080,420),(340,160)]:
        draw.rectangle([(sx-18,sy-18),(sx+18,sy+18)], fill=(20,20,20))
    return base


def img_klee_20251213():
    """Paul Klee grid style — Claude Code in Slack / agent network theme."""
    rng2 = Random(42)
    base = Image.new("RGB", (W, H), (28, 24, 34))
    draw = ImageDraw.Draw(base)
    CELL_W, CELL_H = 80, 70
    cols_grid = W // CELL_W + 1
    rows_grid = H // CELL_H + 1
    warm_cool = [
        (220,80,40),(200,130,30),(80,180,60),(40,160,200),(120,60,180),
        (200,60,120),(240,200,40),(30,140,160),(180,80,160),(60,200,140),
        (220,160,60),(40,80,200),(200,100,80),(80,220,180),(160,40,120),
    ]
    # 1. Colour grid cells
    for row in range(rows_grid):
        for col in range(cols_grid):
            colour = warm_cool[rng2.randint(0, len(warm_cool)-1)]
            alpha = rng2.randint(140, 220)
            lc = layer()
            x0, y0 = col*CELL_W, row*CELL_H
            ImageDraw.Draw(lc).rectangle([(x0+2,y0+2),(x0+CELL_W-2,y0+CELL_H-2)], fill=colour+(alpha,))
            base = comp(base, lc)
    # 2. Dark grid lines
    for x in range(0, W, CELL_W):
        draw.line([(x,0),(x,H)], fill=(28,24,34), width=3)
    for y in range(0, H, CELL_H):
        draw.line([(0,y),(W,y)], fill=(28,24,34), width=3)
    # 3. White node circles at grid intersections (selected)
    node_positions = [(rng2.randint(1,cols_grid-1)*CELL_W, rng2.randint(1,rows_grid-1)*CELL_H) for _ in range(18)]
    for nx, ny in node_positions:
        ln = layer(); ImageDraw.Draw(ln).ellipse([(nx-10,ny-10),(nx+10,ny+10)], fill=(255,255,255,220))
        base = comp(base, ln)
    # 4. Connecting lines between nodes (agent links)
    for i in range(len(node_positions)-1):
        x0,y0 = node_positions[i]; x1,y1 = node_positions[i+1]
        ll = layer(); ImageDraw.Draw(ll).line([(x0,y0),(x1,y1)], fill=(255,255,255,80), width=2)
        base = comp(base, ll)
    return base


def img_kandinsky_20251214():
    """Wassily Kandinsky 'Composition' style — extended thinking / reasoning theme."""
    rng2 = Random(42)
    base = Image.new("RGB", (W, H), (18, 34, 72))
    draw = ImageDraw.Draw(base)
    # 1. Diagonal grid lines
    for i in range(-10, 20):
        x = i * 80
        draw.line([(x, 0),(x+H, H)], fill=(255,255,255,30), width=1)
        draw.line([(x, 0),(x-H, H)], fill=(255,255,255,30), width=1)
    # 2. Large primary circles
    for cx, cy, r, col in [
        (200, 200, 120, (220,60,40,180)),
        (700, 150, 90, (40,140,220,160)),
        (1000, 380, 110, (220,180,30,170)),
        (400, 480, 75, (40,180,100,160)),
    ]:
        lc = layer(); ImageDraw.Draw(lc).ellipse([(cx-r,cy-r),(cx+r,cy+r)], fill=col)
        base = comp(base, lc)
    # 3. Bold triangles (reasoning angles)
    for pts, col in [
        ([(580,80),(720,80),(650,200)], (220,60,40,200)),
        ([(900,440),(1100,440),(1000,280)], (40,140,220,200)),
        ([(60,400),(180,400),(120,550)], (220,180,30,200)),
    ]:
        lt = layer(); ImageDraw.Draw(lt).polygon(pts, fill=col)
        base = comp(base, lt)
    # 4. Black arcs (compositional rhythm)
    for cx, cy, r in [(400,300,160),(800,480,120),(150,120,80)]:
        la = layer(); ImageDraw.Draw(la).arc([(cx-r,cy-r),(cx+r,cy+r)], 30, 270, fill=(0,0,0,180), width=8)
        base = comp(base, la)
    # 5. Small accent circles (thought nodes)
    for _ in range(22):
        ax = rng2.randint(40, W-40); ay = rng2.randint(40, H-40)
        ar = rng2.randint(6, 18)
        col = rng2.choice([(220,60,40),(40,140,220),(220,180,30),(255,255,255)])
        ls = layer(); ImageDraw.Draw(ls).ellipse([(ax-ar,ay-ar),(ax+ar,ay+ar)], fill=col+(200,))
        base = comp(base, ls)
    return base


def img_balla_20251215():
    """Giacomo Balla Futurist style — enterprise partnerships / momentum theme."""
    rng2 = Random(42)
    base = Image.new("RGB", (W, H), (10, 10, 14))
    VPX, VPY = W // 2, H // 2
    # 1. Radiating coloured planes from VP
    colours = [
        (220,60,40),(240,180,30),(40,200,80),(40,120,220),(180,40,200),
        (220,120,30),(30,200,180),(200,40,100),(240,220,40),(60,160,240),
    ]
    for i, col in enumerate(colours):
        angle = i * (360 / len(colours))
        rad = math.radians(angle)
        spread = math.radians(18)
        r1 = math.radians(angle - 9)
        r2 = math.radians(angle + 9)
        ex1 = int(VPX + math.cos(r1) * 900)
        ey1 = int(VPY + math.sin(r1) * 900)
        ex2 = int(VPX + math.cos(r2) * 900)
        ey2 = int(VPY + math.sin(r2) * 900)
        lp = layer()
        ImageDraw.Draw(lp).polygon([(VPX,VPY),(ex1,ey1),(ex2,ey2)], fill=col+(160,))
        base = comp(base, lp)
    # 2. Motion lines (speed streaks)
    for _ in range(30):
        sx = rng2.randint(0, W); sy = rng2.randint(0, H)
        angle_m = math.atan2(sy - VPY, sx - VPX)
        length = rng2.randint(60, 180)
        ex = sx + int(math.cos(angle_m) * length)
        ey = sy + int(math.sin(angle_m) * length)
        col_m = rng2.choice(colours)
        lm = layer(); ImageDraw.Draw(lm).line([(sx,sy),(ex,ey)], fill=col_m+(120,), width=rng2.randint(2,5))
        base = comp(base, lm)
    # 3. Bright central burst
    for r in [80, 55, 32, 14]:
        alpha = 100 + (80 - r) * 2
        lb = layer()
        ImageDraw.Draw(lb).ellipse([(VPX-r,VPY-r),(VPX+r,VPY+r)], fill=(255,255,255,min(255,alpha)))
        base = comp(base, lb)
    # 4. Secondary velocity nodes
    for nx, ny in [(300,180),(900,200),(250,460),(960,430),(500,540)]:
        ln = layer(); ImageDraw.Draw(ln).ellipse([(nx-22,ny-22),(nx+22,ny+22)], fill=(240,200,30,180))
        base = comp(base, ln)
    return base


def img_rothko_20251216():
    """Mark Rothko Colour Field style — Dario Amodei / DealBook / AI investment depth theme."""
    base = Image.new("RGB", (W, H), (20, 12, 8))
    draw = ImageDraw.Draw(base, "RGBA")
    # 1. Three hazy colour bands (classic Rothko)
    bands = [
        (0,        0,        H//3+30,  (140, 30,  20)),    # deep burgundy top
        (H//3-30,  H//3-30,  2*H//3+30,(70,  50,  120)),   # indigo middle
        (2*H//3-30,2*H//3-30,H,        (180, 100, 20)),    # amber base
    ]
    for y0, fy0, y1, col in bands:
        lb = layer()
        ImageDraw.Draw(lb).rectangle([(0, fy0),(W, y1)], fill=col+(200,))
        base = comp(base, lb)
    # 2. Luminous soft edges (Rothko's glow)
    for cx, cy, rw, rh, col in [
        (W//2, H//3,    500, 60, (220, 60, 40, 80)),
        (W//2, 2*H//3,  480, 55, (220, 150, 30, 80)),
        (W//2, H//2,    420, 50, (150, 80, 200, 60)),
    ]:
        for spread in [1.8, 1.4, 1.0]:
            le = layer()
            rw_s = int(rw * spread); rh_s = int(rh * spread)
            alpha = int(40 / spread)
            ImageDraw.Draw(le).ellipse([(cx-rw_s, cy-rh_s),(cx+rw_s, cy+rh_s)], fill=col[:3]+(alpha,))
            base = comp(base, le)
    # 3. Fine horizontal texture lines (Rothko's brushstroke texture)
    for y in range(0, H, 6):
        alpha = 20 + (y % 40)
        draw.line([(0,y),(W,y)], fill=(255,255,255,alpha), width=1)
    # 4. Dark separating lines between bands
    for y in [H//3, 2*H//3]:
        ld = layer(); ImageDraw.Draw(ld).rectangle([(0, y-3),(W, y+3)], fill=(10,8,6,200))
        base = comp(base, ld)
    return base


def img_moholy_20251217():
    """László Moholy-Nagy Bauhaus style — structured outputs / transparency theme."""
    rng2 = Random(42)
    base = Image.new("RGB", (W, H), (248, 246, 240))
    # 1. Large overlapping translucent circles (primary colours)
    circle_specs = [
        (280, 220, 200, (220, 40,  40,  80)),
        (600, 180, 180, (30,  80,  200, 80)),
        (900, 300, 220, (220, 180, 30,  80)),
        (400, 420, 160, (30,  180, 80,  80)),
        (750, 460, 190, (180, 40,  180, 70)),
    ]
    for cx, cy, r, col in circle_specs:
        lc = layer(); ImageDraw.Draw(lc).ellipse([(cx-r,cy-r),(cx+r,cy+r)], fill=col)
        base = comp(base, lc)
    # 2. Overlapping translucent rectangles
    rect_specs = [
        (100, 80,  550, 380, (30,  80,  200, 50)),
        (650, 150, 1150, 480,(220, 40,  40,  50)),
        (200, 350, 800,  580,(220, 180, 30,  50)),
    ]
    for x0,y0,x1,y1,col in rect_specs:
        lr = layer(); ImageDraw.Draw(lr).rectangle([(x0,y0),(x1,y1)], fill=col)
        base = comp(base, lr)
    # 3. Black structural lines (Bauhaus grid)
    draw = ImageDraw.Draw(base)
    for x in [200, 550, 900]:
        draw.line([(x,0),(x,H)], fill=(20,20,20), width=3)
    for y in [160, 340, 500]:
        draw.line([(0,y),(W,y)], fill=(20,20,20), width=3)
    # 4. Small primary accent dots
    for _ in range(20):
        ax = rng2.randint(50, W-50); ay = rng2.randint(50, H-50)
        col = rng2.choice([(220,40,40),(30,80,200),(220,180,30),(30,180,80)])
        la = layer(); ImageDraw.Draw(la).ellipse([(ax-8,ay-8),(ax+8,ay+8)], fill=col+(220,))
        base = comp(base, la)
    return base


def img_seurat_20260402():
    """Georges Seurat pointillist style — user sentiment data / observability theme."""
    base = Image.new("RGB", (W, H), (10, 14, 40))   # deep midnight navy

    draw = ImageDraw.Draw(base)

    # 1. Background dot field — low-saturation cool scatter across the full canvas
    for _ in range(4000):
        x = rng.randint(0, W)
        y = rng.randint(0, H)
        r = rng.randint(1, 3)
        b = rng.randint(25, 70)
        draw.ellipse([(x-r, y-r), (x+r, y+r)], fill=(b-10, b, b+30))

    # 2. Sentiment heat zones — warm-to-cool gradient blobs representing data clusters
    heat_zones = [
        # (cx, cy, radius, inner_colour, outer_colour) — warm = frustration, cool = satisfaction
        (220,  160, 160, (255,  60,  30, 220), (255, 120,  50, 100)),   # hot frustration zone
        (580,  420, 140, (255, 180,  20, 200), (255, 220,  80,  80)),   # medium tension zone
        (950,  200, 170, (30,  160, 255, 200), ( 80, 220, 255, 100)),   # cool satisfied zone
        (800,  490, 130, (40,  200,  80, 190), (100, 240, 140,  80)),   # positive zone
        (350,  500, 110, (200,  30, 200, 180), (240, 100, 240,  90)),   # anomaly / edge case
        (1080, 410, 100, (255, 100,  20, 170), (255, 160,  80,  70)),   # secondary frustration
    ]
    for cx, cy, radius, ic, oc in heat_zones:
        # Outer halo — thousands of tiny dots densifying toward centre
        for _ in range(800):
            angle = rng.uniform(0, 2 * math.pi)
            dist = rng.uniform(0, radius)
            dx = int(cx + dist * math.cos(angle))
            dy = int(cy + dist * math.sin(angle))
            dr = rng.randint(1, 4)
            # Interpolate colour from outer to inner based on proximity
            t = dist / radius
            r_c = int(oc[0] * t + ic[0] * (1 - t))
            g_c = int(oc[1] * t + ic[1] * (1 - t))
            b_c = int(oc[2] * t + ic[2] * (1 - t))
            alpha = int((oc[3] * t + ic[3] * (1 - t)) * (1 - dist / radius * 0.6))
            hl = layer(); ImageDraw.Draw(hl).ellipse([(dx-dr, dy-dr), (dx+dr, dy+dr)],
                                                      fill=(r_c, g_c, b_c, alpha))
            base = comp(base, hl)

    # 3. Signal lines — fine dotted trails connecting the heat zones (data flow)
    connections = [(0, 2), (1, 3), (0, 1), (2, 4), (3, 5)]
    for i, j in connections:
        ax, ay = heat_zones[i][0], heat_zones[i][1]
        bx, by = heat_zones[j][0], heat_zones[j][1]
        sl = layer(); sd = ImageDraw.Draw(sl)
        for step in range(120):
            t = step / 119
            mx = int(ax + (bx - ax) * t)
            my = int(ay + (by - ay) * t)
            dr = rng.randint(1, 3)
            alpha = int(120 * math.sin(math.pi * t))
            sd.ellipse([(mx-dr, my-dr), (mx+dr, my+dr)], fill=(200, 220, 255, alpha))
        base = comp(base, sl)

    # 4. Foreground spectral accent dots — vivid pinpoints across the whole image
    spectral = [
        (255, 50,  50), (255, 140,  0), (240, 230,  0),
        (50,  220, 80), (50,  140, 255), (200, 60,  255),
    ]
    fl = layer(); fd = ImageDraw.Draw(fl)
    for _ in range(500):
        fx = rng.randint(0, W); fy = rng.randint(0, H)
        fr = rng.randint(2, 5)
        col = rng.choice(spectral)
        fd.ellipse([(fx-fr, fy-fr), (fx+fr, fy+fr)], fill=(col[0], col[1], col[2], 160))
    base = comp(base, fl)

    return base


def img_leger_20260403():
    """Fernand Leger mechanical/industrial style — economic data & market growth theme."""
    base = Image.new("RGB", (W, H), (22, 22, 28))   # near-black charcoal

    # 1. Layered background bands suggesting industrial structure
    bl = layer()
    bd = ImageDraw.Draw(bl)
    bd.rectangle([(0, 0), (W, 180)], fill=(44, 44, 54, 255))
    bd.rectangle([(0, 450), (W, H)], fill=(38, 38, 48, 255))
    base = comp(base, bl)

    # 2. Large mechanical circles in Leger's flat primary palette
    circles = [
        (200,  300, 210, (220,  40,  40, 225)),   # large red
        (600,  160, 150, (235, 200,   0, 210)),   # gold/yellow
        (980,  350, 190, (30,  100, 220, 220)),   # deep blue
        (780,  100,  80, (220,  40,  40, 190)),   # small red
        (360,  490, 100, (235, 200,   0, 170)),   # small yellow
        (1100, 220, 115, (30,  100, 220, 185)),   # small blue
        (500,  360,  60, (220, 220, 220, 160)),   # white accent
    ]
    for cx, cy, r, col in circles:
        cl = layer()
        cd = ImageDraw.Draw(cl)
        cd.ellipse([(cx-r, cy-r), (cx+r, cy+r)], fill=col, outline=(0,0,0,255), width=9)
        cd.ellipse([(cx-r//3, cy-r//2), (cx+r//5, cy-r//4)],
                   fill=(255, 255, 255, 90))
        base = comp(base, cl)

    # 3. Structural pipe bars — horizontal + vertical in primary colours
    pipes = [
        (430,  80,  480, 570, (22,  22,  28, 255), 10),   # dark vertical spine
        (0,   290, 1200, 345, (220,  40,  40, 210),  9),   # red horizontal beam
        (650,  50,  700, 630, (235, 200,   0, 190),  9),   # yellow vertical
        (0,   480, 1100, 525, (30,  100, 220, 195),  8),   # blue lower beam
        (860,  10,  910, 420, (22,  22,  28, 255),  10),   # dark right spine
    ]
    for x0, y0, x1, y1, col, w in pipes:
        pl = layer()
        pd = ImageDraw.Draw(pl)
        pd.rectangle([(x0, y0), (x1, y1)], fill=col, outline=(0,0,0,255), width=w)
        base = comp(base, pl)

    # 4. Chart-like rising bar columns — nod to economic data theme
    col_data = [
        (80,  400, 140, 560, (220,  40,  40, 170)),
        (160, 340, 220, 560, (235, 200,   0, 160)),
        (240, 290, 300, 560, (30,  100, 220, 165)),
        (320, 240, 380, 560, (220,  40,  40, 150)),
        (400, 200, 460, 560, (235, 200,   0, 155)),
    ]
    for x0, y0, x1, y1, col in col_data:
        bl2 = layer()
        bd2 = ImageDraw.Draw(bl2)
        bd2.rectangle([(x0, y0), (x1, y1)], fill=col, outline=(0,0,0,200), width=4)
        base = comp(base, bl2)

    # 5. Machine-bolt grid dots — Leger's industrial texture
    dl = layer()
    dd = ImageDraw.Draw(dl)
    for gx in range(70, W, 130):
        for gy in range(70, H, 130):
            r = 9
            dd.ellipse([(gx-r, gy-r), (gx+r, gy+r)],
                       fill=(195, 190, 178, 130), outline=(0,0,0,190), width=3)
    base = comp(base, dl)

    return base


def img_lissitzky_20260404():
    """El Lissitzky Constructivist style — developer toolkit / API features theme."""
    rng2 = Random(42)
    base = Image.new("RGB", (W, H), (242, 238, 224))   # warm cream bg

    # 1. Bold diagonal red parallelogram bars (Constructivist energy)
    for i in range(6):
        x0 = rng2.randint(-80, 900)
        y0 = rng2.randint(-60, 500)
        lr = layer(); dr = ImageDraw.Draw(lr)
        pts = [(x0, y0), (x0 + 220, y0), (x0 + 290, y0 + 80), (x0 + 70, y0 + 80)]
        dr.polygon(pts, fill=(195, 24, 24, 210))
        base = comp(base, lr)

    # 2. Black structural bars (vertical + horizontal grid spine)
    draw = ImageDraw.Draw(base)
    for x in [100, 380, 700, 1020]:
        draw.rectangle([(x - 10, 0), (x + 10, H)], fill=(18, 18, 18))
    for y in [60, 200, 390, 560]:
        draw.rectangle([(0, y - 8), (W, y + 8)], fill=(18, 18, 18))

    # 3. Large Proun circle — red semi-transparent
    lcirc = layer()
    ImageDraw.Draw(lcirc).ellipse([(780, 60), (1120, 400)], fill=(195, 24, 24, 175))
    base = comp(base, lcirc)

    # 4. White rectangle punched through the red circle (negative-space effect)
    lw = layer()
    ImageDraw.Draw(lw).rectangle([(840, 140), (1060, 320)], fill=(242, 238, 224, 245))
    base = comp(base, lw)

    # 5. Small constructivist node squares at grid intersections
    draw = ImageDraw.Draw(base)
    nodes = [(110, 210), (390, 65), (710, 400), (390, 395), (110, 565), (710, 205)]
    for nx, ny in nodes:
        draw.rectangle([(nx - 16, ny - 16), (nx + 16, ny + 16)], fill=(18, 18, 18))

    # 6. Accent yellow rectangles (Constructivist third colour)
    ly = layer()
    yd = ImageDraw.Draw(ly)
    yd.rectangle([(160, 410), (340, 450)], fill=(230, 190, 0, 200))
    yd.rectangle([(450, 90), (660, 125)], fill=(230, 190, 0, 190))
    base = comp(base, ly)

    return base


def img_klimt_20260405():
    """Gustav Klimt — biotech acquisition + billing policy + intricate molecular life-sciences theme."""
    base = Image.new("RGB", (W, H), (10, 6, 18))   # near-black deep violet bg

    # 1. Dense gold spiral field — Klimt's signature tessellated mosaic
    sl = layer()
    sd = ImageDraw.Draw(sl)
    for _ in range(400):
        sx = rng.randint(0, W)
        sy = rng.randint(0, H)
        sr = rng.randint(2, 8)
        alpha = rng.randint(60, 190)
        sd.ellipse([(sx - sr, sy - sr), (sx + sr, sy + sr)], fill=(212, 160, 28, alpha))
    base = comp(base, sl)

    # 2. Large central oval form — double-helix inspired, Klimt portrait silhouette
    ol = layer()
    od = ImageDraw.Draw(ol)
    od.ellipse([(300, 40), (900, 500)], fill=(26, 14, 8, 220), outline=(212, 160, 28, 255), width=8)
    base = comp(base, ol)

    # 3. Teal molecular ring structures — biotech theme
    rl = layer()
    rd = ImageDraw.Draw(rl)
    ring_centers = [(600, 260), (420, 140), (780, 380), (480, 380), (720, 140)]
    for rx, ry in ring_centers:
        r_outer = rng.randint(48, 72)
        r_inner = r_outer - 18
        rd.ellipse([(rx - r_outer, ry - r_outer), (rx + r_outer, ry + r_outer)],
                   fill=(22, 118, 108, 140), outline=(38, 200, 180, 200), width=4)
        rd.ellipse([(rx - r_inner, ry - r_inner), (rx + r_inner, ry + r_inner)],
                   fill=(10, 6, 18, 180))
    base = comp(base, rl)

    # 4. Gold mosaic fragment rectangles — Klimt's decorative surface
    ml = layer()
    md = ImageDraw.Draw(ml)
    fragments = [
        (40,  60, 180, 150,  (212, 160, 28, 170)),
        (1020, 80, 1160, 200, (38, 200, 180, 150)),
        (60,  460, 220, 570,  (190, 70, 18, 155)),
        (1000, 410, 1180, 520, (212, 160, 28, 140)),
        (180, 560, 380, 620,  (38, 200, 180, 130)),
        (900, 530, 1100, 610,  (190, 70, 18, 130)),
        (50,  260, 160, 360,  (212, 160, 28, 130)),
        (1050, 260, 1180, 380, (38, 200, 180, 120)),
    ]
    for px0, py0, px1, py1, col in fragments:
        md.rectangle([(px0, py0), (px1, py1)], fill=col)
    base = comp(base, ml)

    # 5. Rust/copper accent spiral arcs — molecular bond lines
    al = layer()
    ad = ImageDraw.Draw(al)
    for i in range(12):
        cx, cy = 600, 270
        r_arc = 80 + i * 22
        a_start = i * 30
        ad.arc([(cx - r_arc, cy - r_arc), (cx + r_arc, cy + r_arc)],
               start=a_start, end=a_start + 90,
               fill=(212, 160, 28, max(30, 180 - i * 12)), width=3)
    base = comp(base, al)

    # 6. Small tesserae dots — teal, rust, gold scatter
    dl = layer()
    dd = ImageDraw.Draw(dl)
    tesserae = [(212, 160, 28, 210), (38, 200, 180, 200), (190, 70, 18, 200)]
    for _ in range(120):
        dx = rng.randint(0, W)
        dy = rng.randint(0, H)
        dr = rng.randint(3, 9)
        col = tesserae[rng.randint(0, 2)]
        dd.ellipse([(dx - dr, dy - dr), (dx + dr, dy + dr)], fill=col)
    base = comp(base, dl)

    return base


def img_franz_marc_20260406():
    """Franz Marc — rich jewel tones, organic neural forms — AI emotion concepts / interpretability theme."""
    # Deep cobalt background — Franz Marc's signature jewel-tone darkness
    base = Image.new("RGB", (W, H), (14, 26, 88))

    # 1. Large emerald form — lower left, organic blob (the "grounding" emotion mass)
    g1 = layer()
    g1d = ImageDraw.Draw(g1)
    g1d.ellipse([(-80, 300), (480, 680)], fill=(18, 148, 72, 200))
    base = comp(base, g1)

    # 2. Deep crimson arc — upper right (passion / distress vector)
    r1 = layer()
    r1d = ImageDraw.Draw(r1)
    r1d.ellipse([(760, -80), (1280, 400)], fill=(190, 24, 44, 185))
    base = comp(base, r1)

    # 3. Violet sweeping wedge — upper left (mystery / internal state depth)
    v1 = layer()
    v1d = ImageDraw.Draw(v1)
    v1d.polygon([(0, 0), (460, 0), (320, 440), (0, 360)], fill=(88, 16, 168, 155))
    base = comp(base, v1)

    # 4. Amber/gold central diagonal — the causal connection / steering beam
    a1 = layer()
    a1d = ImageDraw.Draw(a1)
    a1d.polygon([(260, 590), (680, 60), (880, 110), (460, 640)], fill=(210, 162, 18, 165))
    base = comp(base, a1)

    # 5. Teal overlapping ellipse — mid-right (balance / measured response)
    t1 = layer()
    t1d = ImageDraw.Draw(t1)
    t1d.ellipse([(650, 260), (1100, 620)], fill=(0, 152, 172, 145))
    base = comp(base, t1)

    # 6. Neural network node scatter — 171 emotion concepts as jewel circles
    jewel_cols = [
        (220, 55, 55, 215), (28, 195, 95, 210), (235, 182, 10, 215),
        (55, 75, 215, 205), (195, 75, 178, 205), (0, 195, 195, 190),
        (235, 125, 25, 215), (75, 35, 195, 205), (255, 200, 80, 200),
    ]
    node_positions = [
        (148, 130), (328, 215), (505, 335), (625, 475), (808, 175),
        (972, 395), (1092, 135), (195, 515), (448, 152), (748, 535),
        (1032, 512), (568, 78), (868, 342), (292, 385), (688, 258),
        (1142, 295), (98, 392), (428, 545), (948, 78), (180, 258),
        (375, 475), (820, 58), (540, 525), (1010, 228), (720, 408),
    ]
    radii_nodes = [20, 14, 26, 16, 22, 12, 18, 24, 10, 16, 20, 14, 18, 12, 22, 16, 10, 14, 18, 20, 14, 18, 12, 16, 22]
    for i, (px, py) in enumerate(node_positions):
        col = jewel_cols[i % len(jewel_cols)]
        r = radii_nodes[i % len(radii_nodes)]
        nl = layer()
        nd = ImageDraw.Draw(nl)
        nd.ellipse([(px - r, py - r), (px + r, py + r)], fill=col, outline=(8, 8, 20, 200), width=2)
        base = comp(base, nl)

    # 7. Bold black contour outlines — Franz Marc's defining linear language
    ol = layer()
    od = ImageDraw.Draw(ol)
    od.ellipse([(-80, 300), (480, 680)], outline=(6, 6, 18, 255), width=7)
    od.ellipse([(760, -80), (1280, 400)], outline=(6, 6, 18, 255), width=7)
    od.ellipse([(650, 260), (1100, 620)], outline=(6, 6, 18, 255), width=5)
    base = comp(base, ol)

    # 8. Luminous white highlight edges — Franz Marc's glow at form intersections
    hl = layer()
    hd = ImageDraw.Draw(hl)
    hd.line([(310, 75), (510, 230)], fill=(255, 255, 255, 95), width=3)
    hd.line([(690, 95), (810, 275)], fill=(255, 255, 255, 80), width=2)
    hd.line([(195, 295), (365, 435)], fill=(255, 255, 255, 70), width=2)
    hd.line([(890, 195), (1040, 355)], fill=(255, 255, 255, 90), width=3)
    hd.line([(480, 440), (680, 300)], fill=(255, 255, 255, 60), width=2)
    base = comp(base, hl)

    return base


def img_malevich_20260410():
    """Kazimir Malevich — Advisor Tool beta + Claude Code security fix + Bedrock API — structure, safety, absolutes."""
    base = Image.new("RGB", (W, H), (240, 236, 220))  # cream bg

    # 1. Large tilted black square — Suprematist anchor (dual-model intelligence)
    bl = layer()
    bd = ImageDraw.Draw(bl)
    cx, cy, s = 560, 260, 210
    sq_pts = [
        (cx - s, cy - 25), (cx + 25, cy - s),
        (cx + s, cy + 25), (cx - 25, cy + s),
    ]
    bd.polygon(sq_pts, fill=(16, 16, 16, 255))
    base = comp(base, bl)

    # 2. Bold red rectangle — primary accent (security patch urgency)
    rl = layer()
    rd = ImageDraw.Draw(rl)
    rd.rectangle([(830, 60), (1160, 200)], fill=(208, 24, 24, 245))
    base = comp(base, rl)

    # 3. Navy elongated diagonal shape — Bedrock infrastructure
    nl = layer()
    nd = ImageDraw.Draw(nl)
    nd.polygon([(60, 490), (310, 420), (400, 590), (150, 625)], fill=(22, 36, 115, 235))
    base = comp(base, nl)

    # 4. Yellow diagonal bar — executor speed / cost optimisation
    yl = layer()
    yd = ImageDraw.Draw(yl)
    yd.polygon([(680, 470), (1180, 390), (1182, 435), (682, 515)], fill=(232, 190, 0, 225))
    base = comp(base, yl)

    # 5. Small white circle — floating Suprematist element (advisor guidance node)
    wl = layer()
    wd = ImageDraw.Draw(wl)
    wd.ellipse([(140, 72), (276, 208)], fill=(240, 236, 220, 245),
               outline=(16, 16, 16, 200), width=4)
    base = comp(base, wl)

    # 6. Thin red vertical bar — right structural rule
    vl = layer()
    vd = ImageDraw.Draw(vl)
    vd.rectangle([(1050, 240), (1076, 580)], fill=(208, 24, 24, 180))
    base = comp(base, vl)

    # 7. Small black rectangle — grounding element bottom-right
    gr = layer()
    gd = ImageDraw.Draw(gr)
    gd.rectangle([(900, 510), (1140, 560)], fill=(16, 16, 16, 200))
    base = comp(base, gr)

    return base


def img_mondrian_20260411():
    """Piet Mondrian Broadway Boogie Woogie style — Claude for Word + enterprise compute theme."""
    base = Image.new("RGB", (W, H), (245, 241, 228))
    draw = ImageDraw.Draw(base)

    YELLOW = (255, 210, 0)
    RED    = (214, 36, 36)
    BLUE   = (26, 72, 192)
    BLACK  = (18, 18, 18)
    BW     = 12   # grid line half-width

    # 1. Vertical dividers — evoke document columns and a sidebar
    vx = [0, 260, 520, 680, 860, 1060, W]
    for x in vx[1:-1]:
        draw.rectangle([(x - BW // 2, 0), (x + BW // 2, H)], fill=BLACK)

    # 2. Horizontal dividers — evoke document rows / section breaks
    hy = [0, 120, 260, 390, 510, H]
    for y in hy[1:-1]:
        draw.rectangle([(0, y - BW // 2), (W, y + BW // 2)], fill=BLACK)

    # 3. Coloured cell fills — primary Mondrian palette
    inset = BW // 2 + 3
    coloured = [
        # (col_idx, row_idx, colour)  — large blocks suggesting document/sidebar regions
        (0, 0, BLUE),    # tall left blue column — the AI sidebar
        (0, 1, BLUE),
        (0, 2, BLUE),
        (1, 0, YELLOW),  # yellow header band
        (2, 0, YELLOW),
        (3, 0, RED),     # red accent top-right
        (4, 0, YELLOW),
        (5, 0, BLUE),    # far-right accent
        (1, 3, RED),     # red block — compute / infrastructure signal
        (3, 2, YELLOW),
        (4, 1, BLUE),
        (5, 3, RED),
        (2, 2, RED),
        (4, 3, YELLOW),
    ]
    for ci, ri, col in coloured:
        if ci < len(vx) - 1 and ri < len(hy) - 1:
            x0 = vx[ci] + inset
            y0 = hy[ri] + inset
            x1 = vx[ci + 1] - inset
            y1 = hy[ri + 1] - inset
            draw.rectangle([(x0, y0), (x1, y1)], fill=col)

    # 4. Yellow accent dashes along key grid intersections (Broadway Boogie energy)
    dot_size = 7
    for i, x in enumerate(vx[1:-1]):
        for j, y in enumerate(hy[1:-1]):
            colour = [YELLOW, RED, BLUE][(i * 3 + j * 2) % 3]
            draw.rectangle(
                [(x - dot_size, y - dot_size), (x + dot_size, y + dot_size)],
                fill=colour
            )

    return base


def img_kandinsky_20260412():
    """Wassily Kandinsky style — safety debate, moral formation, and copyright themes."""
    base = Image.new("RGB", (W, H), (14, 28, 68))  # deep prussian blue bg

    # 1. Diagonal grid — fine white lines suggesting complex interconnection
    grid = layer()
    gd = ImageDraw.Draw(grid)
    step = 55
    for off in range(-H, W + H, step):
        gd.line([(off, 0), (off + H, H)], fill=(255, 255, 255, 18), width=1)
    for off in range(0, W + H + step, step):
        gd.line([(off, 0), (off - H, H)], fill=(255, 255, 255, 18), width=1)
    base = comp(base, grid)

    # 2. Large warning-red triangle — safety boundary / containment breach
    tri = layer()
    td = ImageDraw.Draw(tri)
    td.polygon([(80, 560), (420, 560), (250, 140)], fill=(210, 35, 45, 215), outline=(0, 0, 0, 255), width=6)
    base = comp(base, tri)

    # 3. Gold circle — moral/philosophical illumination
    gc = layer()
    gcd = ImageDraw.Draw(gc)
    gcd.ellipse([(620, -80), (1120, 420)], fill=(245, 200, 30, 210), outline=(0, 0, 0, 255), width=7)
    base = comp(base, gc)

    # 4. Deep blue arc — copyright arc / legal arc
    arc_l = layer()
    ald = ImageDraw.Draw(arc_l)
    ald.arc([(30, 40), (600, 610)], start=250, end=65, fill=(40, 200, 255, 230), width=10)
    base = comp(base, arc_l)

    # 5. Black semi-circle — gated / withheld half
    blk = layer()
    bd = ImageDraw.Draw(blk)
    bd.pieslice([(800, 300), (1150, 610)], start=180, end=360, fill=(15, 15, 15, 240), outline=(0, 0, 0, 255), width=5)
    base = comp(base, blk)

    # 6. Purple diamond — faith / spiritual geometry
    dmnd = layer()
    dd = ImageDraw.Draw(dmnd)
    dd.polygon([(530, 310), (640, 190), (750, 310), (640, 430)], fill=(145, 55, 210, 210), outline=(0, 0, 0, 255), width=4)
    base = comp(base, dmnd)

    # 7. Coral small circle — Anthropic brand / editorial voice
    cc = layer()
    ccd = ImageDraw.Draw(cc)
    ccd.ellipse([(440, 60), (570, 190)], fill=(232, 115, 74, 230), outline=(0, 0, 0, 255), width=5)
    base = comp(base, cc)

    # 8. Green small triangle — licensing/settlement forward motion
    gt = layer()
    gtd = ImageDraw.Draw(gt)
    gtd.polygon([(930, 130), (1080, 130), (1005, 20)], fill=(55, 195, 100, 205), outline=(0, 0, 0, 255), width=3)
    base = comp(base, gt)

    # 9. Scatter of small circles in full spectrum
    scatter = layer()
    sd = ImageDraw.Draw(scatter)
    positions = [
        (160, 310), (340, 430), (500, 100), (710, 50), (870, 520),
        (960, 190), (1060, 70), (1110, 440), (55, 470), (430, 250),
        (310, 180), (750, 490), (1010, 340),
    ]
    colors = [
        (255, 215, 0, 220), (210, 35, 45, 220), (255, 255, 255, 200),
        (40, 200, 255, 200), (232, 115, 74, 220), (145, 55, 210, 200),
        (55, 195, 100, 220), (255, 215, 0, 200), (40, 200, 255, 200),
        (210, 35, 45, 220), (145, 55, 210, 190), (255, 215, 0, 210),
        (232, 115, 74, 200),
    ]
    radii = [17, 13, 11, 19, 9, 15, 12, 14, 11, 16, 10, 13, 8]
    for (px, py), col, r in zip(positions, colors, radii):
        sd.ellipse([(px - r, py - r), (px + r, py + r)], fill=col, outline=(0, 0, 0, 255), width=2)
    base = comp(base, scatter)

    # 10. Bold crossing lines — tension, debate, boundary
    lines = layer()
    ld = ImageDraw.Draw(lines)
    ld.line([(0, 380), (420, 80)],  fill=(0, 0, 0, 255), width=5)
    ld.line([(480, 600), (920, 180)], fill=(0, 0, 0, 255), width=4)
    ld.line([(820, 600), (1150, 280)], fill=(255, 255, 255, 200), width=2)
    base = comp(base, lines)

    return base


def img_balla_20260413():
    """Giacomo Balla Futurism — enterprise surge, labs united, upward momentum."""
    base = Image.new("RGB", (W, H), (8, 8, 16))  # near-black bg

    # Vanishing point at bottom-centre — surge radiates upward and outward
    vp = (600, 720)

    # 1. Wide radiating colour planes from VP — Balla's speed vectors surging upward
    colours = [
        (220,  45,  45, 210),   # hot red
        (240, 160,   0, 200),   # amber
        (240, 230,   0, 195),   # yellow
        ( 60, 210,  80, 200),   # green
        ( 30, 150, 240, 205),   # blue
        (160,  50, 230, 195),   # violet
        (230,  50, 130, 200),   # magenta
        (240, 100,   0, 190),   # orange
        ( 20, 200, 200, 185),   # cyan
        (220,  45,  45, 170),   # red repeat (wide fan)
    ]
    n = len(colours)
    span = 200  # total spread in degrees (fan opens upward)
    start_ang = 90 + span / 2  # angles measured from positive-x axis
    for i, col in enumerate(colours):
        ang = start_ang - i * (span / (n - 1))
        ang2 = start_ang - (i + 1) * (span / (n - 1))
        rad1 = math.radians(ang)
        rad2 = math.radians(ang2)
        ex1 = int(vp[0] + 1400 * math.cos(rad1))
        ey1 = int(vp[1] + 1400 * math.sin(rad1))
        ex2 = int(vp[0] + 1400 * math.cos(rad2))
        ey2 = int(vp[1] + 1400 * math.sin(rad2))
        pl = layer()
        pd = ImageDraw.Draw(pl)
        pd.polygon([vp, (ex1, ey1), (ex2, ey2)], fill=col)
        base = comp(base, pl)

    # 2. Motion lines — fine white streaks radiating upward from VP
    ll = layer()
    ld = ImageDraw.Draw(ll)
    for i in range(30):
        ang = 270 - 90 + (i - 15) * 6  # -90° to +90° spread (upward fan)
        rad = math.radians(ang)
        lx = int(vp[0] + 1000 * math.cos(rad))
        ly = int(vp[1] + 1000 * math.sin(rad))
        ld.line([vp, (lx, ly)], fill=(255, 255, 255, 40), width=1)
    base = comp(base, ll)

    # 3. Bright white burst at VP
    fl = layer()
    fd = ImageDraw.Draw(fl)
    fd.ellipse([(vp[0]-60, vp[1]-60), (vp[0]+60, vp[1]+60)], fill=(255, 255, 255, 230))
    fd.ellipse([(vp[0]-25, vp[1]-25), (vp[0]+25, vp[1]+25)], fill=(255, 240, 200, 255))
    base = comp(base, fl)

    # 4. Speed arcs — concentric semi-circles emanating from VP (upward)
    al = layer()
    ad = ImageDraw.Draw(al)
    for r in [140, 240, 360, 500, 660]:
        ad.arc([(vp[0]-r, vp[1]-r), (vp[0]+r, vp[1]+r)],
               start=200, end=340, fill=(255, 255, 255, 90), width=2)
    base = comp(base, al)

    # 5. Dark overlay on the lower triangle — ground / origin mass
    ov = layer()
    od = ImageDraw.Draw(ov)
    od.polygon([(0, H), (W, H), (W, 560), (600, 630), (0, 560)],
               fill=(5, 5, 12, 200))
    base = comp(base, ov)

    # 6. Small bright corporate nodes — dots representing labs / enterprise adopters
    nodes = [
        (200, 120, 18, (255, 255, 255, 240)),
        (450,  80, 14, (240, 200,  30, 230)),
        (750,  60, 16, (60,  210, 255, 230)),
        (980, 140, 12, (220,  50,  50, 220)),
        (320, 260, 10, (50,  220,  80, 210)),
        (680, 200, 11, (180,  60, 240, 210)),
        (880, 300, 13, (255, 160,   0, 220)),
        (130, 350,  9, (60,  210, 255, 200)),
        (530, 380, 10, (255, 255, 255, 190)),
        (1050, 420,  8, (220,  50, 130, 200)),
    ]
    nl = layer()
    nd = ImageDraw.Draw(nl)
    for nx, ny, nr, nc in nodes:
        nd.ellipse([(nx-nr, ny-nr), (nx+nr, ny+nr)], fill=nc, outline=(0, 0, 0, 180), width=2)
    base = comp(base, nl)

    return base


def img_leger_20260414():
    """Fernand Léger mechanical/industrial style — office integration & custom silicon theme."""
    base = Image.new("RGB", (W, H), (18, 18, 22))   # near-black bg

    # 1. Background structural bands — top and bottom industrial shelves
    bl = layer()
    bd = ImageDraw.Draw(bl)
    bd.rectangle([(0, 0),   (W, 160)], fill=(34, 34, 42, 255))
    bd.rectangle([(0, 470), (W, H)],   fill=(28, 28, 36, 255))
    base = comp(base, bl)

    # 2. Large overlapping primary circles — Léger's signature mechanical roundels
    circles = [
        (180,  280, 220, (220,  40,  40, 215)),   # big red left
        (680,  200, 170, (235, 195,   0, 210)),   # gold centre
        (1020, 350, 195, (28,  95,  220, 220)),   # deep blue right
        (440,  480, 100, (235, 195,   0, 175)),   # small gold lower
        (820,   80,  85, (220,  40,  40, 185)),   # small red upper-right
        (110,  540,  70, (28,  95,  220, 165)),   # small blue lower-left
        (590,  360,  55, (240, 240, 240, 150)),   # white accent
    ]
    for cx, cy, r, col in circles:
        cl = layer()
        cd = ImageDraw.Draw(cl)
        cd.ellipse([(cx-r, cy-r), (cx+r, cy+r)],
                   fill=col, outline=(0, 0, 0, 255), width=10)
        # inner highlight
        cd.ellipse([(cx-r//3, cy-r//2), (cx+r//5, cy-r//5)],
                   fill=(255, 255, 255, 80))
        base = comp(base, cl)

    # 3. Bold pipe/bar structural elements — horizontal and vertical
    pipes = [
        (0,   300, 1200, 352, (220,  40,  40, 205),  10),   # red wide horizontal
        (540,   0,  596, 630, (235, 195,   0, 195),  10),   # gold tall vertical
        (0,   490, 940,  530, (28,   95, 220, 190),   8),   # blue lower beam
        (760,  40,  810, 440, (18,   18,  22, 255),  12),   # dark right spine
        (290,  40,  340, 300, (18,   18,  22, 255),  12),   # dark left spine
    ]
    for x0, y0, x1, y1, col, w in pipes:
        pl = layer()
        pd = ImageDraw.Draw(pl)
        pd.rectangle([(x0, y0), (x1, y1)], fill=col, outline=(0, 0, 0, 220), width=w)
        base = comp(base, pl)

    # 4. Circuit-board trace lines — thin horizontal runs suggesting chip design
    tl = layer()
    td = ImageDraw.Draw(tl)
    trace_y = [90, 130, 400, 440, 570, 600]
    trace_cols = [
        (220,  40,  40, 120),
        (235, 195,   0, 100),
        (28,   95, 220, 110),
        (220,  40,  40, 100),
        (235, 195,   0, 90),
        (28,   95, 220, 95),
    ]
    for ty, tc in zip(trace_y, trace_cols):
        td.line([(0, ty), (W, ty)], fill=tc, width=2)
    # Via dots on traces
    via_positions = [(120, 90), (380, 130), (650, 90), (900, 130), (1100, 90),
                     (200, 400), (460, 440), (720, 400), (960, 440), (1150, 400)]
    for vx, vy in via_positions:
        r = 6
        td.ellipse([(vx-r, vy-r), (vx+r, vy+r)],
                   fill=(240, 240, 200, 180), outline=(0, 0, 0, 200), width=2)
    base = comp(base, tl)

    # 5. Machine-bolt grid dots — Léger's industrial riveted-plate texture
    dl = layer()
    dd = ImageDraw.Draw(dl)
    for gx in range(65, W, 125):
        for gy in range(65, H, 125):
            r = 8
            dd.ellipse([(gx-r, gy-r), (gx+r, gy+r)],
                       fill=(185, 180, 165, 110), outline=(0, 0, 0, 180), width=3)
    base = comp(base, dl)

    return base


def img_rothko_20260415():
    """Mark Rothko colour-field style — valuation, IPO & code routines theme."""
    # Three luminous horizontal bands on a dark charcoal ground
    base = Image.new("RGB", (W, H), (22, 20, 28))   # near-black bg

    # 1. Ambient dark gradient — subtle texture across the full canvas
    tl = layer()
    td = ImageDraw.Draw(tl)
    for y in range(H):
        alpha = int(18 + 12 * abs(y / H - 0.5))
        td.line([(0, y), (W, y)], fill=(40, 35, 55, alpha), width=1)
    base = comp(base, tl)

    # 2. Top band — warm amber gold (valuation / IPO theme)
    for i in range(180):
        t = i / 179
        r = int(210 + 18 * t)
        g = int(140 + 50 * (1 - t))
        b = int(20 + 15 * t)
        alpha = int(200 - 60 * abs(t - 0.5) * 2)
        bl = layer()
        bd = ImageDraw.Draw(bl)
        bd.rectangle([(0, 30 + i), (W, 31 + i)], fill=(r, g, b, alpha))
        base = comp(base, bl)

    # 3. Middle band — cool indigo-slate (code / routines / cloud theme)
    for i in range(200):
        t = i / 199
        r = int(45 + 30 * t)
        g = int(80 + 40 * (1 - t))
        b = int(180 + 50 * t)
        alpha = int(210 - 70 * abs(t - 0.5) * 2)
        bl = layer()
        bd = ImageDraw.Draw(bl)
        bd.rectangle([(0, 250 + i), (W, 251 + i)], fill=(r, g, b, alpha))
        base = comp(base, bl)

    # 4. Bottom band — deep coral-red (trust / effort / safety theme)
    for i in range(160):
        t = i / 159
        r = int(185 + 45 * (1 - t))
        g = int(55 + 30 * t)
        b = int(45 + 20 * t)
        alpha = int(190 - 55 * abs(t - 0.5) * 2)
        bl = layer()
        bd = ImageDraw.Draw(bl)
        bd.rectangle([(0, 460 + i), (W, 461 + i)], fill=(r, g, b, alpha))
        base = comp(base, bl)

    # 5. Soft luminous glow at band edges — Rothko's signature bleed effect
    gl = layer()
    gd = ImageDraw.Draw(gl)
    # Glow between top and middle
    for i in range(40):
        a = int(80 * (1 - i / 39))
        gd.line([(0, 208 + i), (W, 208 + i)], fill=(220, 200, 120, a), width=1)
    # Glow between middle and bottom
    for i in range(40):
        a = int(80 * (1 - i / 39))
        gd.line([(0, 448 + i), (W, 448 + i)], fill=(130, 110, 200, a), width=1)
    base = comp(base, gl)

    # 6. Subtle noise texture — Rothko's canvas grain
    nl = layer()
    nd = ImageDraw.Draw(nl)
    for _ in range(4000):
        nx = rng.randint(0, W - 1)
        ny = rng.randint(0, H - 1)
        na = rng.randint(4, 18)
        nc = rng.choice([(255, 255, 255, na), (0, 0, 0, na)])
        nd.point([(nx, ny)], fill=nc)
    base = comp(base, nl)

    return base


def img_lissitzky_20260416():
    """El Lissitzky Constructivist style — identity verification & platform integrity theme."""
    rng2 = Random(42)
    base = Image.new("RGB", (W, H), (248, 244, 232))   # pale cream bg

    # 1. Large bold black vertical bar left-of-centre — structural spine
    draw = ImageDraw.Draw(base)
    draw.rectangle([(310, 0), (340, H)], fill=(14, 14, 14))

    # 2. Bold horizontal black bars — ID card / registry grid feel
    for y in [90, 280, 470]:
        draw.rectangle([(0, y), (W, y + 14)], fill=(14, 14, 14))

    # 3. Large red diagonal parallelograms — Constructivist kinetic energy
    for x0, y0 in [(60, 20), (420, 160), (700, 320), (900, 30)]:
        lr = layer()
        dr = ImageDraw.Draw(lr)
        pts = [(x0, y0), (x0 + 260, y0), (x0 + 310, y0 + 90), (x0 + 50, y0 + 90)]
        dr.polygon(pts, fill=(196, 22, 22, 200))
        base = comp(base, lr)

    # 4. Proun sphere — large red circle upper-right (identity verification emblem)
    lc = layer()
    ImageDraw.Draw(lc).ellipse([(820, 40), (1160, 380)], fill=(196, 22, 22, 160))
    base = comp(base, lc)

    # 5. White rectangle punched inside the Proun circle — negative space / ID window
    lw = layer()
    ImageDraw.Draw(lw).rectangle([(870, 100), (1110, 320)], fill=(248, 244, 232, 240))
    base = comp(base, lw)

    # 6. Black node squares at structural grid intersections — Lissitzky rivet motif
    draw = ImageDraw.Draw(base)
    nodes = [(310, 90), (310, 280), (310, 470), (0, 280), (700, 90), (700, 470)]
    for nx, ny in nodes:
        draw.rectangle([(nx - 18, ny - 18), (nx + 18, ny + 18)], fill=(14, 14, 14))

    # 7. Yellow accent rectangles — third Constructivist colour; badge/label feel
    ly = layer()
    yd = ImageDraw.Draw(ly)
    yd.rectangle([(50, 310), (275, 355)], fill=(225, 185, 0, 210))
    yd.rectangle([(370, 480), (620, 520)], fill=(225, 185, 0, 200))
    base = comp(base, ly)

    # 8. Fine diagonal hatching in lower-left — texture and depth
    hl = layer()
    hd = ImageDraw.Draw(hl)
    for i in range(0, 300, 12):
        hd.line([(0, 350 + i), (i * 1.2, H)], fill=(14, 14, 14, 55), width=2)
    base = comp(base, hl)

    return base


def img_klee_20260417():
    """Paul Klee colour-cell grid — Opus 4.7 model launch, new capabilities, generational leap."""
    base = Image.new("RGB", (W, H), (10, 14, 28))
    draw = ImageDraw.Draw(base)

    # 1. Klee-style warm→cool colour grid: amber (left, retiring models) → green (centre)
    #    → vivid teal (right, new Opus 4.7 capabilities)
    cell_w, cell_h = 80, 63
    cols_n = math.ceil(W / cell_w) + 1
    rows_n = math.ceil(H / cell_h) + 1

    amber_palette = [(195, 130, 35), (215, 155, 50), (230, 170, 60), (200, 140, 40),
                     (210, 150, 45), (220, 165, 55), (190, 125, 30), (205, 145, 42)]
    green_palette = [(45,  150, 90),  (60,  170, 110), (75,  185, 125), (50,  140, 80),
                     (65,  160, 100), (55,  175, 115), (80,  190, 130), (48,  155, 95)]
    teal_palette  = [(30,  160, 185), (45,  180, 205), (60,  195, 215), (35,  165, 190),
                     (50,  185, 210), (40,  175, 200), (55,  190, 212), (28,  155, 180)]

    for row in range(rows_n):
        y0 = row * cell_h
        for col in range(cols_n):
            x0 = col * cell_w
            x_frac = (x0 + cell_w / 2) / W
            if x_frac < 0.32:
                palette = amber_palette
            elif x_frac < 0.62:
                palette = green_palette
            else:
                palette = teal_palette
            idx = (row * 3 + col * 7) % len(palette)
            bc = palette[idx]
            r = max(0, min(255, bc[0] + rng.randint(-18, 18)))
            g = max(0, min(255, bc[1] + rng.randint(-18, 18)))
            b = max(0, min(255, bc[2] + rng.randint(-18, 18)))
            draw.rectangle([(x0, y0), (x0 + cell_w - 1, y0 + cell_h - 1)], fill=(r, g, b))

    # 2. Dark grid lines — Klee's characteristic structure
    for col in range(cols_n + 1):
        draw.line([(col * cell_w, 0), (col * cell_w, H)], fill=(6, 8, 18), width=2)
    for row in range(rows_n + 1):
        draw.line([(0, row * cell_h), (W, row * cell_h)], fill=(6, 8, 18), width=2)

    # 3. Feature node circles — key Opus 4.7 capabilities at prominent intersections
    #    (task budgets, xhigh effort, high-res images, new tokenizer)
    feature_nodes = [
        (160, 126,  22, (255, 220, 100, 230)),   # amber zone — "retiring" marker
        (400, 189,  26, (100, 240, 155, 220)),   # green zone — task budgets
        (640, 252,  30, (80,  220, 240, 225)),   # teal zone  — xhigh effort
        (880, 189,  28, (60,  195, 230, 220)),   # teal zone  — high-res images
        (1040, 315, 24, (50,  180, 215, 210)),   # teal zone  — new tokenizer
        (240, 378,  20, (200, 230, 100, 190)),   # mid-left   — adaptive thinking
        (560, 441,  18, (70,  210, 180, 200)),   # centre     — board governance
        (800, 378,  22, (45,  200, 220, 210)),   # right      — deprecation marker
    ]
    for nx, ny, radius, colour in feature_nodes:
        nl = layer()
        nd = ImageDraw.Draw(nl)
        nd.ellipse([(nx - radius, ny - radius), (nx + radius, ny + radius)],
                   fill=colour, outline=(255, 255, 255, 120), width=2)
        base = comp(base, nl)

    # 4. Connection lines between feature nodes (capability graph / model architecture)
    connections_idx = [(0, 1), (1, 2), (2, 3), (3, 4), (1, 5), (5, 6), (2, 6),
                       (6, 7), (3, 7), (4, 7)]
    cl = layer()
    cd = ImageDraw.Draw(cl)
    for a, b_i in connections_idx:
        ax, ay = feature_nodes[a][0], feature_nodes[a][1]
        bx2, by2 = feature_nodes[b_i][0], feature_nodes[b_i][1]
        cd.line([(ax, ay), (bx2, by2)], fill=(255, 255, 255, 50), width=1)
    base = comp(base, cl)

    # 5. Large glowing highlight in teal zone — "new model" burst
    gl = layer()
    gd = ImageDraw.Draw(gl)
    gd.ellipse([(750, 80), (1100, 380)], fill=(30, 180, 210, 35))
    gd.ellipse([(820, 130), (1050, 330)], fill=(40, 200, 225, 30))
    base = comp(base, gl)

    # 6. Amber glow in the left zone — outgoing generation warmth
    al = layer()
    ad = ImageDraw.Draw(al)
    ad.ellipse([(0, 60), (320, 390)], fill=(200, 140, 40, 30))
    base = comp(base, al)

    return base


def img_delaunay_20260418():
    """Robert Delaunay Simultanism style — Claude Design launch, visual output, colour spectrum theme."""
    base = Image.new("RGB", (W, H), (6, 10, 32))   # deep indigo-black bg

    # 1. Large overlapping spectral-ring disc system — Delaunay's signature "Windows" series
    #    Arranged to suggest a design canvas with overlapping colour zones
    discs = [
        # (cx, cy, r_outer, r_inner, colour_outer, colour_inner)
        (260,  280, 250, 160, (210, 40,  18, 185), (255, 130,  0, 145)),   # red-orange disc — design warmth
        (680,  180, 210, 130, (15,  80, 200, 175), (70, 170, 255, 125)),   # blue disc — data/tech
        (1020, 390, 220, 135, (28, 155,  55, 182), (110, 230, 95, 128)),   # green disc — finance/growth
        (490,  490, 160,  95, (190, 18, 150, 165), (250, 90, 210, 115)),   # magenta — creative output
        (880,  110, 140,  80, (235, 195,   0, 162), (255, 240, 120, 112)), # yellow — brand/identity
        (80,   80,  120,  65, (0,  190, 195, 155),  (70, 250, 235, 102)),  # cyan — verify/security
        (1120, 530, 130,  72, (150, 50,  220, 158), (200, 120, 255, 108)), # violet — cyber layer
    ]
    for cx, cy, ro, ri, co, ci in discs:
        # Outer ring
        ol = layer(); od = ImageDraw.Draw(ol)
        od.ellipse([(cx-ro, cy-ro), (cx+ro, cy+ro)], fill=co)
        base = comp(base, ol)
        # Inner ring (lighter, contrasting hue)
        il = layer(); id2 = ImageDraw.Draw(il)
        id2.ellipse([(cx-ri, cy-ri), (cx+ri, cy+ri)], fill=ci)
        base = comp(base, il)
        # Core highlight — luminous centre
        cl2 = layer(); cd2 = ImageDraw.Draw(cl2)
        cr = ri // 3
        cd2.ellipse([(cx-cr, cy-cr), (cx+cr, cy+cr)], fill=(255, 255, 255, 90))
        base = comp(base, cl2)

    # 2. Colour-wheel arc bands sweeping from lower-left — Delaunay's "Formes Simultanées"
    arc_layer = layer()
    ad = ImageDraw.Draw(arc_layer)
    rainbow = [
        (215, 18,  18,  195),   # red
        (255, 95,   0,  178),   # orange
        (235, 205,  0,  168),   # yellow
        (35,  175, 48,  178),   # green
        (18,  85, 215,  178),   # blue
        (135, 28, 195,  168),   # violet
        (200, 18, 140,  155),   # magenta
    ]
    cx_arc, cy_arc = 180, H + 60
    for i, col in enumerate(rainbow):
        r = 440 + i * 32
        ad.arc([(cx_arc - r, cy_arc - r), (cx_arc + r, cy_arc + r)],
               start=280 + i * 7, end=345 + i * 7, fill=col, width=16)
    base = comp(base, arc_layer)

    # 3. Canvas-grid overlay — light orthogonal lines suggesting a design canvas
    grid_layer = layer()
    gd = ImageDraw.Draw(grid_layer)
    for x in range(0, W, 80):
        gd.line([(x, 0), (x, H)], fill=(255, 255, 255, 10), width=1)
    for y in range(0, H, 80):
        gd.line([(0, y), (W, y)], fill=(255, 255, 255, 10), width=1)
    base = comp(base, grid_layer)

    # 4. Luminous scatter — small spectral dots simulating colour-field vibrancy
    dot_layer = layer()
    dd = ImageDraw.Draw(dot_layer)
    spectral = [(255, 60, 60, 185), (255, 155, 0, 165), (240, 235, 0, 165),
                (55, 215, 60, 165), (55, 115, 255, 165), (195, 55, 250, 165),
                (250, 55, 180, 155), (55, 240, 225, 155)]
    for _ in range(350):
        dx = rng.randint(0, W); dy = rng.randint(0, H)
        dr = rng.randint(2, 7)
        col = rng.choice(spectral)
        dd.ellipse([(dx-dr, dy-dr), (dx+dr, dy+dr)], fill=col)
    base = comp(base, dot_layer)

    # 5. Thin radial spokes from canvas centre — Delaunay's light-ray signature
    ray_layer = layer()
    rd = ImageDraw.Draw(ray_layer)
    cx0, cy0 = W // 2, H // 2
    for angle_deg in range(0, 360, 15):
        angle = math.radians(angle_deg)
        x1 = int(cx0 + math.cos(angle) * 520)
        y1 = int(cy0 + math.sin(angle) * 520)
        rd.line([(cx0, cy0), (x1, y1)], fill=(255, 255, 255, 14), width=1)
    base = comp(base, ray_layer)

    return base


def img_malevich_20260419():
    """Kazimir Malevich Suprematism — Opus 4.7 breaking changes, Bedrock GA, structure & absolutes."""
    base = Image.new("RGB", (W, H), (235, 231, 215))  # warm cream bg

    # 1. Large tilted black rectangle — dominant Suprematist anchor (hard API rules)
    bl = layer()
    bd = ImageDraw.Draw(bl)
    pts = [(320, 60), (920, 100), (870, 310), (270, 270)]
    bd.polygon(pts, fill=(14, 14, 14, 255))
    base = comp(base, bl)

    # 2. Bold red vertical slab — urgency of breaking changes
    rl = layer()
    rd = ImageDraw.Draw(rl)
    rd.polygon([(80, 140), (195, 130), (210, 530), (95, 540)], fill=(205, 22, 22, 245))
    base = comp(base, rl)

    # 3. Navy tilted square — Bedrock infrastructure / AWS regionality
    nl = layer()
    nd = ImageDraw.Draw(nl)
    cx2, cy2, s2 = 980, 430, 155
    nd.polygon([
        (cx2 - s2, cy2 + 30), (cx2 - 30, cy2 - s2),
        (cx2 + s2, cy2 - 30), (cx2 + 30, cy2 + s2),
    ], fill=(18, 38, 120, 238))
    base = comp(base, nl)

    # 4. Yellow horizontal bar — GA milestone / "open" signal
    yl = layer()
    yd = ImageDraw.Draw(yl)
    yd.rectangle([(240, 390), (820, 448)], fill=(228, 188, 0, 230))
    base = comp(base, yl)

    # 5. Small white circle — floating Suprematist highlight (coordinate / pixel node)
    wl = layer()
    wd = ImageDraw.Draw(wl)
    wd.ellipse([(620, 460), (760, 600)], fill=(235, 231, 215, 245),
               outline=(14, 14, 14, 190), width=5)
    base = comp(base, wl)

    # 6. Thin red diagonal bar — API validation error signal
    dl = layer()
    dd = ImageDraw.Draw(dl)
    dd.polygon([(250, 490), (680, 460), (684, 498), (254, 528)], fill=(205, 22, 22, 170))
    base = comp(base, dl)

    # 7. Small black square — grounding element, bottom-left weight
    gr = layer()
    gd = ImageDraw.Draw(gr)
    gd.rectangle([(60, 560), (190, 610)], fill=(14, 14, 14, 210))
    base = comp(base, gr)

    return base


def img_seurat_20260420():
    """Georges Seurat pointillist style — $800B valuation, federal deployment & FSB oversight theme."""
    base = Image.new("RGB", (W, H), (8, 12, 35))   # deep midnight navy

    draw = ImageDraw.Draw(base)

    # 1. Background field — thousands of cool blue-grey dots across the full canvas
    for _ in range(4500):
        x = rng.randint(0, W)
        y = rng.randint(0, H)
        r = rng.randint(1, 3)
        b = rng.randint(20, 60)
        draw.ellipse([(x - r, y - r), (x + r, y + r)], fill=(b - 5, b + 5, b + 25))

    # 2. Institutional power zones — valuation (gold), government (steel blue), regulatory (teal), risk (orange-red), geopolitical (purple)
    power_zones = [
        # (cx, cy, radius, inner_colour, outer_colour)
        (380, 260, 200, (220, 170, 20, 240), (180, 130, 10, 100)),   # valuation / gold capital zone
        (870, 190, 165, (70, 120, 200, 220), (30,  80, 160,  90)),   # government / steel blue
        (700, 450, 145, (20, 160, 150, 200), (10, 110, 100,  80)),   # regulatory / teal FSB zone
        (120, 450, 110, (200,  70,  30, 180), (160, 50,  20,  70)),  # risk / pressure orange-red
        (1060, 420, 100, (140, 60, 200, 170), (100, 40, 160,  70)),  # geopolitical / purple
    ]
    for cx, cy, radius, ic, oc in power_zones:
        for _ in range(900):
            angle = rng.uniform(0, 2 * math.pi)
            dist  = rng.uniform(0, radius)
            dx = int(cx + dist * math.cos(angle))
            dy = int(cy + dist * math.sin(angle))
            dr = rng.randint(1, 5)
            t  = dist / radius
            r_c = int(oc[0] * t + ic[0] * (1 - t))
            g_c = int(oc[1] * t + ic[1] * (1 - t))
            b_c = int(oc[2] * t + ic[2] * (1 - t))
            alpha = int((oc[3] * t + ic[3] * (1 - t)) * (1 - dist / radius * 0.5))
            hl = layer()
            ImageDraw.Draw(hl).ellipse([(dx - dr, dy - dr), (dx + dr, dy + dr)],
                                       fill=(r_c, g_c, b_c, alpha))
            base = comp(base, hl)

    # 3. Institutional connection threads — faint pointillist dotted trails between zones
    connections = [(0, 1), (1, 2), (0, 2), (2, 3), (1, 4)]
    for i, j in connections:
        ax, ay = power_zones[i][0], power_zones[i][1]
        bx, by = power_zones[j][0], power_zones[j][1]
        sl = layer()
        sd = ImageDraw.Draw(sl)
        for step in range(100):
            t  = step / 99
            mx = int(ax + (bx - ax) * t)
            my = int(ay + (by - ay) * t)
            dr = rng.randint(1, 3)
            alpha = int(90 * math.sin(math.pi * t))
            sd.ellipse([(mx - dr, my - dr), (mx + dr, my + dr)], fill=(220, 240, 255, alpha))
        base = comp(base, sl)

    # 4. Gold and cool accent dots — vivid foreground scatter (capital energy + regulatory cool)
    accent_tones = [
        (255, 215,   0), (255, 200,  20), (240, 180,   0),
        (255, 230,  80), (200, 150,   0), (255, 100,  20),
        (100, 200, 255), (140, 220, 255), (180, 200, 255),
    ]
    fl = layer()
    fd = ImageDraw.Draw(fl)
    for _ in range(650):
        fx  = rng.randint(0, W)
        fy  = rng.randint(0, H)
        fr  = rng.randint(2, 5)
        col = rng.choice(accent_tones)
        fd.ellipse([(fx - fr, fy - fr), (fx + fr, fy + fr)],
                   fill=(col[0], col[1], col[2], 150))
    base = comp(base, fl)

    return base


def img_klimt_20260421():
    """Gustav Klimt — dark bg, gold spirals + mosaic fragments — Amazon $100B AWS compute deal + multi-cloud + legal teams theme."""
    base = Image.new("RGB", (W, H), (8, 4, 14))   # near-black deep violet bg

    # 1. Dense gold spiral field — Klimt's signature scattered tesserae across the whole canvas
    sl = layer()
    sd = ImageDraw.Draw(sl)
    for _ in range(500):
        sx = rng.randint(0, W)
        sy = rng.randint(0, H)
        sr = rng.randint(2, 9)
        alpha = rng.randint(50, 200)
        sd.ellipse([(sx - sr, sy - sr), (sx + sr, sy + sr)], fill=(218, 165, 32, alpha))
    base = comp(base, sl)

    # 2. Three large cloud-zone ellipses — AWS (amber), Google Cloud (blue), Azure (teal) — multi-cloud
    cloud_zones = [
        (310, 230, 260, 190, (200, 140, 20, 180)),   # AWS — amber gold
        (750, 180, 210, 160, (30, 100, 210, 165)),   # Google Cloud — deep blue
        (970, 390, 170, 140, (20, 170, 160, 155)),   # Azure — teal
    ]
    for cx, cy, rw, rh, col in cloud_zones:
        zl = layer()
        zd = ImageDraw.Draw(zl)
        zd.ellipse([(cx - rw, cy - rh), (cx + rw, cy + rh)], fill=col)
        base = comp(base, zl)

    # 3. Gold arc spirals — concentric expanding arcs around the AWS zone (compute scale)
    al = layer()
    ad = ImageDraw.Draw(al)
    for i in range(14):
        r_arc = 60 + i * 26
        a_start = i * 25
        ad.arc([(310 - r_arc, 230 - r_arc), (310 + r_arc, 230 + r_arc)],
               start=a_start, end=a_start + 110,
               fill=(218, 165, 32, max(25, 190 - i * 12)), width=4)
    base = comp(base, al)

    # 4. Mosaic fragment rectangles — Klimt decorative surface, gold + teal + rust corners
    ml = layer()
    md = ImageDraw.Draw(ml)
    fragments = [
        (30,  40, 180, 140,  (218, 165, 32, 160)),   # gold top-left
        (1040, 30, 1185, 160, (20, 170, 160, 145)),  # teal top-right
        (40,  490, 210, 610,  (185, 60, 15, 150)),   # rust bottom-left
        (1000, 480, 1185, 610, (218, 165, 32, 140)), # gold bottom-right
        (500, 20, 700, 90,    (30, 100, 210, 130)),   # blue top-centre
        (480, 550, 720, 620,  (20, 170, 160, 125)),  # teal bottom-centre
        (40,  290, 130, 390,  (218, 165, 32, 130)),  # gold left-mid
        (1080, 260, 1185, 370, (185, 60, 15, 120)),  # rust right-mid
    ]
    for px0, py0, px1, py1, col in fragments:
        md.rectangle([(px0, py0), (px1, py1)], fill=col)
    base = comp(base, ml)

    # 5. Connection threads — faint gold dotted lines linking the three cloud zones
    pairs = [(310, 230, 750, 180), (750, 180, 970, 390), (310, 230, 970, 390)]
    for ax, ay, bx, by in pairs:
        tl = layer()
        td = ImageDraw.Draw(tl)
        for step in range(80):
            t = step / 79
            mx = int(ax + (bx - ax) * t)
            my = int(ay + (by - ay) * t)
            dr = rng.randint(1, 3)
            alpha = int(100 * math.sin(math.pi * t))
            td.ellipse([(mx - dr, my - dr), (mx + dr, my + dr)], fill=(218, 165, 32, alpha))
        base = comp(base, tl)

    # 6. Fine rust/copper detail arcs — legal-document layering texture in lower half
    rl = layer()
    rd = ImageDraw.Draw(rl)
    for i in range(9):
        rx = rng.randint(200, 1000)
        ry = rng.randint(360, 590)
        rr = rng.randint(30, 75)
        a0 = rng.randint(0, 270)
        rd.arc([(rx - rr, ry - rr), (rx + rr, ry + rr)],
               start=a0, end=a0 + 90,
               fill=(185, 60, 15, rng.randint(90, 170)), width=3)
    base = comp(base, rl)

    # 7. Bright tesserae scatter — vivid gold, teal, blue foreground energy
    fl = layer()
    fd = ImageDraw.Draw(fl)
    accent_tones = [
        (255, 215, 0),  (240, 190, 30), (200, 140, 20),
        (30, 200, 190), (20, 140, 210), (185, 60, 15),
    ]
    for _ in range(200):
        fx  = rng.randint(0, W)
        fy  = rng.randint(0, H)
        fr  = rng.randint(3, 8)
        col = rng.choice(accent_tones)
        fd.ellipse([(fx - fr, fy - fr), (fx + fr, fy + fr)],
                   fill=(col[0], col[1], col[2], 180))
    base = comp(base, fl)

    return base


# ── Saving logic ─────────────────────────────────────────────────────────────

def img_miro_20260422():
    """Joan Miró — multi-cloud platform, marketplace, playful automation theme."""
    # Deep indigo background — Miró's signature cosmic night sky
    base = Image.new("RGB", (W, H), (22, 18, 72))

    # 1. Large red biomorphic blob — AWS / Bedrock platform (left anchor)
    b1 = layer()
    b1d = ImageDraw.Draw(b1)
    b1d.polygon([(60, 100), (380, 80), (440, 280), (340, 460), (100, 420), (30, 240)],
                fill=(218, 32, 32, 215))
    b1d.polygon([(60, 100), (380, 80), (440, 280), (340, 460), (100, 420), (30, 240)],
                outline=(10, 8, 18, 255), width=8)
    base = comp(base, b1)

    # 2. Yellow irregular blob — Azure / third cloud (upper-centre)
    b2 = layer()
    b2d = ImageDraw.Draw(b2)
    b2d.polygon([(510, 40), (720, 30), (790, 180), (700, 310), (510, 290), (440, 130)],
                fill=(238, 200, 0, 205))
    b2d.polygon([(510, 40), (720, 30), (790, 180), (700, 310), (510, 290), (440, 130)],
                outline=(10, 8, 18, 255), width=7)
    base = comp(base, b2)

    # 3. Blue large rounded blob — Google Cloud / Vertex (right)
    b3 = layer()
    b3d = ImageDraw.Draw(b3)
    b3d.ellipse([(820, 180), (1160, 530)], fill=(30, 90, 210, 200))
    b3d.ellipse([(820, 180), (1160, 530)], outline=(10, 8, 18, 255), width=9)
    base = comp(base, b3)

    # 4. Small green accent blob — lower centre (Claude connecting the platforms)
    b4 = layer()
    b4d = ImageDraw.Draw(b4)
    b4d.ellipse([(480, 430), (680, 600)], fill=(30, 170, 80, 190))
    b4d.ellipse([(480, 430), (680, 600)], outline=(10, 8, 18, 255), width=6)
    base = comp(base, b4)

    # 5. Thin black connector lines linking the blobs — Miró's characteristic thread
    ll = layer()
    ld = ImageDraw.Draw(ll)
    ld.line([(240, 280), (510, 160), (820, 355)], fill=(10, 8, 18, 215), width=6)
    ld.line([(580, 300), (580, 430)], fill=(10, 8, 18, 190), width=4)
    ld.line([(240, 430), (480, 510)], fill=(10, 8, 18, 180), width=4)
    base = comp(base, ll)

    # 6. Miró stars — 7 white asterisk stars scattered across the canvas
    stl = layer()
    std = ImageDraw.Draw(stl)
    stars = [(320, 60), (700, 500), (1020, 100), (1110, 440), (450, 540),
             (140, 520), (830, 70)]
    for sx, sy in stars:
        for ang in range(0, 360, 60):
            rad = math.radians(ang)
            ex = int(sx + 26 * math.cos(rad))
            ey = int(sy + 26 * math.sin(rad))
            std.line([(sx, sy), (ex, ey)], fill=(255, 255, 255, 230), width=4)
        std.ellipse([(sx - 7, sy - 7), (sx + 7, sy + 7)], fill=(255, 255, 255, 255))
    base = comp(base, stl)

    # 7. Small black filled dot — Miró's signature punctuation mark
    dl = layer()
    dd = ImageDraw.Draw(dl)
    dd.ellipse([(570, 175), (610, 215)], fill=(10, 8, 18, 255))
    dd.ellipse([(890, 390), (920, 420)], fill=(10, 8, 18, 255))
    base = comp(base, dl)

    # 8. Fine dot scatter — cosmic texture
    scl = layer()
    scd = ImageDraw.Draw(scl)
    for _ in range(180):
        sx = rng.randint(0, W)
        sy = rng.randint(0, H)
        sr = rng.randint(1, 3)
        alpha = rng.randint(40, 120)
        scd.ellipse([(sx - sr, sy - sr), (sx + sr, sy + sr)],
                    fill=(255, 255, 255, alpha))
    base = comp(base, scl)

    return base


def img_leger_20260423():
    """Fernand Léger mechanical/industrial style — developer tooling & code release theme."""
    base = Image.new("RGB", (W, H), (14, 14, 18))   # near-black bg

    # 1. Dark structural shelves — top and bottom industrial bands
    bl = layer()
    bd = ImageDraw.Draw(bl)
    bd.rectangle([(0, 0),   (W, 145)], fill=(30, 30, 40, 255))
    bd.rectangle([(0, 485), (W, H)],   fill=(24, 24, 34, 255))
    base = comp(base, bl)

    # 2. Large overlapping mechanical roundels in Léger primaries
    circles = [
        (200,  310, 235, (210,  35,  35, 210)),   # big red left
        (640,  185, 175, (230, 185,   0, 205)),   # gold centre-top
        (1050, 370, 200, (22,  88,  215, 220)),   # deep blue right
        (420,  490, 105, (230, 185,   0, 180)),   # small gold lower
        (850,   85,  90, (210,  35,  35, 185)),   # small red upper-right
        (95,   555,  65, (22,   88, 215, 160)),   # small blue lower-left
        (560,  380,  48, (245, 245, 245, 145)),   # white accent
        (960,  530,  55, (230, 185,   0, 155)),   # gold lower-right
    ]
    for cx, cy, r, col in circles:
        cl = layer()
        cd = ImageDraw.Draw(cl)
        cd.ellipse([(cx-r, cy-r), (cx+r, cy+r)],
                   fill=col, outline=(0, 0, 0, 255), width=9)
        cd.ellipse([(cx-r//3, cy-r//2), (cx+r//5, cy-r//5)],
                   fill=(255, 255, 255, 75))
        base = comp(base, cl)

    # 3. Bold pipe/bar structural members — Léger's industrial scaffolding
    pipes = [
        (0,   295, 1200, 345, (210,  35,  35, 200),  9),   # red wide horizontal
        (510,   0,  565, 630, (230, 185,   0, 190),  9),   # gold tall vertical
        (0,   500,  980, 540, (22,   88, 215, 185),  8),   # blue lower beam
        (740,  40,  790, 460, (14,   14,  18, 255), 11),   # dark right spine
        (260,  40,  310, 295, (14,   14,  18, 255), 11),   # dark left spine
        (790,  40, 1200,  80, (22,   88, 215, 140),  7),   # thin blue top-right
    ]
    for x0, y0, x1, y1, col, w in pipes:
        pl = layer()
        pd = ImageDraw.Draw(pl)
        pd.rectangle([(x0, y0), (x1, y1)], fill=col, outline=(0, 0, 0, 215), width=w)
        base = comp(base, pl)

    # 4. Circuit-trace lines — horizontal runs suggesting release pipeline
    tl = layer()
    td = ImageDraw.Draw(tl)
    trace_y  = [80, 118, 395, 435, 560, 595]
    trace_col = [
        (210,  35,  35, 115),
        (230, 185,   0,  95),
        (22,   88, 215, 105),
        (210,  35,  35,  95),
        (230, 185,   0,  85),
        (22,   88, 215,  90),
    ]
    for ty, tc in zip(trace_y, trace_col):
        td.line([(0, ty), (W, ty)], fill=tc, width=2)
    # Via / solder-dot nodes
    via_pts = [(110, 80), (370, 118), (630, 80), (890, 118), (1100, 80),
               (190, 395), (450, 435), (710, 395), (970, 435), (1160, 395)]
    for vx, vy in via_pts:
        r = 5
        td.ellipse([(vx-r, vy-r), (vx+r, vy+r)],
                   fill=(240, 238, 195, 175), outline=(0, 0, 0, 195), width=2)
    base = comp(base, tl)

    # 5. Rivet-grid dots — Léger's riveted-plate industrial texture
    dl = layer()
    dd = ImageDraw.Draw(dl)
    for gx in range(60, W, 130):
        for gy in range(60, H, 130):
            r = 7
            dd.ellipse([(gx-r, gy-r), (gx+r, gy+r)],
                       fill=(180, 175, 160, 105), outline=(0, 0, 0, 175), width=3)
    base = comp(base, dl)

    return base


def img_mondrian_20260424():
    """Piet Mondrian neoplasticism style — Japan enterprise AI, structured workforce theme."""
    # Off-white / cream background — classic Mondrian canvas
    base = Image.new("RGB", (W, H), (242, 238, 228))

    # 1. Bold black grid lines — Mondrian's structural skeleton
    gl = layer()
    gd = ImageDraw.Draw(gl)
    # Vertical lines
    verticals = [310, 560, 850, 1010]
    for vx in verticals:
        gd.rectangle([(vx - 8, 0), (vx + 8, H)], fill=(12, 10, 8, 255))
    # Horizontal lines
    horizontals = [160, 340, 500]
    for hy in horizontals:
        gd.rectangle([(0, hy - 8), (W, hy + 8)], fill=(12, 10, 8, 255))
    base = comp(base, gl)

    # 2. Primary colour rectangles filling the grid cells
    cells = [
        # (x0, y0, x1, y1, fill_rgba)
        # Top-left large red — bold anchor, NEC red
        (0,    0,  318, 168, (210, 30, 30, 255)),
        # Top-right narrow blue — Anthropic / Claude
        (858,  0, 1200, 168, (22, 78, 200, 255)),
        # Middle-centre yellow — collaboration energy
        (318, 168,  568, 348, (230, 190, 0, 255)),
        # Lower-right blue — enterprise services (large)
        (858, 168, 1200, 508, (22, 78, 200, 245)),
        # Lower-left red — Japan market anchor
        (0,   340,  318, 630, (210, 30, 30, 240)),
        # Centre-right small yellow — local government sector
        (568, 348,  858, 508, (230, 190, 0, 220)),
        # Bottom-centre narrow red strip
        (318, 508,  568, 630, (210, 30, 30, 200)),
        # Top-centre narrow red
        (318,   0,  568, 168, (210, 30, 30, 180)),
    ]
    for x0, y0, x1, y1, col in cells:
        cl = layer()
        cd = ImageDraw.Draw(cl)
        cd.rectangle([(x0 + 8, y0 + 8), (x1 - 8, y1 - 8)], fill=col)
        base = comp(base, cl)

    # 3. Re-draw grid lines on top so they dominate over colour fill bleed
    gl2 = layer()
    g2d = ImageDraw.Draw(gl2)
    for vx in verticals:
        g2d.rectangle([(vx - 8, 0), (vx + 8, H)], fill=(12, 10, 8, 255))
    for hy in horizontals:
        g2d.rectangle([(0, hy - 8), (W, hy + 8)], fill=(12, 10, 8, 255))
    # Outer border
    g2d.rectangle([(0, 0), (W - 1, H - 1)], outline=(12, 10, 8, 255), width=16)
    base = comp(base, gl2)

    # 4. Subtle warm noise texture on cream cells — gives the canvas a painted feel
    nl = layer()
    nd = ImageDraw.Draw(nl)
    for _ in range(2200):
        nx = rng.randint(0, W - 1)
        ny = rng.randint(0, H - 1)
        alpha = rng.randint(6, 28)
        nd.ellipse([(nx, ny), (nx + 2, ny + 2)],
                   fill=(180, 165, 140, alpha))
    base = comp(base, nl)

    return base


def img_balla_20260425():
    """Giacomo Balla Futurism style — massive capital investment, radiating energy theme."""
    # Near-black background
    base = Image.new("RGB", (W, H), (8, 6, 18))

    # 1. Radiating coloured planes from a single vanishing point (upper-right)
    vp_x, vp_y = 1080, 80
    ray_layer = layer()
    rd = ImageDraw.Draw(ray_layer)
    colours = [
        (230, 80,  30, 200),   # burnt orange
        (255, 200,  0, 190),   # gold
        (30,  120, 220, 190),  # cobalt blue
        (220, 40,  80, 180),   # crimson
        (60,  200,  80, 175),  # green
        (200, 60,  220, 165),  # violet
        (255, 140,  0, 185),   # amber
        (20,  200, 200, 170),  # teal
        (255, 255,  80, 180),  # yellow
        (180, 40,  40, 175),   # deep red
        (80,  80,  240, 180),  # indigo
        (255, 100, 160, 165),  # pink
    ]
    import math as _math
    for i, col in enumerate(colours):
        angle = _math.radians(-170 + i * 28)
        length = 1800
        ex = int(vp_x + length * _math.cos(angle))
        ey = int(vp_y + length * _math.sin(angle))
        # Wide plane polygon: two edges slightly spread from the ray
        spread = 0.06
        a1 = angle - spread
        a2 = angle + spread
        ex1 = int(vp_x + length * _math.cos(a1))
        ey1 = int(vp_y + length * _math.sin(a1))
        ex2 = int(vp_x + length * _math.cos(a2))
        ey2 = int(vp_y + length * _math.sin(a2))
        rd.polygon([(vp_x, vp_y), (ex1, ey1), (ex2, ey2)], fill=col)
    base = comp(base, ray_layer)

    # 2. Motion lines — horizontal streaks across left half reinforcing kinetic energy
    ml = layer()
    md = ImageDraw.Draw(ml)
    for _ in range(60):
        y = rng.randint(10, H - 10)
        x0 = rng.randint(0, 200)
        x1 = rng.randint(400, 800)
        alpha = rng.randint(60, 140)
        r = rng.randint(180, 255)
        g = rng.randint(160, 240)
        b = rng.randint(80, 180)
        w = rng.randint(1, 3)
        md.line([(x0, y), (x1, y)], fill=(r, g, b, alpha), width=w)
    base = comp(base, ml)

    # 3. Concentric arc halos around the vanishing point — energy burst
    halo = layer()
    hd = ImageDraw.Draw(halo)
    for r_val in [60, 120, 200, 300, 440]:
        alpha = max(20, 120 - r_val // 4)
        hd.arc(
            [(vp_x - r_val, vp_y - r_val), (vp_x + r_val, vp_y + r_val)],
            start=120, end=300,
            fill=(255, 220, 120, alpha), width=3
        )
    base = comp(base, halo)

    # 4. Scatter of small bright dots — Futurist pointillist energy particles
    sc = layer()
    scd = ImageDraw.Draw(sc)
    for _ in range(320):
        sx = rng.randint(0, W)
        sy = rng.randint(0, H)
        sr = rng.randint(2, 6)
        sa = rng.randint(80, 200)
        sc_r = rng.randint(180, 255)
        sc_g = rng.randint(150, 255)
        sc_b = rng.randint(50, 220)
        scd.ellipse([(sx - sr, sy - sr), (sx + sr, sy + sr)], fill=(sc_r, sc_g, sc_b, sa))
    base = comp(base, sc)

    return base


def img_lissitzky_20260426():
    """El Lissitzky Constructivism — CVE exploit, security research, structured analysis theme."""
    # Cream background — classic Lissitzky ground
    base = Image.new("RGB", (W, H), (246, 243, 233))

    # 1. Bold diagonal red wedge — Lissitzky's 'Beat the Whites' directional energy
    #    Points left→right like a penetrating exploit vector
    rl = layer()
    rd = ImageDraw.Draw(rl)
    rd.polygon([(0, 480), (640, 0), (760, 0), (120, 480)], fill=(204, 20, 20, 245))
    base = comp(base, rl)

    # 2. Heavy black horizontal rule — structural divide (the patched boundary)
    hl = layer()
    hd = ImageDraw.Draw(hl)
    hd.rectangle([(0, 260), (W, 310)], fill=(12, 12, 12, 255))
    base = comp(base, hl)

    # 3. Bold black vertical bar — right-side anchor / structural spine
    vl = layer()
    vd = ImageDraw.Draw(vl)
    vd.rectangle([(840, 0), (895, H)], fill=(12, 12, 12, 255))
    base = comp(base, vl)

    # 4. Large red circle — Proun focal point / the exploit primitive hub
    cl = layer()
    cd = ImageDraw.Draw(cl)
    cd.ellipse([(940, 30), (1170, 260)], fill=(204, 20, 20, 215))
    base = comp(base, cl)

    # 5. White punched square inside the Proun circle — negative space / id window
    wl = layer()
    wd = ImageDraw.Draw(wl)
    wd.rectangle([(985, 75), (1125, 215)], fill=(246, 243, 233, 245))
    base = comp(base, wl)

    # 6. Black framed square — lower-left Lissitzky logo / code-block motif
    sql = layer()
    sqd = ImageDraw.Draw(sql)
    sqd.rectangle([(45, 40), (200, 195)], fill=(12, 12, 12, 255))
    sqd.rectangle([(72, 67), (173, 168)], fill=(246, 243, 233, 255))
    base = comp(base, sql)

    # 7. Yellow accent rectangles — third Constructivist colour; threat-level markers
    yl = layer()
    yd = ImageDraw.Draw(yl)
    yd.rectangle([(55, 225), (295, 253)], fill=(226, 186, 0, 215))
    yd.rectangle([(370, 470), (640, 500)], fill=(226, 186, 0, 205))
    base = comp(base, yl)

    # 8. Fine diagonal hatching upper-right — constructivist depth / memory layout texture
    hl2 = layer()
    hd2 = ImageDraw.Draw(hl2)
    for i in range(7):
        ox = i * 55
        hd2.line([(700 + ox, 0), (700 + ox - 200, 258)], fill=(12, 12, 12, 160), width=3)
    base = comp(base, hl2)

    # 9. Node squares at structural grid intersections — rivet / anchor motif
    draw = ImageDraw.Draw(base)
    for nx, ny in [(840, 260), (840, 310), (0, 260), (640, 0), (640, 260)]:
        draw.rectangle([(nx - 16, ny - 16), (nx + 16, ny + 16)], fill=(12, 12, 12))

    return base


def img_kandinsky_20260427():
    """Wassily Kandinsky style — developer checklist, migration, rate limits, structured tools."""
    base = Image.new("RGB", (W, H), (14, 28, 68))  # deep prussian blue bg

    # 1. Diagonal grid — interconnection of API limits and services
    grid = layer()
    gd = ImageDraw.Draw(grid)
    step = 60
    for off in range(-H, W + H, step):
        gd.line([(off, 0), (off + H, H)], fill=(255, 255, 255, 16), width=1)
    for off in range(0, W + H + step, step):
        gd.line([(off, 0), (off - H, H)], fill=(255, 255, 255, 16), width=1)
    base = comp(base, grid)

    # 2. Large amber/gold circle — the API "budget" / rate limit pool
    gc = layer()
    gcd = ImageDraw.Draw(gc)
    gcd.ellipse([(580, -60), (1120, 480)], fill=(240, 185, 30, 200), outline=(0, 0, 0, 255), width=8)
    base = comp(base, gc)

    # 3. Bold red triangle — breaking change / warning signal
    tri = layer()
    td = ImageDraw.Draw(tri)
    td.polygon([(60, 570), (380, 570), (220, 110)], fill=(205, 38, 48, 220), outline=(0, 0, 0, 255), width=6)
    base = comp(base, tri)

    # 4. Cyan arc — migration path curving upward
    arc_l = layer()
    ald = ImageDraw.Draw(arc_l)
    ald.arc([(40, 60), (640, 620)], start=240, end=60, fill=(30, 195, 245, 225), width=11)
    base = comp(base, arc_l)

    # 5. Deep navy rectangle — context window / buffer block
    rect = layer()
    rd = ImageDraw.Draw(rect)
    rd.rectangle([(760, 320), (1080, 550)], fill=(18, 30, 80, 235), outline=(0, 0, 0, 255), width=5)
    base = comp(base, rect)

    # 6. White checklist squares inside rectangle — the migration checklist
    chk = layer()
    ckd = ImageDraw.Draw(chk)
    for i, y_off in enumerate([345, 390, 435, 480]):
        ckd.rectangle([(785, y_off), (815, y_off + 26)], outline=(240, 240, 240, 220), width=3)
        if i < 2:
            ckd.line([(790, y_off + 13), (799, y_off + 22)], fill=(55, 210, 100, 230), width=3)
            ckd.line([(799, y_off + 22), (813, y_off + 6)], fill=(55, 210, 100, 230), width=3)
    base = comp(base, chk)

    # 7. Purple diamond — the new tokenizer / versioning marker
    dmnd = layer()
    dd = ImageDraw.Draw(dmnd)
    dd.polygon([(490, 280), (600, 155), (710, 280), (600, 405)], fill=(140, 55, 215, 215), outline=(0, 0, 0, 255), width=4)
    base = comp(base, dmnd)

    # 8. Coral small circle — Anthropic brand marker
    cc = layer()
    ccd = ImageDraw.Draw(cc)
    ccd.ellipse([(420, 50), (545, 175)], fill=(232, 115, 74, 235), outline=(0, 0, 0, 255), width=5)
    base = comp(base, cc)

    # 9. Green small triangle — forward / approved path
    gt = layer()
    gtd = ImageDraw.Draw(gt)
    gtd.polygon([(900, 125), (1060, 125), (980, 18)], fill=(50, 200, 95, 210), outline=(0, 0, 0, 255), width=3)
    base = comp(base, gt)

    # 10. Scatter of small coloured circles — full spectrum detail
    scatter = layer()
    sd = ImageDraw.Draw(scatter)
    positions = [
        (155, 305), (335, 440), (505, 95), (720, 45), (875, 510),
        (965, 190), (1070, 68), (1115, 445), (50, 475), (440, 245),
        (305, 180), (755, 490), (1020, 335),
    ]
    colors = [
        (255, 215, 0, 220), (205, 38, 48, 220), (255, 255, 255, 200),
        (30, 195, 245, 200), (232, 115, 74, 220), (140, 55, 215, 200),
        (50, 200, 95, 220), (255, 215, 0, 200), (30, 195, 245, 200),
        (205, 38, 48, 220), (140, 55, 215, 190), (255, 215, 0, 210),
        (232, 115, 74, 200),
    ]
    radii = [16, 12, 10, 18, 9, 14, 11, 13, 10, 15, 9, 12, 8]
    for (px, py), col, r in zip(positions, colors, radii):
        sd.ellipse([(px - r, py - r), (px + r, py + r)], fill=col, outline=(0, 0, 0, 255), width=2)
    base = comp(base, scatter)

    # 11. Bold crossing structural lines
    lines = layer()
    ld = ImageDraw.Draw(lines)
    ld.line([(0, 390), (415, 75)],    fill=(0, 0, 0, 255), width=5)
    ld.line([(475, 610), (915, 175)], fill=(0, 0, 0, 255), width=4)
    ld.line([(825, 610), (1150, 285)], fill=(255, 255, 255, 195), width=2)
    base = comp(base, lines)

    return base


def img_calder_20260428():
    """Alexander Calder mobile style — global partnerships, Sydney/Harvard/AWS expansion theme."""
    base = Image.new("RGB", (W, H), (246, 244, 238))  # warm off-white Calder canvas

    # 1. Three-tier mobile armature — three expansion vectors (APAC / Education / AWS)
    arm = layer(); adraw = ImageDraw.Draw(arm)
    # Top horizontal spine
    adraw.line([(100, 130), (1100, 130)], fill=(18, 18, 18, 240), width=5)
    # Central vertical drop
    adraw.line([(600, 130), (600, 290)], fill=(18, 18, 18, 225), width=4)
    # Mid horizontal cross-arm
    adraw.line([(280, 290), (920, 290)], fill=(18, 18, 18, 215), width=4)
    # Left drop (APAC / Sydney)
    adraw.line([(280, 290), (280, 470)], fill=(18, 18, 18, 205), width=3)
    # Centre drop (Education / Harvard)
    adraw.line([(600, 290), (600, 510)], fill=(18, 18, 18, 205), width=3)
    # Right drop (AWS / Bedrock)
    adraw.line([(920, 290), (920, 460)], fill=(18, 18, 18, 205), width=3)
    # Far-left anchor
    adraw.line([(100, 130), (100, 250)], fill=(18, 18, 18, 195), width=3)
    adraw.line([(50, 250), (200, 250)],  fill=(18, 18, 18, 195), width=3)
    adraw.line([(50, 250), (50, 400)],   fill=(18, 18, 18, 180), width=2)
    adraw.line([(200, 250), (200, 385)], fill=(18, 18, 18, 180), width=2)
    # Far-right anchor
    adraw.line([(1100, 130), (1100, 240)], fill=(18, 18, 18, 195), width=3)
    adraw.line([(1010, 240), (1100, 240)], fill=(18, 18, 18, 190), width=3)
    adraw.line([(1010, 240), (1010, 390)], fill=(18, 18, 18, 175), width=2)
    base = comp(base, arm)

    # 2. Primary-coloured bold shapes — each representing an expansion node
    shapes = [
        # Sydney disc — large red circle on left arm (Pacific expansion)
        ("ellipse", [(155, 370), (415, 565)],  (210, 28, 38, 245),  (18, 18, 18, 255), 5),
        # Harvard disc — large yellow circle, centre (education)
        ("ellipse", [(460, 420), (740, 600)],  (245, 195, 0, 240),  (18, 18, 18, 255), 5),
        # AWS disc — large blue circle on right arm (cloud infrastructure)
        ("ellipse", [(780, 360), (1060, 555)], (26, 80, 200, 240),  (18, 18, 18, 255), 5),
        # Spine left anchor — small yellow disc far-left upper
        ("ellipse", [(25, 145), (135, 255)],   (245, 195, 0, 230),  (18, 18, 18, 255), 3),
        # Spine right anchor — small red disc far-right upper
        ("ellipse", [(1040, 50), (1165, 175)], (210, 28, 38, 225),  (18, 18, 18, 255), 3),
        # Sub-left container A — small blue (CBA / Canva partnership)
        ("ellipse", [(22, 310), (125, 415)],   (26, 80, 200, 215),  (18, 18, 18, 255), 2),
        # Sub-left container B — small green (MOU / government)
        ("ellipse", [(170, 300), (270, 400)],  (50, 200, 95, 215),  (18, 18, 18, 255), 2),
        # Sub-right container — small green (CDK / IaC)
        ("ellipse", [(975, 300), (1080, 400)], (50, 200, 95, 210),  (18, 18, 18, 255), 2),
        # Top central circle — Anthropic coral (the hub everything hangs from)
        ("ellipse", [(500, 30), (700, 130)],   (232, 115, 74, 245), (18, 18, 18, 255), 4),
    ]
    for kind, bbox, fill, outline, lw in shapes:
        sl = layer(); sd = ImageDraw.Draw(sl)
        sd.ellipse(bbox, fill=fill, outline=outline, width=lw)
        base = comp(base, sl)

    # 3. Black pivot dots at every junction point
    dots = layer(); ddraw = ImageDraw.Draw(dots)
    pivots = [
        (100, 130), (600, 130), (1100, 130),
        (280, 290), (600, 290), (920, 290),
        (100, 250), (50, 250), (200, 250),
        (1100, 240), (1010, 240),
    ]
    for px, py in pivots:
        ddraw.ellipse([(px - 9, py - 9), (px + 9, py + 9)],
                      fill=(18, 18, 18, 245), outline=(18, 18, 18, 255), width=2)
    base = comp(base, dots)

    # 4. Canvas warmth texture
    tex = layer(); tdraw = ImageDraw.Draw(tex)
    for _ in range(900):
        tx = rng.randint(0, W); ty = rng.randint(0, H)
        tdraw.ellipse([(tx - 1, ty - 1), (tx + 1, ty + 1)], fill=(165, 142, 100, 15))
    base = comp(base, tex)

    return base


def img_rothko_20260429():
    """Mark Rothko colour field — enterprise lockout & revenue milestone; weight of financial scale."""
    # Deep blue-grey background — the gravity of global finance
    base = Image.new("RGB", (W, H), (16, 20, 32))

    def soft_band(img, y0, y1, colour, feather=65):
        """Soft-edged Rothko colour band with luminous edges."""
        bl = layer()
        bd = ImageDraw.Draw(bl)
        r, g, b = colour
        # Core solid band (inset from canvas edges)
        bd.rectangle([(70, y0 + feather), (W - 70, y1 - feather)], fill=(r, g, b, 215))
        # Feathered top edge
        for i in range(feather):
            alpha = int(190 * (i / feather))
            bd.rectangle([(70 + i, y0 + i), (W - 70 - i, y0 + i + 1)], fill=(r, g, b, alpha))
        # Feathered bottom edge
        for i in range(feather):
            alpha = int(190 * ((feather - i) / feather))
            bd.rectangle([(70 + i, y1 - i - 1), (W - 70 - i, y1 - i)], fill=(r, g, b, alpha))
        return comp(img, bl)

    # Top band — cool slate-blue: the restriction, the locked door in Hong Kong
    base = soft_band(base, 25, 225, (38, 68, 118), feather=60)

    # Middle band — warm amber-gold (widest): the $30B revenue milestone, luminous achievement
    base = soft_band(base, 205, 430, (188, 128, 28), feather=72)

    # Bottom band — deep steel-teal: enterprise depth, Microsoft compute, the infrastructure layer
    base = soft_band(base, 408, 605, (24, 80, 100), feather=58)

    # Luminous inner glow on the gold band — the milestone moment
    gl = layer()
    gd = ImageDraw.Draw(gl)
    for i in range(55):
        alpha = int(65 * (1 - i / 55))
        gd.rectangle([(190 + i, 262 + i), (W - 190 - i, 372 - i)], fill=(248, 210, 90, alpha))
    base = comp(base, gl)

    # Subtle cool bloom along the top band — the restriction's cold presence
    bl2 = layer()
    bd2 = ImageDraw.Draw(bl2)
    for i in range(70):
        alpha = int(35 * (1 - i / 70))
        bd2.ellipse([(W//2 - 240 - i*2, 15 - i), (W//2 + 240 + i*2, 190 + i)],
                    fill=(80, 130, 200, alpha))
    base = comp(base, bl2)

    # Fine luminous edge lines between bands — Rothko's characteristic band borders
    el = layer()
    ed = ImageDraw.Draw(el)
    # Border between top (blue) and gold bands
    for i in range(12):
        alpha = max(0, 50 - i * 4)
        ed.rectangle([(70, 215 + i), (W - 70, 217 + i)], fill=(220, 180, 80, alpha))
    # Border between gold and teal bands
    for i in range(12):
        alpha = max(0, 50 - i * 4)
        ed.rectangle([(70, 420 + i), (W - 70, 422 + i)], fill=(120, 200, 200, alpha))
    base = comp(base, el)

    return base


def img_seurat_20260501():
    """Georges Seurat pointillist — DoD/AI sector rivalry, dense data-field of competing signals."""
    base = Image.new("RGB", (W, H), (14, 22, 48))   # deep navy bg

    # 1. Dense dot field — thousands of coloured points building the AI landscape
    dl = layer()
    dd = ImageDraw.Draw(dl)
    spectral = [
        (220, 40, 40), (220, 100, 30), (210, 180, 30),
        (40, 180, 80), (30, 120, 220), (130, 40, 210),
        (220, 60, 140), (255, 255, 255),
    ]
    for _ in range(4200):
        sx = rng.randint(0, W)
        sy = rng.randint(0, H)
        r = rng.randint(2, 6)
        col = spectral[rng.randint(0, len(spectral) - 1)]
        alpha = rng.randint(50, 200)
        dd.ellipse([(sx - r, sy - r), (sx + r, sy + r)], fill=(col[0], col[1], col[2], alpha))
    base = comp(base, dl)

    # 2. Seven bright company orbs — the competitors in the DoD deal
    orbs = [
        (180, 160, 70, (220, 40, 40, 200)),   # red
        (380, 110, 55, (30, 120, 220, 190)),   # blue
        (600, 200, 65, (210, 180, 30, 200)),   # yellow
        (820, 130, 60, (40, 180, 80, 190)),    # green
        (1000, 220, 70, (220, 100, 30, 200)),  # orange
        (490, 420, 80, (255, 255, 255, 170)),  # white — Anthropic excluded
        (750, 390, 55, (130, 40, 210, 190)),   # violet
    ]
    for cx, cy, r, col in orbs:
        ol = layer()
        od = ImageDraw.Draw(ol)
        od.ellipse([(cx - r, cy - r), (cx + r, cy + r)], fill=col)
        # Halo of dots around each orb
        for _ in range(200):
            angle = rng.uniform(0, 2 * math.pi)
            dist = rng.uniform(r + 3, r + 30)
            dx = int(cx + math.cos(angle) * dist)
            dy = int(cy + math.sin(angle) * dist)
            dr = rng.randint(1, 4)
            dd2 = ImageDraw.Draw(ol)
            dd2.ellipse([(dx - dr, dy - dr), (dx + dr, dy + dr)], fill=(col[0], col[1], col[2], rng.randint(60, 160)))
        base = comp(base, ol)

    # 3. Large exclusion ring around the white orb (Anthropic)
    rl = layer()
    rd = ImageDraw.Draw(rl)
    for i in range(8):
        r_ring = 90 + i * 12
        rd.arc([(490 - r_ring, 420 - r_ring), (490 + r_ring, 420 + r_ring)],
               start=0, end=360, fill=(255, 80, 80, max(10, 80 - i * 9)), width=2)
    base = comp(base, rl)

    # 4. Dark "exclusion" cross over white orb
    xl = layer()
    xd = ImageDraw.Draw(xl)
    xd.line([(455, 385), (525, 455)], fill=(200, 30, 30, 180), width=5)
    xd.line([(525, 385), (455, 455)], fill=(200, 30, 30, 180), width=5)
    base = comp(base, xl)

    return base


def img_miro_20260502():
    """Joan Miró — biomorphic blobs and stars for Claude Code release cycles."""
    base = Image.new("RGB", (W, H), (18, 14, 55))   # deep indigo

    # 1. Star scatter — release versions
    sl = layer()
    sd = ImageDraw.Draw(sl)
    for _ in range(35):
        sx = rng.randint(30, W - 30)
        sy = rng.randint(30, H - 30)
        r = rng.randint(4, 14)
        col_choices = [(255, 220, 0, 220), (255, 80, 80, 200), (255, 255, 255, 200)]
        col = col_choices[rng.randint(0, 2)]
        # 5-point star
        pts = []
        for i in range(10):
            angle = math.pi / 5 * i - math.pi / 2
            rr = r if i % 2 == 0 else r // 2
            pts.append((int(sx + rr * math.cos(angle)), int(sy + rr * math.sin(angle))))
        sd.polygon(pts, fill=col)
    base = comp(base, sl)

    # 2. Large bold biomorphic blobs (Miró primaries)
    blobs = [
        (160, 300, 130, 95, (220, 40, 40, 210)),    # red blob left
        (600, 200, 160, 120, (255, 210, 0, 200)),   # yellow blob centre-top
        (950, 380, 140, 100, (30, 80, 220, 200)),   # blue blob right
        (400, 450, 110, 80, (255, 255, 255, 180)),  # white small blob
        (780, 180, 100, 70, (220, 40, 40, 180)),    # red top-right
    ]
    for cx, cy, rw, rh, col in blobs:
        bl = layer()
        bd = ImageDraw.Draw(bl)
        bd.ellipse([(cx - rw, cy - rh), (cx + rw, cy + rh)], fill=col, outline=(0, 0, 0, 255), width=4)
        base = comp(base, bl)

    # 3. Black connecting lines
    ll = layer()
    ld = ImageDraw.Draw(ll)
    lines = [(160, 300, 400, 450), (400, 450, 600, 200), (600, 200, 950, 380), (950, 380, 780, 180)]
    for ax, ay, bx, by in lines:
        ld.line([(ax, ay), (bx, by)], fill=(0, 0, 0, 255), width=5)
    base = comp(base, ll)

    # 4. Small circle accents (Miró dots)
    al = layer()
    ad = ImageDraw.Draw(al)
    accent_pos = [(250, 150), (500, 350), (700, 480), (1050, 200), (100, 500), (1100, 530)]
    for ax, ay in accent_pos:
        r = rng.randint(8, 22)
        col = [(255, 210, 0, 230), (255, 80, 80, 220), (255, 255, 255, 200)][rng.randint(0, 2)]
        ad.ellipse([(ax - r, ay - r), (ax + r, ay + r)], fill=col, outline=(0, 0, 0, 200), width=3)
    base = comp(base, al)

    return base


def img_franz_marc_20260503():
    """Franz Marc — jewel-toned stylised animal/nature shapes — team practices, collaborative safety."""
    base = Image.new("RGB", (W, H), (12, 28, 68))   # deep cobalt bg

    # 1. Cobalt and emerald interlocking geometric nature shapes
    shapes = [
        # Large cobalt-blue arch (stylised animal body)
        [(100, 580), (100, 300), (300, 150), (500, 300), (500, 580)],
        # Emerald green flowing form (second 'animal')
        [(500, 550), (500, 250), (700, 100), (900, 250), (900, 550)],
        # Deep amber form (third body)
        [(850, 580), (850, 320), (1050, 180), (1200, 320), (1200, 580)],
    ]
    colors = [
        (35, 95, 200, 200),   # cobalt blue
        (20, 160, 80, 190),   # emerald green
        (190, 130, 20, 185),  # amber
    ]
    for pts, col in zip(shapes, colors):
        fl = layer()
        fd = ImageDraw.Draw(fl)
        fd.polygon(pts, fill=col, outline=(0, 0, 0, 200), width=3)
        base = comp(base, fl)

    # 2. Jewel-toned leaf/petal accents across the canvas
    petals = [
        (250, 200, 80, 50, 30, (200, 30, 120, 170)),    # magenta
        (700, 350, 90, 55, -20, (240, 180, 20, 180)),   # gold
        (1050, 240, 70, 40, 45, (80, 200, 200, 170)),   # teal
        (400, 480, 75, 45, 15, (160, 40, 200, 160)),    # violet
        (900, 150, 60, 35, -30, (220, 80, 30, 170)),    # rust
    ]
    for cx, cy, rw, rh, rot, col in petals:
        pl = layer()
        pd = ImageDraw.Draw(pl)
        # Approximate ellipse at angle using polygon
        pts = []
        for i in range(36):
            angle = math.pi * 2 * i / 36
            rot_r = math.radians(rot)
            px = cx + rw * math.cos(angle) * math.cos(rot_r) - rh * math.sin(angle) * math.sin(rot_r)
            py = cy + rw * math.cos(angle) * math.sin(rot_r) + rh * math.sin(angle) * math.cos(rot_r)
            pts.append((int(px), int(py)))
        pd.polygon(pts, fill=col)
        base = comp(base, pl)

    # 3. Fine dark contour lines connecting forms (Franz Marc's bold outlines)
    cl = layer()
    cd = ImageDraw.Draw(cl)
    contours = [(300, 150, 500, 100), (500, 100, 700, 100), (700, 100, 900, 250),
                (150, 400, 300, 300), (900, 400, 1050, 300)]
    for ax, ay, bx, by in contours:
        cd.line([(ax, ay), (bx, by)], fill=(0, 0, 0, 200), width=4)
    base = comp(base, cl)

    # 4. White star/moon highlights
    hl = layer()
    hd = ImageDraw.Draw(hl)
    for hx, hy in [(200, 100), (800, 80), (1100, 450), (450, 250)]:
        hd.ellipse([(hx - 15, hy - 15), (hx + 15, hy + 15)], fill=(255, 255, 255, 180))
    base = comp(base, hl)

    return base


def img_klee_20260504():
    """Paul Klee colour-cell grid — enterprise network, cells, Blackstone/Goldman grid."""
    base = Image.new("RGB", (W, H), (22, 18, 14))   # very dark warm bg

    # 1. Klee-style coloured grid cells
    cols_palette = [
        (180, 60, 30), (210, 140, 20), (30, 100, 180),
        (60, 160, 80), (180, 40, 120), (220, 200, 30),
        (80, 40, 160), (180, 100, 40), (30, 140, 140),
        (200, 60, 60), (40, 180, 140), (160, 160, 60),
    ]
    cell_w, cell_h = 75, 63
    for row in range(10):
        for col in range(16):
            cx = col * cell_w + rng.randint(-5, 5)
            cy = row * cell_h + rng.randint(-5, 5)
            cw = cell_w + rng.randint(-8, 8)
            ch = cell_h + rng.randint(-8, 8)
            col_idx = (row * 3 + col * 2) % len(cols_palette)
            alpha = rng.randint(90, 200)
            cl = layer()
            cd = ImageDraw.Draw(cl)
            cd.rectangle([(cx, cy), (cx + cw, cy + ch)], fill=(cols_palette[col_idx][0], cols_palette[col_idx][1], cols_palette[col_idx][2], alpha))
            base = comp(base, cl)

    # 2. Dark grid lines on top
    gl = layer()
    gd = ImageDraw.Draw(gl)
    for col in range(17):
        gd.line([(col * cell_w, 0), (col * cell_w, H)], fill=(20, 16, 12, 200), width=3)
    for row in range(11):
        gd.line([(0, row * cell_h), (W, row * cell_h)], fill=(20, 16, 12, 200), width=3)
    base = comp(base, gl)

    # 3. White node circles at grid intersections (Klee's compositional nodes)
    nl = layer()
    nd = ImageDraw.Draw(nl)
    for row in range(1, 10):
        for col in range(1, 16):
            if rng.random() < 0.3:
                nx = col * cell_w
                ny = row * cell_h
                nr = rng.randint(4, 10)
                nd.ellipse([(nx - nr, ny - nr), (nx + nr, ny + nr)], fill=(255, 255, 255, 200), outline=(20, 16, 12, 255), width=2)
    base = comp(base, nl)

    return base


def img_moholy_20260505():
    """László Moholy-Nagy Bauhaus — transparent overlapping circles + rectangles — finance agent precision."""
    base = Image.new("RGB", (W, H), (245, 242, 238))   # warm white bg

    # 1. Large overlapping transparent circles (Moholy's core motif)
    circle_data = [
        (300, 280, 220, (220, 40, 40, 100)),    # red large
        (600, 200, 190, (30, 80, 200, 100)),    # blue
        (900, 300, 200, (220, 180, 20, 100)),   # yellow
        (450, 430, 160, (30, 150, 80, 90)),     # green
        (800, 430, 170, (180, 30, 180, 85)),    # violet
        (150, 180, 130, (220, 40, 40, 80)),     # red small left
        (1050, 200, 140, (30, 80, 200, 75)),    # blue right
    ]
    for cx, cy, r, col in circle_data:
        cl = layer()
        cd = ImageDraw.Draw(cl)
        cd.ellipse([(cx - r, cy - r), (cx + r, cy + r)], fill=col, outline=(col[0]//2, col[1]//2, col[2]//2, 200), width=3)
        base = comp(base, cl)

    # 2. Bold horizontal and vertical bars (Bauhaus structure)
    rl = layer()
    rd = ImageDraw.Draw(rl)
    bars = [
        (0, 280, W, 295, (30, 30, 30, 180)),     # thick horizontal
        (580, 0, 595, H, (30, 30, 30, 160)),     # thick vertical
        (0, 500, W, 508, (180, 30, 30, 120)),    # thin red horizontal
        (300, 0, 308, H, (30, 80, 200, 100)),    # thin blue vertical
    ]
    for bx0, by0, bx1, by1, col in bars:
        rd.rectangle([(bx0, by0), (bx1, by1)], fill=col)
    base = comp(base, rl)

    # 3. Small primary-colour squares at intersections
    sq_l = layer()
    sq_d = ImageDraw.Draw(sq_l)
    squares = [
        (294, 274, (220, 40, 40, 220)), (294, 494, (30, 80, 200, 220)),
        (574, 274, (220, 180, 20, 220)), (574, 494, (30, 150, 80, 200)),
    ]
    for sx, sy, col in squares:
        sq_d.rectangle([(sx, sy), (sx + 22, sy + 22)], fill=col)
    base = comp(base, sq_l)

    # 4. Fine radiating lines from centre (transparency/trust visual)
    tl = layer()
    td = ImageDraw.Draw(tl)
    cx, cy = W // 2, H // 2
    for i in range(24):
        angle = math.pi * 2 * i / 24
        ex = int(cx + 500 * math.cos(angle))
        ey = int(cy + 500 * math.sin(angle))
        td.line([(cx, cy), (ex, ey)], fill=(100, 100, 100, 30), width=1)
    base = comp(base, tl)

    return base


def img_delaunay_20260506():
    """Robert Delaunay spectral rings — Code with Claude + SpaceX space-signal theme."""
    base = Image.new("RGB", (W, H), (8, 6, 24))   # near-black bg

    # 1. Large overlapping spectral disc pair (left = earth/code, right = space/satellite)
    disc_data = [
        (350, 310, 260),   # left disc centre — code/SF conference
        (870, 300, 240),   # right disc centre — space/Colossus
    ]
    spectral_rings = [
        (180, 0, 0), (180, 80, 0), (180, 160, 0),
        (0, 160, 0), (0, 80, 180), (80, 0, 180),
        (160, 0, 140), (200, 200, 200),
    ]
    for cx, cy, max_r in disc_data:
        for i, col in enumerate(spectral_rings):
            r = max_r - i * 28
            if r < 5:
                break
            rl = layer()
            rd = ImageDraw.Draw(rl)
            alpha = 160 if i < 3 else 120
            rd.ellipse([(cx - r, cy - r), (cx + r, cy + r)], fill=(col[0], col[1], col[2], alpha))
            base = comp(base, rl)

    # 2. Connecting ring arcs between the two discs (signal transmission)
    al = layer()
    ad = ImageDraw.Draw(al)
    for i in range(6):
        r_arc = 120 + i * 35
        mid_x = (350 + 870) // 2
        ad.arc([(mid_x - r_arc, 310 - r_arc // 2), (mid_x + r_arc, 310 + r_arc // 2)],
               start=200, end=340, fill=(200, 200, 200, max(20, 90 - i * 12)), width=3)
    base = comp(base, al)

    # 3. Small satellite rings in upper corners
    for scx, scy, sr in [(120, 90, 60), (1080, 100, 55), (600, 60, 50)]:
        for i, col in enumerate(spectral_rings[:5]):
            r = sr - i * 10
            if r < 4:
                break
            sl = layer()
            sd = ImageDraw.Draw(sl)
            sd.ellipse([(scx - r, scy - r), (scx + r, scy + r)], fill=(col[0], col[1], col[2], 140))
            base = comp(base, sl)

    # 4. White star dots — the NVIDIA GPU count
    stl = layer()
    std = ImageDraw.Draw(stl)
    for _ in range(120):
        sx = rng.randint(0, W)
        sy = rng.randint(0, H)
        sr = rng.randint(1, 3)
        std.ellipse([(sx - sr, sy - sr), (sx + sr, sy + sr)], fill=(255, 255, 255, rng.randint(80, 200)))
    base = comp(base, stl)

    return base


def img_malevich_20260507():
    """Kazimir Malevich Suprematism — bold geometric shapes — multi-agent orchestration pure structure."""
    base = Image.new("RGB", (W, H), (245, 238, 225))   # cream bg

    # 1. Large black central square — the lead/orchestrator agent
    ml = layer()
    md = ImageDraw.Draw(ml)
    md.rectangle([(430, 170), (770, 460)], fill=(18, 16, 14, 255))
    base = comp(base, ml)

    # 2. Red tilted rectangle — primary specialist
    rl = layer()
    rd = ImageDraw.Draw(rl)
    pts = []
    cx, cy, w, h, angle = 200, 350, 180, 70, -25
    rot = math.radians(angle)
    corners = [(-w//2, -h//2), (w//2, -h//2), (w//2, h//2), (-w//2, h//2)]
    for px, py in corners:
        rx = int(cx + px * math.cos(rot) - py * math.sin(rot))
        ry = int(cy + px * math.sin(rot) + py * math.cos(rot))
        pts.append((rx, ry))
    rd.polygon(pts, fill=(200, 30, 30, 240))
    base = comp(base, rl)

    # 3. Navy blue tilted rectangle — second specialist
    bl = layer()
    bd = ImageDraw.Draw(bl)
    pts = []
    cx, cy, w, h, angle = 1000, 250, 165, 65, 20
    rot = math.radians(angle)
    for px, py in [(-w//2, -h//2), (w//2, -h//2), (w//2, h//2), (-w//2, h//2)]:
        rx = int(cx + px * math.cos(rot) - py * math.sin(rot))
        ry = int(cy + px * math.sin(rot) + py * math.cos(rot))
        pts.append((rx, ry))
    bd.polygon(pts, fill=(20, 40, 140, 230))
    base = comp(base, bl)

    # 4. Yellow bold bar — third specialist (horizontal)
    yl = layer()
    yd = ImageDraw.Draw(yl)
    pts = []
    cx, cy, w, h, angle = 600, 520, 350, 55, -8
    rot = math.radians(angle)
    for px, py in [(-w//2, -h//2), (w//2, -h//2), (w//2, h//2), (-w//2, h//2)]:
        rx = int(cx + px * math.cos(rot) - py * math.sin(rot))
        ry = int(cy + px * math.sin(rot) + py * math.cos(rot))
        pts.append((rx, ry))
    yd.polygon(pts, fill=(220, 185, 15, 230))
    base = comp(base, yl)

    # 5. Small black connecting circles — the shared filesystem/coordination points
    cl = layer()
    cd = ImageDraw.Draw(cl)
    for px, py in [(430, 320), (770, 320), (600, 460), (200, 290), (1000, 215)]:
        cd.ellipse([(px - 12, py - 12), (px + 12, py + 12)], fill=(18, 16, 14, 220))
    base = comp(base, cl)

    # 6. Thin black lines connecting orchestrator to specialists
    ll = layer()
    ld = ImageDraw.Draw(ll)
    ld.line([(430, 320), (200, 350)], fill=(18, 16, 14, 200), width=3)
    ld.line([(770, 320), (1000, 250)], fill=(18, 16, 14, 200), width=3)
    ld.line([(600, 460), (600, 520)], fill=(18, 16, 14, 200), width=3)
    base = comp(base, ll)

    return base


def img_leger_20260508():
    """Fernand Léger — bold mechanical industrial shapes — Akamai cloud infrastructure surge."""
    base = Image.new("RGB", (W, H), (12, 14, 28))   # near-black bg

    # 1. Bold mechanical cylinders/pipes (cloud infra)
    pipes = [
        (0, 180, 400, 240, (180, 180, 180, 200)),    # horizontal left
        (500, 0, 560, 630, (120, 120, 140, 190)),    # vertical centre
        (650, 300, 1200, 360, (200, 160, 30, 190)),  # horizontal right gold
        (880, 0, 940, 400, (180, 60, 30, 180)),      # vertical red-orange right
    ]
    for x0, y0, x1, y1, col in pipes:
        pl = layer()
        pd = ImageDraw.Draw(pl)
        pd.rectangle([(x0, y0), (x1, y1)], fill=col)
        # Highlight edge
        if y1 - y0 > x1 - x0:  # vertical
            pd.rectangle([(x0, y0), (x0 + 8, y1)], fill=(min(col[0]+50, 255), min(col[1]+50, 255), min(col[2]+50, 255), 150))
        else:
            pd.rectangle([(x0, y0), (x1, y0 + 8)], fill=(min(col[0]+50, 255), min(col[1]+50, 255), min(col[2]+50, 255), 150))
        base = comp(base, pl)

    # 2. Bold primary geometric shapes — Léger's flat forms
    shapes = [
        [(100, 380), (380, 380), (380, 580), (100, 580)],   # large grey square
        [(640, 80), (840, 80), (840, 280), (640, 280)],     # red square
        [(960, 380), (1180, 380), (1180, 580), (960, 580)], # yellow square
    ]
    shape_colors = [(70, 80, 100, 200), (200, 50, 30, 210), (210, 180, 20, 200)]
    for pts, col in zip(shapes, shape_colors):
        fl = layer()
        fd = ImageDraw.Draw(fl)
        fd.polygon(pts, fill=col, outline=(220, 220, 220, 180), width=4)
        base = comp(base, fl)

    # 3. Bold circular gears/wheels
    gl = layer()
    gd = ImageDraw.Draw(gl)
    for gcx, gcy, gr, gcol in [(240, 480, 85, (80, 90, 110, 210)), (740, 180, 75, (200, 50, 30, 200)), (1070, 480, 80, (200, 170, 20, 200))]:
        gd.ellipse([(gcx - gr, gcy - gr), (gcx + gr, gcy + gr)], fill=gcol, outline=(220, 220, 220, 200), width=6)
        gd.ellipse([(gcx - gr // 3, gcy - gr // 3), (gcx + gr // 3, gcy + gr // 3)], fill=(12, 14, 28, 255))
    base = comp(base, gl)

    # 4. White bold outlines (Léger's black outlines in white for dark bg)
    ol = layer()
    od = ImageDraw.Draw(ol)
    od.line([(0, 180), (1200, 180)], fill=(220, 220, 220, 120), width=4)
    od.line([(500, 0), (500, 630)], fill=(220, 220, 220, 100), width=4)
    base = comp(base, ol)

    return base


def img_mondrian_20260509():
    """Piet Mondrian grid — structured Claude Code releases, cache and plugin system."""
    base = Image.new("RGB", (W, H), (245, 240, 225))

    YELLOW = (255, 215, 0)
    RED    = (220, 40, 40)
    BLUE   = (30, 80, 200)
    BLACK  = (20, 20, 20)

    # Grid lines at cache-themed spacings
    grid_x = [0, 90, 200, 330, 460, 590, 720, 840, 960, 1080, 1200, W]
    grid_y = [0, 70, 155, 240, 340, 440, 530, H]
    band_w = 14

    for gx in grid_x[1:-1]:
        base_d = ImageDraw.Draw(base)
        base_d.rectangle([(gx - band_w // 2, 0), (gx + band_w // 2, H)], fill=YELLOW)
    for gy in grid_y[1:-1]:
        base_d = ImageDraw.Draw(base)
        base_d.rectangle([(0, gy - band_w // 2), (W, gy + band_w // 2)], fill=YELLOW)

    # Intersection accents
    cycle_colors = [RED, BLUE, YELLOW, (245, 240, 225), RED, BLUE, RED, (245, 240, 225)]
    idx = 0
    draw = ImageDraw.Draw(base)
    for gx in grid_x[1:-1]:
        for gy in grid_y[1:-1]:
            col = cycle_colors[idx % len(cycle_colors)]
            idx += 1
            cx = gx - band_w // 2
            cy = gy - band_w // 2
            draw.rectangle([(cx - 4, cy - 4), (cx + 14, cy + 14)], fill=col)

    # Coloured cells
    inset = band_w // 2 + 2
    colored_cells = [
        (0, 0, RED), (2, 1, BLUE), (4, 0, RED),
        (1, 2, BLUE), (5, 1, RED), (7, 2, BLUE),
        (3, 4, RED), (6, 3, BLUE), (9, 1, RED),
        (8, 5, BLUE), (10, 3, RED),
    ]
    for ci, cj, col in colored_cells:
        if ci < len(grid_x) - 1 and cj < len(grid_y) - 1:
            x0 = grid_x[ci] + inset
            y0 = grid_y[cj] + inset
            x1 = grid_x[ci + 1] - inset
            y1 = grid_y[cj + 1] - inset
            if x1 > x0 and y1 > y0:
                draw.rectangle([(x0, y0), (x1, y1)], fill=col)

    for gx in grid_x:
        draw.line([(gx, 0), (gx, H)], fill=BLACK, width=2)
    for gy in grid_y:
        draw.line([(0, gy), (W, gy)], fill=BLACK, width=2)

    return base


def img_balla_20260510():
    """Giacomo Balla Futurism — radiating motion lines from VP — fiction-based character training, dynamic values."""
    base = Image.new("RGB", (W, H), (8, 6, 18))   # near-black bg

    # 1. Multiple vanishing points radiating planes — different training 'stories' converging
    vps = [(200, 315), (600, 150), (1000, 400)]
    plane_colors = [
        [(220, 30, 30), (220, 100, 30), (200, 180, 20)],    # warm — conflict narratives
        [(30, 100, 220), (30, 180, 180), (100, 30, 200)],   # cool — cooperative narratives
        [(200, 200, 200), (160, 160, 160), (120, 120, 120)], # neutral — factual text
    ]
    for (vpx, vpy), pc in zip(vps, plane_colors):
        for i, col in enumerate(pc):
            angle_start = i * 60 + 10
            for j in range(8):
                angle = math.radians(angle_start + j * 7)
                length = rng.randint(200, 500)
                ex = int(vpx + length * math.cos(angle))
                ey = int(vpy + length * math.sin(angle))
                pl = layer()
                pd = ImageDraw.Draw(pl)
                width = max(1, 6 - j)
                alpha = max(20, 140 - j * 15)
                pd.line([(vpx, vpy), (ex, ey)], fill=(col[0], col[1], col[2], alpha), width=width)
                base = comp(base, pl)

    # 2. Bold central burst — the training moment where fiction reshapes character
    bl = layer()
    bd = ImageDraw.Draw(bl)
    cx, cy = 600, 315
    for i in range(36):
        angle = math.pi * 2 * i / 36
        for r in [40, 70, 100]:
            ex = int(cx + r * math.cos(angle))
            ey = int(cy + r * math.sin(angle))
            dr = max(1, 5 - r // 30)
            col_r = int(200 + 55 * math.sin(angle))
            col_g = int(100 + 100 * math.cos(angle))
            bd.ellipse([(ex - dr, ey - dr), (ex + dr, ey + dr)], fill=(col_r, col_g, 50, 200))
    base = comp(base, bl)

    # 3. Motion arc lines (Balla's speed lines)
    al = layer()
    ad = ImageDraw.Draw(al)
    for i in range(12):
        r_arc = 120 + i * 25
        for vpx, vpy in vps:
            ad.arc([(vpx - r_arc, vpy - r_arc // 2), (vpx + r_arc, vpy + r_arc // 2)],
                   start=rng.randint(180, 240), end=rng.randint(300, 360),
                   fill=(220, 220, 220, max(10, 60 - i * 4)), width=2)
    base = comp(base, al)

    # 4. Scattered bright specks — the data points that form the training signal
    sl = layer()
    sd = ImageDraw.Draw(sl)
    for _ in range(500):
        sx = rng.randint(0, W)
        sy = rng.randint(0, H)
        sr = rng.randint(1, 3)
        alpha = rng.randint(60, 200)
        col = [(220, 30, 30), (30, 120, 220), (220, 180, 20), (255, 255, 255)][rng.randint(0, 3)]
        sd.ellipse([(sx - sr, sy - sr), (sx + sr, sy + sr)], fill=(col[0], col[1], col[2], alpha))
    base = comp(base, sl)

    return base


def img_lissitzky_20260511():
    """El Lissitzky Constructivism — white/cream bg, bold red+black bars — stock market structure, regulatory."""
    base = Image.new("RGB", (W, H), (248, 244, 236))   # cream bg

    draw = ImageDraw.Draw(base)

    # 1. Bold diagonal red bar (the dominant Lissitzky element — regulatory sweep)
    pts_red = [(0, 180), (700, 180), (1200, 0), (1200, 80), (700, 260), (0, 260)]
    draw.polygon(pts_red, fill=(200, 30, 30))

    # 2. Bold black horizontal bar (market authority)
    draw.rectangle([(0, 380), (W, 440)], fill=(18, 16, 14))

    # 3. Bold vertical black bar (the IPO preparation axis)
    draw.rectangle([(540, 0), (600, H)], fill=(18, 16, 14))

    # 4. Red circles at structural junctions (Lissitzky's node points)
    cl = layer()
    cd = ImageDraw.Draw(cl)
    for cx, cy in [(540, 180), (600, 180), (540, 440), (600, 440)]:
        cd.ellipse([(cx - 22, cy - 22), (cx + 22, cy + 22)], fill=(200, 30, 30, 255))
    base = comp(base, cl)

    # 5. Thin red diagonal lines (secondary Lissitzky bars)
    tl = layer()
    td = ImageDraw.Draw(tl)
    for i in range(5):
        y_off = i * 40
        td.line([(0, 300 + y_off), (540, 180 + y_off // 2)], fill=(200, 30, 30, 100), width=2)
        td.line([(600, 200 + y_off // 2), (W, 350 + y_off)], fill=(200, 30, 30, 80), width=2)
    base = comp(base, tl)

    # 6. White rectangle cutout over red bar (pure Lissitzky geometric tension)
    wl = layer()
    wd = ImageDraw.Draw(wl)
    wd.rectangle([(200, 190), (400, 250)], fill=(248, 244, 236, 230))
    wd.rectangle([(800, 195), (1000, 248)], fill=(248, 244, 236, 210))
    base = comp(base, wl)

    return base


def img_lissitzky_20260520():
    """El Lissitzky Constructivism — white/cream bg, bold red+black geometry — SDK acquisition, developer toolchain."""
    base = Image.new("RGB", (W, H), (245, 242, 232))   # warm cream bg

    draw = ImageDraw.Draw(base)

    # 1. Thick black vertical spine (the SDK / API axis)
    draw.rectangle([(480, 0), (550, H)], fill=(14, 12, 10))

    # 2. Bold diagonal red bar sweeping lower-left to upper-right (acquisition momentum)
    pts_red = [(0, 420), (480, 160), (550, 160), (550, 200), (80, 450), (0, 450)]
    draw.polygon(pts_red, fill=(195, 28, 28))

    # 3. Black horizontal bar (toolchain consolidation)
    draw.rectangle([(0, 310), (480, 365)], fill=(14, 12, 10))

    # 4. Large red circle at the intersection (Lissitzky's focal node — the deal)
    cl = layer()
    cd = ImageDraw.Draw(cl)
    cd.ellipse([(440, 140), (590, 290)], fill=(195, 28, 28, 240))
    base = comp(base, cl)

    # 5. White cutout rectangle over red bar (geometric tension)
    wl = layer()
    wd = ImageDraw.Draw(wl)
    wd.rectangle([(120, 320), (340, 355)], fill=(245, 242, 232, 220))
    base = comp(base, wl)

    # 6. Secondary thin red bars (SDK languages — TypeScript, Python, Go, Java, Ruby)
    sl = layer()
    sd = ImageDraw.Draw(sl)
    lang_y = [80, 120, 160, 200, 240]
    for i, y in enumerate(lang_y):
        x_end = 250 + i * 45
        sd.rectangle([(560, y), (560 + x_end, y + 14)], fill=(195, 28, 28, 180))
    base = comp(base, sl)

    # 7. Small black square accents (Lissitzky structural nodes)
    for sx, sy in [(480, 310), (550, 310), (480, 365), (550, 365)]:
        draw.rectangle([(sx - 10, sy - 10), (sx + 10, sy + 10)], fill=(14, 12, 10))

    return base


def img_kandinsky_20260512():
    """Wassily Kandinsky — bold primaries, diagonals, circles + triangles — valuation complexity, IPO momentum."""
    base = Image.new("RGB", (W, H), (18, 34, 72))

    # 1. Diagonal grid
    grid_layer = layer()
    gd = ImageDraw.Draw(grid_layer)
    step = 58
    line_color = (255, 255, 255, 22)
    for offset in range(-H, W + H, step):
        gd.line([(offset, 0), (offset + H, H)], fill=line_color, width=1)
    for offset in range(0, W + H + step, step):
        gd.line([(offset, 0), (offset - H, H)], fill=line_color, width=1)
    base = comp(base, grid_layer)

    # 2. Large gold circle (the valuation balloon)
    c_layer = layer()
    cd = ImageDraw.Draw(c_layer)
    cd.ellipse([(580, -80), (1100, 440)], fill=(255, 215, 0, 220), outline=(0, 0, 0, 255), width=6)
    base = comp(base, c_layer)

    # 3. Red upward triangle (market momentum)
    t_layer = layer()
    td = ImageDraw.Draw(t_layer)
    td.polygon([(150, 560), (450, 560), (300, 160)], fill=(220, 30, 50, 220), outline=(0, 0, 0, 255))
    base = comp(base, t_layer)

    # 4. Blue pie-slice (investor share)
    p_layer = layer()
    pd = ImageDraw.Draw(p_layer)
    pd.pieslice([(780, 350), (1150, 620)], start=170, end=340, fill=(30, 90, 220, 200), outline=(0, 0, 0, 255), width=5)
    base = comp(base, p_layer)

    # 5. Large arc (market curve)
    a_layer = layer()
    ad = ImageDraw.Draw(a_layer)
    ad.arc([(30, 40), (560, 560)], start=250, end=60, fill=(0, 0, 0, 255), width=8)
    base = comp(base, a_layer)

    # 6. Orange accent circle
    oc_layer = layer()
    ocd = ImageDraw.Draw(oc_layer)
    ocd.ellipse([(80, 60), (260, 240)], fill=(255, 120, 20, 220), outline=(0, 0, 0, 255), width=5)
    base = comp(base, oc_layer)

    # 7. Purple circle (EU/regulatory overlay)
    pc_layer = layer()
    pcd = ImageDraw.Draw(pc_layer)
    pcd.ellipse([(350, 20), (510, 180)], fill=(150, 50, 200, 200), outline=(0, 0, 0, 255), width=4)
    base = comp(base, pc_layer)

    # 8. Green diamond (data point)
    gm_layer = layer()
    gmd = ImageDraw.Draw(gm_layer)
    gmd.polygon([(520, 400), (610, 300), (700, 400), (610, 500)], fill=(40, 180, 90, 200), outline=(0, 0, 0, 255), width=4)
    base = comp(base, gm_layer)

    # 9. Scatter circles (market signals)
    scatter = layer()
    sd = ImageDraw.Draw(scatter)
    positions = [(130, 350), (310, 420), (480, 120), (720, 40), (860, 520), (950, 210), (1060, 70), (1110, 480), (50, 510), (420, 310)]
    colors = [(255, 215, 0, 220), (220, 30, 50, 220), (255, 255, 255, 200), (0, 240, 255, 200),
              (255, 120, 20, 220), (150, 50, 200, 200), (50, 220, 50, 220), (255, 215, 0, 200),
              (0, 240, 255, 200), (220, 30, 50, 220)]
    radii = [18, 14, 11, 20, 9, 16, 13, 15, 12, 17]
    for (px, py), col, r in zip(positions, colors, radii):
        sd.ellipse([(px - r, py - r), (px + r, py + r)], fill=col, outline=(0, 0, 0, 255), width=2)
    base = comp(base, scatter)

    # 10. Bold lines
    lines_layer = layer()
    ld = ImageDraw.Draw(lines_layer)
    ld.line([(0, 440), (420, 110)], fill=(0, 0, 0, 255), width=4)
    ld.line([(480, 610), (880, 210)], fill=(0, 0, 0, 255), width=3)
    ld.line([(780, 610), (1100, 280)], fill=(255, 255, 255, 255), width=2)
    base = comp(base, lines_layer)

    return base


def img_klimt_20260430():
    """Gustav Klimt — dark bg, gold spirals + mosaic fragments — creative tools connector launch theme."""
    base = Image.new("RGB", (W, H), (6, 3, 12))   # near-black deep indigo bg

    # 1. Dense gold tesserae field — Klimt's scattered gold leaf across the whole canvas
    sl = layer()
    sd = ImageDraw.Draw(sl)
    for _ in range(600):
        sx = rng.randint(0, W)
        sy = rng.randint(0, H)
        sr = rng.randint(1, 7)
        alpha = rng.randint(40, 180)
        sd.ellipse([(sx - sr, sy - sr), (sx + sr, sy + sr)], fill=(218, 165, 32, alpha))
    base = comp(base, sl)

    # 2. Five creative-app orbs: Adobe (crimson), Blender (tangerine), Ableton (lime), Autodesk (sky blue), Splice (violet)
    app_zones = [
        (220,  160, 180, 140, (195,  30,  40, 175)),   # Adobe — crimson
        (590,  240, 150, 120, (225,  90,  15, 170)),   # Blender — tangerine
        (920,  155, 140, 110, (100, 195,  40, 165)),   # Ableton — lime-green
        (340,  430, 130, 105, ( 30, 110, 210, 160)),   # Autodesk — sky blue
        (830,  410, 120, 100, (140,  40, 200, 160)),   # Splice — violet
    ]
    for cx, cy, rw, rh, col in app_zones:
        zl = layer()
        zd = ImageDraw.Draw(zl)
        zd.ellipse([(cx - rw, cy - rh), (cx + rw, cy + rh)], fill=col)
        base = comp(base, zl)

    # 3. Gold arc spirals — concentric expanding arcs around the central Blender orb (craft/creation)
    al = layer()
    ad = ImageDraw.Draw(al)
    for i in range(16):
        r_arc = 55 + i * 22
        a_start = i * 22
        ad.arc([(590 - r_arc, 240 - r_arc), (590 + r_arc, 240 + r_arc)],
               start=a_start, end=a_start + 100,
               fill=(218, 165, 32, max(20, 175 - i * 10)), width=4)
    base = comp(base, al)

    # 4. Gold mosaic fragment rectangles — Klimt decorative surface at canvas corners
    ml = layer()
    md = ImageDraw.Draw(ml)
    fragments = [
        ( 25,   25, 190, 125, (218, 165,  32, 155)),  # gold top-left
        (1020,  20, 1185, 135, (195,  30,  40, 140)),  # crimson top-right
        ( 30,  505, 195, 610, (100, 195,  40, 140)),   # lime bottom-left
        (1010, 500, 1185, 610, (218, 165,  32, 140)),  # gold bottom-right
        (460,   18, 730,  80, (140,  40, 200, 120)),   # violet top-centre
        (470,  555, 740, 618, ( 30, 110, 210, 118)),   # blue bottom-centre
        ( 30,  280, 115, 370, (218, 165,  32, 125)),   # gold left-mid
        (1090, 265, 1185, 360, (225,  90,  15, 120)),  # tangerine right-mid
    ]
    for px0, py0, px1, py1, col in fragments:
        md.rectangle([(px0, py0), (px1, py1)], fill=col)
    base = comp(base, ml)

    # 5. Gold dotted threads connecting app orbs — the connector network
    connections = [
        (220, 160, 590, 240),
        (590, 240, 920, 155),
        (590, 240, 340, 430),
        (590, 240, 830, 410),
        (220, 160, 340, 430),
        (920, 155, 830, 410),
    ]
    for ax, ay, bx, by in connections:
        tl = layer()
        td = ImageDraw.Draw(tl)
        for step in range(70):
            t = step / 69
            mx = int(ax + (bx - ax) * t)
            my = int(ay + (by - ay) * t)
            dr = rng.randint(1, 3)
            alpha = int(110 * math.sin(math.pi * t))
            td.ellipse([(mx - dr, my - dr), (mx + dr, my + dr)], fill=(218, 165, 32, alpha))
        base = comp(base, tl)

    # 6. Fine rust/copper arc details — Klimt's decorative ornamental layering
    rl = layer()
    rd = ImageDraw.Draw(rl)
    for i in range(10):
        rx = rng.randint(150, 1050)
        ry = rng.randint(320, 590)
        rr = rng.randint(25, 65)
        a0 = rng.randint(0, 270)
        rd.arc([(rx - rr, ry - rr), (rx + rr, ry + rr)],
               start=a0, end=a0 + 85,
               fill=(185, 60, 15, rng.randint(80, 160)), width=3)
    base = comp(base, rl)

    return base


def img_klee_20260513():
    """Paul Klee colour-cell grid — SAP enterprise agent grid, Microsoft 365 app suite."""
    base = Image.new("RGB", (W, H), (14, 22, 35))   # deep cool navy bg

    # 1. Klee-style coloured grid cells — cooler blue/teal palette to differ from May 4
    cols_palette = [
        (20, 80, 160),  (40, 140, 180), (80, 180, 160),
        (160, 60, 120), (200, 160, 20), (20, 120, 80),
        (100, 40, 160), (40, 160, 200), (180, 100, 20),
        (60, 180, 120), (160, 40, 60),  (100, 160, 40),
    ]
    cell_w, cell_h = 90, 70
    for row in range(9):
        for col in range(14):
            cx = col * cell_w + rng.randint(-6, 6)
            cy = row * cell_h + rng.randint(-6, 6)
            cw = cell_w + rng.randint(-10, 10)
            ch = cell_h + rng.randint(-10, 10)
            col_idx = (row * 5 + col * 3) % len(cols_palette)
            alpha = rng.randint(80, 190)
            cl = layer()
            cd = ImageDraw.Draw(cl)
            cd.rectangle(
                [(cx, cy), (cx + cw, cy + ch)],
                fill=(cols_palette[col_idx][0], cols_palette[col_idx][1], cols_palette[col_idx][2], alpha)
            )
            base = comp(base, cl)

    # 2. Dark grid lines
    gl = layer()
    gd = ImageDraw.Draw(gl)
    for col in range(15):
        gd.line([(col * cell_w, 0), (col * cell_w, H)], fill=(10, 16, 24, 210), width=3)
    for row in range(10):
        gd.line([(0, row * cell_h), (W, row * cell_h)], fill=(10, 16, 24, 210), width=3)
    base = comp(base, gl)

    # 3. White node circles at grid intersections (Klee's compositional nodes)
    nl = layer()
    nd = ImageDraw.Draw(nl)
    for row in range(1, 9):
        for col in range(1, 14):
            if rng.random() < 0.28:
                nx = col * cell_w
                ny = row * cell_h
                nr = rng.randint(5, 12)
                nd.ellipse(
                    [(nx - nr, ny - nr), (nx + nr, ny + nr)],
                    fill=(240, 240, 250, 210),
                    outline=(10, 16, 24, 255), width=2
                )
    base = comp(base, nl)

    # 4. Thin connecting lines between some nodes (agent communication links)
    ll = layer()
    ld = ImageDraw.Draw(ll)
    node_positions = [
        (col * cell_w, row * cell_h)
        for row in range(1, 9) for col in range(1, 14)
        if rng.random() < 0.15
    ]
    for i in range(min(len(node_positions) - 1, 20)):
        x0, y0 = node_positions[i]
        x1, y1 = node_positions[i + 1]
        ld.line([(x0, y0), (x1, y1)], fill=(180, 220, 255, 90), width=2)
    base = comp(base, ll)

    return base


def img_calder_20260514():
    """Alexander Calder mobile style — small business integrations; connectors as hanging shapes."""
    base = Image.new("RGB", (W, H), (248, 246, 240))  # warm off-white canvas

    # 1. Mobile armature — a central spine with seven connector drops
    arm = layer(); adraw = ImageDraw.Draw(arm)
    # Top horizontal spine
    adraw.line([(80, 100), (1120, 100)], fill=(18, 18, 18, 245), width=5)
    # Central vertical drop to mid-bar
    adraw.line([(600, 100), (600, 240)], fill=(18, 18, 18, 225), width=4)
    # Mid horizontal bar
    adraw.line([(200, 240), (1000, 240)], fill=(18, 18, 18, 215), width=4)
    # Left cluster drops (finance: QuickBooks + PayPal)
    adraw.line([(200, 240), (200, 400)], fill=(18, 18, 18, 205), width=3)
    adraw.line([(120, 400), (320, 400)], fill=(18, 18, 18, 200), width=3)
    adraw.line([(120, 400), (120, 540)], fill=(18, 18, 18, 190), width=2)
    adraw.line([(320, 400), (320, 530)], fill=(18, 18, 18, 190), width=2)
    # Centre drop (Claude hub)
    adraw.line([(600, 240), (600, 520)], fill=(18, 18, 18, 210), width=4)
    # Right cluster drops (sales/marketing: HubSpot + Canva)
    adraw.line([(1000, 240), (1000, 390)], fill=(18, 18, 18, 205), width=3)
    adraw.line([(860, 390), (1000, 390)], fill=(18, 18, 18, 200), width=3)
    adraw.line([(860, 390), (860, 540)], fill=(18, 18, 18, 185), width=2)
    adraw.line([(1000, 390), (1000, 530)], fill=(18, 18, 18, 185), width=2)
    # Far-left anchor (DocuSign)
    adraw.line([(80, 100), (80, 320)], fill=(18, 18, 18, 195), width=3)
    # Far-right anchor (Google Workspace)
    adraw.line([(1120, 100), (1120, 300)], fill=(18, 18, 18, 195), width=3)
    base = comp(base, arm)

    # 2. Hanging shapes — each represents an integration node
    shapes = [
        # QuickBooks — green disc, far-left finance arm
        ("ellipse", [(70, 515), (190, 600)],   (46, 160, 80, 245),   (18, 18, 18, 255), 4),
        # PayPal — blue disc, inner finance arm
        ("ellipse", [(260, 505), (400, 590)],  (0, 78, 168, 245),    (18, 18, 18, 255), 4),
        # Claude hub — large coral circle, centre
        ("ellipse", [(490, 440), (710, 600)],  (232, 115, 74, 250),  (18, 18, 18, 255), 5),
        # HubSpot — orange disc, inner right arm
        ("ellipse", [(800, 510), (935, 590)],  (255, 91, 0, 245),    (18, 18, 18, 255), 4),
        # Canva — purple disc, outer right arm
        ("ellipse", [(940, 495), (1070, 575)], (120, 50, 200, 240),  (18, 18, 18, 255), 4),
        # DocuSign — red disc, far-left anchor
        ("ellipse", [(20, 290), (155, 395)],   (210, 30, 38, 240),   (18, 18, 18, 255), 4),
        # Google Workspace — yellow disc, far-right anchor
        ("ellipse", [(1065, 260), (1185, 365)], (245, 195, 0, 245),  (18, 18, 18, 255), 4),
        # Slack — small teal square (rotated) mid-spine accent
        ("poly",    [(540, 150), (600, 105), (660, 150), (600, 195)], (74, 21, 75, 235), (18, 18, 18, 255), 3),
    ]
    for kind, pts, fill, outline, lw in shapes:
        sl = layer(); sd = ImageDraw.Draw(sl)
        if kind == "ellipse":
            sd.ellipse(pts, fill=fill, outline=outline, width=lw)
        else:
            sd.polygon(pts, fill=fill, outline=outline)
        base = comp(base, sl)

    # 3. Black pivot dots at every armature junction
    dots = layer(); ddraw = ImageDraw.Draw(dots)
    pivots = [
        (80, 100), (600, 100), (1120, 100),
        (200, 240), (600, 240), (1000, 240),
        (120, 400), (320, 400), (860, 390), (1000, 390),
    ]
    for px, py in pivots:
        ddraw.ellipse([(px - 8, py - 8), (px + 8, py + 8)],
                      fill=(18, 18, 18, 250), outline=(18, 18, 18, 255), width=2)
    base = comp(base, dots)

    # 4. Canvas warmth texture
    tex = layer(); tdraw = ImageDraw.Draw(tex)
    for _ in range(800):
        tx = rng.randint(0, W); ty = rng.randint(0, H)
        tdraw.ellipse([(tx - 1, ty - 1), (tx + 1, ty + 1)], fill=(160, 138, 95, 14))
    base = comp(base, tex)

    return base


def img_klimt_20260515():
    """Gustav Klimt — Gates Foundation global health pact + PwC enterprise rollout + legal AI."""
    base = Image.new("RGB", (W, H), (6, 3, 12))   # near-black deep violet bg

    # 1. Dense gold tessera field — Klimt's signature scattered mosaic across the whole canvas
    tl = layer()
    td = ImageDraw.Draw(tl)
    for _ in range(600):
        tx = rng.randint(0, W)
        ty = rng.randint(0, H)
        tr = rng.randint(2, 8)
        alpha = rng.randint(40, 190)
        td.ellipse([(tx - tr, ty - tr), (tx + tr, ty + tr)], fill=(218, 165, 32, alpha))
    base = comp(base, tl)

    # 2. Three thematic oval zones — global health (teal), enterprise (amber), legal (rust)
    zones = [
        (280, 220, 240, 175, (20, 170, 155, 170)),   # teal — global health (Gates Foundation)
        (700, 200, 210, 160, (200, 140, 20, 175)),   # amber gold — enterprise (PwC)
        (980, 380, 165, 135, (185, 60, 15, 160)),    # rust copper — legal AI
    ]
    for cx, cy, rw, rh, col in zones:
        zl = layer()
        zd = ImageDraw.Draw(zl)
        zd.ellipse([(cx - rw, cy - rh), (cx + rw, cy + rh)], fill=col)
        base = comp(base, zl)

    # 3. Concentric gold arc spirals around the health zone (global reach / ripple effect)
    al = layer()
    ad = ImageDraw.Draw(al)
    for i in range(13):
        r_arc = 55 + i * 28
        a_start = i * 27
        ad.arc([(280 - r_arc, 220 - r_arc), (280 + r_arc, 220 + r_arc)],
               start=a_start, end=a_start + 105,
               fill=(218, 165, 32, max(20, 185 - i * 13)), width=4)
    base = comp(base, al)

    # 4. Mosaic fragment rectangles — Klimt decorative surface, gold + teal + rust corners
    ml = layer()
    md = ImageDraw.Draw(ml)
    fragments = [
        (25,  30, 175, 130,  (218, 165, 32, 155)),   # gold top-left
        (1040, 25, 1185, 150, (20, 170, 155, 140)),  # teal top-right
        (35,  490, 200, 615,  (185, 60, 15, 145)),   # rust bottom-left
        (1005, 485, 1185, 615, (218, 165, 32, 140)), # gold bottom-right
        (490, 15, 700, 85,    (200, 140, 20, 125)),   # amber top-centre
        (475, 555, 725, 620,  (20, 170, 155, 120)),  # teal bottom-centre
        (35,  285, 125, 390,  (218, 165, 32, 125)),  # gold left-mid
        (1080, 250, 1185, 365, (185, 60, 15, 115)),  # rust right-mid
    ]
    for px0, py0, px1, py1, col in fragments:
        md.rectangle([(px0, py0), (px1, py1)], fill=col)
    base = comp(base, ml)

    # 5. Connecting partnership threads — dotted gold lines linking the three zones
    pairs = [(280, 220, 700, 200), (700, 200, 980, 380), (280, 220, 980, 380)]
    for ax, ay, bx, by in pairs:
        pl = layer()
        pd = ImageDraw.Draw(pl)
        for step in range(80):
            t = step / 79
            mx = int(ax + (bx - ax) * t)
            my = int(ay + (by - ay) * t)
            dr = rng.randint(1, 3)
            alpha = int(110 * math.sin(math.pi * t))
            pd.ellipse([(mx - dr, my - dr), (mx + dr, my + dr)], fill=(218, 165, 32, alpha))
        base = comp(base, pl)

    # 6. Fine leaf/vine arcs — organic life-science texture in upper half (health + agriculture)
    vl = layer()
    vd = ImageDraw.Draw(vl)
    for i in range(11):
        vx = rng.randint(100, 1100)
        vy = rng.randint(30, 350)
        vr = rng.randint(25, 70)
        a0 = rng.randint(0, 300)
        col_choice = [(20, 170, 155, rng.randint(80, 160)),
                      (218, 165, 32, rng.randint(60, 140)),
                      (185, 60, 15, rng.randint(60, 130))][i % 3]
        vd.arc([(vx - vr, vy - vr), (vx + vr, vy + vr)],
               start=a0, end=a0 + 95,
               fill=col_choice, width=3)
    base = comp(base, vl)

    return base


def img_rothko_20260516():
    """Mark Rothko colour field — Claude Platform on AWS, Stainless SDK acquisition, enterprise spend."""
    # Deep charcoal-blue background — the weight of cloud infrastructure
    base = Image.new("RGB", (W, H), (14, 18, 28))

    def soft_band(img, y0, y1, colour, feather=65):
        """Soft-edged Rothko colour band with luminous edges."""
        bl = layer()
        bd = ImageDraw.Draw(bl)
        r, g, b = colour
        # Core solid band (inset from canvas edges)
        bd.rectangle([(65, y0 + feather), (W - 65, y1 - feather)], fill=(r, g, b, 210))
        # Feathered top edge
        for i in range(feather):
            alpha = int(185 * (i / feather))
            bd.rectangle([(65 + i, y0 + i), (W - 65 - i, y0 + i + 1)], fill=(r, g, b, alpha))
        # Feathered bottom edge
        for i in range(feather):
            alpha = int(185 * ((feather - i) / feather))
            bd.rectangle([(65 + i, y1 - i - 1), (W - 65 - i, y1 - i)], fill=(r, g, b, alpha))
        return comp(img, bl)

    # Top band — AWS orange-amber: the cloud platform layer, scale and reach
    base = soft_band(base, 20, 215, (210, 105, 30), feather=62)

    # Middle band — steel blue (widest): the API and integration layer, cool precision
    base = soft_band(base, 196, 428, (38, 96, 168), feather=75)

    # Bottom band — warm slate-violet: enterprise foundation, capital commitment, strategic depth
    base = soft_band(base, 408, 608, (88, 52, 110), feather=60)

    # Luminous inner glow on the blue band — the platform integration light
    gl = layer()
    gd = ImageDraw.Draw(gl)
    for i in range(44):
        alpha = int(70 * (1 - i / 44))
        gd.rectangle([(200 + i, 268 + i), (W - 200 - i, 360 - i)], fill=(100, 168, 240, alpha))
    base = comp(base, gl)

    # Warm bloom at the top of the amber band — AWS orange glow
    bl2 = layer()
    bd2 = ImageDraw.Draw(bl2)
    for i in range(75):
        alpha = int(40 * (1 - i / 75))
        bd2.ellipse([(W//2 - 280 - i*2, 10 - i), (W//2 + 280 + i*2, 185 + i)],
                    fill=(230, 140, 40, alpha))
    base = comp(base, bl2)

    # Fine luminous edge lines between bands — Rothko's characteristic borders
    el = layer()
    ed = ImageDraw.Draw(el)
    # Amber/blue boundary — warm shimmer
    for i in range(18):
        alpha = int(90 * (1 - i / 18))
        ed.rectangle([(65 + i, 208 - i), (W - 65 - i, 210 + i)], fill=(240, 185, 80, alpha))
    # Blue/violet boundary — cool-to-warm transition
    for i in range(18):
        alpha = int(85 * (1 - i / 18))
        ed.rectangle([(65 + i, 418 - i), (W - 65 - i, 420 + i)], fill=(140, 110, 200, alpha))
    base = comp(base, el)

    # Subtle cool vertical shimmer — reinforces the "layered stack" reading
    sv = layer()
    svd = ImageDraw.Draw(sv)
    for i in range(45):
        alpha = int(22 * (1 - i / 45))
        svd.rectangle([(W//2 - 5 - i*4, 40), (W//2 + 5 + i*4, H - 40)],
                      fill=(180, 210, 255, alpha))
    base = comp(base, sv)

    return base


def img_leger_20260517():
    """Fernand Léger — bold mechanical industrial shapes — plugin ecosystem, developer tooling, business adoption."""
    base = Image.new("RGB", (W, H), (10, 12, 22))   # near-black bg

    # 1. Bold horizontal and vertical structural bars — plugin module grid
    bars = [
        (0,   120, 1200, 165,  (48,  48,  80,  210)),   # wide horizontal band
        (0,   380, 1200, 425,  (30,  80,  160, 190)),   # blue horizontal band
        (180, 0,   230,  630,  (180, 60,  30,  180)),   # vertical red-orange
        (700, 0,   750,  630,  (200, 170, 20,  170)),   # vertical gold
        (980, 0,   1020, 630,  (60,  160, 80,  160)),   # vertical green
    ]
    for x0, y0, x1, y1, col in bars:
        bl = layer()
        bd = ImageDraw.Draw(bl)
        bd.rectangle([(x0, y0), (x1, y1)], fill=col)
        # Bright highlight edge
        if (y1 - y0) > (x1 - x0):  # vertical
            bd.rectangle([(x0, y0), (x0 + 6, y1)], fill=(min(col[0]+70, 255), min(col[1]+70, 255), min(col[2]+70, 255), 130))
        else:
            bd.rectangle([(x0, y0), (x1, y0 + 6)], fill=(min(col[0]+70, 255), min(col[1]+70, 255), min(col[2]+70, 255), 130))
        base = comp(base, bl)

    # 2. Primary bold rectangles — plugin "blocks" in Léger's flat geometric style
    blocks = [
        [(40,  200), (170, 360)],   # large left block — dark slate
        [(270, 470), (470, 590)],   # bottom left — red
        [(520, 60),  (680, 310)],   # centre-top — yellow
        [(770, 440), (960, 590)],   # bottom right — blue
        [(1050,180), (1190, 370)],  # right — orange
    ]
    block_cols = [
        (55, 65, 90, 210),
        (200, 45, 30, 215),
        (210, 185, 25, 205),
        (30, 80, 200, 210),
        (210, 105, 30, 205),
    ]
    for pts, col in zip(blocks, block_cols):
        fl = layer()
        fd = ImageDraw.Draw(fl)
        fd.rectangle(pts, fill=col, outline=(220, 220, 220, 140), width=5)
        base = comp(base, fl)

    # 3. Bold circular "node" elements — connection points in the plugin graph
    nodes = [
        (205, 143, 55, (200, 60, 30, 200)),    # red-orange node on vertical bar
        (725, 402, 50, (210, 185, 25, 200)),   # gold node on gold bar
        (1000, 402, 48, (60, 175, 90, 200)),   # green node on green bar
        (105, 290, 40, (100, 120, 200, 190)),  # small blue node, left area
    ]
    nl = layer()
    nd = ImageDraw.Draw(nl)
    for cx, cy, r, col in nodes:
        nd.ellipse([(cx - r, cy - r), (cx + r, cy + r)], fill=col, outline=(220, 220, 220, 180), width=5)
        nd.ellipse([(cx - r//3, cy - r//3), (cx + r//3, cy + r//3)], fill=(10, 12, 22, 255))
    base = comp(base, nl)

    # 4. Fine white bold outlines — Léger's characteristic black outlines, inverted for dark bg
    ol = layer()
    od = ImageDraw.Draw(ol)
    # Diagonal accent lines (Léger often added slight diagonals for dynamism)
    od.line([(0, 380), (180, 120)], fill=(220, 220, 220, 80), width=3)
    od.line([(750, 0), (980, 380)], fill=(220, 220, 220, 70), width=3)
    od.line([(470, 310), (700, 440)], fill=(220, 220, 220, 60), width=2)
    base = comp(base, ol)

    # 5. Subtle background texture — scattered small squares (circuit-board feel)
    tl = layer()
    td = ImageDraw.Draw(tl)
    for _ in range(60):
        tx = rng.randint(0, W)
        ty = rng.randint(0, H)
        ts = rng.randint(3, 9)
        tc = rng.choice([(180, 60, 30), (210, 185, 25), (30, 80, 200), (60, 160, 80)])
        td.rectangle([(tx, ty), (tx + ts, ty + ts)], fill=(*tc, 55))
    base = comp(base, tl)

    return base


def img_moholy_20260518():
    """László Moholy-Nagy Bauhaus — transparency + regulatory disclosure + legal infrastructure + multi-agent coordination."""
    # White/near-white background — Moholy's signature light-saturated canvas
    base = Image.new("RGB", (W, H), (248, 248, 246))

    # 1. Large overlapping transparent circles — photogram motif, data-flow / transparency
    circles = [
        (300, 210, 200, (25,  75, 205,  80)),   # deep blue — regulatory trust
        (520, 290, 175, (210, 30,  30,  72)),    # red — Mythos risk signal
        (420, 155, 155, (225, 190,  0,  65)),    # yellow — legal platform
        (700, 250, 160, (25,  75, 205,  60)),    # blue — agent network
        (250, 390, 125, (210, 30,  30,  50)),    # red lower-left
        (600, 400, 140, (225, 190,  0,  55)),    # yellow lower
        (800, 140, 110, (60, 180, 100,  55)),    # green accent — MCP connectors
        (950, 340, 130, (25,  75, 205,  45)),    # blue right
    ]
    for cx, cy, r, col in circles:
        cl = layer()
        cd = ImageDraw.Draw(cl)
        cd.ellipse([(cx - r, cy - r), (cx + r, cy + r)],
                   fill=col, outline=(0, 0, 0, 105), width=3)
        base = comp(base, cl)

    # 2. Semi-transparent rectangles — Bauhaus structural geometry, legal document layers
    rects = [
        (700,  40, 1160, 360, (25,  75, 205, 44)),   # large blue — regulatory field
        (840, 180, 1190, 510, (210, 30,  30, 38)),    # red overlay
        (760, 330, 1080, 590, (225, 190,  0, 48)),    # yellow lower-right
        (920,  30, 1170, 200, (0,   0,   0,  18)),    # dark accent top-right
        (50,  480,  400, 610, (60, 180, 100, 40)),    # green bottom-left — MCP
    ]
    for x0, y0, x1, y1, col in rects:
        rl = layer()
        rd = ImageDraw.Draw(rl)
        rd.rectangle([(x0, y0), (x1, y1)], fill=col, outline=(0, 0, 0, 85), width=2)
        base = comp(base, rl)

    # 3. Thin black structural grid — Bauhaus engineering precision
    gl = layer()
    gd = ImageDraw.Draw(gl)
    for y in [158, 315, 472]:
        gd.line([(0, y), (1200, y)], fill=(20, 20, 20, 155), width=2)
    for x in [400, 680, 960]:
        gd.line([(x, 0), (x, 630)], fill=(20, 20, 20, 155), width=2)
    base = comp(base, gl)

    # 4. Bold solid anchor shapes
    al = layer()
    ad = ImageDraw.Draw(al)
    # Black filled circle — top-right anchor (regulatory authority)
    ad.ellipse([(1050, 22), (1160, 132)], fill=(12, 12, 12, 255))
    # Red square — bottom-left (risk signal)
    ad.rectangle([(35, 490), (145, 600)], fill=(205, 20, 20, 255))
    # Yellow triangle — lower-centre (legal platform wedge)
    ad.polygon([(555, 600), (640, 430), (725, 600)], fill=(210, 175, 0, 215))
    # Blue thin horizontal bar — mid-left (agent view row)
    ad.rectangle([(0, 312), (380, 320)], fill=(25, 75, 205, 210))
    # Green thin vertical bar — right side (MCP connector)
    ad.rectangle([(958, 0), (966, 320)], fill=(60, 180, 100, 200))
    base = comp(base, al)

    # 5. Photogram scatter — tiny primary dots suggesting data signals / trust nodes
    dl = layer()
    dd = ImageDraw.Draw(dl)
    dot_data = [
        (120, 180, 5, (25,  75, 205, 200)),
        (195, 260, 4, (210, 30,  30, 190)),
        (340, 440, 6, (225, 190,  0, 200)),
        (470, 520, 4, (25,  75, 205, 180)),
        (610, 110, 5, (60, 180, 100, 195)),
        (830, 490, 5, (210, 30,  30, 185)),
        (1000, 90, 4, (225, 190,  0, 190)),
        (1120, 400, 6, (25,  75, 205, 175)),
        (70,  350, 4, (60, 180, 100, 185)),
        (280, 570, 5, (210, 30,  30, 180)),
        (750,  60, 4, (25,  75, 205, 190)),
        (1060, 550, 5, (225, 190,  0, 180)),
    ]
    for dx, dy, dr, dc in dot_data:
        dd.ellipse([(dx - dr, dy - dr), (dx + dr, dy + dr)], fill=dc)
    base = comp(base, dl)

    return base


def img_delaunay_20260519():
    """Robert Delaunay spectral rings — Code with Claude London conference + global broadcast signal theme."""
    base = Image.new("RGB", (W, H), (8, 6, 24))   # near-black bg

    spectral_rings = [
        (180, 0, 0), (180, 80, 0), (200, 170, 0),
        (0, 160, 60), (0, 100, 200), (80, 0, 200),
        (170, 0, 150), (220, 220, 220),
    ]

    # 1. Large central disc — the London conference hub
    cx, cy, max_r = 580, 290, 280
    for i, col in enumerate(spectral_rings):
        r = max_r - i * 30
        if r < 8:
            break
        rl = layer()
        rd = ImageDraw.Draw(rl)
        alpha = 170 if i < 3 else 130
        rd.ellipse([(cx - r, cy - r), (cx + r, cy + r)], fill=(col[0], col[1], col[2], alpha))
        base = comp(base, rl)

    # 2. Smaller disc upper-left — Claude Security scanner pulse
    for i, col in enumerate(spectral_rings):
        r = 140 - i * 16
        if r < 6:
            break
        rl = layer()
        rd = ImageDraw.Draw(rl)
        rd.ellipse([(180 - r, 140 - r), (180 + r, 140 + r)], fill=(col[0], col[1], col[2], 145))
        base = comp(base, rl)

    # 3. Smaller disc lower-right — Anthropic Institute research signal
    for i, col in enumerate(spectral_rings):
        r = 130 - i * 14
        if r < 6:
            break
        rl = layer()
        rd = ImageDraw.Draw(rl)
        rd.ellipse([(1020 - r, 490 - r), (1020 + r, 490 + r)], fill=(col[0], col[1], col[2], 135))
        base = comp(base, rl)

    # 4. Broadcast arc bands radiating from centre — livestream signal rings
    al = layer()
    ad = ImageDraw.Draw(al)
    for i in range(7):
        r_arc = 300 + i * 55
        ad.arc([(cx - r_arc, cy - r_arc), (cx + r_arc, cy + r_arc)],
               start=0, end=360, fill=(220, 220, 220, max(10, 70 - i * 9)), width=2)
    base = comp(base, al)

    # 5. White star dots — attendees / distributed sessions
    stl = layer()
    std = ImageDraw.Draw(stl)
    for _ in range(130):
        sx = rng.randint(0, W)
        sy = rng.randint(0, H)
        sr = rng.randint(1, 3)
        std.ellipse([(sx - sr, sy - sr), (sx + sr, sy + sr)],
                    fill=(255, 255, 255, rng.randint(60, 190)))
    base = comp(base, stl)

    return base


def img_delaunay_20260601():
    """Robert Delaunay spectral rings — programmatic credit pools, Tokyo broadcast, model lifecycle."""
    base = Image.new("RGB", (W, H), (6, 4, 20))   # near-black deep indigo bg

    spectral_rings = [
        (200, 30, 30), (200, 100, 20), (210, 185, 20),
        (30, 175, 80), (20, 110, 215), (100, 20, 210),
        (180, 20, 140), (230, 230, 230),
    ]

    # 1. Large central disc — programmatic credit pool hub
    cx, cy, max_r = 560, 300, 260
    for i, col in enumerate(spectral_rings):
        r = max_r - i * 28
        if r < 8:
            break
        rl = layer()
        rd = ImageDraw.Draw(rl)
        alpha = 180 if i < 4 else 120
        rd.ellipse([(cx - r, cy - r), (cx + r, cy + r)], fill=(col[0], col[1], col[2], alpha))
        base = comp(base, rl)

    # 2. Medium disc upper-right — Tokyo conference signal
    tx, ty = 960, 155
    for i, col in enumerate(spectral_rings):
        r = 145 - i * 16
        if r < 6:
            break
        rl = layer()
        rd = ImageDraw.Draw(rl)
        rd.ellipse([(tx - r, ty - r), (tx + r, ty + r)], fill=(col[0], col[1], col[2], 150))
        base = comp(base, rl)

    # 3. Smaller disc lower-left — model lifecycle signal
    lx, ly = 145, 480
    for i, col in enumerate(spectral_rings):
        r = 115 - i * 13
        if r < 5:
            break
        rl = layer()
        rd = ImageDraw.Draw(rl)
        rd.ellipse([(lx - r, ly - r), (lx + r, ly + r)], fill=(col[0], col[1], col[2], 135))
        base = comp(base, rl)

    # 4. Radiating arc bands from centre — subscription tiers / credit flow
    al = layer()
    ad = ImageDraw.Draw(al)
    for i in range(8):
        r_arc = 280 + i * 52
        ad.arc([(cx - r_arc, cy - r_arc), (cx + r_arc, cy + r_arc)],
               start=0, end=360, fill=(200, 200, 255, max(8, 65 - i * 8)), width=2)
    base = comp(base, al)

    # 5. Connecting arc bands between discs — signal lines
    cl = layer()
    cd = ImageDraw.Draw(cl)
    # Central to Tokyo arc
    for i in range(4):
        rx = abs(tx - cx) // 2 + i * 18
        ry = abs(ty - cy) // 2 + i * 18
        mx = (cx + tx) // 2
        my = (cy + ty) // 2
        cd.arc([(mx - rx, my - ry), (mx + rx, my + ry)],
               start=210, end=355, fill=(180, 220, 255, max(10, 55 - i * 12)), width=2)
    base = comp(base, cl)

    # 6. Star field — distributed developer nodes
    stl = layer()
    std = ImageDraw.Draw(stl)
    for _ in range(150):
        sx = rng.randint(0, W)
        sy = rng.randint(0, H)
        sr = rng.randint(1, 3)
        std.ellipse([(sx - sr, sy - sr), (sx + sr, sy + sr)],
                    fill=(255, 255, 255, rng.randint(50, 180)))
    base = comp(base, stl)

    return base


def img_seurat_20260521():
    """Georges Seurat pointillist — revenue milestone and enterprise scale theme."""
    base = Image.new("RGB", (W, H), (10, 18, 42))   # deep navy bg

    # 1. Dense dot field — pointillist texture across the canvas
    dl = layer()
    dd = ImageDraw.Draw(dl)
    spectral = [
        (220, 40, 40), (220, 120, 30), (210, 190, 40),
        (60, 190, 90), (40, 130, 230), (140, 50, 220),
        (230, 70, 150), (255, 240, 200),
    ]
    for _ in range(5000):
        sx = rng.randint(0, W)
        sy = rng.randint(0, H)
        r = rng.randint(2, 5)
        col = spectral[rng.randint(0, len(spectral) - 1)]
        alpha = rng.randint(25, 120)
        dd.ellipse([(sx - r, sy - r), (sx + r, sy + r)], fill=(col[0], col[1], col[2], alpha))
    base = comp(base, dl)

    # 2. Rising bar columns built from dense dots (revenue growth)
    bars = [
        (130, 560, 75, (190, 100, 50, 180)),
        (270, 490, 75, (210, 140, 40, 190)),
        (410, 400, 75, (232, 115, 74, 200)),
        (550, 290, 75, (80, 200, 120, 200)),
        (690, 160, 75, (80, 160, 240, 210)),
        (830, 80,  75, (255, 215, 0, 220)),
    ]
    for bx, by, bw, col in bars:
        bl = layer()
        bd = ImageDraw.Draw(bl)
        for _ in range(500):
            dx = rng.randint(bx - bw // 2, bx + bw // 2)
            dy = rng.randint(by, 590)
            r2 = rng.randint(2, 7)
            bd.ellipse([(dx - r2, dy - r2), (dx + r2, dy + r2)], fill=col)
        base = comp(base, bl)

    # 3. Large golden orb — the profitable quarter milestone
    ol = layer()
    od = ImageDraw.Draw(ol)
    cx, cy, orb_r = 1020, 190, 130
    od.ellipse([(cx - orb_r, cy - orb_r), (cx + orb_r, cy + orb_r)], fill=(255, 215, 0, 210))
    # Pointillist radiant halo
    for _ in range(800):
        angle = rng.uniform(0, 2 * math.pi)
        dist = rng.uniform(orb_r + 4, orb_r + 80)
        dx = int(cx + math.cos(angle) * dist)
        dy = int(cy + math.sin(angle) * dist)
        r3 = rng.randint(1, 5)
        od.ellipse([(dx - r3, dy - r3), (dx + r3, dy + r3)],
                   fill=(255, 215, 0, rng.randint(30, 140)))
    base = comp(base, ol)

    # 4. Arc of enterprise alliance dots orbiting the golden orb
    al = layer()
    ad = ImageDraw.Draw(al)
    ent_cols = [
        (30, 100, 220, 210), (40, 180, 90, 210), (220, 40, 40, 210),
        (150, 50, 200, 210), (255, 120, 20, 210), (0, 200, 210, 210),
    ]
    for i in range(12):
        angle = math.radians(-60 + i * 22)
        ax = int(cx + 200 * math.cos(angle))
        ay = int(cy + 200 * math.sin(angle))
        r4 = 14 + (i % 3) * 5
        col = ent_cols[i % len(ent_cols)]
        ad.ellipse([(ax - r4, ay - r4), (ax + r4, ay + r4)], fill=col)
        # Small pointillist halo on each enterprise dot
        for _ in range(40):
            ang2 = rng.uniform(0, 2 * math.pi)
            dist2 = rng.uniform(r4 + 2, r4 + 18)
            ex = int(ax + math.cos(ang2) * dist2)
            ey = int(ay + math.sin(ang2) * dist2)
            ad.ellipse([(ex - 2, ey - 2), (ex + 2, ey + 2)],
                       fill=(col[0], col[1], col[2], rng.randint(50, 140)))
    base = comp(base, al)

    return base


def img_miro_20260522():
    """Joan Miró — biomorphic blobs on deep indigo — agent tunnels and private network access theme."""
    base = Image.new("RGB", (W, H), (18, 14, 55))   # deep indigo bg

    # 1. Background texture — subtle grid of tiny dots suggesting network nodes
    tl = layer()
    td = ImageDraw.Draw(tl)
    for gx in range(0, W, 60):
        for gy in range(0, H, 60):
            td.ellipse([(gx - 2, gy - 2), (gx + 2, gy + 2)], fill=(80, 60, 160, 60))
    base = comp(base, tl)

    # 2. Tunnel arcs — curved lines suggesting secure connections between nodes
    al = layer()
    ad = ImageDraw.Draw(al)
    arcs = [
        ((-50, 200), (400, 580), (200, 150)),   # left sweep
        ((200, 150), (800, 500), (550, 80)),     # centre arc
        ((550, 80), (1250, 400), (950, 200)),    # right arc
    ]
    for (x0, y0), (x1, y1), (cx, cy) in arcs:
        # draw curved line as series of line segments approximating bezier
        steps = 40
        pts = []
        for i in range(steps + 1):
            t = i / steps
            px = (1 - t)**2 * x0 + 2 * (1 - t) * t * cx + t**2 * x1
            py = (1 - t)**2 * y0 + 2 * (1 - t) * t * cy + t**2 * y1
            pts.append((int(px), int(py)))
        for i in range(len(pts) - 1):
            ad.line([pts[i], pts[i + 1]], fill=(0, 0, 0, 220), width=6)
    base = comp(base, al)

    # 3. Large biomorphic blobs — nodes in the network
    blobs = [
        (200, 160, 120, 90,  (220, 40, 40, 215)),     # red — left gateway node
        (550, 90,  100, 75,  (255, 210, 0, 210)),     # yellow — centre hub
        (950, 210, 130, 95,  (30, 80, 220, 210)),     # blue — right private node
        (380, 490, 100, 70,  (255, 255, 255, 185)),   # white — internal service
        (750, 480, 115, 80,  (60, 190, 80, 200)),     # green — self-hosted sandbox
    ]
    for cx, cy, rw, rh, col in blobs:
        bl = layer()
        bd = ImageDraw.Draw(bl)
        bd.ellipse([(cx - rw, cy - rh), (cx + rw, cy + rh)], fill=col, outline=(0, 0, 0, 255), width=5)
        base = comp(base, bl)

    # 4. Star scatter — MCP protocol signals
    sl = layer()
    sd = ImageDraw.Draw(sl)
    for _ in range(28):
        sx = rng.randint(20, W - 20)
        sy = rng.randint(20, H - 20)
        r = rng.randint(5, 13)
        col_choices = [(255, 220, 0, 210), (255, 80, 80, 190), (255, 255, 255, 190), (60, 200, 255, 190)]
        col = col_choices[rng.randint(0, 3)]
        pts = []
        for i in range(10):
            angle = math.pi / 5 * i - math.pi / 2
            rr = r if i % 2 == 0 else r // 2
            pts.append((int(sx + rr * math.cos(angle)), int(sy + rr * math.sin(angle))))
        sd.polygon(pts, fill=col)
    base = comp(base, sl)

    # 5. Small circle accents — Miró dot signature
    dot_l = layer()
    dot_d = ImageDraw.Draw(dot_l)
    accent_pos = [(290, 270), (460, 370), (680, 280), (870, 490), (1050, 340), (130, 420), (1120, 130)]
    for ax, ay in accent_pos:
        r = rng.randint(10, 24)
        col = [(255, 210, 0, 230), (255, 80, 80, 220), (255, 255, 255, 200), (60, 200, 255, 220)][rng.randint(0, 3)]
        dot_d.ellipse([(ax - r, ay - r), (ax + r, ay + r)], fill=col, outline=(0, 0, 0, 200), width=3)
    base = comp(base, dot_l)

    return base


def img_marc_20260523():
    """Franz Marc — rich jewel-toned bg, stylised shapes — global impact, ethics, AI values theme."""
    base = Image.new("RGB", (W, H), (14, 42, 98))   # deep cobalt bg

    # 1. Background gradient-wash — layered emerald and cobalt bands
    bg_l = layer()
    bg_d = ImageDraw.Draw(bg_l)
    for y in range(0, H, 4):
        t = y / H
        r = int(14 + t * 10)
        g = int(42 + t * 60)
        b = int(98 + t * 40)
        bg_d.line([(0, y), (W, y)], fill=(r, g, b, 80))
    base = comp(base, bg_l)

    # 2. Large sun / moral compass — gold circle centre-right
    sun_l = layer()
    sun_d = ImageDraw.Draw(sun_l)
    sun_d.ellipse([(700, 40), (1100, 440)], fill=(255, 200, 20, 210), outline=(180, 120, 0, 255), width=8)
    base = comp(base, sun_l)

    # 3. Emerald mountain / rising arc — global health symbolism
    mt_l = layer()
    mt_d = ImageDraw.Draw(mt_l)
    mt_d.polygon([
        (0, H), (180, 200), (360, H),
    ], fill=(30, 160, 90, 200), outline=(0, 80, 40, 255), width=5)
    mt_d.polygon([
        (200, H), (420, 140), (640, H),
    ], fill=(20, 130, 110, 195), outline=(0, 60, 50, 255), width=4)
    base = comp(base, mt_l)

    # 4. Stylised bird / rising figure — aspiration, cross-faith dialogue
    bird_l = layer()
    bird_d = ImageDraw.Draw(bird_l)
    # Body ellipse
    bird_d.ellipse([(820, 220), (1020, 360)], fill=(200, 50, 50, 210), outline=(80, 0, 0, 255), width=5)
    # Left wing
    bird_d.polygon([(820, 290), (580, 160), (760, 310)], fill=(200, 50, 50, 180), outline=(80, 0, 0, 200), width=3)
    # Right wing
    bird_d.polygon([(1020, 290), (1200, 140), (1080, 330)], fill=(200, 50, 50, 180), outline=(80, 0, 0, 200), width=3)
    base = comp(base, bird_l)

    # 5. Teal river / flowing data arc — health data for LMICs
    river_l = layer()
    river_d = ImageDraw.Draw(river_l)
    steps = 60
    pts = []
    for i in range(steps + 1):
        t = i / steps
        px = int(t * W)
        py = int(H * 0.75 + math.sin(t * math.pi * 2.5) * 60)
        pts.append((px, py))
    for i in range(len(pts) - 1):
        river_d.line([pts[i], pts[i + 1]], fill=(0, 200, 190, 160), width=12)
    base = comp(base, river_l)

    # 6. Rust/amber diamond — funding, value, exchange
    dia_l = layer()
    dia_d = ImageDraw.Draw(dia_l)
    dia_d.polygon([(200, 440), (320, 340), (440, 440), (320, 540)],
                  fill=(210, 110, 30, 210), outline=(120, 60, 0, 255), width=5)
    base = comp(base, dia_l)

    # 7. Small jewel-dot scatter — communities, traditions, diversity
    dot_l = layer()
    dot_d = ImageDraw.Draw(dot_l)
    gem_colours = [
        (255, 200, 20, 220),   # gold
        (200, 50, 50, 210),    # deep red
        (0, 200, 190, 200),    # teal
        (210, 110, 30, 210),   # amber
        (255, 255, 255, 180),  # white
        (130, 60, 200, 200),   # violet
    ]
    dot_positions = [
        (90, 150), (550, 500), (680, 80), (1100, 510), (470, 350),
        (160, 530), (780, 580), (960, 80), (320, 260), (1060, 310),
        (580, 270), (840, 480), (140, 380), (700, 200), (1150, 200),
    ]
    for idx, (dx, dy) in enumerate(dot_positions):
        r = rng.randint(8, 20)
        col = gem_colours[idx % len(gem_colours)]
        dot_d.ellipse([(dx - r, dy - r), (dx + r, dy + r)], fill=col, outline=(0, 0, 0, 180), width=2)
    base = comp(base, dot_l)

    return base


def img_kandinsky_20260524():
    """Wassily Kandinsky — deep prussian-blue bg, bold geometric composition — RSP, transparency, trust theme."""
    base = Image.new("RGB", (W, H), (15, 28, 68))   # deep prussian blue

    # 1. Diagonal grid — policy framework structure
    grid_l = layer()
    gd = ImageDraw.Draw(grid_l)
    step = 80
    line_color = (255, 255, 255, 18)
    for offset in range(-H, W + H, step):
        gd.line([(offset, 0), (offset + H, H)], fill=line_color, width=1)
    for offset in range(0, W + H + step, step):
        gd.line([(offset, 0), (offset - H, H)], fill=line_color, width=1)
    base = comp(base, grid_l)

    # 2. Large gold circle — accountability, public commitment
    gc_l = layer()
    gc_d = ImageDraw.Draw(gc_l)
    gc_d.ellipse([(680, -80), (1180, 420)], fill=(240, 195, 30, 200), outline=(0, 0, 0, 255), width=7)
    base = comp(base, gc_l)

    # 3. White broad arc — transparency, openness (RSP disclosure arc)
    arc_l = layer()
    arc_d = ImageDraw.Draw(arc_l)
    arc_d.arc([(60, 40), (620, 580)], start=240, end=80, fill=(255, 255, 255, 240), width=12)
    base = comp(base, arc_l)

    # 4. Teal triangle — workspace snapshots, forward progress
    tri_l = layer()
    tri_d = ImageDraw.Draw(tri_l)
    tri_d.polygon([(140, 560), (420, 560), (280, 200)],
                  fill=(20, 200, 195, 210), outline=(0, 80, 80, 255), width=5)
    base = comp(base, tri_l)

    # 5. Red pie-slice — policy enforcement zone
    pie_l = layer()
    pie_d = ImageDraw.Draw(pie_l)
    pie_d.pieslice([(840, 300), (1180, 590)], start=200, end=360,
                   fill=(215, 35, 55, 210), outline=(0, 0, 0, 255), width=5)
    base = comp(base, pie_l)

    # 6. Orange circle — trust badge / operator signal
    oc_l = layer()
    oc_d = ImageDraw.Draw(oc_l)
    oc_d.ellipse([(90, 90), (270, 270)],
                 fill=(255, 130, 30, 215), outline=(0, 0, 0, 255), width=5)
    base = comp(base, oc_l)

    # 7. Purple rectangle — containment commitment
    rect_l = layer()
    rect_d = ImageDraw.Draw(rect_l)
    rect_d.rectangle([(500, 60), (680, 200)],
                     fill=(140, 45, 210, 190), outline=(0, 0, 0, 255), width=4)
    base = comp(base, rect_l)

    # 8. Small scatter circles — red-team data points, diversity of signals
    scatter = layer()
    sd = ImageDraw.Draw(scatter)
    positions = [
        (160, 350), (340, 420), (500, 160), (720, 80), (860, 510),
        (960, 180), (1060, 70), (1110, 440), (55, 490), (430, 310),
        (590, 390), (750, 540), (300, 150), (1030, 350), (680, 300),
    ]
    colors = [
        (240, 195, 30, 220),   # gold
        (215, 35, 55, 210),    # red
        (255, 255, 255, 200),  # white
        (20, 200, 195, 200),   # teal
        (255, 130, 30, 210),   # orange
        (140, 45, 210, 200),   # purple
        (60, 220, 80, 200),    # green
        (240, 195, 30, 190),   # gold
        (20, 200, 195, 200),   # teal
        (215, 35, 55, 200),    # red
        (255, 255, 255, 180),  # white
        (255, 130, 30, 200),   # orange
        (60, 220, 80, 190),    # green
        (140, 45, 210, 190),   # purple
        (240, 195, 30, 210),   # gold
    ]
    radii = [14, 11, 18, 16, 10, 15, 12, 17, 9, 13, 20, 8, 11, 14, 16]
    for (px, py), col, r in zip(positions, colors, radii):
        sd.ellipse([(px - r, py - r), (px + r, py + r)], fill=col, outline=(0, 0, 0, 200), width=2)
    base = comp(base, scatter)

    # 9. Bold composition lines — structured policy framework
    lines_l = layer()
    ld = ImageDraw.Draw(lines_l)
    ld.line([(0, 420), (450, 110)], fill=(0, 0, 0, 255), width=5)
    ld.line([(520, 590), (950, 220)], fill=(0, 0, 0, 255), width=3)
    ld.line([(820, 590), (1150, 310)], fill=(255, 255, 255, 200), width=2)
    base = comp(base, lines_l)

    return base


def img_malevich_20260525():
    """Kazimir Malevich — Project Glasswing security scan, vulnerability discovery, structural absolutes."""
    base = Image.new("RGB", (W, H), (236, 232, 216))

    # 1. Large navy tilted parallelogram — infrastructure being scanned
    nl = layer()
    nd = ImageDraw.Draw(nl)
    nd.polygon([(380, 60), (980, 40), (900, 350), (300, 370)], fill=(22, 38, 110, 235))
    base = comp(base, nl)

    # 2. Bold red tilted rectangle — threat/vulnerability indicator
    rl = layer()
    rd = ImageDraw.Draw(nl)
    rd = ImageDraw.Draw(rl)
    rd.polygon([(60, 160), (300, 120), (360, 300), (120, 340)], fill=(205, 24, 24, 245))
    base = comp(base, rl)

    # 3. Small black tilted square — top-right anchor
    bl = layer()
    bd = ImageDraw.Draw(bl)
    cx, cy, s = 1040, 130, 100
    bd.polygon([
        (cx - s//2, cy - 15), (cx + 15, cy - s//2),
        (cx + s//2, cy + 15), (cx - 15, cy + s//2),
    ], fill=(14, 14, 14, 255))
    base = comp(base, bl)

    # 4. Yellow diagonal bar — scanning sweep
    yl = layer()
    yd = ImageDraw.Draw(yl)
    yd.polygon([(50, 490), (720, 430), (730, 475), (60, 535)], fill=(228, 190, 0, 225))
    base = comp(base, yl)

    # 5. Small cream circle — Suprematist floating element
    wl = layer()
    wd = ImageDraw.Draw(wl)
    wd.ellipse([(820, 440), (940, 560)], fill=(236, 232, 216, 230), outline=(14, 14, 14, 180), width=3)
    base = comp(base, wl)

    # 6. Tiny black rectangles — vulnerability markers scattered
    scatter = layer()
    sd = ImageDraw.Draw(scatter)
    markers = [
        (150, 240, 22, 8), (470, 150, 18, 7), (650, 90, 25, 9),
        (840, 200, 20, 8), (200, 420, 16, 6), (960, 480, 22, 8),
        (1100, 320, 14, 6), (580, 390, 19, 7), (350, 510, 21, 8),
    ]
    for (mx, my, mw, mh) in markers:
        scatter_layer = layer()
        sld = ImageDraw.Draw(scatter_layer)
        sld.rectangle([(mx, my), (mx + mw, my + mh)], fill=(14, 14, 14, 200))
        base = comp(base, scatter_layer)

    # 7. Thin white horizontal rule — policy line
    hrl = layer()
    hrd = ImageDraw.Draw(hrl)
    hrd.rectangle([(0, 392), (W, 398)], fill=(255, 255, 255, 160))
    base = comp(base, hrl)

    return base


def img_klimt_20260526():
    """Gustav Klimt — Vatican AI encyclical + Model Spec Midtraining alignment research."""
    base = Image.new("RGB", (W, H), (4, 2, 10))   # deep near-black violet-black bg

    # 1. Dense gold tessera field across full canvas — Klimt signature mosaic
    tl = layer()
    td = ImageDraw.Draw(tl)
    for _ in range(700):
        tx = rng.randint(0, W)
        ty = rng.randint(0, H)
        tr = rng.randint(2, 7)
        alpha = rng.randint(35, 175)
        td.ellipse([(tx - tr, ty - tr), (tx + tr, ty + tr)], fill=(218, 165, 32, alpha))
    base = comp(base, tl)

    # 2. Three thematic oval zones — Vatican (gold/purple), MSM alignment (teal), moral oversight (rust)
    zones = [
        (310, 210, 255, 185, (180, 120, 25, 180)),   # warm gold — Vatican / encyclical
        (820, 195, 230, 170, (15, 155, 145, 175)),   # teal — alignment / MSM research
        (580, 420, 185, 145, (155, 45, 120, 160)),   # deep magenta-purple — values / inner states
    ]
    for cx, cy, rw, rh, col in zones:
        zl = layer()
        zd = ImageDraw.Draw(zl)
        zd.ellipse([(cx - rw, cy - rh), (cx + rw, cy + rh)], fill=col)
        base = comp(base, zl)

    # 3. Concentric gold arc spirals around Vatican zone — spiritual radiance / encyclical reach
    al = layer()
    ad = ImageDraw.Draw(al)
    for i in range(14):
        r_arc = 60 + i * 30
        a_start = i * 25
        ad.arc([(310 - r_arc, 210 - r_arc), (310 + r_arc, 210 + r_arc)],
               start=a_start, end=a_start + 110,
               fill=(218, 165, 32, max(18, 190 - i * 12)), width=4)
    base = comp(base, al)

    # 4. Mosaic corner fragments — Klimt decorative frame with gold, teal, and purple
    ml = layer()
    md = ImageDraw.Draw(ml)
    fragments = [
        (20,  20, 185, 130,  (218, 165, 32, 150)),   # gold top-left
        (1025, 18, 1185, 155, (15, 155, 145, 140)),  # teal top-right
        (20,  490, 195, 615,  (155, 45, 120, 145)),  # purple bottom-left
        (1010, 490, 1185, 615, (218, 165, 32, 145)), # gold bottom-right
        (500, 12, 710, 80,    (180, 120, 25, 120)),   # amber top-centre
        (480, 558, 730, 618,  (15, 155, 145, 115)),  # teal bottom-centre
        (28,  280, 118, 390,  (218, 165, 32, 120)),  # gold left-mid
        (1082, 255, 1185, 375, (155, 45, 120, 110)), # purple right-mid
    ]
    for px0, py0, px1, py1, col in fragments:
        md.rectangle([(px0, py0), (px1, py1)], fill=col)
    base = comp(base, ml)

    # 5. Dotted gold threads linking the three zones — moral, values, oversight network
    pairs = [(310, 210, 820, 195), (820, 195, 580, 420), (310, 210, 580, 420)]
    for ax, ay, bx, by in pairs:
        pl = layer()
        pd = ImageDraw.Draw(pl)
        for step in range(90):
            t = step / 89
            mx = int(ax + (bx - ax) * t)
            my = int(ay + (by - ay) * t)
            dr = rng.randint(1, 3)
            alpha = int(120 * math.sin(math.pi * t))
            pd.ellipse([(mx - dr, my - dr), (mx + dr, my + dr)], fill=(218, 165, 32, alpha))
        base = comp(base, pl)

    # 6. Organic arc flourishes — vine/leaf ornament suggestive of illuminated manuscript tradition
    vl = layer()
    vd = ImageDraw.Draw(vl)
    palette = [(218, 165, 32), (15, 155, 145), (155, 45, 120)]
    for i in range(14):
        vx = rng.randint(80, 1120)
        vy = rng.randint(25, 380)
        vr = rng.randint(28, 72)
        a0 = rng.randint(0, 320)
        r, g, b = palette[i % 3]
        alpha = rng.randint(65, 150)
        vd.arc([(vx - vr, vy - vr), (vx + vr, vy + vr)],
               start=a0, end=a0 + 100,
               fill=(r, g, b, alpha), width=3)
    base = comp(base, vl)

    # 7. Fine gold stipple ring around values/inner-states zone (purple) — consciousness halo
    hl = layer()
    hd = ImageDraw.Draw(hl)
    for i in range(48):
        angle = 2 * math.pi * i / 48
        hx = int(580 + 200 * math.cos(angle))
        hy = int(420 + 158 * math.sin(angle))
        hr = rng.randint(2, 5)
        alpha = rng.randint(80, 180)
        hd.ellipse([(hx - hr, hy - hr), (hx + hr, hy + hr)], fill=(218, 165, 32, alpha))
    base = comp(base, hl)

    return base


def img_leger_20260527():
    """Fernand Léger — bold mechanical industrial shapes — enterprise security integrations, developer tooling, global reach."""
    base = Image.new("RGB", (W, H), (8, 10, 20))   # near-black bg

    # 1. Primary structural grid bars — Léger's signature mechanical geometry
    bars = [
        (0,   95,  1200, 140,  (40,  60, 160, 200)),   # deep blue horizontal band
        (0,   430, 1200, 475,  (160, 40,  30, 185)),   # red-orange horizontal band
        (140, 0,   190,  630,  (200, 170, 20, 175)),   # vertical gold bar
        (560, 0,   610,  630,  (50,  160, 80, 165)),   # vertical green bar
        (950, 0,   1000, 630,  (30,  100, 200, 170)),  # vertical blue bar
    ]
    for x0, y0, x1, y1, col in bars:
        bl = layer()
        bd = ImageDraw.Draw(bl)
        bd.rectangle([(x0, y0), (x1, y1)], fill=col)
        vert = (y1 - y0) > (x1 - x0)
        if vert:
            bd.rectangle([(x0, y0), (x0 + 6, y1)], fill=(min(col[0]+80, 255), min(col[1]+80, 255), min(col[2]+80, 255), 120))
        else:
            bd.rectangle([(x0, y0), (x1, y0 + 6)], fill=(min(col[0]+80, 255), min(col[1]+80, 255), min(col[2]+80, 255), 120))
        base = comp(base, bl)

    # 2. Bold flat primary rectangles — "integration block" modules
    blocks = [
        ([(210, 160), (390, 310)], (200,  40,  30, 210)),   # red left-centre
        ([(630, 70),  (830, 250)], (210, 185,  25, 205)),   # yellow centre-top
        ([(640, 500), (850, 610)], (30,   80, 200, 210)),   # blue centre-bottom
        ([(1020,220), (1185, 420)], (50,  160,  80, 205)),  # green right
        ([(30,  300), (135, 415)], (200, 120,  30, 200)),   # orange far-left
    ]
    for pts, col in blocks:
        fl = layer()
        fd = ImageDraw.Draw(fl)
        fd.rectangle(pts, fill=col, outline=(215, 215, 215, 130), width=5)
        base = comp(base, fl)

    # 3. Bold mechanical circle "nodes" — security connection endpoints
    nodes = [
        (165, 117,  52, (200, 170,  20, 200)),   # gold node on gold bar
        (585, 452,  48, ( 50, 175,  90, 200)),   # green node on green bar
        (975, 452,  50, ( 30, 110, 220, 200)),   # blue node on blue bar
        (300, 235,  36, (210,  40,  30, 185)),   # red detail node
        (730, 160,  32, (230, 200,  30, 185)),   # yellow detail node
    ]
    nl = layer()
    nd = ImageDraw.Draw(nl)
    for cx, cy, r, col in nodes:
        nd.ellipse([(cx - r, cy - r), (cx + r, cy + r)], fill=col, outline=(215, 215, 215, 170), width=5)
        nd.ellipse([(cx - r//3, cy - r//3), (cx + r//3, cy + r//3)], fill=(8, 10, 20, 255))
    base = comp(base, nl)

    # 4. Diagonal accent lines — Léger's dynamism, here representing data flows between nodes
    ol = layer()
    od = ImageDraw.Draw(ol)
    od.line([(190, 430), (140, 160)],  fill=(215, 215, 215, 70), width=3)
    od.line([(610, 430), (560, 160)],  fill=(215, 215, 215, 65), width=3)
    od.line([(390, 235), (560, 160)],  fill=(215, 215, 215, 60), width=2)
    od.line([(830, 160), (950, 430)],  fill=(215, 215, 215, 55), width=2)
    od.line([(135, 360), (210, 310)],  fill=(215, 215, 215, 50), width=2)
    base = comp(base, ol)

    # 5. Scattered small square texture — circuit-board / integration grid feel
    tl = layer()
    td = ImageDraw.Draw(tl)
    for _ in range(70):
        tx = rng.randint(0, W)
        ty = rng.randint(0, H)
        ts = rng.randint(3, 8)
        tc = rng.choice([(200, 40, 30), (210, 185, 25), (30, 80, 200), (50, 160, 80), (200, 120, 30)])
        td.rectangle([(tx, ty), (tx + ts, ty + ts)], fill=(*tc, 50))
    base = comp(base, tl)

    return base


def img_klee_20260528():
    """Paul Klee — warm-to-cool grid with dense hub nodes — agent mesh / MCP server reliability."""
    base = Image.new("RGB", (W, H), (18, 14, 26))

    GRID_W = 12
    GRID_H = 8
    cw = W // GRID_W
    ch = H // GRID_H

    # 1. Warm-to-cool colour grid cells — denser grid than usual, jewel tones
    warm = [(210, 80, 20), (180, 140, 10), (200, 50, 60)]
    cool = [(20, 90, 180), (30, 150, 130), (80, 30, 140)]
    for row in range(GRID_H):
        for col in range(GRID_W):
            t = col / (GRID_W - 1)
            if (row + col) % 3 == 0:
                src = warm[row % len(warm)]
                dst = cool[col % len(cool)]
            elif (row + col) % 3 == 1:
                src = cool[row % len(cool)]
                dst = warm[col % len(warm)]
            else:
                src = warm[(row + 1) % len(warm)]
                dst = cool[(col + 1) % len(cool)]
            col_rgb = tuple(int(src[k] * (1 - t) + dst[k] * t) for k in range(3))
            alpha = rng.randint(140, 210)
            cl = layer()
            cd = ImageDraw.Draw(cl)
            cd.rectangle(
                [(col * cw + 2, row * ch + 2), (col * cw + cw - 2, row * ch + ch - 2)],
                fill=col_rgb + (alpha,)
            )
            base = comp(base, cl)

    # 2. Dark grid lines
    gl = layer()
    gd = ImageDraw.Draw(gl)
    for c in range(GRID_W + 1):
        gd.line([(c * cw, 0), (c * cw, H)], fill=(14, 10, 22, 255), width=3)
    for r in range(GRID_H + 1):
        gd.line([(0, r * ch), (W, r * ch)], fill=(14, 10, 22, 255), width=3)
    base = comp(base, gl)

    # 3. Connector lines — "agent mesh" routing paths
    al = layer()
    ad = ImageDraw.Draw(al)
    connections = [
        (0,0,4,2),(1,1,5,0),(2,2,6,3),(4,0,8,2),(6,1,10,3),
        (3,4,7,6),(5,3,9,5),(2,5,6,7),(8,0,11,2),(7,3,11,5),
        (1,6,4,5),(9,2,11,4),(0,4,3,7),(5,6,8,7),(10,1,12,3),
    ]
    for c1, r1, c2, r2 in connections:
        alpha = rng.randint(80, 140)
        ad.line(
            [(min(c1, GRID_W) * cw, min(r1, GRID_H) * ch),
             (min(c2, GRID_W) * cw, min(r2, GRID_H) * ch)],
            fill=(255, 220, 90, alpha), width=2
        )
    base = comp(base, al)

    # 4. Hub nodes at key intersections — larger "MCP server" nodes
    hub_nodes = [(2,2), (4,0), (6,3), (9,2), (11,4), (3,6), (7,5), (0,4)]
    nl = layer()
    nd = ImageDraw.Draw(nl)
    for ci, ri in hub_nodes:
        r = rng.randint(10, 16)
        cx, cy = ci * cw, ri * ch
        nd.ellipse([(cx - r, cy - r), (cx + r, cy + r)],
                   fill=(255, 255, 255, 220), outline=(14, 10, 22, 255), width=3)
        nd.ellipse([(cx - 4, cy - 4), (cx + 4, cy + 4)],
                   fill=(255, 160, 60, 255))
    base = comp(base, nl)

    # 5. Smaller standard nodes at all remaining intersections
    sn = layer()
    sd = ImageDraw.Draw(sn)
    hub_set = set(hub_nodes)
    for ci in range(GRID_W + 1):
        for ri in range(GRID_H + 1):
            if (ci, ri) in hub_set:
                continue
            cx, cy = ci * cw, ri * ch
            r = 5
            sd.ellipse([(cx - r, cy - r), (cx + r, cy + r)],
                       fill=(255, 255, 255, 170), outline=(14, 10, 22, 200), width=2)
    base = comp(base, sn)

    return base


def img_mondrian_20260529():
    """Piet Mondrian De Stijl style — model launch / AWS platform grid theme."""
    base = Image.new("RGB", (W, H), (245, 242, 232))   # off-white

    draw = ImageDraw.Draw(base)

    # 1. Define a Mondrian-style grid of thick black lines
    # Vertical dividers (x positions)
    vlines = [190, 420, 680, 900, 1060]
    # Horizontal dividers (y positions)
    hlines = [120, 290, 440, 560]

    # 2. Flood colour into specific rectangular cells
    # Build list of (x0,y0,x1,y1, colour) with off-white as default
    all_xs = [0] + vlines + [W]
    all_ys = [0] + hlines + [H]

    red    = (214, 40, 40)
    blue   = (23, 68, 158)
    yellow = (240, 196, 30)
    black  = (15, 15, 15)

    colour_map = {
        # (col_idx, row_idx): colour  — 0-indexed cells between lines
        (0, 0): yellow,
        (1, 2): red,
        (3, 0): blue,
        (4, 3): red,
        (2, 4): yellow,
        (5, 1): blue,
        (0, 3): red,
        (4, 1): yellow,
        (3, 3): blue,
        (1, 4): red,
        (5, 2): yellow,
    }

    cl = layer()
    cd = ImageDraw.Draw(cl)
    for ci in range(len(all_xs) - 1):
        for ri in range(len(all_ys) - 1):
            col = colour_map.get((ci, ri), None)
            if col:
                alpha = rng.randint(210, 245)
                cd.rectangle(
                    [(all_xs[ci] + 1, all_ys[ri] + 1),
                     (all_xs[ci + 1] - 1, all_ys[ri + 1] - 1)],
                    fill=col + (alpha,)
                )
    base = comp(base, cl)

    # 3. Heavy black grid lines
    gl = layer()
    gd = ImageDraw.Draw(gl)
    lw_v = [10, 12, 8, 14, 10]
    lw_h = [12, 8, 10, 14]
    for i, x in enumerate(vlines):
        gd.line([(x, 0), (x, H)], fill=black + (255,), width=lw_v[i])
    for i, y in enumerate(hlines):
        gd.line([(0, y), (W, y)], fill=black + (255,), width=lw_h[i])
    # Border
    gd.rectangle([(0, 0), (W - 1, H - 1)], outline=black + (255,), width=14)
    base = comp(base, gl)

    # 4. Small accent squares — Mondrian sometimes adds nested inner rectangles
    accent_cells = [(0, 0), (3, 0), (1, 2), (4, 3)]
    al = layer()
    ad = ImageDraw.Draw(al)
    for ci, ri in accent_cells:
        x0, y0 = all_xs[ci] + 20, all_ys[ri] + 20
        x1, y1 = all_xs[ci + 1] - 20, all_ys[ri + 1] - 20
        if x1 > x0 + 10 and y1 > y0 + 10:
            ad.rectangle([(x0, y0), (x1, y1)],
                         outline=black + (180,), width=4)
    base = comp(base, al)

    return base


def img_rothko_20260530():
    """Mark Rothko colour field — monumental $65B Series H / near-$1T valuation, European expansion."""
    # Deep near-black with a hint of midnight blue — the gravity of near-trillion-dollar scale
    base = Image.new("RGB", (W, H), (10, 12, 24))

    def soft_band(img, y0, y1, colour, feather=68):
        """Soft-edged Rothko band with luminous haze."""
        bl = layer()
        bd = ImageDraw.Draw(bl)
        r, g, b = colour
        bd.rectangle([(60, y0 + feather), (W - 60, y1 - feather)], fill=(r, g, b, 215))
        for i in range(feather):
            alpha = int(190 * (i / feather))
            bd.rectangle([(60 + i, y0 + i), (W - 60 - i, y0 + i + 1)], fill=(r, g, b, alpha))
        for i in range(feather):
            alpha = int(190 * ((feather - i) / feather))
            bd.rectangle([(60 + i, y1 - i - 1), (W - 60 - i, y1 - i)], fill=(r, g, b, alpha))
        return comp(img, bl)

    # Top band — emerald-green: the Series H growth trajectory, EMEA expansion
    base = soft_band(base, 15, 205, (28, 130, 80), feather=60)

    # Middle band — deep gold (widest, most luminous): the $965B valuation, financial zenith
    base = soft_band(base, 185, 440, (195, 148, 24), feather=78)

    # Bottom band — royal purple-indigo: infrastructure depth, compute partnerships, future scale
    base = soft_band(base, 418, 615, (72, 38, 140), feather=62)

    # Luminous inner glow on gold band — the trillion-dollar luminance
    gl = layer()
    gd = ImageDraw.Draw(gl)
    for i in range(40):
        alpha = int(80 * (1 - i / 40))
        gd.rectangle([(160 + i, 280 + i), (W - 160 - i, 380 - i)], fill=(255, 220, 80, alpha))
    base = comp(base, gl)

    # Warm bloom at centre of gold band — radiant financial milestone
    bl2 = layer()
    bd2 = ImageDraw.Draw(bl2)
    for i in range(90):
        alpha = int(45 * (1 - i / 90))
        bd2.ellipse([(W//2 - 320 - i*2, 195 - i), (W//2 + 320 + i*2, 435 + i)],
                    fill=(245, 200, 60, alpha))
    base = comp(base, bl2)

    # Edge lines between bands — Rothko's characteristic luminous boundaries
    el = layer()
    ed = ImageDraw.Draw(el)
    # Green/gold boundary — hopeful shimmer
    for i in range(20):
        alpha = int(100 * (1 - i / 20))
        ed.rectangle([(60 + i, 196 - i), (W - 60 - i, 198 + i)], fill=(200, 240, 120, alpha))
    # Gold/purple boundary — transition to infrastructure depth
    for i in range(20):
        alpha = int(95 * (1 - i / 20))
        ed.rectangle([(60 + i, 428 - i), (W - 60 - i, 430 + i)], fill=(210, 160, 80, alpha))
    base = comp(base, el)

    # Subtle vertical shimmer — reinforces monumental depth
    sv = layer()
    svd = ImageDraw.Draw(sv)
    for i in range(50):
        alpha = int(18 * (1 - i / 50))
        svd.rectangle([(W//2 - 6 - i*5, 30), (W//2 + 6 + i*5, H - 30)],
                      fill=(220, 240, 180, alpha))
    base = comp(base, sv)

    return base


def img_seurat_20260531():
    """Georges Seurat pointillist — enterprise deployment patterns, Opus 4.8 migration, Auto mode."""
    base = Image.new("RGB", (W, H), (14, 22, 50))   # deep midnight-blue bg

    # 1. Dense ambient dot field — the granular texture of enterprise-scale data
    dl = layer()
    dd = ImageDraw.Draw(dl)
    spectral = [
        (210, 50, 50), (215, 130, 30), (200, 200, 40),
        (50, 195, 100), (40, 140, 235), (130, 55, 215),
        (235, 75, 155), (255, 245, 200),
    ]
    for _ in range(6000):
        sx = rng.randint(0, W)
        sy = rng.randint(0, H)
        r = rng.randint(1, 5)
        col = spectral[rng.randint(0, len(spectral) - 1)]
        alpha = rng.randint(18, 95)
        dd.ellipse([(sx - r, sy - r), (sx + r, sy + r)], fill=(col[0], col[1], col[2], alpha))
    base = comp(base, dl)

    # 2. Large globe built from pointillist dots — BMS global enterprise deployment
    gl = layer()
    gd = ImageDraw.Draw(gl)
    cx, cy, gr = 880, 200, 160
    globe_cols = [
        (50, 140, 240), (30, 200, 110), (220, 185, 40),
        (210, 80, 50), (160, 60, 210),
    ]
    # Fill globe interior with layered spectral dots
    for _ in range(4500):
        angle = rng.uniform(0, 2 * math.pi)
        dist = rng.uniform(0, gr)
        px = int(cx + math.cos(angle) * dist)
        py = int(cy + math.sin(angle) * dist)
        r2 = rng.randint(2, 7)
        col = globe_cols[rng.randint(0, len(globe_cols) - 1)]
        alpha = rng.randint(60, 195)
        gd.ellipse([(px - r2, py - r2), (px + r2, py + r2)], fill=(col[0], col[1], col[2], alpha))
    # Bright pointillist halo around globe
    for _ in range(1200):
        angle = rng.uniform(0, 2 * math.pi)
        dist = rng.uniform(gr + 3, gr + 65)
        px = int(cx + math.cos(angle) * dist)
        py = int(cy + math.sin(angle) * dist)
        r3 = rng.randint(1, 4)
        col = globe_cols[rng.randint(0, len(globe_cols) - 1)]
        gd.ellipse([(px - r3, py - r3), (px + r3, py + r3)],
                   fill=(col[0], col[1], col[2], rng.randint(40, 130)))
    base = comp(base, gl)

    # 3. Migration path — left-to-right arc of dots rising from Opus 4.6 to Opus 4.8
    ml = layer()
    md = ImageDraw.Draw(ml)
    # Wavy arc path: starts at bottom-left, rises to upper-right
    path_cols = [
        (220, 80, 50, 200),   # warm start — Opus 4.6
        (220, 140, 40, 200),  # transition amber
        (200, 210, 50, 200),  # mid-yellow
        (60, 210, 110, 210),  # cool green
        (50, 160, 240, 215),  # arrival blue — Opus 4.8
    ]
    for step in range(180):
        t = step / 179.0
        px = int(60 + t * 700)
        # gentle upward curve with slight sine wave
        py = int(570 - t * 380 + math.sin(t * math.pi * 3) * 28)
        col_idx = min(int(t * len(path_cols)), len(path_cols) - 1)
        col = path_cols[col_idx]
        for _ in range(12):
            dx = px + rng.randint(-14, 14)
            dy = py + rng.randint(-14, 14)
            r4 = rng.randint(2, 8)
            md.ellipse([(dx - r4, dy - r4), (dx + r4, dy + r4)],
                       fill=(col[0], col[1], col[2], rng.randint(80, col[3])))
    base = comp(base, ml)

    # 4. Auto mode tier rings — three concentric rings of dots (Haiku / Sonnet / Opus)
    rl = layer()
    rd = ImageDraw.Draw(rl)
    tier_rings = [
        (230, 470, 50, (100, 200, 240, 190), 40),   # Haiku — small inner ring
        (230, 470, 95, (90,  180, 90,  200), 70),   # Sonnet — mid ring
        (230, 470, 145, (232, 115, 74,  210), 100), # Opus — outer ring
    ]
    for rx, ry, rrad, col, n_dots in tier_rings:
        for i in range(n_dots):
            angle = (2 * math.pi * i) / n_dots + rng.uniform(-0.06, 0.06)
            px = int(rx + math.cos(angle) * rrad)
            py = int(ry + math.sin(angle) * rrad)
            r5 = rng.randint(3, 9)
            rd.ellipse([(px - r5, py - r5), (px + r5, py + r5)],
                       fill=(col[0], col[1], col[2], col[3]))
    # Small bright centre dot — Auto mode orchestrator
    rd.ellipse([(230 - 18, 470 - 18), (230 + 18, 470 + 18)], fill=(255, 230, 80, 230))
    base = comp(base, rl)

    return base


def img_klimt_20260604():
    """Gustav Klimt — partner network tiers, AI cyber-threat mapping, intricate ecosystem."""
    base = Image.new("RGB", (W, H), (3, 1, 8))   # near-black deep violet bg

    # 1. Dense gold tessera field — Klimt signature mosaic across full canvas
    tl = layer()
    td = ImageDraw.Draw(tl)
    for _ in range(800):
        tx = rng.randint(0, W)
        ty = rng.randint(0, H)
        tr = rng.randint(2, 6)
        alpha = rng.randint(28, 165)
        td.ellipse([(tx - tr, ty - tr), (tx + tr, ty + tr)], fill=(212, 160, 28, alpha))
    base = comp(base, tl)

    # 2. Four partner-tier oval glows — Select (amber), Preferred (teal), Global Premier (deep gold),
    #    Threat-mapping (rust-red)
    zones = [
        (220,  200, 195, 145, (180, 100, 18, 165)),    # amber — Select tier
        (650,  160, 225, 170, (12, 148, 138, 165)),    # teal — Preferred tier
        (1020, 235, 190, 155, (205, 155, 10, 178)),    # rich gold — Global Premier
        (480,  430, 210, 158, (165, 28, 40, 160)),     # rust-red — threat mapping
    ]
    for cx, cy, rw, rh, col in zones:
        zl = layer()
        zd = ImageDraw.Draw(zl)
        zd.ellipse([(cx - rw, cy - rh), (cx + rw, cy + rh)], fill=col)
        base = comp(base, zl)

    # 3. Concentric gold arcs around Global Premier zone — topmost tier radiance
    al = layer()
    ad = ImageDraw.Draw(al)
    for i in range(12):
        r_arc = 55 + i * 28
        a_start = i * 30
        ad.arc([(1020 - r_arc, 235 - r_arc), (1020 + r_arc, 235 + r_arc)],
               start=a_start, end=a_start + 105,
               fill=(212, 160, 28, max(15, 185 - i * 13)), width=4)
    base = comp(base, al)

    # 4. Dotted gold threads connecting all four zones — partner ecosystem network
    pairs = [(220, 200, 650, 160), (650, 160, 1020, 235), (220, 200, 480, 430), (650, 160, 480, 430), (1020, 235, 480, 430)]
    for ax, ay, bx, by in pairs:
        pl = layer()
        pd = ImageDraw.Draw(pl)
        for step in range(80):
            t = step / 79
            mx = int(ax + (bx - ax) * t)
            my = int(ay + (by - ay) * t)
            dr = rng.randint(1, 3)
            alpha = int(110 * math.sin(math.pi * t))
            pd.ellipse([(mx - dr, my - dr), (mx + dr, my + dr)], fill=(212, 160, 28, alpha))
        base = comp(base, pl)

    # 5. Klimt mosaic corner fragments
    ml = layer()
    md = ImageDraw.Draw(ml)
    fragments = [
        (18,  18, 195, 140, (212, 160, 28, 145)),    # gold top-left
        (1015, 15, 1185, 148, (12, 148, 138, 135)),  # teal top-right
        (18,  490, 200, 618,  (165, 28, 40, 140)),   # rust bottom-left
        (1010, 490, 1185, 618, (205, 155, 10, 140)), # amber bottom-right
        (495, 10, 715, 76,    (180, 100, 18, 115)),  # amber top-centre
        (475, 558, 735, 618,  (12, 148, 138, 110)),  # teal bottom-centre
        (25,  278, 112, 388,  (212, 160, 28, 115)),  # gold left-mid
        (1080, 252, 1185, 370, (165, 28, 40, 105)),  # rust right-mid
    ]
    for px0, py0, px1, py1, col in fragments:
        md.rectangle([(px0, py0), (px1, py1)], fill=col)
    base = comp(base, ml)

    # 6. Organic arc flourishes — certification/credential vine ornament
    vl = layer()
    vd = ImageDraw.Draw(vl)
    palette = [(212, 160, 28), (12, 148, 138), (165, 28, 40), (205, 155, 10)]
    for i in range(16):
        vx = rng.randint(80, 1120)
        vy = rng.randint(25, 400)
        vr = rng.randint(22, 68)
        a0 = rng.randint(0, 320)
        r, g, b = palette[i % 4]
        alpha = rng.randint(55, 145)
        vd.arc([(vx - vr, vy - vr), (vx + vr, vy + vr)],
               start=a0, end=a0 + rng.randint(50, 140),
               fill=(r, g, b, alpha), width=rng.randint(2, 5))
    base = comp(base, vl)

    # 7. Small espionage threat scatter dots (deep red) — 832 banned accounts
    sl = layer()
    sd = ImageDraw.Draw(sl)
    for _ in range(120):
        sx = rng.randint(30, W - 30)
        sy = rng.randint(30, H - 30)
        sr = rng.randint(1, 3)
        sd.ellipse([(sx - sr, sy - sr), (sx + sr, sy + sr)], fill=(200, 40, 40, rng.randint(60, 140)))
    base = comp(base, sl)

    return base


def img_malevich_20260603():
    """Kazimir Malevich Suprematism — cream bg, bold tilted shapes — Project Glasswing cybersecurity expansion, 150 new orgs, critical infrastructure."""
    base = Image.new("RGB", (W, H), (238, 234, 218))   # warm cream bg

    # 1. Large navy tilted quadrilateral — critical infrastructure slab
    nl = layer()
    nd = ImageDraw.Draw(nl)
    nd.polygon([(120, 30), (820, 50), (760, 330), (60, 310)], fill=(18, 30, 95, 240))
    base = comp(base, nl)

    # 2. Bold red tilted rectangle — vulnerability / threat indicator
    rl = layer()
    rd = ImageDraw.Draw(rl)
    rd.polygon([(870, 80), (1140, 60), (1160, 230), (890, 250)], fill=(204, 22, 22, 245))
    base = comp(base, rl)

    # 3. Black tilted bar sweeping across lower field — scanner sweep
    bl = layer()
    bd = ImageDraw.Draw(bl)
    bd.polygon([(0, 430), (W, 390), (W, 435), (0, 480)], fill=(12, 10, 8, 255))
    base = comp(base, bl)

    # 4. Yellow diamond — patch / fix signal (Suprematist floating form)
    yl = layer()
    yd = ImageDraw.Draw(yl)
    cx, cy, s = 980, 430, 85
    yd.polygon([
        (cx, cy - s), (cx + s, cy), (cx, cy + s), (cx - s, cy)
    ], fill=(224, 186, 0, 235))
    base = comp(base, yl)

    # 5. White circle — Suprematist void / zero-day patched
    wl = layer()
    wd = ImageDraw.Draw(wl)
    wd.ellipse([(210, 370), (360, 520)], fill=(238, 234, 218, 230), outline=(12, 10, 8, 190), width=4)
    base = comp(base, wl)

    # 6. Scatter of small black marker rectangles — 10k+ vulnerabilities found
    for (mx, my, mw, mh) in [
        (170, 100, 24, 9), (420, 70, 20, 8), (600, 130, 28, 10),
        (320, 220, 18, 7), (550, 260, 22, 9), (700, 180, 16, 7),
        (100, 190, 20, 8), (480, 150, 14, 6), (660, 85, 26, 10),
        (250, 290, 18, 7), (390, 300, 22, 8), (760, 270, 15, 6),
    ]:
        ml = layer()
        md = ImageDraw.Draw(ml)
        md.rectangle([(mx, my), (mx + mw, my + mh)], fill=(12, 10, 8, 210))
        base = comp(base, ml)

    # 7. Thin coral horizontal accent line — 15+ countries breadth
    al = layer()
    ad = ImageDraw.Draw(al)
    ad.rectangle([(0, 355), (W, 361)], fill=(232, 115, 74, 180))
    base = comp(base, al)

    return base


def img_lissitzky_20260602():
    """El Lissitzky Constructivism — cream bg, bold red+black geometry — IPO filing, SpaceX compute, dynamic agent orchestration."""
    base = Image.new("RGB", (W, H), (246, 242, 232))   # warm cream bg

    draw = ImageDraw.Draw(base)

    # 1. Bold black vertical spine (structural axis — corporate filing)
    draw.rectangle([(490, 0), (555, H)], fill=(10, 8, 6))

    # 2. Bold black horizontal bar (financial floor — IPO structure)
    draw.rectangle([(0, 270), (W, 335)], fill=(10, 8, 6))

    # 3. Bold diagonal red polygon sweeping from upper-left area to mid-right (IPO momentum)
    pts_red = [(0, 0), (490, 0), (490, 210), (220, 270), (0, 270)]
    draw.polygon(pts_red, fill=(200, 24, 24))

    # 4. Secondary red rectangle lower-right (SpaceX compute deal)
    pts_red2 = [(555, 335), (W, 335), (W, H), (720, H)]
    draw.polygon(pts_red2, fill=(200, 24, 24))

    # 5. Red circles at structural junctions (Lissitzky's focal nodes)
    cl = layer()
    cd = ImageDraw.Draw(cl)
    for nx, ny in [(490, 270), (555, 270), (490, 335), (555, 335)]:
        cd.ellipse([(nx - 30, ny - 30), (nx + 30, ny + 30)], fill=(200, 24, 24, 255))
    # Inner cream rings — transparency / cutout tension
    for nx, ny in [(490, 270), (555, 270), (490, 335), (555, 335)]:
        cd.ellipse([(nx - 14, ny - 14), (nx + 14, ny + 14)], fill=(246, 242, 232, 240))
    base = comp(base, cl)

    # 6. Thin parallel red lines radiating right of vertical spine (agent orchestration lines)
    tl = layer()
    td = ImageDraw.Draw(tl)
    for i in range(8):
        y_pos = 60 + i * 27
        td.line([(555, y_pos), (W - 30, y_pos + (i * 8))],
                fill=(200, 24, 24, max(20, 90 - i * 10)), width=1)
    base = comp(base, tl)

    # 7. White cutout rectangle over red upper-left zone (geometric tension)
    wl = layer()
    wd = ImageDraw.Draw(wl)
    wd.rectangle([(60, 50), (320, 130)], fill=(246, 242, 232, 190))
    base = comp(base, wl)

    # 8. Small black rectangles lower-left (dynamic subagent nodes)
    nl = layer()
    nd = ImageDraw.Draw(nl)
    node_positions = [(80, 380), (180, 420), (290, 395), (80, 480), (210, 500), (340, 465)]
    for nx, ny in node_positions:
        w_rect = rng.randint(18, 36)
        h_rect = rng.randint(12, 22)
        nd.rectangle([(nx, ny), (nx + w_rect, ny + h_rect)], fill=(10, 8, 6, 210))
    base = comp(base, nl)

    return base


def img_marc_20260605():
    """Franz Marc — jewel-toned bg, converging animal shapes — alignment, safety, values theme."""
    base = Image.new("RGB", (W, H), (10, 28, 80))  # deep sapphire bg

    # 1. Rich gradient wash — deep sapphire to emerald
    bg_l = layer()
    bg_d = ImageDraw.Draw(bg_l)
    for y in range(0, H, 3):
        t = y / H
        r = int(10 + t * 5)
        g = int(28 + t * 80)
        b = int(80 - t * 30)
        bg_d.line([(0, y), (W, y)], fill=(r, g, b, 70))
    base = comp(base, bg_l)

    # 2. Central radiant circle — gold "core values" sun
    core_l = layer()
    core_d = ImageDraw.Draw(core_l)
    for radius in range(180, 0, -12):
        alpha = int(60 + (180 - radius) * 0.8)
        gold = (255, 195 + rng.randint(-15, 15), 20, min(alpha, 240))
        core_d.ellipse(
            [(W // 2 - radius, H // 2 - radius),
             (W // 2 + radius, H // 2 + radius)],
            fill=gold
        )
    base = comp(base, core_l)

    # 3. Four stylised animal silhouettes converging toward the centre (alignment)
    an_l = layer()
    an_d = ImageDraw.Draw(an_l)
    # Left — deep red stag body heading right
    an_d.ellipse([(80, 230), (320, 420)], fill=(180, 40, 40, 200), outline=(80, 0, 0, 255), width=4)
    an_d.polygon([(200, 230), (240, 130), (280, 230)], fill=(160, 30, 30, 190))  # neck/head
    an_d.polygon([(240, 130), (200, 60), (260, 100), (290, 50), (310, 110)],     # antlers
                 fill=(140, 20, 20, 180))
    # Right — teal deer body heading left
    an_d.ellipse([(880, 230), (1120, 420)], fill=(20, 150, 140, 200), outline=(0, 70, 60, 255), width=4)
    an_d.polygon([(1000, 230), (960, 130), (920, 230)], fill=(10, 130, 120, 190))
    # Top — cobalt bird descending
    an_d.ellipse([(520, 30), (680, 160)], fill=(40, 60, 180, 210), outline=(10, 20, 90, 255), width=4)
    an_d.polygon([(530, 90), (370, 30), (510, 130)], fill=(30, 50, 160, 180))   # left wing
    an_d.polygon([(670, 90), (830, 30), (690, 130)], fill=(30, 50, 160, 180))   # right wing
    # Bottom — amber fox rising
    an_d.ellipse([(490, 450), (710, 570)], fill=(200, 110, 20, 210), outline=(110, 55, 0, 255), width=4)
    an_d.polygon([(600, 450), (550, 360), (650, 360)], fill=(185, 95, 15, 190))  # head up
    base = comp(base, an_l)

    # 4. Convergence lines — thin rays from each animal toward the gold centre
    conv_l = layer()
    conv_d = ImageDraw.Draw(conv_l)
    cx, cy = W // 2, H // 2
    anchors = [(200, 325), (1000, 325), (600, 95), (600, 510)]
    colours = [(180, 40, 40), (20, 150, 140), (40, 60, 180), (200, 110, 20)]
    for (ax, ay), col in zip(anchors, colours):
        for offset in range(-18, 19, 6):
            px = ax + offset
            conv_d.line([(px, ay), (cx, cy)], fill=(*col, 90), width=2)
    base = comp(base, conv_l)

    # 5. Jewel-dot scatter — small gems radiating from centre
    dot_l = layer()
    dot_d = ImageDraw.Draw(dot_l)
    gem_cols = [
        (255, 195, 20, 220),   # gold
        (180, 40, 40, 200),    # deep red
        (20, 150, 140, 200),   # teal
        (40, 60, 180, 200),    # cobalt
        (200, 110, 20, 200),   # amber
        (130, 30, 160, 200),   # violet
    ]
    for _ in range(220):
        angle = rng.uniform(0, 2 * math.pi)
        dist  = rng.uniform(30, 420)
        dx = int(cx + math.cos(angle) * dist)
        dy = int(cy + math.sin(angle) * dist)
        r  = rng.randint(3, 8)
        col = rng.choice(gem_cols)
        dot_d.ellipse([(dx - r, dy - r), (dx + r, dy + r)], fill=col)
    base = comp(base, dot_l)

    return base


def img_kandinsky_20260606():
    """Wassily Kandinsky — deep prussian-blue bg, recursive circular forms — AI self-authoring, recursive improvement theme."""
    base = Image.new("RGB", (W, H), (14, 26, 62))  # deep prussian blue

    # 1. Diagonal grid — the lattice of interconnected systems
    grid_l = layer()
    gd = ImageDraw.Draw(grid_l)
    step = 70
    line_color = (255, 255, 255, 16)
    for offset in range(-H, W + H, step):
        gd.line([(offset, 0), (offset + H, H)], fill=line_color, width=1)
    for offset in range(0, W + H + step, step):
        gd.line([(offset, 0), (offset - H, H)], fill=line_color, width=1)
    base = comp(base, grid_l)

    # 2. Concentric gold circles — recursive loop, AI building on AI
    rings_l = layer()
    rings_d = ImageDraw.Draw(rings_l)
    cx, cy = 700, 280
    for r in range(260, 20, -40):
        alpha = int(50 + (260 - r) * 0.7)
        rings_d.ellipse(
            [(cx - r, cy - r), (cx + r, cy + r)],
            outline=(245, 200, 30, min(alpha, 230)),
            width=3 if r > 100 else 2
        )
    # Filled bright centre
    rings_d.ellipse([(cx - 22, cy - 22), (cx + 22, cy + 22)], fill=(245, 200, 30, 240))
    base = comp(base, rings_l)

    # 3. Large teal arc sweeping left — forward trajectory, self-improvement curve
    arc_l = layer()
    arc_d = ImageDraw.Draw(arc_l)
    arc_d.arc([(40, 30), (680, 590)], start=250, end=70, fill=(20, 200, 190, 230), width=11)
    base = comp(base, arc_l)

    # 4. Red triangle — structural node, decision point
    tri_l = layer()
    tri_d = ImageDraw.Draw(tri_l)
    tri_d.polygon([(120, 540), (380, 540), (250, 210)],
                  fill=(215, 35, 50, 215), outline=(0, 0, 0, 255), width=5)
    base = comp(base, tri_l)

    # 5. Orange small circle — code authorship signal
    oc_l = layer()
    oc_d = ImageDraw.Draw(oc_l)
    oc_d.ellipse([(80, 80), (240, 240)],
                 fill=(255, 125, 25, 210), outline=(0, 0, 0, 255), width=5)
    base = comp(base, oc_l)

    # 6. Purple pie-slice — governance zone
    pie_l = layer()
    pie_d = ImageDraw.Draw(pie_l)
    pie_d.pieslice([(870, 330), (1190, 600)], start=195, end=355,
                   fill=(140, 42, 205, 205), outline=(0, 0, 0, 255), width=4)
    base = comp(base, pie_l)

    # 7. Green diamond — emergent capability
    gem_l = layer()
    gem_d = ImageDraw.Draw(gem_l)
    gem_d.polygon([(520, 370), (610, 265), (700, 370), (610, 475)],
                  fill=(38, 185, 85, 200), outline=(0, 0, 0, 255), width=4)
    base = comp(base, gem_l)

    # 8. Scatter dots — data points, tokens, code commits
    scatter = layer()
    sd = ImageDraw.Draw(scatter)
    positions = [
        (155, 340), (330, 430), (495, 155), (730, 75), (860, 505),
        (965, 175), (1060, 68), (1105, 445), (52, 495), (425, 315),
        (580, 400), (760, 545), (295, 160), (1035, 355), (670, 305),
        (200, 480), (460, 70), (900, 90), (1150, 250), (350, 260),
    ]
    colors = [
        (245, 200, 30, 220),   # gold
        (215, 35, 50, 210),    # red
        (255, 255, 255, 195),  # white
        (20, 200, 190, 200),   # teal
        (255, 125, 25, 210),   # orange
        (140, 42, 205, 200),   # purple
        (38, 185, 85, 200),    # green
        (245, 200, 30, 190),   # gold
        (20, 200, 190, 200),   # teal
        (215, 35, 50, 200),    # red
        (255, 255, 255, 175),  # white
        (255, 125, 25, 195),   # orange
        (38, 185, 85, 185),    # green
        (140, 42, 205, 185),   # purple
        (245, 200, 30, 210),   # gold
        (20, 200, 190, 185),   # teal
        (215, 35, 50, 185),    # red
        (255, 255, 255, 165),  # white
        (140, 42, 205, 175),   # purple
        (38, 185, 85, 195),    # green
    ]
    radii = [13, 10, 17, 15, 9, 14, 11, 16, 8, 12, 19, 7, 10, 13, 15, 9, 11, 14, 8, 12]
    for (px, py), col, r in zip(positions, colors, radii):
        sd.ellipse([(px - r, py - r), (px + r, py + r)], fill=col, outline=(0, 0, 0, 180), width=2)
    base = comp(base, scatter)

    # 9. Bold composition lines
    lines_l = layer()
    ld = ImageDraw.Draw(lines_l)
    ld.line([(0, 430), (440, 120)], fill=(0, 0, 0, 255), width=5)
    ld.line([(510, 600), (940, 230)], fill=(0, 0, 0, 255), width=3)
    ld.line([(830, 600), (1150, 320)], fill=(255, 255, 255, 190), width=2)
    base = comp(base, lines_l)

    return base


def img_klee_20260607():
    """Paul Klee — warm-to-cool delegation grid with orchestrator hub — agentic coding trends / delegation gap theme."""
    base = Image.new("RGB", (W, H), (16, 12, 28))   # very dark indigo bg

    GRID_W = 10
    GRID_H = 7
    cw = W // GRID_W
    ch = H // GRID_H

    # 1. Warm-to-cool colour grid — each cell a distinct delegation "zone"
    palettes = [
        [(190, 70, 30), (210, 150, 20), (230, 100, 50)],   # warm: rust, amber, coral
        [(20, 100, 170), (40, 160, 130), (70, 40, 160)],   # cool: cerulean, teal, violet
    ]
    for row in range(GRID_H):
        for col in range(GRID_W):
            t = col / max(GRID_W - 1, 1)
            warm = palettes[0][row % 3]
            cool = palettes[1][col % 3]
            col_rgb = tuple(int(warm[k] * (1 - t) + cool[k] * t) for k in range(3))
            alpha = rng.randint(130, 200)
            cl = layer()
            cd = ImageDraw.Draw(cl)
            cd.rectangle(
                [(col * cw + 3, row * ch + 3), (col * cw + cw - 3, row * ch + ch - 3)],
                fill=col_rgb + (alpha,)
            )
            base = comp(base, cl)

    # 2. Dark grid lines — the Klee grid structure
    gl = layer()
    gd = ImageDraw.Draw(gl)
    for c in range(GRID_W + 1):
        gd.line([(c * cw, 0), (c * cw, H)], fill=(12, 8, 20, 255), width=3)
    for r in range(GRID_H + 1):
        gd.line([(0, r * ch), (W, r * ch)], fill=(12, 8, 20, 255), width=3)
    base = comp(base, gl)

    # 3. Delegation arrows from orchestrator (col 2, row 1) down to worker nodes
    al = layer()
    ad = ImageDraw.Draw(al)
    orch_col, orch_row = 2, 1
    worker_targets = [(0, 4), (2, 5), (4, 4), (6, 5), (8, 4)]
    for wc, wr in worker_targets:
        x1, y1 = orch_col * cw + cw // 2, orch_row * ch + ch
        x2, y2 = wc * cw + cw // 2, wr * ch
        alpha = rng.randint(100, 170)
        ad.line([(x1, y1), (x2, y2)], fill=(255, 220, 80, alpha), width=2)
    base = comp(base, al)

    # 4. Cross-worker coordination lines — peer communication in the agent mesh
    cl2 = layer()
    cd2 = ImageDraw.Draw(cl2)
    coord_pairs = [((0, 4), (2, 5)), ((2, 5), (4, 4)), ((4, 4), (6, 5)), ((6, 5), (8, 4))]
    for (c1, r1), (c2, r2) in coord_pairs:
        x1, y1 = c1 * cw + cw // 2, r1 * ch + ch // 2
        x2, y2 = c2 * cw + cw // 2, r2 * ch + ch // 2
        alpha = rng.randint(50, 100)
        cd2.line([(x1, y1), (x2, y2)], fill=(180, 255, 220, alpha), width=1)
    base = comp(base, cl2)

    # 5. Orchestrator hub node — large, bright, central authority
    hl = layer()
    hd = ImageDraw.Draw(hl)
    hx, hy = orch_col * cw + cw // 2, orch_row * ch + ch // 2
    hd.ellipse([(hx - 22, hy - 22), (hx + 22, hy + 22)],
               fill=(255, 255, 255, 240), outline=(12, 8, 20, 255), width=4)
    hd.ellipse([(hx - 9, hy - 9), (hx + 9, hy + 9)],
               fill=(255, 165, 50, 255))
    base = comp(base, hl)

    # 6. Worker nodes at target intersections
    wl = layer()
    wd = ImageDraw.Draw(wl)
    for wc, wr in worker_targets:
        wx, wy = wc * cw + cw // 2, wr * ch + ch // 2
        r = rng.randint(10, 15)
        wd.ellipse([(wx - r, wy - r), (wx + r, wy + r)],
                   fill=(255, 255, 255, 200), outline=(12, 8, 20, 255), width=3)
        wd.ellipse([(wx - 4, wy - 4), (wx + 4, wy + 4)],
                   fill=(80, 200, 160, 255))
    base = comp(base, wl)

    # 7. Small standard intersection nodes — all remaining grid intersections
    sn = layer()
    sd = ImageDraw.Draw(sn)
    special = set(worker_targets) | {(orch_col, orch_row)}
    for ci in range(GRID_W + 1):
        for ri in range(GRID_H + 1):
            if (ci, ri) in special:
                continue
            sx, sy = ci * cw, ri * ch
            sr = rng.randint(3, 6)
            sd.ellipse([(sx - sr, sy - sr), (sx + sr, sy + sr)],
                       fill=(255, 255, 255, rng.randint(100, 170)))
    base = comp(base, sn)

    # 8. Faint human-checkpoint markers — small coral diamonds at top row intersections
    dm = layer()
    dd = ImageDraw.Draw(dm)
    checkpoint_cols = [1, 4, 7, 9]
    for cc in checkpoint_cols:
        dx, dy = cc * cw, 0
        dd.polygon([(dx, dy - 10), (dx + 8, dy), (dx, dy + 10), (dx - 8, dy)],
                   fill=(232, 115, 74, 180))
    base = comp(base, dm)

    return base


def img_mondrian_20260608():
    """Piet Mondrian grid — model values, alignment structure, API architecture."""
    base = Image.new("RGB", (W, H), (242, 237, 220))

    YELLOW = (255, 213, 0)
    RED    = (215, 35, 35)
    BLUE   = (25, 75, 195)
    BLACK  = (18, 18, 18)

    # Asymmetric grid — wider columns for the "architecture" feel
    grid_x = [0, 80, 210, 370, 520, 680, 820, 950, 1070, 1160, W]
    grid_y = [0, 60, 140, 250, 370, 460, 545, H]
    bw = 16   # band width for grid lines

    draw = ImageDraw.Draw(base)

    # Yellow band highlights on specific columns — gives depth before black lines
    for gx in [grid_x[2], grid_x[5], grid_x[8]]:
        draw.rectangle([(gx - bw // 2, 0), (gx + bw // 2, H)], fill=YELLOW)
    for gy in [grid_y[2], grid_y[5]]:
        draw.rectangle([(0, gy - bw // 2), (W, gy + bw // 2)], fill=YELLOW)

    # Filled cells — primary colours in deliberate pattern
    inset = bw // 2 + 3
    colored_cells = [
        # (col_idx, row_idx, colour)
        (0, 0, RED),
        (1, 3, BLUE),
        (3, 0, RED),
        (5, 1, BLUE),
        (4, 4, RED),
        (7, 0, BLUE),
        (6, 5, RED),
        (9, 2, RED),
        (8, 4, BLUE),
        (2, 5, RED),
        (0, 6, BLUE),
    ]
    for ci, ri, col in colored_cells:
        if ci < len(grid_x) - 1 and ri < len(grid_y) - 1:
            x0 = grid_x[ci] + inset
            y0 = grid_y[ri] + inset
            x1 = grid_x[ci + 1] - inset
            y1 = grid_y[ri + 1] - inset
            if x1 > x0 and y1 > y0:
                draw.rectangle([(x0, y0), (x1, y1)], fill=col)

    # Bold black grid lines
    for gx in grid_x:
        draw.line([(gx, 0), (gx, H)], fill=BLACK, width=3)
    for gy in grid_y:
        draw.line([(0, gy), (W, gy)], fill=BLACK, width=3)

    # Small yellow squares at every intersection — alignment node markers
    node_cycle = [YELLOW, RED, BLUE, (242, 237, 220), YELLOW, BLUE, RED]
    ni = 0
    for gx in grid_x[1:-1]:
        for gy in grid_y[1:-1]:
            col = node_cycle[ni % len(node_cycle)]
            ni += 1
            cx, cy = gx, gy
            draw.rectangle([(cx - 5, cy - 5), (cx + 5, cy + 5)], fill=col)

    return base


def img_balla_20260609():
    """Giacomo Balla Futurism — Apple WWDC integration, platform launch momentum."""
    base = Image.new("RGB", (W, H), (8, 8, 16))

    # Vanishing point at center-left, slightly above center
    vp = (160, 290)

    # 1. Radiating coloured planes from VP — Apple ecosystem + Anthropic coral
    colours = [
        (232, 115, 74, 200),  # coral — Anthropic
        (90, 180, 255, 190),  # electric blue — Apple sky
        (255, 215, 0, 180),   # gold — premium
        (180, 255, 180, 160), # mint — iOS green
        (200, 100, 255, 160), # purple — visionOS
        (255, 80, 80, 140),   # red — Apple brand
        (80, 200, 255, 140),  # cyan — watchOS
        (255, 160, 60, 130),  # amber — momentum
        (140, 200, 100, 120), # green — growth
    ]
    n = len(colours)
    for i, col in enumerate(colours):
        ang = i * (360 / n) - 30
        rad  = math.radians(ang)
        rad2 = math.radians(ang + 360 / n)
        ex  = int(vp[0] + 1500 * math.cos(rad))
        ey  = int(vp[1] + 1500 * math.sin(rad))
        ex2 = int(vp[0] + 1500 * math.cos(rad2))
        ey2 = int(vp[1] + 1500 * math.sin(rad2))
        pl = layer()
        pd = ImageDraw.Draw(pl)
        pd.polygon([vp, (ex, ey), (ex2, ey2)], fill=col)
        base = comp(base, pl)

    # 2. Concentric motion lines from VP — speed vectors
    ll = layer()
    ld = ImageDraw.Draw(ll)
    for i in range(32):
        ang = i * (360 / 32)
        rad = math.radians(ang)
        lx = int(vp[0] + 1000 * math.cos(rad))
        ly = int(vp[1] + 1000 * math.sin(rad))
        ld.line([vp, (lx, ly)], fill=(255, 255, 255, 40), width=2)
    base = comp(base, ll)

    # 3. Bright flash at VP — launch burst
    fl = layer()
    fd = ImageDraw.Draw(fl)
    for r, a in [(80, 240), (50, 200), (25, 220)]:
        fd.ellipse([(vp[0]-r, vp[1]-r), (vp[0]+r, vp[1]+r)], fill=(255, 255, 255, a))
    base = comp(base, fl)

    # 4. Speed arc sweeps — platform expansion arcs
    al = layer()
    ad = ImageDraw.Draw(al)
    arc_cols = [(232, 115, 74, 120), (90, 180, 255, 100), (255, 215, 0, 90), (200, 100, 255, 80)]
    for j, (r, ac) in enumerate(zip([180, 310, 460, 620], arc_cols)):
        ad.arc([(vp[0]-r, vp[1]-r), (vp[0]+r, vp[1]+r)],
               start=320, end=180, fill=ac, width=4)
    base = comp(base, al)

    # 5. Scatter of small bright dots — device nodes across the canvas
    sl = layer()
    sd = ImageDraw.Draw(sl)
    dot_cols = [(255, 255, 255), (232, 115, 74), (90, 180, 255), (255, 215, 0)]
    for _ in range(60):
        dx = rng.randint(300, W - 50)
        dy = rng.randint(20, H - 20)
        r  = rng.randint(3, 10)
        dc = dot_cols[rng.randint(0, 3)]
        a  = rng.randint(120, 220)
        sd.ellipse([(dx-r, dy-r), (dx+r, dy+r)], fill=(*dc, a))
    base = comp(base, sl)

    return base


def img_rothko_20260610():
    """Mark Rothko colour field — Claude Fable 5 launch, Mythos-class depth, long-horizon autonomy."""
    # Near-black base — the gravity of a new capability tier
    base = Image.new("RGB", (W, H), (8, 6, 18))

    def soft_band(img, y0, y1, colour, feather=68):
        """Soft-edged Rothko band with luminous haze."""
        bl = layer()
        bd = ImageDraw.Draw(bl)
        r, g, b = colour
        bd.rectangle([(55, y0 + feather), (W - 55, y1 - feather)], fill=(r, g, b, 215))
        for i in range(feather):
            alpha = int(188 * (i / feather))
            bd.rectangle([(55 + i, y0 + i), (W - 55 - i, y0 + i + 1)], fill=(r, g, b, alpha))
        for i in range(feather):
            alpha = int(188 * ((feather - i) / feather))
            bd.rectangle([(55 + i, y1 - i - 1), (W - 55 - i, y1 - i)], fill=(r, g, b, alpha))
        return comp(img, bl)

    # Top band — deep crimson: the Mythos-class frontier, Fable 5 capability ceiling
    base = soft_band(base, 12, 200, (148, 18, 42), feather=58)

    # Middle band — luminous amber-gold (widest): long-horizon autonomy, the main breakthrough
    base = soft_band(base, 178, 440, (210, 148, 28), feather=82)

    # Bottom band — cobalt-indigo: infrastructure depth, Glasswing Mythos 5, Project depth
    base = soft_band(base, 415, 618, (28, 52, 148), feather=65)

    # Luminous inner glow on gold band — the Fable 5 radiance
    gl = layer()
    gd = ImageDraw.Draw(gl)
    for i in range(48):
        alpha = int(72 * (1 - i / 48))
        gd.rectangle([(170 + i, 272 + i), (W - 170 - i, 388 - i)], fill=(255, 210, 60, alpha))
    base = comp(base, gl)

    # Warm bloom centred on gold band — long-horizon luminance halo
    bl2 = layer()
    bd2 = ImageDraw.Draw(bl2)
    for i in range(100):
        alpha = int(38 * (1 - i / 100))
        bd2.ellipse([(W//2 - 340 - i*2, 188 - i), (W//2 + 340 + i*2, 448 + i)],
                    fill=(240, 185, 40, alpha))
    base = comp(base, bl2)

    # Edge lines between bands — Rothko's characteristic luminous boundaries
    el = layer()
    ed = ImageDraw.Draw(el)
    # Crimson / gold boundary — capability threshold shimmer
    for i in range(22):
        alpha = int(110 * (1 - i / 22))
        ed.rectangle([(55 + i, 190 - i), (W - 55 - i, 192 + i)], fill=(220, 120, 80, alpha))
    # Gold / indigo boundary — depth transition
    for i in range(22):
        alpha = int(100 * (1 - i / 22))
        ed.rectangle([(55 + i, 426 - i), (W - 55 - i, 428 + i)], fill=(180, 155, 90, alpha))
    base = comp(base, el)

    # Subtle vertical shimmer — the monumental quality of the new tier
    sv = layer()
    svd = ImageDraw.Draw(sv)
    for i in range(55):
        alpha = int(14 * (1 - i / 55))
        svd.rectangle([(W//2 - 8 - i*5, 25), (W//2 + 8 + i*5, H - 25)],
                      fill=(230, 200, 160, alpha))
    base = comp(base, sv)

    return base


def img_lissitzky_20260611():
    """El Lissitzky Constructivism — Tokyo Day 2 builders, policy frameworks, cron scheduling."""
    base = Image.new("RGB", (W, H), (243, 240, 228))  # warm cream bg

    draw = ImageDraw.Draw(base)

    # 1. Bold red diagonal wedge from upper-left — builders' momentum
    draw.polygon([(0, 0), (560, 0), (400, H), (0, H)], fill=(202, 22, 22))

    # 2. Thin black horizontal rule dividing upper and lower cream zones
    draw.rectangle([(560, 210), (W, 218)], fill=(12, 10, 8))

    # 3. Bold black vertical pillar — right anchor, structural platform
    draw.rectangle([(720, 0), (778, H)], fill=(12, 10, 8))

    # 4. Red circle focal point — upper right (policy / governance node)
    cl = layer()
    cd = ImageDraw.Draw(cl)
    cd.ellipse([(860, 55), (1110, 305)], fill=(202, 22, 22, 230))
    cd.ellipse([(910, 105), (1060, 255)], fill=(243, 240, 228, 210))  # cream cutout
    base = comp(base, cl)

    # 5. Parallel thin red lines radiating from pillar rightward — scheduling grid
    ll = layer()
    ld = ImageDraw.Draw(ll)
    for i in range(6):
        y_pos = 260 + i * 48
        ld.line([(778, y_pos), (W - 20, y_pos + i * 10)],
                fill=(202, 22, 22, max(25, 110 - i * 16)), width=2)
    base = comp(base, ll)

    # 6. Black framed square — lower left Constructivist logo element
    sq = layer()
    sqd = ImageDraw.Draw(sq)
    sqd.rectangle([(48, 420), (230, 580)], fill=(12, 10, 8, 255))
    sqd.rectangle([(76, 448), (202, 552)], fill=(243, 240, 228, 255))
    base = comp(base, sq)

    # 7. Scattered small black marker bars — cron schedule ticks / data points
    tick_coords = [
        (620, 80, 48, 8), (640, 115, 38, 7), (598, 148, 52, 8),
        (625, 180, 42, 7), (610, 50, 36, 6),
        (820, 340, 44, 8), (860, 370, 30, 6), (835, 400, 50, 8),
        (870, 430, 34, 7), (815, 460, 46, 8),
    ]
    for tx, ty, tw, th in tick_coords:
        tl = layer()
        td = ImageDraw.Draw(tl)
        td.rectangle([(tx, ty), (tx + tw, ty + th)], fill=(12, 10, 8, 200))
        base = comp(base, tl)

    # 8. Thin coral accent line — brand energy across the composition
    al = layer()
    ad = ImageDraw.Draw(al)
    ad.rectangle([(560, 0), (565, 210)], fill=(232, 115, 74, 200))
    base = comp(base, al)

    return base


def img_calder_20260612():
    """Alexander Calder mobile — Claude Corps fellowship balance, community reach, safe-mode resilience."""
    # Warm off-white Calder canvas
    base = Image.new("RGB", (W, H), (248, 245, 238))

    # 1. Primary horizontal spine — the connective "wire" of the mobile
    wl = layer()
    wd = ImageDraw.Draw(wl)
    # Top anchor wire dropping from upper-centre
    wd.line([(600, 0), (600, 130)], fill=(14, 12, 10, 255), width=4)
    # Main horizontal spine
    wd.line([(120, 130), (1080, 130)], fill=(14, 12, 10, 255), width=4)
    # Left sub-arm cluster — representing community/nonprofit spread
    wd.line([(120, 130), (120, 270)], fill=(14, 12, 10, 255), width=3)
    wd.line([(50, 270), (280, 270)], fill=(14, 12, 10, 255), width=3)
    wd.line([(50, 270), (50, 430)], fill=(14, 12, 10, 255), width=2)
    wd.line([(280, 270), (280, 410)], fill=(14, 12, 10, 255), width=2)
    # Centre-left arm — balance point (safe mode / fallback symmetry)
    wd.line([(420, 130), (420, 320)], fill=(14, 12, 10, 255), width=3)
    wd.line([(320, 320), (520, 320)], fill=(14, 12, 10, 255), width=3)
    wd.line([(320, 320), (320, 490)], fill=(14, 12, 10, 255), width=2)
    wd.line([(520, 320), (520, 470)], fill=(14, 12, 10, 255), width=2)
    # Right arm — Tokyo / workshop repo branch
    wd.line([(850, 130), (850, 280)], fill=(14, 12, 10, 255), width=3)
    wd.line([(750, 280), (980, 280)], fill=(14, 12, 10, 255), width=3)
    wd.line([(750, 280), (750, 450)], fill=(14, 12, 10, 255), width=2)
    wd.line([(980, 280), (980, 420)], fill=(14, 12, 10, 255), width=2)
    # Far-right pendant
    wd.line([(1080, 130), (1080, 260)], fill=(14, 12, 10, 255), width=3)
    base = comp(base, wl)

    # 2. Bold Calder primary shapes — each node on the mobile
    shapes = [
        # Top-left large red disc — Claude Corps scale
        ("ellipse", [(10, 340), (130, 520)],  (218, 28, 28, 245)),
        # Top-left inner right yellow rect — CodePath/training
        ((200, 390), (360, 480),               (230, 188, 0, 245), "rect"),
        # Centre-left blue disc — safe mode / clean slate
        ("ellipse", [(260, 430), (410, 545)],  (24, 78, 210, 245)),
        # Centre-right red small disc
        ("ellipse", [(450, 400), (570, 500)],  (218, 28, 28, 235)),
        # Right yellow large disc — workshop repo / open source
        ("ellipse", [(665, 355), (870, 530)],  (230, 188, 0, 240)),
        # Far-right blue rect
        ("ellipse", [(910, 330), (1050, 490)], (24, 78, 210, 235)),
        # Far-right pendant green disc
        ("ellipse", [(1020, 170), (1140, 310)], (28, 148, 68, 235)),
        # Upper-left small pivot disc
        ("ellipse", [(560, 55), (660, 130)],   (218, 28, 28, 230)),
    ]
    for item in shapes:
        sl = layer()
        sd = ImageDraw.Draw(sl)
        if item[0] == "ellipse":
            _, bounds, col = item
            sd.ellipse(bounds, fill=col)
        else:
            # rect variant: (x1,y1),(x2,y2), col, "rect"
            (x1, y1), (x2, y2), col, _ = item
            sd.rectangle([(x1, y1), (x2, y2)], fill=col)
        base = comp(base, sl)

    # 3. Fine black outlines on each shape — Calder's characteristic heavy contour
    ol = layer()
    od = ImageDraw.Draw(ol)
    od.ellipse([(10, 340), (130, 520)],   outline=(14, 12, 10, 255), width=3)
    od.rectangle([(200, 390), (360, 480)], outline=(14, 12, 10, 255), width=3)
    od.ellipse([(260, 430), (410, 545)],  outline=(14, 12, 10, 255), width=3)
    od.ellipse([(450, 400), (570, 500)],  outline=(14, 12, 10, 255), width=3)
    od.ellipse([(665, 355), (870, 530)],  outline=(14, 12, 10, 255), width=3)
    od.ellipse([(910, 330), (1050, 490)], outline=(14, 12, 10, 255), width=3)
    od.ellipse([(1020, 170), (1140, 310)], outline=(14, 12, 10, 255), width=3)
    od.ellipse([(560, 55), (660, 130)],   outline=(14, 12, 10, 255), width=3)
    base = comp(base, ol)

    # 4. Small secondary shapes scattered across mid-field — the 1,000 fellows
    secondary = [
        (180,  80, 18, (218, 28,  28, 210)),
        (370,  60, 14, (24,  78, 210, 210)),
        (760,  50, 16, (230,188,   0, 210)),
        (940,  75, 12, (218, 28,  28, 200)),
        (160, 200, 14, (28, 148,  68, 200)),
        (490, 185, 16, (230,188,   0, 200)),
        (680, 190, 12, (24,  78, 210, 200)),
        (110, 590, 14, (230,188,   0, 200)),
        (420, 560, 16, (218, 28,  28, 200)),
        (590, 540, 12, (28, 148,  68, 200)),
    ]
    for sx, sy, sr, sc in secondary:
        el = layer()
        ed = ImageDraw.Draw(el)
        ed.ellipse([(sx - sr, sy - sr), (sx + sr, sy + sr)], fill=sc,
                   outline=(14, 12, 10, 200), width=2)
        base = comp(base, el)

    # 5. Fine dot scatter — Calder's airy sense of suspended motion
    dl = layer()
    dd = ImageDraw.Draw(dl)
    dot_colours = [
        (218, 28, 28, 100), (24, 78, 210, 100),
        (230, 188, 0, 100), (28, 148, 68, 90),
    ]
    for _ in range(60):
        dx = rng.randint(0, W)
        dy = rng.randint(0, H)
        dr = rng.randint(2, 5)
        dc = dot_colours[rng.randint(0, len(dot_colours) - 1)]
        dd.ellipse([(dx - dr, dy - dr), (dx + dr, dy + dr)], fill=dc)
    base = comp(base, dl)

    return base


def img_leger_20260614():
    """Fernand Léger mechanical industrial — enterprise IT deployment, DXC/TCS partnerships, model control."""
    base = Image.new("RGB", (W, H), (16, 16, 24))   # near-black bg

    # 1. Structural background: subtle horizontal register bands (industrial blueprint feel)
    bl = layer()
    bd = ImageDraw.Draw(bl)
    for by in [120, 240, 380, 510]:
        bd.rectangle([(0, by - 3), (W, by + 3)], fill=(200, 200, 200, 30))
    base = comp(base, bl)

    # 2. Large primary rectangular panels — enterprise data-centre blocks / server modules
    panels = [
        # (x0, y0, x1, y1, fill_rgba)
        (40,   50,  340, 320, (195, 30,  30,  210)),   # crimson left
        (180,  180, 520, 480, (24,  80,  195, 200)),   # cobalt blue centre-left
        (480,  40,  820, 310, (210, 175, 20,  200)),   # golden yellow centre
        (700,  250, 1050, 570, (195, 30, 30,  185)),   # crimson right-centre
        (940,  60,  1170, 370, (50, 50, 60,   220)),   # dark slate right
    ]
    for x0, y0, x1, y1, col in panels:
        pl = layer()
        pd = ImageDraw.Draw(pl)
        pd.rectangle([(x0, y0), (x1, y1)], fill=col)
        pd.rectangle([(x0, y0), (x1, y1)], outline=(240, 240, 240, 175), width=8)
        pd.rectangle([(x0, y0), (x1, y0 + 10)], fill=(255, 255, 255, 55))
        base = comp(base, pl)

    # 3. Bold industrial circles — three "hubs" (DXC, TCS, Anthropic)
    hubs = [
        (200, 530, 95,  (70, 80, 100, 220)),   # DXC — bottom left
        (600, 420, 110, (210, 175, 20, 210)),   # TCS — centre
        (1000, 180, 90, (195, 30, 30, 210)),    # Anthropic — upper right
    ]
    gl = layer()
    gd = ImageDraw.Draw(gl)
    for gcx, gcy, gr, gcol in hubs:
        gd.ellipse([(gcx - gr, gcy - gr), (gcx + gr, gcy + gr)],
                   fill=gcol, outline=(240, 240, 240, 200), width=9)
        ir = gr // 2
        gd.ellipse([(gcx - ir, gcy - ir), (gcx + ir, gcy + ir)],
                   fill=(16, 16, 24, 255), outline=(240, 240, 240, 140), width=5)
        cr = gr // 6
        gd.ellipse([(gcx - cr, gcy - cr), (gcx + cr, gcy + cr)],
                   fill=(240, 240, 240, 230))
    base = comp(base, gl)

    # 4. Bold diagonal pipelines connecting the three hubs
    dl = layer()
    dd = ImageDraw.Draw(dl)
    # DXC → TCS
    dd.line([(200, 530), (600, 420)], fill=(200, 200, 200, 140), width=18)
    dd.line([(200, 530), (600, 420)], fill=(240, 240, 240, 70), width=6)
    # TCS → Anthropic
    dd.line([(600, 420), (1000, 180)], fill=(200, 200, 200, 140), width=18)
    dd.line([(600, 420), (1000, 180)], fill=(240, 240, 240, 70), width=6)
    # Long accent diagonal (full canvas)
    dd.line([(40, 80), (1170, 550)], fill=(200, 175, 20, 70), width=12)
    base = comp(base, dl)

    # 5. Fine white accent stripes — Léger's compositional rhythm
    sl = layer()
    sd = ImageDraw.Draw(sl)
    for ax in [340, 520, 820, 1050]:
        sd.rectangle([(ax, 0), (ax + 6, H)], fill=(255, 255, 255, 45))
    for ay in [180, 310, 480]:
        sd.rectangle([(0, ay), (W, ay + 4)], fill=(255, 255, 255, 35))
    base = comp(base, sl)

    return base


def img_moholy_20260615():
    """László Moholy-Nagy Bauhaus — billing credit pools, policy transparency, governance frameworks."""
    base = Image.new("RGB", (W, H), (248, 246, 240))   # warm cream bg

    # 1. Three large overlapping transparent circles — the three credit pool tiers (Pro / Max 5× / Max 20×)
    tiers = [
        (280,  270, 230, (220, 60,  30)),    # Pro — coral-red, left
        (640,  220, 260, (30,  80, 200)),    # Max 5× — blue, centre
        (1000, 300, 210, (220, 170, 20)),    # Max 20× — amber, right
    ]
    for cx, cy, r, col in tiers:
        for opacity in [35, 80, 165]:
            cl = layer()
            ImageDraw.Draw(cl).ellipse([(cx - r, cy - r), (cx + r, cy + r)],
                                       fill=(*col, opacity),
                                       outline=(*col, 220), width=5)
            base = comp(base, cl)

    # 2. Three policy-tier rectangles stacked — Tiers 1 / 2 / 3 of the EPF
    policy_bands = [
        (60, 380, 420, 480, (220, 60, 30)),    # Tier 1 coral
        (60, 490, 420, 550, (30, 80, 200)),    # Tier 2 blue
        (60, 560, 420, 610, (20, 20, 20)),     # Tier 3 near-black
    ]
    for x0, y0, x1, y1, col in policy_bands:
        rl = layer()
        rd = ImageDraw.Draw(rl)
        rd.rectangle([(x0, y0), (x1, y1)], fill=(*col, 80), outline=(*col, 200), width=4)
        base = comp(base, rl)

    # 3. Bauhaus structural cross-lines — transparency grid
    ll = layer()
    ld = ImageDraw.Draw(ll)
    # Horizontal axis
    ld.line([(0, 320), (W, 320)], fill=(0, 0, 0, 90), width=3)
    # Vertical axis
    ld.line([(600, 0), (600, H)], fill=(0, 0, 0, 90), width=3)
    # Secondary horizontal
    ld.line([(0, 480), (W, 480)], fill=(0, 0, 0, 50), width=2)
    base = comp(base, ll)

    # 4. Fine diagonal accent — governance oversight arrow (bottom-left to upper-right)
    al = layer()
    ad = ImageDraw.Draw(al)
    ad.line([(50, 600), (1150, 80)], fill=(20, 20, 20, 55), width=8)
    ad.line([(50, 570), (1150, 50)], fill=(20, 20, 20, 30), width=4)
    base = comp(base, al)

    # 5. Small Bauhaus squares — four corner anchors (FAA framework pillars)
    pillars = [(80, 60, 160, 140), (1040, 60, 1120, 140), (80, 500, 160, 580), (1040, 500, 1120, 580)]
    pil_cols = [(220, 60, 30), (30, 80, 200), (220, 170, 20), (20, 20, 20)]
    for (x0, y0, x1, y1), col in zip(pillars, pil_cols):
        ql = layer()
        ImageDraw.Draw(ql).rectangle([(x0, y0), (x1, y1)], fill=(*col, 200), outline=(0, 0, 0, 180), width=4)
        base = comp(base, ql)

    return base


def img_miro_20260616():
    """Joan Miró — deep indigo bg, bold biomorphic blobs, playful stars — small business tools, design, finance theme."""
    base = Image.new("RGB", (W, H), (18, 12, 58))   # deep indigo bg

    # 1. Background texture — grid of tiny dots suggesting a network of connected tools
    tl = layer()
    td = ImageDraw.Draw(tl)
    for gx in range(0, W, 70):
        for gy in range(0, H, 70):
            td.ellipse([(gx - 2, gy - 2), (gx + 2, gy + 2)], fill=(90, 60, 180, 55))
    base = comp(base, tl)

    # 2. Bold black connector lines — the "toggle install" between tools
    ll = layer()
    ld = ImageDraw.Draw(ll)
    connections = [
        (170, 310, 440, 200),   # left blob → centre-top blob
        (440, 200, 720, 380),   # centre-top → centre blob
        (720, 380, 980, 180),   # centre → right-top blob
        (980, 180, 1090, 460),  # right-top → right-bottom blob
        (440, 200, 680, 490),   # centre-top → lower blob
        (680, 490, 980, 180),   # lower → right-top (cross-connection)
    ]
    for x0, y0, x1, y1 in connections:
        ld.line([(x0, y0), (x1, y1)], fill=(0, 0, 0, 200), width=7)
    base = comp(base, ll)

    # 3. Large biomorphic blobs — each represents an integrated tool / product
    blobs = [
        (170, 310, 115, 85,  (220, 45,  45,  220)),    # red — QuickBooks / finance
        (440, 200, 100, 72,  (255, 210,  0,  210)),    # yellow — Canva / design
        (720, 380, 130, 95,  (30,  90,  230, 215)),    # blue — HubSpot / CRM
        (980, 180, 110, 78,  (45,  195,  80, 210)),    # green — Claude Design
        (680, 490, 105, 72,  (230,  90, 200, 200)),    # magenta — finance agents
        (1090, 460, 90, 65,  (255, 255, 255, 185)),    # white — approval model node
    ]
    for cx, cy, rw, rh, col in blobs:
        bl = layer()
        bd = ImageDraw.Draw(bl)
        bd.ellipse([(cx - rw, cy - rh), (cx + rw, cy + rh)], fill=col, outline=(0, 0, 0, 240), width=5)
        base = comp(base, bl)

    # 4. Star scatter — the 15 agentic skills / workflows
    sl = layer()
    sd = ImageDraw.Draw(sl)
    star_cols = [(255, 215, 0, 215), (255, 80, 80, 195), (255, 255, 255, 195), (60, 210, 255, 195)]
    for _ in range(32):
        sx = rng.randint(25, W - 25)
        sy = rng.randint(25, H - 25)
        r = rng.randint(5, 14)
        col = star_cols[rng.randint(0, 3)]
        pts = []
        for i in range(10):
            angle = math.pi / 5 * i - math.pi / 2
            rr = r if i % 2 == 0 else r // 2
            pts.append((int(sx + rr * math.cos(angle)), int(sy + rr * math.sin(angle))))
        sd.polygon(pts, fill=col)
    base = comp(base, sl)

    # 5. Miró dot accents — small coloured circles echoing the blob palette
    dot_l = layer()
    dot_d = ImageDraw.Draw(dot_l)
    accents = [(310, 420), (550, 280), (840, 250), (1030, 330), (760, 130), (200, 160), (1110, 240), (490, 540)]
    for ax, ay in accents:
        r = rng.randint(12, 26)
        col = [(255, 210, 0, 235), (255, 80, 80, 225), (255, 255, 255, 205), (60, 210, 255, 225)][rng.randint(0, 3)]
        dot_d.ellipse([(ax - r, ay - r), (ax + r, ay + r)], fill=col, outline=(0, 0, 0, 200), width=3)
    base = comp(base, dot_l)

    return base


def img_seurat_20260613():
    """Georges Seurat pointillist — public opinion survey, 52,000 data points, trust landscape."""
    base = Image.new("RGB", (W, H), (10, 16, 42))   # deep midnight-indigo bg

    # 1. Full-canvas ambient dot field — 52,000 respondents rendered as spectral pixels
    al = layer()
    ad = ImageDraw.Draw(al)
    spectral = [
        (215, 55,  55),   # red — fear / concern
        (215, 135, 30),   # amber — uncertainty
        (200, 205, 40),   # yellow-green — neutral
        (50,  200, 110),  # green — hope
        (40,  145, 235),  # blue — trust
        (130, 55,  218),  # violet — regulation support
        (235, 80,  160),  # magenta — daily users
        (255, 248, 205),  # cream — optimism
    ]
    for _ in range(7500):
        sx = rng.randint(0, W)
        sy = rng.randint(0, H)
        r = rng.randint(1, 4)
        col = spectral[rng.randint(0, len(spectral) - 1)]
        alpha = rng.randint(15, 80)
        ad.ellipse([(sx - r, sy - r), (sx + r, sy + r)], fill=(col[0], col[1], col[2], alpha))
    base = comp(base, al)

    # 2. Large hemisphere of opinion — upper-right, built from dense pointillist dots
    #    Fear (red-amber) at left edge, Hope (green-blue) at right, Trust (violet) at apex
    hl = layer()
    hd = ImageDraw.Draw(hl)
    hcx, hcy, hr = 870, 180, 220
    opinion_zones = [
        # (angle_start, angle_end, colour, n_dots)
        (180, 270, (215, 55, 55, 190), 1400),    # left half — fear / concern (red)
        (270, 360, (40, 145, 235, 200), 1400),   # right half — hope / optimism (blue)
        (240, 300, (200, 205, 40, 180), 800),    # centre band — neutral / mixed (yellow)
    ]
    for ang_s, ang_e, col, n in opinion_zones:
        for _ in range(n):
            angle = rng.uniform(math.radians(ang_s), math.radians(ang_e))
            dist = rng.uniform(0, hr)
            px = int(hcx + math.cos(angle) * dist)
            py = int(hcy + math.sin(angle) * dist)
            r2 = rng.randint(2, 7)
            hd.ellipse([(px - r2, py - r2), (px + r2, py + r2)], fill=(col[0], col[1], col[2], col[3]))
    # Bright halo around hemisphere
    for _ in range(900):
        angle = rng.uniform(math.pi, 2 * math.pi)
        dist = rng.uniform(hr + 2, hr + 60)
        px = int(hcx + math.cos(angle) * dist)
        py = int(hcy + math.sin(angle) * dist)
        r3 = rng.randint(1, 3)
        col = spectral[rng.randint(0, len(spectral) - 1)]
        hd.ellipse([(px - r3, py - r3), (px + r3, py + r3)], fill=(col[0], col[1], col[2], 90))
    base = comp(base, hl)

    # 3. Trust bar — a horizontal pointillist band showing institutional trust gradient
    #    Left: AI companies (low, 15%) — dim red; Right: Academia (higher) — bright green
    tl = layer()
    td = ImageDraw.Draw(tl)
    bar_y, bar_h = 420, 80
    for bx in range(0, W, 1):
        t = bx / W
        # gradient: red → amber → yellow → green → blue
        if t < 0.15:
            col = (215, 55, 55, 200)     # AI companies — lowest trust
        elif t < 0.35:
            col = (215, 135, 30, 200)    # tech sector generally
        elif t < 0.55:
            col = (200, 205, 40, 200)    # neutral mid institutions
        elif t < 0.75:
            col = (50, 200, 110, 200)    # academia / science
        else:
            col = (40, 145, 235, 200)    # government / civil society
        for _ in range(6):
            dy = rng.randint(bar_y, bar_y + bar_h)
            r4 = rng.randint(1, 5)
            td.ellipse([(bx - r4, dy - r4), (bx + r4, dy + r4)], fill=col)
    base = comp(base, tl)

    # 4. Three dense vertical columns — left 48% cancer hope, centre 64% job-loss fear, right 70% daily-user shift
    cols_data = [
        (160, 255, (50, 200, 110, 210),  0.48, 2200),   # green — cancer/Alzheimer hope
        (510, 255, (215, 55,  55, 210),  0.64, 2800),   # red — job displacement fear
        (860, 255, (40, 145, 235, 210),  0.70, 3000),   # blue — regulation support
    ]
    cl = layer()
    cd = ImageDraw.Draw(cl)
    for col_x, col_base_y, col, frac, n_pts in cols_data:
        col_height = int(frac * 340)
        for _ in range(n_pts):
            px = col_x + rng.randint(-55, 55)
            py = col_base_y + rng.randint(-col_height // 2, col_height // 2)
            r5 = rng.randint(2, 6)
            cd.ellipse([(px - r5, py - r5), (px + r5, py + r5)], fill=col)
    base = comp(base, cl)

    # 5. Fine dot scatter overlay — depth and texture
    fl = layer()
    fd = ImageDraw.Draw(fl)
    for _ in range(1800):
        fx = rng.randint(0, W)
        fy = rng.randint(0, H)
        fr = rng.randint(1, 3)
        fc = spectral[rng.randint(0, len(spectral) - 1)]
        fd.ellipse([(fx - fr, fy - fr), (fx + fr, fy + fr)], fill=(fc[0], fc[1], fc[2], 45))
    base = comp(base, fl)

    return base


def img_mondrian_20260617():
    """Piet Mondrian neo-plasticism — G7 governance grid, global policy structure, recursive growth."""
    base = Image.new("RGB", (W, H), (248, 244, 236))   # off-white/cream bg

    # 1. Primary Mondrian grid: thick black horizontal and vertical lines
    ll = layer()
    ld = ImageDraw.Draw(ll)
    # Vertical lines
    for vx, w in [(200, 8), (560, 12), (820, 8), (1050, 10)]:
        ld.rectangle([(vx, 0), (vx + w, H)], fill=(10, 10, 10, 255))
    # Horizontal lines
    for hy, h in [(140, 10), (320, 8), (490, 10), (580, 8)]:
        ld.rectangle([(0, hy), (W, hy + h)], fill=(10, 10, 10, 255))
    base = comp(base, ll)

    # 2. Primary colour rectangles — seven G7 nations / three policy domains
    rects = [
        # (x0, y0, x1, y1, colour, alpha) — primary Mondrian palette
        (0,    0,   200, 140,  (220,  45,  30), 210),   # top-left: red — biosecurity
        (568,  0,   820, 140,  (30,   80, 200), 200),   # top-centre: blue — cyber governance
        (1058, 330, W,   490,  (220, 170,  20), 205),   # right-mid: yellow — compute thresholds
        (0,    330, 200, 490,  (220,  45,  30), 160),   # left-mid: red (lighter)
        (568,  330, 820, 490,  (30,   80, 200), 155),   # centre-mid: blue (lighter)
        (0,    588, 200, H,    (220, 170,  20), 190),   # bottom-left: yellow
        (828,  148, 1050, 320, (220,  45,  30), 175),   # right-upper: red band
    ]
    for x0, y0, x1, y1, col, alpha in rects:
        rl = layer()
        ImageDraw.Draw(rl).rectangle([(x0, y0), (x1, y1)], fill=(*col, alpha))
        base = comp(base, rl)

    # 3. Thin secondary lines — G7 coordination grid overlay
    sl = layer()
    sd = ImageDraw.Draw(sl)
    for vx in [380, 700, 940]:
        sd.rectangle([(vx, 0), (vx + 3, H)], fill=(10, 10, 10, 60))
    for hy in [220, 410, 540]:
        sd.rectangle([(0, hy), (W, hy + 3)], fill=(10, 10, 10, 50))
    base = comp(base, sl)

    # 4. Small accent squares — policy pillars / capability threshold markers
    pillars = [
        (828, 498, 1050, 580, (30,   80, 200), 180),   # blue square
        (208, 148, 552,  320, (220, 170,  20), 170),   # yellow wide band
        (208, 498, 552,  580, (10,   10,  10), 140),   # black accent bar
        (1058, 148, W,   320, (248, 244, 236), 0),     # off-white (no-fill, keep bg)
    ]
    for x0, y0, x1, y1, col, alpha in pillars:
        if alpha > 0:
            pl = layer()
            ImageDraw.Draw(pl).rectangle([(x0, y0), (x1, y1)], fill=(*col, alpha))
            base = comp(base, pl)

    # 5. Fine dot scatter — minimal pointillist texture in white cells
    dl = layer()
    dd = ImageDraw.Draw(dl)
    for _ in range(600):
        dx = rng.randint(210, 550)
        dy = rng.randint(150, 310)
        r = rng.randint(1, 3)
        dd.ellipse([(dx - r, dy - r), (dx + r, dy + r)], fill=(10, 10, 10, 25))
    for _ in range(400):
        dx = rng.randint(830, 1040)
        dy = rng.randint(150, 310)
        r = rng.randint(1, 3)
        dd.ellipse([(dx - r, dy - r), (dx + r, dy + r)], fill=(10, 10, 10, 20))
    base = comp(base, dl)

    return base


def img_kandinsky_20260618():
    """Wassily Kandinsky — prussian-blue bg, radiating composition nodes — European founder community theme."""
    base = Image.new("RGB", (W, H), (14, 26, 62))  # deep prussian blue

    # 1. Diagonal grid — background lattice
    grid_l = layer()
    gd = ImageDraw.Draw(grid_l)
    step = 80
    for offset in range(-H, W + H, step):
        gd.line([(offset, 0), (offset + H, H)], fill=(255, 255, 255, 14), width=1)
    for offset in range(0, W + H + step, step):
        gd.line([(offset, 0), (offset - H, H)], fill=(255, 255, 255, 14), width=1)
    base = comp(base, grid_l)

    # 2. Large yellow semicircle — the "gathering" hemisphere (left side)
    semi_l = layer()
    semi_d = ImageDraw.Draw(semi_l)
    semi_d.pieslice([(60, 80), (500, 520)], start=270, end=90,
                    fill=(245, 198, 28, 210), outline=(0, 0, 0, 200), width=5)
    base = comp(base, semi_l)

    # 3. Red trapezoid — structural stage / podium shape (centre)
    trap_l = layer()
    trap_d = ImageDraw.Draw(trap_l)
    trap_d.polygon([(480, 200), (750, 200), (820, 440), (410, 440)],
                   fill=(215, 35, 50, 205), outline=(0, 0, 0, 240), width=5)
    base = comp(base, trap_l)

    # 4. Blue circle cluster — attendee nodes (right side)
    blue_l = layer()
    blue_d = ImageDraw.Draw(blue_l)
    cluster_centers = [(900, 150), (1020, 240), (1130, 160), (980, 350), (1100, 400)]
    cluster_radii   = [70, 55, 45, 80, 60]
    for (cx, cy), r in zip(cluster_centers, cluster_radii):
        blue_d.ellipse([(cx - r, cy - r), (cx + r, cy + r)],
                       fill=(30, 100, 210, 190), outline=(0, 0, 0, 200), width=3)
    base = comp(base, blue_l)

    # 5. Teal arc — connecting thread sweeping across the composition
    arc_l = layer()
    arc_d = ImageDraw.Draw(arc_l)
    arc_d.arc([(550, 50), (1180, 580)], start=215, end=350, fill=(20, 200, 180, 220), width=10)
    base = comp(base, arc_l)

    # 6. Orange accent circles — energy nodes scattered across the canvas
    oc_l = layer()
    oc_d = ImageDraw.Draw(oc_l)
    oc_positions = [(130, 480), (350, 555), (680, 500), (820, 80)]
    oc_radii     = [45, 35, 25, 40]
    for (px, py), r in zip(oc_positions, oc_radii):
        oc_d.ellipse([(px - r, py - r), (px + r, py + r)],
                     fill=(255, 125, 25, 215), outline=(0, 0, 0, 200), width=3)
    base = comp(base, oc_l)

    # 7. White and gold diagonal composition lines
    lines_l = layer()
    ld = ImageDraw.Draw(lines_l)
    ld.line([(0, 430), (600, 50)],    fill=(255, 255, 255, 200), width=4)
    ld.line([(430, 630), (1200, 220)], fill=(255, 255, 255, 160), width=3)
    ld.line([(0, 310), (350, 580)],   fill=(245, 198, 28, 180),  width=3)
    base = comp(base, lines_l)

    # 8. Green diamond — European hub symbol
    gem_l = layer()
    gem_d = ImageDraw.Draw(gem_l)
    gem_d.polygon([(580, 515), (660, 440), (740, 515), (660, 590)],
                  fill=(38, 185, 85, 215), outline=(0, 0, 0, 230), width=4)
    base = comp(base, gem_l)

    # 9. Scatter of small Kandinsky dots — spectral variety
    scatter = layer()
    sd = ImageDraw.Draw(scatter)
    dot_positions = [
        (80, 200),  (180, 350), (290, 120), (420, 290), (550, 380),
        (700, 270), (770, 160), (870, 490), (960, 90),  (1050, 530),
        (1140, 300),(200, 570), (360, 460), (640, 600), (850, 580),
        (500, 100), (1000, 430),(760, 590), (95, 560),  (1185, 450),
    ]
    dot_colors = [
        (245, 198, 28,  200),  # gold
        (20,  200, 180, 200),  # teal
        (215,  35,  50, 200),  # red
        (255, 255, 255, 180),  # white
        (255, 125,  25, 200),  # orange
        (38,  185,  85, 190),  # green
        (140,  42, 205, 190),  # purple
        (30,  100, 210, 200),  # blue
        (245, 198,  28, 210),  # gold
        (20,  200, 180, 190),  # teal
        (215,  35,  50, 195),  # red
        (255, 255, 255, 170),  # white
        (140,  42, 205, 180),  # purple
        (38,  185,  85, 200),  # green
        (255, 125,  25, 200),  # orange
        (30,  100, 210, 185),  # blue
        (245, 198,  28, 195),  # gold
        (20,  200, 180, 185),  # teal
        (215,  35,  50, 190),  # red
        (255, 255, 255, 165),  # white
    ]
    dot_radii = [12, 9, 15, 11, 8, 13, 10, 14, 7, 11, 16, 8, 12, 9, 13, 10, 14, 8, 11, 7]
    for (px, py), col, r in zip(dot_positions, dot_colors, dot_radii):
        sd.ellipse([(px - r, py - r), (px + r, py + r)], fill=col, outline=(0, 0, 0, 160), width=2)
    base = comp(base, scatter)

    return base


def img_delaunay_20260619():
    """Robert Delaunay spectral rings — Seoul global hub, identity federation, live artifact signals."""
    base = Image.new("RGB", (W, H), (5, 4, 22))   # deep indigo bg

    spectral_rings = [
        (210, 30, 30), (210, 110, 0), (210, 190, 0),
        (0, 180, 70), (0, 120, 210), (90, 0, 210),
        (180, 0, 160), (230, 230, 230),
    ]

    # 1. Large central disc — Seoul hub: main broadcast node
    cx, cy, max_r = 560, 300, 270
    for i, col in enumerate(spectral_rings):
        r = max_r - i * 28
        if r < 8:
            break
        rl = layer()
        rd = ImageDraw.Draw(rl)
        alpha = 180 if i < 3 else 140
        rd.ellipse([(cx - r, cy - r), (cx + r, cy + r)], fill=(col[0], col[1], col[2], alpha))
        base = comp(base, rl)

    # 2. Smaller disc upper-left — Workload Identity keyless auth node
    for i, col in enumerate(spectral_rings):
        r = 150 - i * 17
        if r < 6:
            break
        rl = layer()
        rd = ImageDraw.Draw(rl)
        rd.ellipse([(170 - r, 145 - r), (170 + r, 145 + r)], fill=(col[0], col[1], col[2], 155))
        base = comp(base, rl)

    # 3. Smaller disc lower-right — Artifacts live page signal
    for i, col in enumerate(spectral_rings):
        r = 125 - i * 14
        if r < 6:
            break
        rl = layer()
        rd = ImageDraw.Draw(rl)
        rd.ellipse([(1030 - r, 490 - r), (1030 + r, 490 + r)], fill=(col[0], col[1], col[2], 140))
        base = comp(base, rl)

    # 4. Medium disc upper-right — Korea enterprise partner cluster
    for i, col in enumerate(spectral_rings):
        r = 100 - i * 11
        if r < 5:
            break
        rl = layer()
        rd = ImageDraw.Draw(rl)
        rd.ellipse([(980 - r, 130 - r), (980 + r, 130 + r)], fill=(col[0], col[1], col[2], 130))
        base = comp(base, rl)

    # 5. Arc broadcast rings radiating from central Seoul disc
    al = layer()
    ad = ImageDraw.Draw(al)
    for i in range(8):
        r_arc = 295 + i * 52
        ad.arc([(cx - r_arc, cy - r_arc), (cx + r_arc, cy + r_arc)],
               start=0, end=360, fill=(220, 220, 220, max(8, 65 - i * 8)), width=2)
    base = comp(base, al)

    # 6. Coral identity link lines — connecting Seoul hub to satellite nodes
    ll = layer()
    ld = ImageDraw.Draw(ll)
    nodes = [(170, 145), (1030, 490), (980, 130)]
    for nx, ny in nodes:
        ld.line([(cx, cy), (nx, ny)], fill=(232, 115, 74, 70), width=2)
    base = comp(base, ll)

    # 7. Star scatter — global developer nodes
    stl = layer()
    std = ImageDraw.Draw(stl)
    for _ in range(120):
        sx = rng.randint(0, W)
        sy = rng.randint(0, H)
        sr = rng.randint(1, 3)
        std.ellipse([(sx - sr, sy - sr), (sx + sr, sy + sr)],
                    fill=(255, 255, 255, rng.randint(50, 180)))
    base = comp(base, stl)

    return base


def img_klee_20260620():
    """Paul Klee — warm-to-cool grid cells, node circles — background subagents / stream hints theme."""
    base = Image.new("RGB", (W, H), (28, 24, 40))

    grid_l = layer()
    gd = ImageDraw.Draw(grid_l)
    cols, rows = 12, 7
    cw, ch = W / cols, H / rows
    palette = [(214, 168, 90), (120, 150, 120), (90, 120, 160), (200, 110, 90), (170, 190, 150)]
    for r in range(rows):
        for c in range(cols):
            if rng.random() < 0.55:
                col = rng.choice(palette)
                a = rng.randint(60, 150)
                gd.rectangle([(c*cw, r*ch), ((c+1)*cw, (r+1)*ch)], fill=(col[0], col[1], col[2], a))
    base = comp(base, grid_l)

    line_l = layer()
    ld = ImageDraw.Draw(line_l)
    for r in range(rows + 1):
        ld.line([(0, r*ch), (W, r*ch)], fill=(20, 16, 30, 200), width=2)
    for c in range(cols + 1):
        ld.line([(c*cw, 0), (c*cw, H)], fill=(20, 16, 30, 200), width=2)
    base = comp(base, line_l)

    node_l = layer()
    nd = ImageDraw.Draw(node_l)
    nodes = [(200, 180), (420, 340), (650, 200), (860, 420), (980, 160), (330, 480)]
    for (nx, ny) in nodes:
        nd.ellipse([(nx-22, ny-22), (nx+22, ny+22)], fill=(250, 245, 235, 230), outline=(20, 16, 30, 255), width=3)
    for i in range(len(nodes) - 1):
        nd.line([nodes[i], nodes[i+1]], fill=(250, 245, 235, 140), width=2)
    base = comp(base, node_l)

    return base


def img_malevich_20260621():
    """Kazimir Malevich — cream bg, tilted geometric shapes — git safety / config guardrails theme."""
    base = Image.new("RGB", (W, H), (238, 231, 214))

    shapes_l = layer()
    sd = ImageDraw.Draw(shapes_l)
    sd.polygon([(150, 460), (700, 380), (760, 470), (200, 560)], fill=(20, 20, 20, 255))
    sd.rectangle([(520, 90), (760, 420)], fill=(200, 30, 40, 235))
    sd.polygon([(780, 460), (1080, 340), (1140, 420), (860, 540)], fill=(30, 60, 150, 230))
    sd.polygon([(880, 60), (1000, 60), (960, 260), (860, 250)], fill=(230, 190, 20, 230))
    base = comp(base, shapes_l)

    line_l = layer()
    ld = ImageDraw.Draw(line_l)
    ld.line([(60, 560), (1140, 90)], fill=(20, 20, 20, 160), width=3)
    base = comp(base, line_l)
    return base


def img_klimt_20260622():
    """Gustav Klimt — dark bg, gold mosaic — Micron partnership / infrastructure theme."""
    base = Image.new("RGB", (W, H), (18, 14, 10))

    gold_l = layer()
    gd = ImageDraw.Draw(gold_l)
    gd.ellipse([(360, 60), (900, 570)], fill=(160, 120, 30, 60))
    for _ in range(220):
        x = rng.randint(300, 950)
        y = rng.randint(40, 590)
        s = rng.randint(6, 18)
        shade = rng.choice([(212, 175, 55), (180, 140, 40), (230, 200, 100), (140, 100, 30)])
        gd.rectangle([(x, y), (x+s, y+s)], fill=(shade[0], shade[1], shade[2], rng.randint(120, 220)))
    base = comp(base, gold_l)

    teal_l = layer()
    td = ImageDraw.Draw(teal_l)
    td.ellipse([(560, 250), (700, 390)], fill=(30, 120, 120, 220), outline=(10, 60, 60, 255), width=4)
    base = comp(base, teal_l)
    return base


def img_balla_20260623():
    """Giacomo Balla / Futurism — near-black bg, radiating planes — governed-AI / data residency theme."""
    base = Image.new("RGB", (W, H), (10, 10, 12))

    rays_l = layer()
    rd = ImageDraw.Draw(rays_l)
    vp = (600, 300)
    cols = [(60, 140, 210), (210, 90, 40), (230, 200, 40), (90, 200, 140)]
    for i in range(28):
        ang = i * (360/28) * math.pi / 180
        length = rng.randint(300, 560)
        x2 = vp[0] + length * math.cos(ang)
        y2 = vp[1] + length * math.sin(ang) * 0.6
        col = rng.choice(cols)
        rd.line([vp, (x2, y2)], fill=(col[0], col[1], col[2], 130), width=rng.randint(3, 9))
    base = comp(base, rays_l)

    core_l = layer()
    cd = ImageDraw.Draw(core_l)
    cd.ellipse([(vp[0]-70, vp[1]-70), (vp[0]+70, vp[1]+70)], fill=(240, 235, 220, 235))
    base = comp(base, core_l)
    return base


def img_moholy_20260624():
    """László Moholy-Nagy — transparent overlapping circles on white — account security / transparency theme."""
    base = Image.new("RGB", (W, H), (245, 245, 240))

    shapes_l = layer()
    sd = ImageDraw.Draw(shapes_l)
    circles = [
        (280, 280, 190, (210, 40, 60, 140)),
        (520, 220, 160, (40, 90, 200, 140)),
        (700, 380, 210, (230, 190, 30, 140)),
        (420, 420, 140, (30, 160, 120, 140)),
    ]
    for (cx, cy, r, col) in circles:
        sd.ellipse([(cx-r, cy-r), (cx+r, cy+r)], fill=col, outline=(20, 20, 20, 220), width=3)
    base = comp(base, shapes_l)

    rect_l = layer()
    rd = ImageDraw.Draw(rect_l)
    rd.rectangle([(760, 80), (1120, 260)], outline=(20, 20, 20, 220), width=4)
    rd.rectangle([(820, 340), (1080, 540)], outline=(20, 20, 20, 220), width=4)
    base = comp(base, rect_l)
    return base


def img_rothko_20260625():
    """Mark Rothko — hazy colour bands — auto-mode depth / long-running sessions theme."""
    base = Image.new("RGB", (W, H), (25, 18, 20))

    band_l = layer()
    bd = ImageDraw.Draw(band_l)
    bd.rectangle([(80, 60), (1120, 280)], fill=(180, 70, 40, 210))
    for _ in range(4000):
        x = rng.randint(80, 1120); y = rng.randint(60, 280)
        bd.point((x, y), fill=(200, 90, 50, rng.randint(20, 60)))
    base = comp(base, band_l)

    band2_l = layer()
    b2d = ImageDraw.Draw(band2_l)
    b2d.rectangle([(80, 320), (1120, 560)], fill=(40, 60, 110, 210))
    for _ in range(4000):
        x = rng.randint(80, 1120); y = rng.randint(320, 560)
        b2d.point((x, y), fill=(60, 80, 140, rng.randint(20, 60)))
    base = comp(base, band2_l)
    return base


def img_lissitzky_20260626():
    """El Lissitzky — white/cream bg, red+black bars — CLAUDE.md / tooling / structure theme."""
    base = Image.new("RGB", (W, H), (240, 236, 226))

    bars_l = layer()
    bd = ImageDraw.Draw(bars_l)
    bd.rectangle([(120, 460), (1080, 500)], fill=(20, 20, 20, 255))
    bd.polygon([(200, 460), (900, 200), (940, 240), (240, 500)], fill=(200, 30, 40, 235))
    bd.rectangle([(700, 100), (740, 460)], fill=(20, 20, 20, 255))
    bd.ellipse([(660, 260), (760, 360)], fill=(200, 30, 40, 235), outline=(20,20,20,255), width=3)
    base = comp(base, bars_l)
    return base


def img_calder_20260627():
    """Alexander Calder — white bg, flat primary shapes on thin lines — balance / self-verification theme."""
    base = Image.new("RGB", (W, H), (250, 248, 244))

    line_l = layer()
    ld = ImageDraw.Draw(line_l)
    ld.line([(600, 40), (600, 560)], fill=(20, 20, 20, 255), width=5)
    ld.line([(300, 200), (900, 260)], fill=(20, 20, 20, 255), width=4)
    ld.line([(150, 380), (500, 340)], fill=(20, 20, 20, 255), width=4)
    ld.line([(700, 400), (1050, 440)], fill=(20, 20, 20, 255), width=4)
    base = comp(base, line_l)

    shapes_l = layer()
    sd = ImageDraw.Draw(shapes_l)
    sd.ellipse([(560, 20), (640, 100)], fill=(220, 40, 40, 255))
    sd.ellipse([(280, 175), (330, 225)], fill=(40, 90, 200, 255))
    sd.ellipse([(870, 235), (930, 295)], fill=(235, 195, 30, 255))
    sd.ellipse([(130, 360), (185, 415)], fill=(40, 150, 90, 255))
    sd.ellipse([(1020, 415), (1080, 475)], fill=(220, 40, 40, 255))
    base = comp(base, shapes_l)
    return base


def img_miro_20260628():
    """Joan Miró — indigo bg, biomorphic blobs — sub-agent networks / playful automation theme."""
    base = Image.new("RGB", (W, H), (18, 14, 45))

    blob_l = layer()
    bd = ImageDraw.Draw(blob_l)
    bd.ellipse([(200, 200), (420, 400)], fill=(230, 190, 30, 230))
    bd.ellipse([(600, 150), (760, 310)], fill=(210, 40, 60, 230))
    bd.ellipse([(820, 350), (1040, 520)], fill=(40, 150, 200, 230))
    bd.line([(310, 300), (680, 230)], fill=(240, 240, 230, 200), width=4)
    bd.line([(680, 230), (930, 430)], fill=(240, 240, 230, 200), width=4)
    base = comp(base, blob_l)

    star_l = layer()
    sd = ImageDraw.Draw(star_l)
    for _ in range(20):
        x = rng.randint(60, 1140); y = rng.randint(40, 580)
        sd.ellipse([(x-3, y-3), (x+3, y+3)], fill=(240, 240, 230, 200))
    base = comp(base, star_l)
    return base


def img_mondrian_20260629():
    """Piet Mondrian — off-white grid, primary rectangles — government structure theme."""
    base = Image.new("RGB", (W, H), (240, 236, 224))

    grid_l = layer()
    gd = ImageDraw.Draw(grid_l)
    gd.line([(300, 0), (300, H)], fill=(20, 20, 20, 255), width=6)
    gd.line([(700, 0), (700, H)], fill=(20, 20, 20, 255), width=6)
    gd.line([(0, 220), (W, 220)], fill=(20, 20, 20, 255), width=6)
    gd.line([(0, 440), (W, 440)], fill=(20, 20, 20, 255), width=6)
    base = comp(base, grid_l)

    fill_l = layer()
    fd = ImageDraw.Draw(fill_l)
    fd.rectangle([(0, 0), (300, 220)], fill=(210, 30, 40, 235))
    fd.rectangle([(700, 220), (W, 440)], fill=(30, 70, 190, 235))
    fd.rectangle([(300, 440), (700, H)], fill=(235, 195, 30, 235))
    base = comp(base, fill_l)
    return base


def img_kandinsky_20260630():
    """Wassily Kandinsky — bold composition, launch-day energy theme."""
    base = Image.new("RGB", (W, H), (16, 30, 66))

    grid_l = layer()
    gd = ImageDraw.Draw(grid_l)
    for offset in range(-H, W + H, 90):
        gd.line([(offset, 0), (offset + H, H)], fill=(255, 255, 255, 16), width=1)
    base = comp(base, grid_l)

    shapes_l = layer()
    sd = ImageDraw.Draw(shapes_l)
    sd.ellipse([(430, 130), (770, 470)], outline=(245, 198, 28, 240), width=8)
    sd.ellipse([(500, 200), (700, 400)], fill=(215, 35, 50, 210))
    sd.polygon([(600, 60), (900, 300), (600, 300)], fill=(30, 120, 210, 190), outline=(0,0,0,200), width=3)
    sd.line([(150, 500), (1050, 120)], fill=(255,255,255,180), width=4)
    base = comp(base, shapes_l)
    return base


def img_delaunay_20260701():
    """Robert Delaunay — spectral rings, global return / broadcast theme."""
    base = Image.new("RGB", (W, H), (6, 5, 24))

    spectral_rings = [
        (210, 30, 30), (210, 110, 0), (210, 190, 0),
        (0, 180, 70), (0, 120, 210), (90, 0, 210), (180, 0, 160),
    ]
    for cx, cy, maxr in [(400, 300, 240), (860, 220, 170)]:
        for i, col in enumerate(spectral_rings):
            r = maxr - i * (maxr // 8)
            if r < 8: break
            rl = layer(); rd = ImageDraw.Draw(rl)
            rd.ellipse([(cx-r, cy-r), (cx+r, cy+r)], fill=(col[0], col[1], col[2], 160))
            base = comp(base, rl)
    return base


def img_leger_20260702():
    """Fernand Léger — dark bg, mechanical outlines — platform / desktop infrastructure theme."""
    base = Image.new("RGB", (W, H), (18, 18, 20))

    shapes_l = layer()
    sd = ImageDraw.Draw(shapes_l)
    sd.rectangle([(150, 150), (450, 450)], outline=(230, 60, 40, 240), width=10)
    sd.ellipse([(550, 180), (800, 430)], outline=(240, 200, 30, 240), width=10)
    sd.polygon([(850, 420), (1080, 420), (1000, 180)], outline=(40, 130, 220, 240), width=8)
    sd.rectangle([(280, 260), (350, 340)], fill=(230, 60, 40, 220))
    base = comp(base, shapes_l)
    return base


def img_seurat_20260703():
    """Georges Seurat — pointillist dots — background processes / lo-fi radio theme."""
    base = Image.new("RGB", (W, H), (14, 16, 30))

    dots_l = layer()
    dd = ImageDraw.Draw(dots_l)
    for _ in range(6000):
        x = rng.randint(0, W); y = rng.randint(0, H)
        col = rng.choice([(230, 120, 90), (90, 150, 220), (230, 200, 90), (120, 200, 150)])
        dd.ellipse([(x-2, y-2), (x+2, y+2)], fill=(col[0], col[1], col[2], rng.randint(90, 200)))
    base = comp(base, dots_l)
    return base


def img_franzmarc_20260704():
    """Franz Marc — jewel-toned bg, stylised nature shapes — genetics / rare-disease research theme."""
    base = Image.new("RGB", (W, H), (10, 40, 55))

    shapes_l = layer()
    sd = ImageDraw.Draw(shapes_l)
    sd.polygon([(300, 480), (420, 200), (540, 480)], fill=(210, 90, 40, 220))
    sd.ellipse([(600, 150), (900, 420)], fill=(30, 120, 90, 210))
    sd.polygon([(750, 460), (950, 300), (1080, 470)], fill=(180, 40, 120, 210))
    base = comp(base, shapes_l)

    line_l = layer()
    ld = ImageDraw.Draw(line_l)
    for _ in range(14):
        x1 = rng.randint(100, 1100); y1 = rng.randint(80, 550)
        x2 = x1 + rng.randint(-80, 80); y2 = y1 + rng.randint(-80, 80)
        ld.line([(x1, y1), (x2, y2)], fill=(240, 220, 190, 140), width=2)
    base = comp(base, line_l)
    return base


def img_klimt_20260705():
    """Gustav Klimt — dark bg, gold mosaic — model-tier craftsmanship theme."""
    base = Image.new("RGB", (W, H), (16, 12, 8))

    gold_l = layer()
    gd = ImageDraw.Draw(gold_l)
    gd.ellipse([(300, 60), (860, 570)], fill=(160, 120, 30, 55))
    for _ in range(200):
        x = rng.randint(280, 900); y = rng.randint(50, 590)
        s = rng.randint(6, 16)
        shade = rng.choice([(212, 175, 55), (180, 140, 40), (230, 200, 100)])
        gd.rectangle([(x, y), (x+s, y+s)], fill=(shade[0], shade[1], shade[2], rng.randint(120, 210)))
    base = comp(base, gold_l)
    return base


def img_lissitzky_20260706():
    """El Lissitzky — cream bg, red+black bars — MCP tooling theme."""
    base = Image.new("RGB", (W, H), (238, 234, 224))

    bars_l = layer()
    bd = ImageDraw.Draw(bars_l)
    bd.rectangle([(140, 440), (1060, 480)], fill=(20, 20, 20, 255))
    bd.polygon([(220, 440), (860, 180), (900, 220), (260, 480)], fill=(200, 30, 40, 235))
    bd.ellipse([(560, 240), (660, 340)], fill=(30, 80, 190, 230), outline=(20,20,20,255), width=3)
    base = comp(base, bars_l)
    return base


def img_moholy_20260707():
    """László Moholy-Nagy — transparent circles on white — cloud / connected-workflows theme."""
    base = Image.new("RGB", (W, H), (245, 245, 240))

    shapes_l = layer()
    sd = ImageDraw.Draw(shapes_l)
    circles = [
        (300, 260, 170, (40, 130, 200, 140)),
        (560, 200, 150, (230, 150, 30, 140)),
        (760, 380, 190, (40, 160, 120, 140)),
        (460, 420, 130, (200, 40, 60, 140)),
    ]
    for (cx, cy, r, col) in circles:
        sd.ellipse([(cx-r, cy-r), (cx+r, cy+r)], fill=col, outline=(20, 20, 20, 210), width=3)
    base = comp(base, shapes_l)
    return base


def img_klee_20260708():
    """Paul Klee — grid cells, node circles — Cowork vs Claude Code decision theme."""
    base = Image.new("RGB", (W, H), (30, 26, 42))

    grid_l = layer()
    gd = ImageDraw.Draw(grid_l)
    cols, rows = 10, 6
    cw, ch = W / cols, H / rows
    palette = [(200, 160, 90), (110, 140, 110), (90, 120, 170), (190, 100, 90)]
    for r in range(rows):
        for c in range(cols):
            if rng.random() < 0.5:
                col = rng.choice(palette)
                gd.rectangle([(c*cw, r*ch), ((c+1)*cw, (r+1)*ch)], fill=(col[0], col[1], col[2], rng.randint(70, 150)))
    base = comp(base, grid_l)
    return base


def img_rothko_20260709():
    """Mark Rothko — hazy colour bands — Reflect / introspection theme."""
    base = Image.new("RGB", (W, H), (20, 16, 18))

    band_l = layer()
    bd = ImageDraw.Draw(band_l)
    bd.rectangle([(100, 70), (1100, 270)], fill=(160, 90, 130, 200))
    band2_l = layer()
    b2d = ImageDraw.Draw(band2_l)
    b2d.rectangle([(100, 330), (1100, 550)], fill=(60, 90, 150, 200))
    base = comp(base, band_l)
    base = comp(base, band2_l)
    return base


def img_balla_20260710():
    """Giacomo Balla / Futurism — radiating planes — browser + desktop speed theme."""
    base = Image.new("RGB", (W, H), (12, 12, 14))

    rays_l = layer()
    rd = ImageDraw.Draw(rays_l)
    vp = (600, 300)
    cols = [(60, 160, 220), (220, 100, 40), (230, 200, 40)]
    for i in range(24):
        ang = i * (360/24) * math.pi / 180
        length = rng.randint(280, 540)
        x2 = vp[0] + length * math.cos(ang)
        y2 = vp[1] + length * math.sin(ang) * 0.6
        col = rng.choice(cols)
        rd.line([vp, (x2, y2)], fill=(col[0], col[1], col[2], 130), width=rng.randint(3, 8))
    base = comp(base, rays_l)
    return base


def img_mondrian_20260711():
    """Piet Mondrian — grid, primary rectangles — cloud platform structure theme."""
    base = Image.new("RGB", (W, H), (242, 238, 226))

    grid_l = layer()
    gd = ImageDraw.Draw(grid_l)
    gd.line([(400, 0), (400, H)], fill=(20, 20, 20, 255), width=6)
    gd.line([(800, 0), (800, H)], fill=(20, 20, 20, 255), width=6)
    gd.line([(0, 300), (W, 300)], fill=(20, 20, 20, 255), width=6)
    base = comp(base, grid_l)

    fill_l = layer()
    fd = ImageDraw.Draw(fill_l)
    fd.rectangle([(0, 0), (400, 300)], fill=(30, 70, 190, 235))
    fd.rectangle([(800, 300), (W, H)], fill=(210, 30, 40, 235))
    fd.rectangle([(400, 0), (800, 300)], fill=(235, 195, 30, 235))
    base = comp(base, fill_l)
    return base


def img_calder_20260712():
    """Alexander Calder — flat shapes on thin lines — platform choice / balance theme."""
    base = Image.new("RGB", (W, H), (248, 246, 242))

    line_l = layer()
    ld = ImageDraw.Draw(line_l)
    ld.line([(600, 40), (600, 560)], fill=(20, 20, 20, 255), width=5)
    ld.line([(250, 220), (950, 260)], fill=(20, 20, 20, 255), width=4)
    base = comp(base, line_l)

    shapes_l = layer()
    sd = ImageDraw.Draw(shapes_l)
    sd.ellipse([(560, 20), (640, 100)], fill=(220, 40, 40, 255))
    sd.ellipse([(220, 195), (280, 255)], fill=(40, 90, 200, 255))
    sd.ellipse([(900, 235), (960, 295)], fill=(235, 195, 30, 255))
    base = comp(base, shapes_l)
    return base


def img_delaunay_20260713():
    """Robert Delaunay — spectral rings — global reach / India pricing theme."""
    base = Image.new("RGB", (W, H), (8, 6, 26))

    spectral_rings = [(210, 30, 30), (210, 110, 0), (210, 190, 0), (0, 180, 70), (0, 120, 210), (90, 0, 210)]
    for cx, cy, maxr in [(420, 280, 230), (850, 320, 180)]:
        for i, col in enumerate(spectral_rings):
            r = maxr - i * (maxr // 7)
            if r < 8: break
            rl = layer(); rd = ImageDraw.Draw(rl)
            rd.ellipse([(cx-r, cy-r), (cx+r, cy+r)], fill=(col[0], col[1], col[2], 160))
            base = comp(base, rl)
    return base


def img_kandinsky_20260714():
    """Wassily Kandinsky — bold composition — major product launch theme."""
    base = Image.new("RGB", (W, H), (18, 32, 68))

    shapes_l = layer()
    sd = ImageDraw.Draw(shapes_l)
    sd.ellipse([(420, 120), (760, 460)], outline=(245, 198, 28, 240), width=8)
    sd.ellipse([(490, 190), (690, 390)], fill=(215, 35, 50, 210))
    sd.polygon([(600, 60), (880, 290), (600, 290)], fill=(30, 120, 210, 190), outline=(0,0,0,200), width=3)
    base = comp(base, shapes_l)
    return base


def img_leger_20260715():
    """Fernand Léger — mechanical outlines — admin/infrastructure tooling theme."""
    base = Image.new("RGB", (W, H), (20, 20, 22))

    shapes_l = layer()
    sd = ImageDraw.Draw(shapes_l)
    sd.rectangle([(180, 160), (460, 440)], outline=(230, 60, 40, 240), width=10)
    sd.ellipse([(560, 190), (800, 430)], outline=(240, 200, 30, 240), width=10)
    sd.rectangle([(870, 200), (1080, 420)], outline=(40, 130, 220, 240), width=8)
    base = comp(base, shapes_l)
    return base


def img_lissitzky_20260716():
    """El Lissitzky — red+black bars — structured API feature theme."""
    base = Image.new("RGB", (W, H), (236, 232, 222))

    bars_l = layer()
    bd = ImageDraw.Draw(bars_l)
    bd.rectangle([(150, 450), (1050, 490)], fill=(20, 20, 20, 255))
    bd.polygon([(230, 450), (880, 190), (920, 230), (270, 490)], fill=(200, 30, 40, 235))
    base = comp(base, bars_l)
    return base


def img_seurat_20260717():
    """Georges Seurat — pointillist dots — patterns / week-closer theme."""
    base = Image.new("RGB", (W, H), (16, 18, 32))

    dots_l = layer()
    dd = ImageDraw.Draw(dots_l)
    for _ in range(5500):
        x = rng.randint(0, W); y = rng.randint(0, H)
        col = rng.choice([(230, 120, 90), (90, 150, 220), (230, 200, 90), (120, 200, 150)])
        dd.ellipse([(x-2, y-2), (x+2, y+2)], fill=(col[0], col[1], col[2], rng.randint(90, 200)))
    base = comp(base, dots_l)
    return base


def img_malevich_20260718():
    """Kazimir Malevich — cream bg, tilted shapes — confirmed announcement / finality theme."""
    base = Image.new("RGB", (W, H), (236, 229, 212))

    shapes_l = layer()
    sd = ImageDraw.Draw(shapes_l)
    sd.polygon([(160, 470), (720, 390), (780, 480), (210, 570)], fill=(20, 20, 20, 255))
    sd.rectangle([(540, 100), (770, 420)], fill=(200, 30, 40, 235))
    sd.polygon([(800, 460), (1080, 350), (1130, 430), (870, 540)], fill=(30, 60, 150, 230))
    base = comp(base, shapes_l)
    return base


def img_rothko_20260719():
    """Mark Rothko — hazy colour bands — reflective / practice-piece theme."""
    base = Image.new("RGB", (W, H), (22, 18, 20))

    band_l = layer(); bd = ImageDraw.Draw(band_l)
    bd.rectangle([(90, 70), (1110, 280)], fill=(150, 80, 60, 200))
    base = comp(base, band_l)
    band2_l = layer(); b2d = ImageDraw.Draw(band2_l)
    b2d.rectangle([(90, 330), (1110, 550)], fill=(50, 70, 130, 200))
    base = comp(base, band2_l)
    return base


def img_klimt_20260720():
    """Gustav Klimt — dark bg, gold mosaic — subscription value / pricing theme."""
    base = Image.new("RGB", (W, H), (16, 12, 8))

    gold_l = layer(); gd = ImageDraw.Draw(gold_l)
    gd.ellipse([(320, 60), (880, 570)], fill=(160, 120, 30, 55))
    for _ in range(200):
        x = rng.randint(300, 920); y = rng.randint(50, 590)
        s = rng.randint(6, 16)
        shade = rng.choice([(212, 175, 55), (180, 140, 40), (230, 200, 100)])
        gd.rectangle([(x, y), (x+s, y+s)], fill=(shade[0], shade[1], shade[2], rng.randint(120, 210)))
    base = comp(base, gold_l)
    return base


def img_moholy_20260721():
    """László Moholy-Nagy — transparent circles — data policy transparency theme."""
    base = Image.new("RGB", (W, H), (245, 245, 240))

    shapes_l = layer(); sd = ImageDraw.Draw(shapes_l)
    circles = [(320, 260, 170, (40, 130, 200, 140)), (580, 210, 150, (230, 150, 30, 140)),
               (780, 390, 190, (40, 160, 120, 140)), (470, 430, 130, (200, 40, 60, 140))]
    for (cx, cy, r, col) in circles:
        sd.ellipse([(cx-r, cy-r), (cx+r, cy+r)], fill=col, outline=(20, 20, 20, 210), width=3)
    base = comp(base, shapes_l)
    return base


def img_klee_20260722():
    """Paul Klee — grid cells, node circles — fork / subagent coordination theme."""
    base = Image.new("RGB", (W, H), (28, 24, 40))

    grid_l = layer(); gd = ImageDraw.Draw(grid_l)
    cols, rows = 11, 6
    cw, ch = W / cols, H / rows
    palette = [(200, 160, 90), (110, 140, 110), (90, 120, 170), (190, 100, 90)]
    for r in range(rows):
        for c in range(cols):
            if rng.random() < 0.5:
                col = rng.choice(palette)
                gd.rectangle([(c*cw, r*ch), ((c+1)*cw, (r+1)*ch)], fill=(col[0], col[1], col[2], rng.randint(70, 150)))
    base = comp(base, grid_l)
    return base


def img_balla_20260723():
    """Giacomo Balla / Futurism — radiating planes — voice mode / fast pace theme."""
    base = Image.new("RGB", (W, H), (10, 10, 14))

    rays_l = layer(); rd = ImageDraw.Draw(rays_l)
    vp = (600, 300)
    cols = [(60, 160, 220), (220, 100, 40), (230, 200, 40)]
    for i in range(26):
        ang = i * (360/26) * math.pi / 180
        length = rng.randint(280, 550)
        x2 = vp[0] + length * math.cos(ang)
        y2 = vp[1] + length * math.sin(ang) * 0.6
        col = rng.choice(cols)
        rd.line([vp, (x2, y2)], fill=(col[0], col[1], col[2], 130), width=rng.randint(3, 8))
    base = comp(base, rays_l)
    return base


def img_kandinsky_20260724():
    """Wassily Kandinsky — bold composition — flagship model launch theme."""
    base = Image.new("RGB", (W, H), (16, 30, 66))

    shapes_l = layer(); sd = ImageDraw.Draw(shapes_l)
    sd.ellipse([(430, 130), (770, 470)], outline=(245, 198, 28, 240), width=8)
    sd.ellipse([(500, 200), (700, 400)], fill=(215, 35, 50, 210))
    sd.polygon([(600, 60), (900, 300), (600, 300)], fill=(30, 120, 210, 190), outline=(0,0,0,200), width=3)
    sd.line([(150, 500), (1050, 120)], fill=(255,255,255,170), width=4)
    base = comp(base, shapes_l)
    return base


def img_mondrian_20260725():
    """Piet Mondrian — grid, primary rectangles — default model / structure theme."""
    base = Image.new("RGB", (W, H), (240, 236, 224))
    grid_l = layer(); gd = ImageDraw.Draw(grid_l)
    gd.line([(420, 0), (420, H)], fill=(20, 20, 20, 255), width=6)
    gd.line([(0, 280), (W, 280)], fill=(20, 20, 20, 255), width=6)
    base = comp(base, grid_l)
    fill_l = layer(); fd = ImageDraw.Draw(fill_l)
    fd.rectangle([(0, 0), (420, 280)], fill=(210, 30, 40, 235))
    fd.rectangle([(420, 280), (W, H)], fill=(30, 70, 190, 235))
    base = comp(base, fill_l)
    return base


def img_calder_20260726():
    """Alexander Calder — flat shapes on lines — effort toggle balance theme."""
    base = Image.new("RGB", (W, H), (248, 246, 242))
    line_l = layer(); ld = ImageDraw.Draw(line_l)
    ld.line([(600, 40), (600, 560)], fill=(20, 20, 20, 255), width=5)
    ld.line([(280, 250), (920, 200), (600, 300)], fill=(20, 20, 20, 255), width=4)
    base = comp(base, line_l)
    shapes_l = layer(); sd = ImageDraw.Draw(shapes_l)
    sd.ellipse([(560, 20), (640, 100)], fill=(220, 40, 40, 255))
    sd.ellipse([(250, 220), (310, 280)], fill=(40, 90, 200, 255))
    sd.ellipse([(890, 170), (950, 230)], fill=(235, 195, 30, 255))
    base = comp(base, shapes_l)
    return base


def img_franzmarc_20260727():
    """Franz Marc — jewel-toned bg, nature shapes — privacy / trust theme."""
    base = Image.new("RGB", (W, H), (12, 32, 48))
    shapes_l = layer(); sd = ImageDraw.Draw(shapes_l)
    sd.polygon([(280, 470), (400, 190), (520, 470)], fill=(200, 80, 40, 220))
    sd.ellipse([(620, 140), (900, 400)], fill=(30, 130, 100, 210))
    base = comp(base, shapes_l)
    return base


def img_lissitzky_20260728():
    """El Lissitzky — bars — MCP spec / structured protocol theme."""
    base = Image.new("RGB", (W, H), (236, 232, 222))
    bars_l = layer(); bd = ImageDraw.Draw(bars_l)
    bd.rectangle([(140, 440), (1060, 480)], fill=(20, 20, 20, 255))
    bd.polygon([(220, 440), (880, 180), (920, 220), (260, 480)], fill=(200, 30, 40, 235))
    bd.rectangle([(700, 90), (740, 440)], fill=(20, 20, 20, 255))
    base = comp(base, bars_l)
    return base


def img_seurat_20260729():
    """Georges Seurat — pointillist dots — network / distributed data theme."""
    base = Image.new("RGB", (W, H), (16, 18, 32))
    dots_l = layer(); dd = ImageDraw.Draw(dots_l)
    for _ in range(5500):
        x = rng.randint(0, W); y = rng.randint(0, H)
        col = rng.choice([(230, 120, 90), (90, 150, 220), (230, 200, 90)])
        dd.ellipse([(x-2, y-2), (x+2, y+2)], fill=(col[0], col[1], col[2], rng.randint(90, 200)))
    base = comp(base, dots_l)
    return base


def img_malevich_20260730():
    """Kazimir Malevich — tilted shapes — security disclosure / absolutes theme."""
    base = Image.new("RGB", (W, H), (236, 229, 212))
    shapes_l = layer(); sd = ImageDraw.Draw(shapes_l)
    sd.polygon([(160, 470), (720, 390), (780, 480), (210, 570)], fill=(20, 20, 20, 255))
    sd.rectangle([(540, 100), (770, 420)], fill=(200, 30, 40, 235))
    base = comp(base, shapes_l)
    return base


def img_leger_20260731():
    """Fernand Léger — mechanical outlines — network isolation checklist theme."""
    base = Image.new("RGB", (W, H), (20, 20, 22))
    shapes_l = layer(); sd = ImageDraw.Draw(shapes_l)
    sd.rectangle([(180, 160), (460, 440)], outline=(230, 60, 40, 240), width=10)
    sd.ellipse([(560, 190), (800, 430)], outline=(240, 200, 30, 240), width=10)
    sd.rectangle([(870, 200), (1080, 420)], outline=(40, 130, 220, 240), width=8)
    base = comp(base, shapes_l)
    return base


def img_miro_20260801():
    """Joan Miró — indigo bg, biomorphic blobs — accessibility / QoL fixes theme."""
    base = Image.new("RGB", (W, H), (16, 12, 42))
    blob_l = layer(); bd = ImageDraw.Draw(blob_l)
    bd.ellipse([(220, 210), (440, 410)], fill=(230, 190, 30, 230))
    bd.ellipse([(620, 160), (780, 320)], fill=(210, 40, 60, 230))
    bd.ellipse([(840, 360), (1060, 530)], fill=(40, 150, 200, 230))
    bd.line([(330, 310), (700, 240)], fill=(240, 240, 230, 200), width=4)
    base = comp(base, blob_l)
    star_l = layer(); sd = ImageDraw.Draw(star_l)
    for _ in range(18):
        x = rng.randint(60, 1140); y = rng.randint(40, 580)
        sd.ellipse([(x-3, y-3), (x+3, y+3)], fill=(240, 240, 230, 200))
    base = comp(base, star_l)
    return base


def img_klee_20260802():
    """Paul Klee colour-grid style — team agents / multiplayer collaboration theme."""
    # Warm background
    base = Image.new("RGB", (W, H), (38, 28, 18))

    # 1. Colour-field grid cells (warm→cool gradient across columns)
    grid_l = layer()
    gd = ImageDraw.Draw(grid_l)
    cols = 14
    rows = 8
    cw = W // cols
    ch = H // rows
    warm_cool = [
        (210, 90, 40), (220, 140, 50), (200, 180, 60), (160, 200, 70),
        (80, 190, 120), (50, 160, 180), (40, 110, 210), (60, 70, 200),
        (100, 50, 190), (150, 60, 180), (190, 70, 140), (210, 80, 90),
        (220, 100, 60), (215, 120, 50),
    ]
    for ci in range(cols):
        base_col = warm_cool[ci % len(warm_cool)]
        for ri in range(rows):
            brightness = int(100 + rng.randint(0, 80) - ri * 8)
            brightness = max(60, min(220, brightness))
            cell_col = tuple(min(255, int(c * brightness / 180)) for c in base_col)
            x0, y0 = ci * cw, ri * ch
            x1, y1 = x0 + cw - 2, y0 + ch - 2
            gd.rectangle([(x0, y0), (x1, y1)], fill=(cell_col[0], cell_col[1], cell_col[2], 200))
    base = comp(base, grid_l)

    # 2. Dark grid lines
    lines_l = layer()
    ld = ImageDraw.Draw(lines_l)
    for ci in range(cols + 1):
        ld.line([(ci * cw, 0), (ci * cw, H)], fill=(20, 14, 8, 220), width=3)
    for ri in range(rows + 1):
        ld.line([(0, ri * ch), (W, ri * ch)], fill=(20, 14, 8, 220), width=3)
    base = comp(base, lines_l)

    # 3. White node circles at grid intersections (selected)
    nodes_l = layer()
    nd = ImageDraw.Draw(nodes_l)
    node_positions = [
        (2, 2), (5, 1), (8, 3), (11, 2), (13, 4),
        (1, 5), (4, 6), (7, 4), (10, 5), (12, 6),
        (3, 7), (6, 3), (9, 6),
    ]
    for (nc, nr) in node_positions:
        cx = nc * cw
        cy = nr * ch
        nd.ellipse([(cx - 10, cy - 10), (cx + 10, cy + 10)], fill=(255, 255, 255, 230), outline=(20, 14, 8, 255), width=2)
    base = comp(base, nodes_l)

    # 4. Connecting lines between selected nodes (network / team links)
    conn_l = layer()
    cd = ImageDraw.Draw(conn_l)
    connections = [(0, 1), (1, 2), (2, 3), (3, 4), (5, 6), (6, 7), (7, 8), (8, 9), (10, 11), (11, 12)]
    coords = [(nc * cw, nr * ch) for (nc, nr) in node_positions]
    for (a, b) in connections:
        if a < len(coords) and b < len(coords):
            cd.line([coords[a], coords[b]], fill=(255, 255, 255, 100), width=2)
    base = comp(base, conn_l)
    return base


def img_kandinsky_20260803():
    """Wassily Kandinsky — bold primaries, diagonal grid — cost planning / expertise leverage theme."""
    base = Image.new("RGB", (W, H), (14, 26, 58))

    # 1. Diagonal diagonal-line grid (signature Kandinsky construction)
    grid_l = layer()
    gd = ImageDraw.Draw(grid_l)
    for offset in range(-H, W + H, 80):
        gd.line([(offset, 0), (offset + H, H)], fill=(255, 255, 255, 18), width=1)
    for offset in range(W + H, -H, -80):
        gd.line([(offset, 0), (offset - H, H)], fill=(255, 255, 255, 12), width=1)
    base = comp(base, grid_l)

    # 2. Large bold geometric shapes
    shapes_l = layer()
    sd = ImageDraw.Draw(shapes_l)
    # Gold circle outline — "the cost cliff"
    sd.ellipse([(380, 80), (820, 520)], outline=(245, 195, 30, 240), width=10)
    # Red filled ellipse (inner urgency)
    sd.ellipse([(480, 180), (720, 420)], fill=(210, 38, 48, 215))
    # Prussian-blue triangle (expertise leverage)
    sd.polygon([(100, 540), (370, 160), (500, 540)], fill=(28, 100, 200, 195), outline=(0, 0, 0, 180), width=3)
    # Small yellow triangle (counterpoint)
    sd.polygon([(820, 420), (1060, 260), (1060, 540)], fill=(242, 185, 28, 200))
    base = comp(base, shapes_l)

    # 3. White diagonal accent line (Kandinsky's signature cross-canvas stroke)
    line_l = layer()
    ld = ImageDraw.Draw(line_l)
    ld.line([(90, 570), (1110, 60)], fill=(255, 255, 255, 190), width=5)
    base = comp(base, line_l)

    # 4. Small arc scatter (Kandinsky's arcs / tick marks)
    arcs_l = layer()
    ad = ImageDraw.Draw(arcs_l)
    arc_positions = [(880, 90, 80), (150, 200, 55), (960, 480, 65), (310, 490, 45)]
    for (ax, ay, ar) in arc_positions:
        ad.arc([(ax - ar, ay - ar), (ax + ar, ay + ar)], start=20, end=160, fill=(240, 240, 240, 160), width=4)
    base = comp(base, arcs_l)
    return base


def img_delaunay_20260804():
    """Robert Delaunay — overlapping spectral rings — security signals / cryptographic waves theme."""
    base = Image.new("RGB", (W, H), (6, 4, 22))

    # 1. Three overlapping spectral-ring disc clusters radiating outward
    spectral = [
        (200, 28, 28), (210, 105, 0), (200, 185, 0),
        (0, 170, 65), (0, 110, 200), (85, 0, 200),
    ]
    disc_centres = [(320, 290, 210), (740, 210, 180), (960, 390, 155)]
    for cx, cy, maxr in disc_centres:
        for i, col in enumerate(spectral):
            r = maxr - i * (maxr // 7)
            if r < 10:
                break
            rl = layer()
            rd = ImageDraw.Draw(rl)
            rd.ellipse([(cx - r, cy - r), (cx + r, cy + r)], fill=(col[0], col[1], col[2], 145))
            base = comp(base, rl)

    # 2. Thin concentric rings emanating from the left disc (signal / breach ripple)
    ring_l = layer()
    rnd = ImageDraw.Draw(ring_l)
    for r in range(220, 430, 28):
        rnd.ellipse([(320 - r, 290 - r), (320 + r, 290 + r)],
                    outline=(255, 255, 255, 30), width=1)
    base = comp(base, ring_l)

    # 3. Semi-transparent arc sweep (Delaunay signature motion arc)
    arc_l = layer()
    ad = ImageDraw.Draw(arc_l)
    ad.arc([(80, 50), (580, 550)], start=340, end=100, fill=(240, 240, 240, 55), width=6)
    ad.arc([(600, 80), (1120, 540)], start=160, end=340, fill=(240, 240, 240, 40), width=4)
    base = comp(base, arc_l)

    # 4. Small bright dot scatter (stars / signal noise)
    dot_l = layer()
    dd = ImageDraw.Draw(dot_l)
    for _ in range(60):
        x = rng.randint(30, W - 30)
        y = rng.randint(30, H - 30)
        r = rng.randint(2, 5)
        dd.ellipse([(x - r, y - r), (x + r, y + r)], fill=(255, 255, 240, 180))
    base = comp(base, dot_l)

    return base


def img_klimt_20260805():
    """Gustav Klimt — dark bg, gold mosaics, teal accents — policy hire / compute deal theme."""
    base = Image.new("RGB", (W, H), (14, 10, 6))

    # 1. Deep golden glow at centre-right (the 'power source' — Volta deal)
    glow_l = layer()
    gd = ImageDraw.Draw(glow_l)
    gd.ellipse([(480, 80), (1080, 560)], fill=(140, 100, 18, 50))
    gd.ellipse([(560, 140), (1000, 500)], fill=(160, 118, 22, 45))
    base = comp(base, glow_l)

    # 2. Dense gold mosaic fragments (Klimt's signature decorated field)
    mosaic_l = layer()
    md = ImageDraw.Draw(mosaic_l)
    gold_shades = [
        (212, 175, 55), (200, 160, 44), (228, 196, 80),
        (180, 140, 38), (240, 210, 100), (190, 152, 50),
    ]
    for _ in range(340):
        x = rng.randint(60, W - 60)
        y = rng.randint(40, H - 40)
        s = rng.randint(5, 18)
        shade = rng.choice(gold_shades)
        alpha = rng.randint(100, 220)
        shape = rng.randint(0, 2)
        if shape == 0:
            md.rectangle([(x, y), (x + s, y + s)], fill=(shade[0], shade[1], shade[2], alpha))
        elif shape == 1:
            md.ellipse([(x, y), (x + s, y + s)], fill=(shade[0], shade[1], shade[2], alpha))
        else:
            md.polygon([(x, y + s), (x + s // 2, y), (x + s, y + s)],
                       fill=(shade[0], shade[1], shade[2], alpha))
    base = comp(base, mosaic_l)

    # 3. Gold spiral curves (Klimt's decorative swirls — policy/legal complexity)
    spiral_l = layer()
    sd = ImageDraw.Draw(spiral_l)
    for cx, cy, maxr in [(320, 300, 160), (720, 180, 120), (980, 420, 140)]:
        for r in range(20, maxr, 22):
            sd.arc([(cx - r, cy - r), (cx + r, cy + r)],
                   start=rng.randint(0, 60), end=rng.randint(180, 320),
                   fill=(212, 175, 55, rng.randint(60, 130)), width=rng.randint(2, 4))
    base = comp(base, spiral_l)

    # 4. Teal accent strokes (technology / infrastructure counterpoint)
    teal_l = layer()
    td = ImageDraw.Draw(teal_l)
    teal_shades = [(40, 160, 140), (30, 130, 120), (60, 180, 160)]
    for _ in range(40):
        x = rng.randint(30, W - 30)
        y = rng.randint(30, H - 30)
        s = rng.randint(6, 14)
        shade = rng.choice(teal_shades)
        td.rectangle([(x, y), (x + s, y + s // 2)],
                     fill=(shade[0], shade[1], shade[2], rng.randint(90, 180)))
    base = comp(base, teal_l)

    return base


def img_lissitzky_20260806():
    """El Lissitzky Constructivism — security patches / code-review ultra theme."""
    base = Image.new("RGB", (W, H), (236, 232, 222))

    # 1. Bold red diagonal beam — /code-review ultra 'scan' sweep
    beam_l = layer(); bd = ImageDraw.Draw(beam_l)
    bd.polygon([(80, H - 80), (1100, 60), (1100, 120), (80, H - 20)],
               fill=(200, 30, 40, 245))
    base = comp(base, beam_l)

    # 2. Black horizontal structure bars (code/permission layers)
    bars_l = layer(); brd = ImageDraw.Draw(bars_l)
    brd.rectangle([(60, 200), (560, 248)], fill=(20, 20, 20, 255))
    brd.rectangle([(60, 340), (860, 376)], fill=(20, 20, 20, 255))
    brd.rectangle([(60, 480), (420, 510)], fill=(20, 20, 20, 255))
    base = comp(base, bars_l)

    # 3. Bold black vertical bar on right (structured authority / org policy)
    vert_l = layer(); vd = ImageDraw.Draw(vert_l)
    vd.rectangle([(1040, 60), (1086, 560)], fill=(20, 20, 20, 255))
    base = comp(base, vert_l)

    # 4. Red circle — the patched vulnerability node
    circ_l = layer(); cd = ImageDraw.Draw(circ_l)
    cd.ellipse([(680, 80), (940, 340)], fill=(200, 30, 40, 220))
    cd.ellipse([(730, 130), (890, 290)], fill=(236, 232, 222, 200))
    base = comp(base, circ_l)

    # 5. Small black squares — the four security fixes
    sq_l = layer(); sqd = ImageDraw.Draw(sq_l)
    for x, y in [(160, 430), (280, 430), (400, 430), (520, 430)]:
        sqd.rectangle([(x, y), (x + 38, y + 38)], fill=(20, 20, 20, 230))
    base = comp(base, sq_l)

    return base


def img_franzmarc_20260807():
    """Franz Marc — jewel-toned organic shapes — biology safeguards / safety theme."""
    base = Image.new("RGB", (W, H), (14, 26, 68))  # deep cobalt bg

    # 1. Large emerald organic body form (nature / biology)
    body_l = layer(); bd = ImageDraw.Draw(body_l)
    bd.ellipse([(60, 160), (520, 490)], fill=(25, 130, 88, 225))
    base = comp(base, body_l)

    # 2. Cobalt arc — safety classifier sweep
    arc_l = layer(); ad = ImageDraw.Draw(arc_l)
    ad.ellipse([(380, 50), (720, 360)], fill=(35, 55, 185, 205))
    base = comp(base, arc_l)

    # 3. Gold disc — safe / approved signal
    sun_l = layer(); sd = ImageDraw.Draw(sun_l)
    sd.ellipse([(820, 70), (1080, 330)], fill=(205, 172, 28, 225))
    # Inner ring to give depth
    sd.ellipse([(870, 120), (1030, 280)], fill=(235, 205, 60, 180))
    base = comp(base, sun_l)

    # 4. Teal rolling hills — landscape / ecosystem safety
    hill_l = layer(); hd = ImageDraw.Draw(hill_l)
    hd.polygon([(0, 490), (320, 340), (680, 430), (1020, 310), (1200, 380), (1200, 630), (0, 630)],
               fill=(18, 105, 115, 215))
    base = comp(base, hill_l)

    # 5. Rust/amber inner animal form
    rust_l = layer(); rd = ImageDraw.Draw(rust_l)
    rd.ellipse([(140, 250), (380, 460)], fill=(192, 78, 32, 195))
    base = comp(base, rust_l)

    # 6. Star scatter (night sky, jewel-like)
    star_l = layer(); std = ImageDraw.Draw(star_l)
    for _ in range(22):
        x = rng.randint(580, 1180)
        y = rng.randint(20, 290)
        r = rng.randint(1, 3)
        std.ellipse([(x - r, y - r), (x + r, y + r)], fill=(242, 232, 212, 175))
    base = comp(base, star_l)

    return base


def img_kandinsky_20251124():
    """Wassily Kandinsky — bold composition, flagship model launch theme."""
    base = Image.new("RGB", (W, H), (16, 30, 66))

    grid_l = layer()
    gd = ImageDraw.Draw(grid_l)
    for offset in range(-H, W + H, 90):
        gd.line([(offset, 0), (offset + H, H)], fill=(255, 255, 255, 16), width=1)
    base = comp(base, grid_l)

    shapes_l = layer()
    sd = ImageDraw.Draw(shapes_l)
    sd.ellipse([(420, 120), (780, 480)], outline=(245, 198, 28, 240), width=8)
    sd.ellipse([(500, 200), (700, 400)], fill=(215, 35, 50, 210))
    sd.polygon([(620, 60), (940, 300), (620, 300)], fill=(30, 120, 210, 190), outline=(0, 0, 0, 200), width=3)
    sd.polygon([(150, 480), (330, 380), (300, 520)], fill=(240, 180, 30, 200))
    sd.line([(120, 520), (1080, 100)], fill=(255, 255, 255, 180), width=4)
    base = comp(base, shapes_l)
    return base


def img_lissitzky_20251125():
    """El Lissitzky — bars — desktop app / developer tooling theme."""
    base = Image.new("RGB", (W, H), (236, 232, 222))
    bars_l = layer(); bd = ImageDraw.Draw(bars_l)
    bd.rectangle([(120, 420), (1080, 470)], fill=(20, 20, 20, 255))
    bd.polygon([(200, 420), (860, 160), (900, 200), (240, 460)], fill=(200, 30, 40, 235))
    bd.rectangle([(660, 80), (700, 420)], fill=(20, 20, 20, 255))
    bd.rectangle([(760, 80), (800, 420)], fill=(30, 90, 200, 235))
    base = comp(base, bars_l)
    return base


def img_malevich_20251126():
    """Kazimir Malevich — tilted shapes — congressional scrutiny theme."""
    base = Image.new("RGB", (W, H), (236, 229, 212))
    shapes_l = layer(); sd = ImageDraw.Draw(shapes_l)
    sd.polygon([(160, 470), (720, 390), (780, 480), (210, 570)], fill=(20, 20, 20, 255))
    sd.rectangle([(540, 100), (770, 420)], fill=(200, 30, 40, 235))
    sd.ellipse([(180, 130), (340, 290)], fill=(30, 70, 160, 220))
    base = comp(base, shapes_l)
    return base


def img_franz_marc_20251127():
    """Franz Marc — jewel-toned, stylised organic forms — Africa education theme."""
    base = Image.new("RGB", (W, H), (18, 42, 105))
    fl = layer(); fd = ImageDraw.Draw(fl)
    fd.polygon([(0, 420), (300, 280), (600, 350), (900, 240), (1200, 320), (1200, 630), (0, 630)],
               fill=(22, 140, 90, 230))
    base = comp(base, fl)
    sl = layer(); sd = ImageDraw.Draw(sl)
    sd.polygon([(0, 500), (200, 380), (500, 440), (800, 360), (1100, 430), (1200, 400),
                (1200, 630), (0, 630)], fill=(18, 110, 130, 200))
    base = comp(base, sl)
    sun_l = layer(); sund = ImageDraw.Draw(sun_l)
    sund.ellipse([(880, 100), (1040, 260)], fill=(235, 190, 40, 220))
    base = comp(base, sun_l)
    star_l = layer(); std = ImageDraw.Draw(star_l)
    for _ in range(14):
        x = rng.randint(60, 1140); y = rng.randint(30, 220)
        std.ellipse([(x - 2, y - 2), (x + 2, y + 2)], fill=(240, 240, 230, 190))
    base = comp(base, star_l)
    return base


def img_balla_20251128():
    """Giacomo Balla Futurism — cost/effort speed theme."""
    base = Image.new("RGB", (W, H), (10, 10, 18))
    vp = (200, 315)
    colours = [
        (230, 60, 40, 200), (240, 180, 0, 190), (40, 120, 220, 190),
        (180, 40, 200, 160), (40, 200, 100, 160), (230, 60, 40, 140),
        (240, 180, 0, 140), (40, 120, 220, 140),
    ]
    angles = [i * (360 / len(colours)) for i in range(len(colours))]
    plane_l = layer(); pd = ImageDraw.Draw(plane_l)
    for col, ang in zip(colours, angles):
        rad = math.radians(ang)
        ex = int(vp[0] + 1400 * math.cos(rad))
        ey = int(vp[1] + 1400 * math.sin(rad))
        rad2 = math.radians(ang + 360 / len(colours))
        ex2 = int(vp[0] + 1400 * math.cos(rad2))
        ey2 = int(vp[1] + 1400 * math.sin(rad2))
        pd.polygon([vp, (ex, ey), (ex2, ey2)], fill=col)
    base = comp(base, plane_l)
    line_l = layer(); ld = ImageDraw.Draw(line_l)
    for i in range(6):
        y = 100 + i * 80
        ld.line([(vp[0], y), (1150, y - 40)], fill=(255, 255, 255, 90), width=2)
    base = comp(base, line_l)
    return base


def img_moholy_20251129():
    """László Moholy-Nagy Bauhaus — benchmark transparency theme."""
    base = Image.new("RGB", (W, H), (252, 250, 245))
    circles = [(300, 315, 240, (220, 80, 30)), (700, 315, 200, (30, 80, 200)),
               (1000, 200, 160, (220, 180, 20)), (500, 450, 140, (40, 160, 100))]
    for cx, cy, r, col in circles:
        for opacity in [40, 80, 150]:
            cl = layer(); ImageDraw.Draw(cl).ellipse([(cx - r, cy - r), (cx + r, cy + r)], fill=(*col, opacity), outline=(*col, 220), width=4); base = comp(base, cl)
    rects = [(50, 100, 300, 350, (30, 80, 200)), (800, 200, 1100, 500, (220, 80, 30))]
    for x0, y0, x1, y1, col in rects:
        rl = layer(); ImageDraw.Draw(rl).rectangle([(x0, y0), (x1, y1)], fill=(*col, 60), outline=(*col, 200), width=5); base = comp(base, rl)
    ll = layer(); ld = ImageDraw.Draw(ll)
    ld.line([(0, 315), (W, 315)], fill=(0, 0, 0, 180), width=3)
    ld.line([(600, 0), (600, H)], fill=(0, 0, 0, 180), width=3)
    base = comp(base, ll)
    return base


def img_leger_20251130():
    """Fernand Léger — mechanical outlines — infrastructure investment theme."""
    base = Image.new("RGB", (W, H), (20, 20, 22))
    shapes_l = layer(); sd = ImageDraw.Draw(shapes_l)
    sd.rectangle([(160, 150), (440, 440)], outline=(230, 60, 40, 240), width=10)
    sd.ellipse([(540, 180), (790, 430)], outline=(240, 200, 30, 240), width=10)
    sd.rectangle([(860, 190), (1080, 420)], outline=(40, 130, 220, 240), width=8)
    sd.rectangle([(340, 480), (760, 520)], fill=(240, 200, 30, 220))
    base = comp(base, shapes_l)
    return base


def img_leger_20260808():
    """Fernand Léger — mechanical outlines + flat primaries — budget controls / spend limits theme."""
    base = Image.new("RGB", (W, H), (18, 18, 20))  # near-black bg

    # 1. Large industrial cylinder (left) — red outline
    cyl_l = layer(); cd = ImageDraw.Draw(cyl_l)
    cd.ellipse([(60, 120), (340, 380)], outline=(230, 60, 40, 240), width=10)
    cd.rectangle([(60, 250), (340, 480)], outline=(230, 60, 40, 200), width=8)
    cd.ellipse([(60, 360), (340, 480)], fill=(230, 60, 40, 35), outline=(230, 60, 40, 180), width=6)
    base = comp(base, cyl_l)

    # 2. Central dial / gauge (yellow rectangle + hollow circle + crosshairs)
    gear_l = layer(); gd = ImageDraw.Draw(gear_l)
    gd.rectangle([(430, 100), (780, 520)], fill=(240, 195, 30, 40), outline=(240, 195, 30, 240), width=10)
    gd.ellipse([(530, 200), (680, 420)], fill=(18, 18, 20, 255), outline=(240, 195, 30, 220), width=8)
    gd.line([(605, 160), (605, 460)], fill=(240, 195, 30, 180), width=4)
    gd.line([(440, 310), (770, 310)], fill=(240, 195, 30, 180), width=4)
    base = comp(base, gear_l)

    # 3. Right mechanical block (blue) with grid interior
    block_l = layer(); bd = ImageDraw.Draw(block_l)
    bd.rectangle([(850, 160), (1120, 470)], outline=(40, 130, 220, 240), width=10)
    bd.rectangle([(900, 220), (1070, 410)], fill=(40, 130, 220, 35), outline=(40, 130, 220, 180), width=6)
    for yi in range(3):
        y = 280 + yi * 50
        bd.line([(900, y), (1070, y)], fill=(40, 130, 220, 120), width=2)
    for xi in range(2):
        x = 970 + xi * 50
        bd.line([(x, 220), (x, 410)], fill=(40, 130, 220, 120), width=2)
    base = comp(base, block_l)

    # 4. Connecting pipes between shapes
    pipes_l = layer(); pd = ImageDraw.Draw(pipes_l)
    pd.rectangle([(340, 295), (430, 325)], fill=(255, 255, 255, 50), outline=(255, 255, 255, 150), width=3)
    pd.rectangle([(780, 295), (850, 325)], fill=(255, 255, 255, 50), outline=(255, 255, 255, 150), width=3)
    base = comp(base, pipes_l)

    # 5. Rivet dots at shape corners (industrial detail)
    rivet_l = layer(); rd = ImageDraw.Draw(rivet_l)
    rivets = [
        (70, 130), (330, 130), (70, 370), (330, 370),
        (440, 110), (770, 110), (440, 520), (770, 520),
        (860, 170), (1110, 170), (860, 460), (1110, 460),
    ]
    for (rx, ry) in rivets:
        rd.ellipse([(rx - 6, ry - 6), (rx + 6, ry + 6)], fill=(200, 200, 200, 200), outline=(80, 80, 80, 255), width=2)
    base = comp(base, rivet_l)

    return base


def img_malevich_20260809():
    """Kazimir Malevich — cream bg, bold tilted geometric shapes — security / DLP / absolutes theme."""
    base = Image.new("RGB", (W, H), (238, 231, 215))  # warm cream bg

    # 1. Large black parallelogram (barrier / deny gate)
    shapes_l = layer()
    sd = ImageDraw.Draw(shapes_l)
    sd.polygon([(70, 130), (680, 70), (705, 255), (95, 315)], fill=(18, 18, 18, 255))

    # 2. Bold red tilted rectangle (alert / block signal)
    sd.polygon([(720, 60), (960, 80), (950, 330), (710, 310)], fill=(198, 28, 38, 250))

    # 3. Navy tilted square (allow / pass signal)
    sd.polygon([(120, 420), (300, 385), (325, 515), (145, 550)], fill=(22, 48, 128, 248))

    # 4. Narrow yellow band (checkpoint / verdict line)
    sd.polygon([(340, 490), (920, 425), (930, 478), (350, 544)], fill=(218, 176, 28, 242))

    # 5. Small white square (log entry dot)
    sd.polygon([(820, 70), (910, 65), (915, 145), (825, 150)], fill=(252, 252, 248, 220))

    base = comp(base, shapes_l)
    return base


def img_balla_20260810():
    """Giacomo Balla Futurist style — near-black bg, radiating coloured planes, motion lines — auto mode / speed / autonomy theme."""
    img = Image.new("RGB", (W, H), (10, 8, 20))  # near-black bg

    # 1. Radiating planes bursting from left vanishing point (speed lines)
    vp = (80, H // 2)
    planes = [
        ((255, 60, 20), [(80, 315), (W, 0), (W, 120), (80, 315)]),
        ((255, 165, 0), [(80, 315), (W, 110), (W, 240), (80, 315)]),
        ((240, 220, 0), [(80, 315), (W, 225), (W, 355), (80, 315)]),
        ((0, 200, 80),  [(80, 315), (W, 340), (W, 470), (80, 315)]),
        ((0, 140, 255), [(80, 315), (W, 455), (W, 580), (80, 315)]),
        ((160, 0, 255), [(80, 315), (W, 565), (W, 630), (80, 315)]),
    ]
    planes_l = layer()
    pd = ImageDraw.Draw(planes_l)
    for colour, pts in planes:
        pd.polygon(pts, fill=colour + (210,))
    img = comp(img, planes_l)

    # 2. Thin bright motion streaks radiating from VP (Balla speed lines)
    streaks_l = layer()
    sd = ImageDraw.Draw(streaks_l)
    streak_cols = [
        (255, 255, 255), (255, 200, 60), (100, 220, 255),
        (255, 80, 40),   (180, 255, 80), (200, 100, 255),
    ]
    for i, col in enumerate(streak_cols):
        frac = (i + 0.5) / len(streak_cols)
        y_end = int(frac * H)
        sd.line([vp, (W, y_end)], fill=col + (180,), width=2)
    img = comp(img, streaks_l)

    # 3. Overlapping translucent speed arcs (motion blur effect)
    arcs_l = layer()
    ad = ImageDraw.Draw(arcs_l)
    arc_data = [
        ((-60, 130, 400, 500), (255, 120, 0, 90), 14),
        ((-100, 80, 500, 560), (255, 220, 0, 70), 10),
        ((-40, 160, 320, 480), (0, 180, 255, 80), 8),
        ((-80, 100, 420, 530), (200, 0, 255, 60), 6),
    ]
    for bbox, fill, width in arc_data:
        ad.arc(bbox, start=300, end=60, fill=fill, width=width)
    img = comp(img, arcs_l)

    # 4. Diagonal dark band at bottom (ground plane / stability)
    ground_l = layer()
    gd = ImageDraw.Draw(ground_l)
    gd.polygon([(0, 530), (W, 490), (W, H), (0, H)], fill=(6, 4, 14, 200))
    img = comp(img, ground_l)

    return img


def img_mondrian_20260811():
    """Piet Mondrian grid — government structure / compliance framework theme."""
    base = Image.new("RGB", (W, H), (240, 236, 224))

    # 1. Primary grid lines (thick black)
    grid_l = layer()
    gd = ImageDraw.Draw(grid_l)
    gd.line([(310, 0), (310, H)], fill=(20, 20, 20, 255), width=8)
    gd.line([(760, 0), (760, H)], fill=(20, 20, 20, 255), width=6)
    gd.line([(0, 210), (W, 210)], fill=(20, 20, 20, 255), width=8)
    gd.line([(0, 490), (W, 490)], fill=(20, 20, 20, 255), width=5)
    gd.line([(0, 350), (310, 350)], fill=(20, 20, 20, 255), width=4)
    gd.line([(760, 340), (W, 340)], fill=(20, 20, 20, 255), width=4)
    base = comp(base, grid_l)

    # 2. Colour rectangle fills
    fill_l = layer()
    fd = ImageDraw.Draw(fill_l)
    # Red: top-left
    fd.rectangle([(0, 0), (310, 210)], fill=(205, 35, 42, 230))
    # Blue: bottom-right large block
    fd.rectangle([(760, 490), (W, H)], fill=(28, 68, 186, 230))
    # Yellow: mid-right band
    fd.rectangle([(760, 210), (W, 340)], fill=(228, 193, 28, 215))
    # Smaller red accent: bottom-left
    fd.rectangle([(0, 490), (310, H)], fill=(205, 35, 42, 180))
    # Blue accent: top-right strip
    fd.rectangle([(760, 0), (W, 210)], fill=(28, 68, 186, 160))
    base = comp(base, fill_l)

    return base


def img_seurat_20260812():
    """Georges Seurat pointillist style — compliance, data auditing, silicon precision theme."""
    base = Image.new("RGB", (W, H), (18, 24, 52))   # deep navy bg

    draw = ImageDraw.Draw(base)

    # 1. Background dot field — low-saturation fine scatter
    for _ in range(4000):
        x = rng.randint(0, W)
        y = rng.randint(0, H)
        r = rng.randint(1, 2)
        val = rng.randint(25, 65)
        draw.ellipse([(x-r, y-r), (x+r, y+r)], fill=(val, val+8, val+28))

    # 2. Three luminous disc forms (compliance audit nodes)
    centers = [(240, 200), (600, 330), (980, 190)]
    palettes = [
        [(220, 70, 40), (255, 130, 60), (255, 200, 130), (255, 240, 210)],
        [(40, 100, 230), (80, 160, 255), (140, 210, 255), (210, 235, 255)],
        [(50, 190, 100), (90, 225, 120), (150, 250, 160), (215, 255, 215)],
    ]
    for (cx, cy), pal in zip(centers, palettes):
        for radius, col in zip([100, 68, 40, 18], pal):
            nl = layer()
            nd = ImageDraw.Draw(nl)
            for _ in range(700):
                angle = rng.uniform(0, 2 * math.pi)
                dist = rng.uniform(0, radius)
                dx = int(cx + dist * math.cos(angle))
                dy = int(cy + dist * math.sin(angle))
                dr = rng.randint(1, 4)
                alpha = int(200 * (1 - dist / radius))
                nd.ellipse([(dx-dr, dy-dr), (dx+dr, dy+dr)],
                           fill=(col[0], col[1], col[2], alpha))
            base = comp(base, nl)

    # 3. Data-stream arcs between nodes
    pairs = [(0, 1), (1, 2), (0, 2)]
    arc_cols = [(255, 150, 50), (100, 190, 255), (140, 255, 150)]
    for idx, (i, j) in enumerate(pairs):
        ax, ay = centers[i]
        bx, by = centers[j]
        al = layer()
        ad = ImageDraw.Draw(al)
        col = arc_cols[idx]
        for t_i in range(220):
            t = t_i / 219
            mx = ax + (bx - ax) * t
            my = ay + (by - ay) * t - 70 * math.sin(math.pi * t)
            dr = rng.randint(2, 5)
            alpha = int(210 * math.sin(math.pi * t))
            ad.ellipse([(mx-dr, my-dr), (mx+dr, my+dr)],
                       fill=(col[0], col[1], col[2], alpha))
        base = comp(base, al)

    # 4. Lower half — dense silicon-grid dot matrix in spectral colours
    spectral = [
        (255, 60, 60), (255, 140, 0), (230, 220, 0),
        (60, 220, 90), (60, 160, 255), (190, 90, 255),
    ]
    fl = layer()
    fd = ImageDraw.Draw(fl)
    for _ in range(2500):
        x = rng.randint(0, W)
        y = rng.randint(320, H)
        col = rng.choice(spectral)
        r = rng.randint(1, 3)
        alpha = rng.randint(40, 130)
        fd.ellipse([(x-r, y-r), (x+r, y+r)], fill=(col[0], col[1], col[2], alpha))
    base = comp(base, fl)

    return base


def img_rothko_20260813():
    """Mark Rothko colour field — SSE keepalives and sustained agentic depth theme."""
    # Deep charcoal background — sense of sustained presence
    base = Image.new("RGB", (W, H), (22, 18, 28))

    def soft_band(img, y0, y1, colour, feather=65):
        """Draw a soft-edged Rothko colour band with luminous feathered edges."""
        bl = layer()
        bd = ImageDraw.Draw(bl)
        r, g, b = colour
        # Solid core
        bd.rectangle([(70, y0 + feather), (W - 70, y1 - feather)], fill=(r, g, b, 215))
        # Feathered top edge
        for i in range(feather):
            alpha = int(190 * (i / feather))
            bd.rectangle([(70 + i, y0 + i), (W - 70 - i, y0 + i + 1)], fill=(r, g, b, alpha))
        # Feathered bottom edge
        for i in range(feather):
            alpha = int(190 * ((feather - i) / feather))
            bd.rectangle([(70 + i, y1 - i - 1), (W - 70 - i, y1 - i)], fill=(r, g, b, alpha))
        return comp(img, bl)

    # Top band — deep forest green: the persistent connection, keepalive signal
    base = soft_band(base, 30, 235, (18, 88, 52), feather=60)

    # Middle band — warm amber-gold: the active intelligence sustained across the pause
    base = soft_band(base, 210, 430, (188, 118, 28), feather=72)

    # Bottom band — deep indigo-slate: the infrastructure layer, the network beneath
    base = soft_band(base, 400, 600, (32, 48, 108), feather=58)

    # Luminous inner glow on middle band — the moment of sustained brightness
    gl = layer()
    gd = ImageDraw.Draw(gl)
    for i in range(48):
        alpha = int(65 * (1 - i / 48))
        gd.rectangle([(190 + i, 268 + i), (W - 190 - i, 378 - i)], fill=(245, 195, 70, alpha))
    base = comp(base, gl)

    # Subtle green glow at top band core — the keepalive pulse
    tg = layer()
    tgd = ImageDraw.Draw(tg)
    for i in range(30):
        alpha = int(35 * (1 - i / 30))
        tgd.rectangle([(120 + i, 95 + i), (W - 120 - i, 165 - i)], fill=(80, 210, 130, alpha))
    base = comp(base, tg)

    return base


def img_klee_20260814():
    """Paul Klee colour-grid style — subagent forking and branching multi-agent networks theme."""
    # Warm dark background
    base = Image.new("RGB", (W, H), (30, 22, 14))

    # 1. Colour-field grid cells — a dense mosaic of warm-to-cool hues
    grid_l = layer()
    gd = ImageDraw.Draw(grid_l)
    cols = 16
    rows = 9
    cw = W // cols
    ch = H // rows
    palette = [
        (218, 82, 36),  (225, 130, 45), (210, 175, 55), (170, 205, 65),
        (90,  200, 110),(50,  170, 180),(45,  115, 215),(70,  68, 205),
        (115, 50, 195), (165, 58, 185),(205, 68, 145),(218, 80, 90),
        (222, 105, 55), (215, 150, 50),(195, 185, 60),(145, 210, 70),
    ]
    for ci in range(cols):
        base_col = palette[ci % len(palette)]
        for ri in range(rows):
            brightness = int(110 + rng.randint(0, 70) - ri * 7)
            brightness = max(55, min(215, brightness))
            cell_col = tuple(min(255, int(c * brightness / 175)) for c in base_col)
            x0, y0 = ci * cw, ri * ch
            x1, y1 = x0 + cw - 2, y0 + ch - 2
            gd.rectangle([(x0, y0), (x1, y1)], fill=(cell_col[0], cell_col[1], cell_col[2], 205))
    base = comp(base, grid_l)

    # 2. Dark grid lines — the structural skeleton of the cell network
    lines_l = layer()
    ld = ImageDraw.Draw(lines_l)
    for ci in range(cols + 1):
        ld.line([(ci * cw, 0), (ci * cw, H)], fill=(18, 12, 6, 230), width=3)
    for ri in range(rows + 1):
        ld.line([(0, ri * ch), (W, ri * ch)], fill=(18, 12, 6, 230), width=3)
    base = comp(base, lines_l)

    # 3. Parent node (large circle) and forked child nodes — the fork topology
    nodes_l = layer()
    nd = ImageDraw.Draw(nodes_l)
    # Parent node — centre-left
    parent = (4 * cw, 4 * ch)
    nd.ellipse([(parent[0]-18, parent[1]-18), (parent[0]+18, parent[1]+18)],
               fill=(255, 255, 255, 240), outline=(18, 12, 6, 255), width=3)
    # Branch lines from parent to children
    children = [
        (8 * cw, 2 * ch),
        (8 * cw, 4 * ch),
        (8 * cw, 6 * ch),
    ]
    branch_l = layer()
    bd2 = ImageDraw.Draw(branch_l)
    mid_x = 6 * cw
    bd2.line([parent, (mid_x, parent[1])], fill=(255, 255, 255, 180), width=4)
    bd2.line([(mid_x, 2 * ch), (mid_x, 6 * ch)], fill=(255, 255, 255, 140), width=3)
    for cx, cy in children:
        bd2.line([(mid_x, cy), (cx, cy)], fill=(255, 255, 255, 160), width=3)
    base = comp(base, branch_l)
    for cx, cy in children:
        nd.ellipse([(cx-13, cy-13), (cx+13, cy+13)],
                   fill=(255, 255, 255, 220), outline=(18, 12, 6, 255), width=2)
    # Grand-children from child 2 — a second fork level
    grandchildren = [(12 * cw, 3 * ch), (12 * cw, 5 * ch)]
    branch2_l = layer()
    bd3 = ImageDraw.Draw(branch2_l)
    mid2_x = 10 * cw
    child2 = children[1]
    bd3.line([child2, (mid2_x, child2[1])], fill=(255, 255, 255, 130), width=2)
    bd3.line([(mid2_x, 3 * ch), (mid2_x, 5 * ch)], fill=(255, 255, 255, 100), width=2)
    for gx, gy in grandchildren:
        bd3.line([(mid2_x, gy), (gx, gy)], fill=(255, 255, 255, 120), width=2)
    base = comp(base, branch2_l)
    for gx, gy in grandchildren:
        nd.ellipse([(gx-9, gy-9), (gx+9, gy+9)],
                   fill=(255, 240, 200, 200), outline=(18, 12, 6, 255), width=2)
    base = comp(base, nodes_l)

    # 4. Scattered small accent dots — cache tokens flowing through the network
    dots_l = layer()
    dd = ImageDraw.Draw(dots_l)
    accent_cols = [(255, 200, 100), (180, 255, 180), (150, 200, 255), (255, 150, 150)]
    for _ in range(60):
        dx = rng.randint(0, W)
        dy = rng.randint(0, H)
        dr = rng.randint(2, 5)
        dc = accent_cols[rng.randint(0, len(accent_cols) - 1)]
        dd.ellipse([(dx - dr, dy - dr), (dx + dr, dy + dr)], fill=(dc[0], dc[1], dc[2], 140))
    base = comp(base, dots_l)

    return base


def img_moholy_20260815():
    """László Moholy-Nagy (Bauhaus) — overlapping transparent geometry — risk transparency theme."""
    base = Image.new("RGB", (W, H), (248, 246, 240))

    # 1. Large overlapping transparent rectangles — structural disclosure layers
    rect_l = layer()
    rd = ImageDraw.Draw(rect_l)
    rects = [
        (60,  80,  560, 420, (30,  110, 190, 110)),
        (340, 200, 860, 560, (200, 50,  50,  100)),
        (500, 40,  1000, 360, (40,  160, 100, 90)),
        (150, 310, 700, 590, (200, 150, 20,  80)),
    ]
    for (x1, y1, x2, y2, col) in rects:
        rd.rectangle([(x1, y1), (x2, y2)], fill=col, outline=(20, 20, 20, 180), width=3)
    base = comp(base, rect_l)

    # 2. Overlapping transparent circles — information rings / probability bands
    circ_l = layer()
    cd = ImageDraw.Draw(circ_l)
    circles = [
        (300, 300, 200, (30, 80, 200, 90)),
        (600, 220, 160, (210, 60, 30, 80)),
        (820, 390, 140, (40, 150, 90, 85)),
        (480, 480, 110, (180, 130, 20, 95)),
    ]
    for (cx, cy, r, col) in circles:
        cd.ellipse([(cx - r, cy - r), (cx + r, cy + r)], fill=col, outline=(20, 20, 20, 200), width=2)
    base = comp(base, circ_l)

    # 3. Thin black structural lines crossing the composition — Bauhaus grid scaffold
    line_l = layer()
    ld = ImageDraw.Draw(line_l)
    lines = [
        [(0, 200), (W, 200)],
        [(0, 430), (W, 430)],
        [(380, 0), (380, H)],
        [(720, 0), (720, H)],
        [(80, 0), (500, H)],
        [(900, 0), (500, H)],
    ]
    for pts in lines:
        ld.line(pts, fill=(20, 20, 20, 160), width=2)
    base = comp(base, line_l)

    # 4. Small primary-colour accent dots — data points / risk indicators
    dot_l = layer()
    dd = ImageDraw.Draw(dot_l)
    accent = [(210, 30, 40, 200), (30, 100, 200, 200), (220, 190, 20, 200), (20, 150, 80, 200)]
    for _ in range(40):
        dx = rng.randint(50, W - 50)
        dy = rng.randint(50, H - 50)
        dr = rng.randint(4, 10)
        dc = accent[rng.randint(0, len(accent) - 1)]
        dd.ellipse([(dx - dr, dy - dr), (dx + dr, dy + dr)], fill=dc)
    base = comp(base, dot_l)

    return base


def img_kandinsky_20260816():
    """Wassily Kandinsky — bold primaries, diagonal grid — multiagent collision / turf war theme."""
    base = Image.new("RGB", (W, H), (12, 22, 52))

    # 1. Diagonal grid (signature Kandinsky construction — represents interconnected agent topology)
    grid_l = layer()
    gd = ImageDraw.Draw(grid_l)
    for offset in range(-H, W + H, 75):
        gd.line([(offset, 0), (offset + H, H)], fill=(255, 255, 255, 16), width=1)
    for offset in range(W + H, -H, -75):
        gd.line([(offset, 0), (offset - H, H)], fill=(255, 255, 255, 10), width=1)
    base = comp(base, grid_l)

    # 2. Three large bold agent-circles (representing three colliding agents)
    circles_l = layer()
    cd = ImageDraw.Draw(circles_l)
    # Agent 1 — red (aggressive)
    cd.ellipse([(80, 80), (420, 420)], fill=(210, 35, 48, 200))
    # Agent 2 — prussian blue (structural)
    cd.ellipse([(400, 200), (740, 540)], fill=(28, 98, 210, 195))
    # Agent 3 — gold (competitive)
    cd.ellipse([(720, 60), (1060, 400)], fill=(220, 170, 20, 185))
    base = comp(base, circles_l)

    # 3. Crossing conflict lines (representing sabotage vectors between agents)
    conflict_l = layer()
    fld = ImageDraw.Draw(conflict_l)
    # Red → Blue conflict
    fld.line([(250, 250), (570, 370)], fill=(255, 255, 255, 210), width=6)
    # Blue → Gold conflict
    fld.line([(570, 370), (890, 230)], fill=(255, 255, 255, 210), width=6)
    # Red → Gold cross-conflict
    fld.line([(250, 250), (890, 230)], fill=(255, 80, 80, 150), width=3)
    # Arrow-head marks at intersections
    fld.ellipse([(560, 360), (580, 380)], fill=(255, 255, 255, 230))
    base = comp(base, conflict_l)

    # 4. Triangles (Kandinsky's geometric tension markers — malware propagation shapes)
    tri_l = layer()
    td = ImageDraw.Draw(tri_l)
    # White sharp triangle (forward aggression)
    td.polygon([(1050, 450), (1160, 290), (1170, 600)], fill=(240, 240, 240, 180))
    # Small red triangle (replication marker)
    td.polygon([(60, 520), (160, 430), (200, 570)], fill=(230, 60, 50, 200))
    base = comp(base, tri_l)

    # 5. Arc scatter (Kandinsky's tick / arc motif — representing attempted truces)
    arcs_l = layer()
    ad = ImageDraw.Draw(arcs_l)
    arc_defs = [(200, 540, 55, 10, 140), (980, 500, 70, 200, 330), (580, 120, 45, 0, 180), (100, 300, 38, 240, 360)]
    for (ax, ay, ar, a1, a2) in arc_defs:
        ad.arc([(ax - ar, ay - ar), (ax + ar, ay + ar)], start=a1, end=a2, fill=(255, 240, 200, 170), width=4)
    base = comp(base, arcs_l)

    # 6. Small dot scatter (noise / entropy from malware replication)
    dot_l = layer()
    dd = ImageDraw.Draw(dot_l)
    dot_colors = [(255, 220, 60, 180), (80, 200, 255, 160), (255, 100, 80, 150), (200, 255, 120, 140)]
    for _ in range(55):
        dx = rng.randint(30, W - 30)
        dy = rng.randint(30, H - 30)
        dr = rng.randint(2, 6)
        dc = dot_colors[rng.randint(0, len(dot_colors) - 1)]
        dd.ellipse([(dx - dr, dy - dr), (dx + dr, dy + dr)], fill=dc)
    base = comp(base, dot_l)

    return base


def img_calder_20260817():
    """Alexander Calder — flat primary shapes on thin black armature — M&A deals and alignment audits theme."""
    base = Image.new("RGB", (W, H), (248, 246, 242))  # warm off-white Calder canvas

    # 1. Main mobile armature — three tiers representing deals and audit layers
    arm_l = layer(); ad = ImageDraw.Draw(arm_l)
    # Top horizontal spine
    ad.line([(120, 100), (1080, 100)], fill=(18, 18, 18, 240), width=5)
    # Central drop from spine midpoint
    ad.line([(600, 100), (600, 240)], fill=(18, 18, 18, 230), width=4)
    # Second-tier horizontal bar
    ad.line([(280, 240), (920, 240)], fill=(18, 18, 18, 225), width=4)
    # Left drop from second-tier
    ad.line([(280, 240), (280, 400)], fill=(18, 18, 18, 210), width=3)
    # Right drop from second-tier
    ad.line([(920, 240), (920, 380)], fill=(18, 18, 18, 210), width=3)
    # Far-left arm from spine
    ad.line([(120, 100), (120, 220)], fill=(18, 18, 18, 200), width=3)
    ad.line([(60, 220), (230, 220)], fill=(18, 18, 18, 195), width=3)
    ad.line([(60, 220), (60, 370)], fill=(18, 18, 18, 185), width=2)
    ad.line([(230, 220), (230, 350)], fill=(18, 18, 18, 185), width=2)
    # Far-right arm from spine
    ad.line([(1080, 100), (1080, 210)], fill=(18, 18, 18, 200), width=3)
    ad.line([(980, 210), (1080, 210)], fill=(18, 18, 18, 195), width=3)
    ad.line([(980, 210), (980, 360)], fill=(18, 18, 18, 180), width=2)
    base = comp(base, arm_l)

    # 2. Bold primary flat shapes — each representing a deal or audit node
    shapes_data = [
        # Large red disc — Decart acquisition (largest shape = biggest deal)
        ("ellipse", [(460, 20),  (740, 190)],  (210, 28, 40, 250),  (18, 18, 18, 255), 4),
        # Blue elongated oval — Riot data centre deal
        ("ellipse", [(155, 150), (415, 320)],  (26, 82, 205, 240),  (18, 18, 18, 255), 4),
        # Yellow disc — AuditBench / alignment research (right side)
        ("ellipse", [(870, 130), (1140, 290)], (240, 195, 10, 235), (18, 18, 18, 255), 4),
        # Red elongated shape — left execution sandbox (Decart integration)
        ("ellipse", [(175, 310), (385, 480)],  (210, 28, 40, 225),  (18, 18, 18, 255), 4),
        # Blue disc — right audit probe node
        ("ellipse", [(795, 295), (1055, 475)], (26, 82, 205, 220),  (18, 18, 18, 255), 4),
        # Small yellow — far-left sub-node
        ("ellipse", [(20,  275), (140, 390)],  (240, 195, 10, 215), (18, 18, 18, 255), 3),
        # Small red — far-left lower
        ("ellipse", [(145, 270), (265, 380)],  (210, 28, 40, 205),  (18, 18, 18, 255), 3),
        # Small blue — far-right sub-node
        ("ellipse", [(940, 270), (1080, 380)], (26, 82, 205, 210),  (18, 18, 18, 255), 3),
    ]
    for kind, bbox, fill, outline, lw in shapes_data:
        sl = layer(); sd = ImageDraw.Draw(sl)
        sd.ellipse(bbox, fill=fill, outline=outline, width=lw)
        base = comp(base, sl)

    # 3. Black pivot dots at all balance/junction points
    dots_l = layer(); dd = ImageDraw.Draw(dots_l)
    pivots = [
        (120, 100), (600, 100), (1080, 100),
        (280, 240), (600, 240), (920, 240),
        (120, 220), (60, 220), (230, 220),
        (1080, 210), (980, 210),
    ]
    for px, py in pivots:
        dd.ellipse([(px - 7, py - 7), (px + 7, py + 7)], fill=(18, 18, 18, 255))
    base = comp(base, dots_l)

    # 4. Ground line and hanging weight dots at the bottom of each drop
    ground_l = layer(); gd = ImageDraw.Draw(ground_l)
    ground_l2 = layer(); gd2 = ImageDraw.Draw(ground_l2)
    weights = [(280, 400), (920, 380), (60, 370), (230, 350), (980, 360)]
    weight_fills = [
        (210, 28, 40, 230), (26, 82, 205, 225),
        (240, 195, 10, 215), (210, 28, 40, 200), (26, 82, 205, 200),
    ]
    for (wx, wy), wfill in zip(weights, weight_fills):
        gd.ellipse([(wx - 22, wy - 22), (wx + 22, wy + 22)], fill=wfill, outline=(18, 18, 18, 255), width=3)
    base = comp(base, ground_l)

    # 5. Light background texture — faint diagonal pencil strokes (Calder canvas grain)
    grain_l = layer(); grd = ImageDraw.Draw(grain_l)
    for i in range(0, W + H, 90):
        grd.line([(i, 0), (0, i)], fill=(180, 170, 155, 18), width=1)
        grd.line([(W - i, H), (W, H - i)], fill=(180, 170, 155, 12), width=1)
    base = comp(base, grain_l)

    return base


def img_delaunay_20260818():
    """Robert Delaunay — overlapping spectral-ring discs — revenue surge / IPO valuation theme."""
    base = Image.new("RGB", (W, H), (4, 6, 18))  # deep near-black bg

    # 1. Five large overlapping spectral-ring disc clusters — each ring = valuation layer
    spectral = [
        (220, 40,  20),   # crimson
        (215, 120,  0),   # amber
        (195, 200,  0),   # chartreuse
        (0,  175,  80),   # emerald
        (0,  120, 215),   # cobalt
        (100,  0, 215),   # violet
    ]
    disc_centres = [
        (230, 200, 230),   # top-left cluster (Riot / revenue)
        (580, 310, 195),   # centre cluster (overall growth)
        (940, 190, 210),   # top-right cluster (IPO valuation)
        (360, 470, 155),   # lower-left (enterprise)
        (820, 470, 170),   # lower-right (SynthID)
    ]
    for cx, cy, maxr in disc_centres:
        for i, col in enumerate(spectral):
            r = maxr - i * (maxr // 7)
            if r < 8:
                break
            rl = layer()
            rd = ImageDraw.Draw(rl)
            alpha = 130 + i * 8
            rd.ellipse([(cx - r, cy - r), (cx + r, cy + r)],
                       fill=(col[0], col[1], col[2], min(alpha, 190)))
            base = comp(base, rl)

    # 2. Thin concentric rings from the centre cluster (signal = growth rippling outward)
    ring_l = layer()
    rnd = ImageDraw.Draw(ring_l)
    for r in range(210, 520, 35):
        rnd.ellipse([(580 - r, 310 - r), (580 + r, 310 + r)],
                    outline=(255, 255, 255, 22), width=1)
    base = comp(base, ring_l)

    # 3. Bold Delaunay arc sweeps (signature arcs framing the composition)
    arc_l = layer()
    ad = ImageDraw.Draw(arc_l)
    ad.arc([(40, 30),  (560, 590)], start=320, end=90,  fill=(255, 255, 200, 50), width=7)
    ad.arc([(640, 20), (1160, 560)], start=140, end=320, fill=(255, 255, 200, 40), width=5)
    ad.arc([(200, 120), (980, 560)], start=200, end=360, fill=(200, 255, 240, 30), width=4)
    base = comp(base, arc_l)

    # 4. Fine star-field scatter (depth / space behind the discs)
    dot_l = layer()
    dd = ImageDraw.Draw(dot_l)
    for _ in range(80):
        x = rng.randint(20, W - 20)
        y = rng.randint(20, H - 20)
        r = rng.randint(1, 4)
        dd.ellipse([(x - r, y - r), (x + r, y + r)], fill=(255, 250, 230, 160))
    base = comp(base, dot_l)

    return base


def img_balla_20260819():
    """Giacomo Balla Futurism — radiating planes, motion lines — developer velocity theme."""
    base = Image.new("RGB", (W, H), (5, 5, 18))  # near-black bg

    # 1. Radiating wedge planes from vanishing point (bottom-left, speed rushing right/up)
    vp = (180, 560)  # vanishing point: lower-left
    plane_tips = [
        (W + 60, -40),
        (W + 60, 120),
        (W + 60, 280),
        (W + 60, 420),
        (W + 60, 580),
        (900, -50),
        (700, -50),
        (500, -50),
        (300, -50),
    ]
    plane_colours = [
        (220, 50,  30,  160),   # crimson
        (230, 130,  0,  145),   # amber
        (200, 210,  0,  140),   # chartreuse
        (0,  195,  80,  155),   # emerald
        (0,  140, 230,  150),   # cobalt
        (130,  0, 230,  140),   # violet
        (220, 60, 160,  135),   # magenta
        (240, 200,  0,  130),   # gold
        (0,  220, 210,  125),   # teal
    ]
    for i, (tx, ty) in enumerate(plane_tips):
        col = plane_colours[i % len(plane_colours)]
        # Each wedge: vp + two slightly spread rays to tip
        spread = 28 + i * 8
        import math as _math
        dx = tx - vp[0]
        dy = ty - vp[1]
        length = _math.hypot(dx, dy) or 1
        perp_x = -dy / length * spread
        perp_y =  dx / length * spread
        poly = [
            vp,
            (tx + perp_x, ty + perp_y),
            (tx - perp_x, ty - perp_y),
        ]
        pl = layer()
        pd = ImageDraw.Draw(pl)
        pd.polygon(poly, fill=col)
        base = comp(base, pl)

    # 2. Bold motion lines (thin arcs sweeping left-to-right at speed)
    ml = layer()
    md = ImageDraw.Draw(ml)
    for i in range(18):
        y_start = 40 + i * 32
        md.arc([(vp[0] - 80, y_start - 220), (vp[0] + 1400, y_start + 220)],
               start=345, end=15,
               fill=(255, 255, 255, 18 + i * 3), width=2)
    base = comp(base, ml)

    # 3. Speed-dot scatter — dense near VP, sparse toward right edge (velocity gradient)
    dl = layer()
    dd = ImageDraw.Draw(dl)
    for _ in range(320):
        # Bias x toward left (near VP)
        x = int(rng.triangular(0, W, 220))
        y = rng.randint(0, H)
        r = rng.randint(1, 3)
        alpha = rng.randint(60, 180)
        hue_choice = rng.choice(plane_colours)
        dd.ellipse([(x - r, y - r), (x + r, y + r)],
                   fill=(hue_choice[0], hue_choice[1], hue_choice[2], alpha))
    base = comp(base, dl)

    # 4. Three bold horizontal speed bars across the mid-section (Futurist signature)
    bl = layer()
    bd = ImageDraw.Draw(bl)
    bar_specs = [
        (210, 215, (220, 60,  30,  90), 14),
        (305, 310, (0,  170, 230,  80), 10),
        (395, 400, (195, 200,  0,  70),  8),
    ]
    for y0, y1, col, _ in bar_specs:
        bd.rectangle([(vp[0] + 60, y0), (W, y1)], fill=col)
    base = comp(base, bl)

    return base


def img_leger_20260820():
    """Fernand Léger — mechanical outlines, flat primaries — S-1 filing / custom silicon / IPO theme."""
    base = Image.new("RGB", (W, H), (14, 14, 18))  # near-black bg

    # 1. Silicon wafer (left) — circular die with hexagonal grid interior
    wafer_l = layer()
    wd = ImageDraw.Draw(wafer_l)
    # Outer wafer ring
    wd.ellipse([(30, 60), (440, 570)], fill=(30, 30, 38, 200), outline=(230, 60, 40, 240), width=9)
    # Inner die grid — horizontal
    for row in range(7):
        y = 120 + row * 65
        wd.line([(60, y), (410, y)], fill=(230, 60, 40, 90), width=2)
    # Inner die grid — vertical
    for col in range(6):
        x = 90 + col * 58
        wd.line([(x, 80), (x, 550)], fill=(230, 60, 40, 90), width=2)
    # Highlight cells (individual die sites)
    cell_cols = [(220, 50, 30, 140), (240, 180, 30, 120), (40, 120, 220, 130), (40, 180, 80, 110)]
    positions = [(120, 140), (240, 205), (178, 335), (295, 405), (145, 470), (350, 270)]
    for i, (cx, cy) in enumerate(positions):
        col = cell_cols[i % len(cell_cols)]
        wd.rectangle([(cx, cy), (cx + 52, cy + 52)], fill=col)
    base = comp(base, wafer_l)

    # 2. Central S-1 document rectangle (yellow outline, inner structure)
    doc_l = layer()
    dd = ImageDraw.Draw(doc_l)
    dd.rectangle([(490, 70), (820, 560)], fill=(240, 190, 30, 28), outline=(240, 190, 30, 240), width=9)
    # Document rule lines (filing text visual metaphor)
    for row in range(9):
        y = 130 + row * 47
        width_var = 270 if row % 3 == 2 else 295
        dd.rectangle([(520, y), (520 + width_var, y + 14)], fill=(240, 190, 30, 55))
    # SEC logo circle
    dd.ellipse([(590, 88), (720, 118)], fill=(240, 190, 30, 80))
    dd.text((617, 88), "SEC", fill=(240, 190, 30, 255), font=fnt(20, bold=True))
    base = comp(base, doc_l)

    # 3. Right exchange tower (blue — Nasdaq / capital markets)
    tower_l = layer()
    td = ImageDraw.Draw(tower_l)
    # Outer frame
    td.rectangle([(870, 80), (1150, 540)], fill=(38, 110, 220, 25), outline=(40, 130, 220, 240), width=9)
    # Three horizontal bands (trading floors / bar chart)
    bars = [(540, 470, 52), (395, 475, 72), (250, 480, 95), (105, 485, 40)]
    for y_bottom, alpha, bar_h in bars:
        td.rectangle([(910, y_bottom - bar_h), (1110, y_bottom)], fill=(40, 130, 220, alpha))
    # Vertical grid
    for xi in range(3):
        x = 940 + xi * 58
        td.line([(x, 90), (x, 540)], fill=(40, 130, 220, 70), width=1)
    # NASDAQ label area
    td.rectangle([(880, 90), (1140, 135)], fill=(40, 130, 220, 100))
    base = comp(base, tower_l)

    # 4. Connecting pipes (L→C and C→R)
    pipes_l = layer()
    pd = ImageDraw.Draw(pipes_l)
    pd.rectangle([(440, 295), (492, 320)], fill=(255, 255, 255, 50), outline=(255, 255, 255, 150), width=3)
    pd.rectangle([(820, 295), (872, 320)], fill=(255, 255, 255, 50), outline=(255, 255, 255, 150), width=3)
    base = comp(base, pipes_l)

    # 5. Rivet dots (Léger industrial signature)
    rivet_l = layer()
    rd = ImageDraw.Draw(rivet_l)
    rivets = [
        (490, 80), (820, 80), (490, 560), (820, 560),
        (870, 90), (1140, 90), (870, 540), (1140, 540),
    ]
    for rx, ry in rivets:
        rd.ellipse([(rx - 6, ry - 6), (rx + 6, ry + 6)], fill=(200, 200, 200, 200), outline=(80, 80, 80, 255), width=2)
    base = comp(base, rivet_l)

    # 6. Fine dot scatter (depth)
    scatter_l = layer()
    sd = ImageDraw.Draw(scatter_l)
    for _ in range(60):
        x = rng.randint(20, W - 20)
        y = rng.randint(20, H - 20)
        r = rng.randint(1, 3)
        sd.ellipse([(x - r, y - r), (x + r, y + r)], fill=(200, 200, 200, 60))
    base = comp(base, scatter_l)

    return base


def img_mondrian_20260821():
    """Piet Mondrian grid — 4D AI Fluency Framework / Claude Academy theme.
    Four quadrants (Delegation, Description, Discernment, Diligence) in primary
    Mondrian colours, thick black dividers, accent strips, and intersection markers.
    """
    base = Image.new("RGB", (W, H), (238, 234, 218))  # warm cream bg

    # 1. Primary grid lines (thick black) — major cross dividing four quadrants
    grid_l = layer()
    gd = ImageDraw.Draw(grid_l)
    # Main vertical spine
    gd.line([(520, 0), (520, H)], fill=(15, 15, 15, 255), width=11)
    # Main horizontal spine
    gd.line([(0, 315), (W, 315)], fill=(15, 15, 15, 255), width=11)
    # Secondary vertical (splits right half)
    gd.line([(860, 0), (860, 315)], fill=(15, 15, 15, 255), width=5)
    # Secondary horizontal (splits left half lower)
    gd.line([(0, 490), (520, 490)], fill=(15, 15, 15, 255), width=5)
    # Sub-divider: top-left inner horizontal
    gd.line([(0, 145), (520, 145)], fill=(15, 15, 15, 255), width=4)
    # Sub-divider: bottom-right inner vertical
    gd.line([(710, 315), (710, H)], fill=(15, 15, 15, 255), width=4)
    base = comp(base, grid_l)

    # 2. Colour rectangle fills — four primary Mondrian colours, one per D
    fill_l = layer()
    fd = ImageDraw.Draw(fill_l)
    # Delegation — red: top-left large block
    fd.rectangle([(0, 145), (520, 315)], fill=(208, 36, 40, 220))
    # Description — blue: top-right large block
    fd.rectangle([(860, 0), (W, 315)], fill=(26, 66, 196, 215))
    # Discernment — yellow: bottom-right main block
    fd.rectangle([(520, 315), (710, H)], fill=(228, 190, 22, 210))
    # Diligence — deep blue accent: bottom-left narrow strip
    fd.rectangle([(0, 490), (520, H)], fill=(26, 66, 196, 165))
    # Red accent: top-left sub-cell
    fd.rectangle([(0, 0), (520, 145)], fill=(208, 36, 40, 130))
    # Yellow accent: top-right upper strip
    fd.rectangle([(520, 0), (860, 315)], fill=(228, 190, 22, 100))
    # Blue accent: bottom-right far block
    fd.rectangle([(710, 315), (W, H)], fill=(26, 66, 196, 185))
    # White inner accent: bottom-left mid panel
    fd.rectangle([(0, 315), (520, 490)], fill=(250, 248, 238, 220))
    base = comp(base, fill_l)

    # 3. Intersection markers — small filled squares where grid lines cross
    marker_l = layer()
    md = ImageDraw.Draw(marker_l)
    intersections = [
        (520, 315), (520, 145), (520, 490),
        (860, 315), (710, 315),
        (0, 145), (0, 490),
    ]
    for ix, iy in intersections:
        half = 10
        md.rectangle([(ix - half, iy - half), (ix + half, iy + half)],
                     fill=(15, 15, 15, 255))
    base = comp(base, marker_l)

    # 4. Fine dot scatter (Mondrian paper texture)
    dot_l = layer()
    dd = ImageDraw.Draw(dot_l)
    for _ in range(90):
        x = rng.randint(10, W - 10)
        y = rng.randint(10, H - 10)
        r = rng.randint(1, 4)
        dd.ellipse([(x - r, y - r), (x + r, y + r)], fill=(15, 15, 15, 45))
    base = comp(base, dot_l)

    return base


def img_lissitzky_20260822():
    """El Lissitzky Constructivism — agent stack GA, developer platform theme.
    White/cream bg, bold red diagonal bar (lower-left to upper-right), heavy
    black structural cross, large red circle upper-left, parallel hatching
    lower-right, geometric punctuation squares.
    """
    base = Image.new("RGB", (W, H), (244, 241, 230))  # cream bg

    # 1. Bold red diagonal bar — lower-left to upper-right (reversed wedge)
    rl = layer()
    rd = ImageDraw.Draw(rl)
    rd.polygon([(0, H), (580, 0), (680, 0), (120, H)], fill=(208, 22, 22, 235))
    base = comp(base, rl)

    # 2. Heavy black horizontal bar — mid-height structural rule
    hl = layer()
    hd = ImageDraw.Draw(hl)
    hd.rectangle([(0, 295), (W, 345)], fill=(15, 15, 15, 255))
    base = comp(base, hl)

    # 3. Heavy black vertical bar — right-side anchor
    vl = layer()
    vd = ImageDraw.Draw(vl)
    vd.rectangle([(820, 0), (875, H)], fill=(15, 15, 15, 255))
    base = comp(base, vl)

    # 4. Large red circle — upper-left focal element (Lissitzky's Proun motif)
    cl = layer()
    cd = ImageDraw.Draw(cl)
    cd.ellipse([(40, 30), (260, 250)], fill=(208, 22, 22, 215))
    base = comp(base, cl)

    # 5. Black hollow square — geometric anchor lower-left (above horizontal bar)
    sql = layer()
    sqd = ImageDraw.Draw(sql)
    sqd.rectangle([(60, 360), (220, 520)], fill=(15, 15, 15, 255))
    sqd.rectangle([(90, 390), (190, 490)], fill=(244, 241, 230, 255))
    base = comp(base, sql)

    # 6. Parallel diagonal lines — upper-right hatching (constructivist tension)
    ll = layer()
    ld = ImageDraw.Draw(ll)
    for i in range(7):
        x_off = i * 52
        ld.line([(920 + x_off, 0), (700 + x_off, 293)], fill=(15, 15, 15, 185), width=4)
    base = comp(base, ll)

    # 7. Red thin accent lines — lower-right echo
    al = layer()
    ad = ImageDraw.Draw(al)
    for i in range(5):
        y_off = i * 32
        ad.line([(880, 360 + y_off), (1180, 420 + y_off)], fill=(208, 22, 22, 160), width=3)
    base = comp(base, al)

    # 8. Small filled black rectangle — top-right structural tab
    tr = layer()
    trd = ImageDraw.Draw(tr)
    trd.rectangle([(950, 30), (1180, 100)], fill=(15, 15, 15, 240))
    base = comp(base, tr)

    return base


def img_malevich_20260823():
    """Kazimir Malevich Suprematism — cybersecurity / Claude Security scanner theme.
    Cream bg, large tilted black shield-like square as anchor, bold red diagonal
    slash (scan beam), navy elongated rectangle (code block), yellow accent bar,
    small scattered geometric fragments suggesting vulnerability findings.
    """
    base = Image.new("RGB", (W, H), (236, 232, 216))  # warm cream

    def rotated_rect(cx, cy, hw, hh, angle_deg):
        rad = math.radians(angle_deg)
        corners = [(-hw, -hh), (hw, -hh), (hw, hh), (-hw, hh)]
        return [(cx + p[0]*math.cos(rad) - p[1]*math.sin(rad),
                 cy + p[0]*math.sin(rad) + p[1]*math.cos(rad)) for p in corners]

    # 1. Large tilted black square — Suprematist anchor / shield metaphor
    bl = layer()
    bd = ImageDraw.Draw(bl)
    bd.polygon(rotated_rect(480, 290, 195, 195, -14), fill=(16, 16, 16, 255))
    base = comp(base, bl)

    # 2. Bold red diagonal slash — scan beam crossing the composition
    rl = layer()
    rd = ImageDraw.Draw(rl)
    rd.polygon([(0, 160), (W, 390), (W, 430), (0, 200)], fill=(208, 28, 28, 230))
    base = comp(base, rl)

    # 3. Navy elongated tilted rectangle — code / codebase block
    nl = layer()
    nd = ImageDraw.Draw(nl)
    nd.polygon(rotated_rect(880, 180, 200, 38, 6), fill=(22, 38, 130, 235))
    base = comp(base, nl)

    # 4. Yellow thin diagonal accent bar — Suprematist energy line
    yl = layer()
    yd = ImageDraw.Draw(yl)
    yd.polygon([(60, 490), (600, 415), (606, 455), (66, 530)], fill=(230, 190, 0, 220))
    base = comp(base, yl)

    # 5. Small black rectangle — upper-right structural tab
    tl = layer()
    td = ImageDraw.Draw(tl)
    td.rectangle([(920, 40), (1140, 110)], fill=(16, 16, 16, 245))
    base = comp(base, tl)

    # 6. Red small square — lower-right punctuation (vulnerability marker)
    vl = layer()
    vd = ImageDraw.Draw(vl)
    vd.polygon(rotated_rect(1060, 470, 55, 55, 18), fill=(208, 28, 28, 220))
    base = comp(base, vl)

    # 7. Cream circle cutout — Suprematist void / negative space
    wl = layer()
    wd = ImageDraw.Draw(wl)
    wd.ellipse([(170, 60), (350, 240)], fill=(236, 232, 216, 245), outline=(16, 16, 16, 200), width=4)
    base = comp(base, wl)

    # 8. Scatter of small geometric fragments — CWE finding dots
    fl = layer()
    fd = ImageDraw.Draw(fl)
    fragments = [
        (740, 80, 18, (16, 16, 16)),
        (800, 500, 14, (208, 28, 28)),
        (160, 390, 12, (22, 38, 130)),
        (1100, 300, 16, (230, 190, 0)),
        (380, 570, 10, (16, 16, 16)),
        (960, 560, 13, (208, 28, 28)),
    ]
    for fx, fy, fr, col in fragments:
        fd.polygon(rotated_rect(fx, fy, fr, fr, 30), fill=(*col, 210))
    base = comp(base, fl)

    return base


def img_moholy_20260825():
    """László Moholy-Nagy (Bauhaus) — transparent overlapping panes — dev tooling / API transparency theme."""
    base = Image.new("RGB", (W, H), (248, 246, 240))

    # 1. Three large transparent vertical panes representing three tools (Claude Code, SDK, Playground)
    panes_l = layer()
    pd = ImageDraw.Draw(panes_l)
    pd.rectangle([(60,  60), (500, 570)], fill=(30, 100, 200,  85), outline=(20, 20, 20, 180), width=3)
    pd.rectangle([(340, 40), (840, 550)], fill=(200, 50,  40,  75), outline=(20, 20, 20, 180), width=3)
    pd.rectangle([(680, 80), (1140, 580)], fill=(30, 160,  90, 70), outline=(20, 20, 20, 180), width=3)
    base = comp(base, panes_l)

    # 2. Overlapping transparent circles at panel intersections — API call/response nodes
    circ_l = layer()
    cd = ImageDraw.Draw(circ_l)
    circles = [
        (420, 310,  90, (30,  120, 210, 110)),
        (760, 280,  80, (200,  50,  50, 100)),
        (590, 430,  70, (220, 180,  20, 110)),
        (200, 200,  55, (30,  160, 100,  90)),
        (960, 450,  65, (30,  100, 200,  85)),
    ]
    for (cx, cy, r, col) in circles:
        cd.ellipse([(cx - r, cy - r), (cx + r, cy + r)], fill=col, outline=(20, 20, 20, 200), width=2)
    base = comp(base, circ_l)

    # 3. Thin black Bauhaus structural lines — horizontal dividers + diagonals sweeping across panes
    line_l = layer()
    ld = ImageDraw.Draw(line_l)
    for pts in [
        [(0, 190), (W, 190)],
        [(0, 400), (W, 400)],
        [(340,  0), (340, H)],
        [(680,  0), (680, H)],
        [(60,   0), (400, H)],
        [(840,  0), (1140, H)],
    ]:
        ld.line(pts, fill=(20, 20, 20, 140), width=2)
    base = comp(base, line_l)

    # 4. Small primary-colour accent dots — scattered data points / token markers
    dot_l = layer()
    dd = ImageDraw.Draw(dot_l)
    accent = [(210, 30, 40, 200), (30, 100, 200, 200), (220, 190, 20, 200), (20, 150, 80, 200)]
    for _ in range(45):
        dx = rng.randint(50, W - 50)
        dy = rng.randint(50, H - 50)
        dr = rng.randint(4, 11)
        dc = accent[rng.randint(0, len(accent) - 1)]
        dd.ellipse([(dx - dr, dy - dr), (dx + dr, dy + dr)], fill=dc)
    base = comp(base, dot_l)

    return base


def img_klimt_20260824():
    """Gustav Klimt — dark bg, gold mosaics, teal/rust accents — platform outage + protein design + constitutional AI theme."""
    base = Image.new("RGB", (W, H), (12, 8, 4))  # near-black bg

    # 1. Deep golden central glow — the 'nucleus' (protein binding site / constitutional centre)
    glow_l = layer()
    gd = ImageDraw.Draw(glow_l)
    gd.ellipse([(300, 60), (920, 570)], fill=(130, 90, 14, 45))
    gd.ellipse([(380, 120), (840, 510)], fill=(155, 112, 22, 50))
    gd.ellipse([(460, 180), (760, 440)], fill=(180, 135, 35, 40))
    base = comp(base, glow_l)

    # 2. Dense gold mosaic fragments — Klimt's signature decorative field
    mosaic_l = layer()
    md = ImageDraw.Draw(mosaic_l)
    gold_shades = [
        (212, 175, 55), (200, 160, 44), (228, 196, 80),
        (180, 140, 38), (240, 210, 100), (255, 220, 60),
        (190, 152, 50), (170, 130, 32),
    ]
    for _ in range(420):
        x = rng.randint(50, W - 50)
        y = rng.randint(30, H - 30)
        s = rng.randint(4, 20)
        shade = rng.choice(gold_shades)
        alpha = rng.randint(80, 210)
        shape = rng.randint(0, 3)
        if shape == 0:
            md.rectangle([(x, y), (x + s, y + s)], fill=(shade[0], shade[1], shade[2], alpha))
        elif shape == 1:
            md.ellipse([(x, y), (x + s, y + s)], fill=(shade[0], shade[1], shade[2], alpha))
        elif shape == 2:
            md.polygon([(x, y + s), (x + s // 2, y), (x + s, y + s)],
                       fill=(shade[0], shade[1], shade[2], alpha))
        else:
            md.rectangle([(x, y), (x + s * 2, y + s // 3)],
                         fill=(shade[0], shade[1], shade[2], alpha))
    base = comp(base, mosaic_l)

    # 3. Gold spiral curves — constitutional AI complexity / protein helix motif
    spiral_l = layer()
    sd = ImageDraw.Draw(spiral_l)
    for cx, cy, maxr in [(220, 310, 190), (610, 130, 140), (1000, 390, 160), (780, 510, 110)]:
        for r in range(18, maxr, 20):
            sd.arc([(cx - r, cy - r), (cx + r, cy + r)],
                   start=rng.randint(0, 80), end=rng.randint(170, 330),
                   fill=(212, 175, 55, rng.randint(55, 140)), width=rng.randint(2, 5))
    base = comp(base, spiral_l)

    # 4. Teal accent elements — technology / science / reliability counterpoint
    teal_l = layer()
    td = ImageDraw.Draw(teal_l)
    teal_shades = [(38, 158, 138), (28, 124, 116), (58, 176, 158), (20, 100, 100)]
    for _ in range(55):
        x = rng.randint(30, W - 30)
        y = rng.randint(30, H - 30)
        s = rng.randint(5, 16)
        shade = rng.choice(teal_shades)
        shape = rng.randint(0, 1)
        if shape == 0:
            td.rectangle([(x, y), (x + s, y + s // 2)],
                         fill=(shade[0], shade[1], shade[2], rng.randint(100, 190)))
        else:
            td.ellipse([(x, y), (x + s, y + s)],
                       fill=(shade[0], shade[1], shade[2], rng.randint(80, 160)))
    base = comp(base, teal_l)

    # 5. Rust-red accent dots — outage / alert signals
    rust_l = layer()
    rd = ImageDraw.Draw(rust_l)
    rust_positions = [(120, 80), (1050, 150), (940, 560), (200, 540), (660, 80), (1080, 430)]
    for rx, ry in rust_positions:
        r = rng.randint(8, 18)
        rd.ellipse([(rx - r, ry - r), (rx + r, ry + r)],
                   fill=(180, 62, 30, rng.randint(160, 240)))
    base = comp(base, rust_l)

    return base


def img_marc_20260826():
    """Franz Marc — rich jewel-toned bg, stylised nature shapes — unified memory, wellbeing, care theme."""
    base = Image.new("RGB", (W, H), (10, 38, 80))   # deep cobalt bg

    # 1. Background gradient wash — cobalt to deep teal, evoking night sky / consciousness
    bg_l = layer()
    bg_d = ImageDraw.Draw(bg_l)
    for y in range(0, H, 3):
        t = y / H
        r = int(10 + t * 8)
        g = int(38 + t * 55)
        b = int(80 + t * 35)
        bg_d.line([(0, y), (W, y)], fill=(r, g, b, 90))
    base = comp(base, bg_l)

    # 2. Large emerald hillform — Franz Marc's rolling landscape / memory terrain
    hill_l = layer()
    hill_d = ImageDraw.Draw(hill_l)
    hill_d.polygon([
        (0, H), (0, 420), (160, 280), (360, 380), (520, 220),
        (680, 340), (860, 180), (1060, 310), (1200, 250), (1200, H),
    ], fill=(22, 130, 85, 195), outline=(10, 70, 45, 220), width=4)
    base = comp(base, hill_l)

    # 3. Stylised deer form (memory symbol) — cobalt blue with amber outline
    deer_l = layer()
    deer_d = ImageDraw.Draw(deer_l)
    # Body ellipse
    deer_d.ellipse([(680, 180), (950, 370)], fill=(30, 80, 195, 210), outline=(200, 150, 30, 240), width=6)
    # Head ellipse
    deer_d.ellipse([(900, 110), (1010, 210)], fill=(30, 80, 195, 210), outline=(200, 150, 30, 240), width=5)
    # Neck connecting body to head
    deer_d.polygon([
        (900, 160), (960, 130), (1010, 175), (950, 195)
    ], fill=(30, 80, 195, 200), outline=(200, 150, 30, 220), width=3)
    # Antler branches (memory nodes / tree structure)
    deer_d.line([(960, 115), (930, 60)], fill=(200, 150, 30, 230), width=5)
    deer_d.line([(930, 60), (900, 30)], fill=(200, 150, 30, 220), width=4)
    deer_d.line([(930, 60), (960, 25)], fill=(200, 150, 30, 220), width=4)
    deer_d.line([(960, 115), (1000, 65)], fill=(200, 150, 30, 230), width=5)
    deer_d.line([(1000, 65), (980, 30)], fill=(200, 150, 30, 220), width=4)
    deer_d.line([(1000, 65), (1030, 35)], fill=(200, 150, 30, 220), width=4)
    # Legs
    for lx in [730, 790, 860, 910]:
        deer_d.line([(lx, 365), (lx - 10, 460)], fill=(25, 65, 170, 200), width=8)
    base = comp(base, deer_l)

    # 4. Memory constellation — glowing nodes connected by thin lines (unified memory graph)
    mem_l = layer()
    mem_d = ImageDraw.Draw(mem_l)
    nodes = [
        (120, 150), (240, 90),  (60, 280),  (200, 310),
        (340, 130), (420, 240), (300, 420), (480, 380),
    ]
    node_colors = [
        (255, 220, 80, 200), (200, 255, 160, 190), (100, 200, 255, 200),
        (255, 160, 80, 195), (180, 255, 200, 185), (255, 200, 120, 200),
        (140, 220, 255, 190), (255, 240, 100, 195),
    ]
    # Draw connecting lines first
    connections = [(0,1),(0,2),(1,3),(2,3),(3,4),(3,5),(4,5),(5,7),(6,7),(2,6)]
    for a, b in connections:
        mem_d.line([nodes[a], nodes[b]], fill=(255, 255, 200, 60), width=2)
    # Draw nodes on top
    for (nx, ny), nc in zip(nodes, node_colors):
        r = 14
        mem_d.ellipse([(nx-r, ny-r), (nx+r, ny+r)], fill=nc, outline=(255,255,255,180), width=2)
    base = comp(base, mem_l)

    # 5. Warm amber heart glow (lower left) — wellbeing / care motif
    heart_l = layer()
    heart_d = ImageDraw.Draw(heart_l)
    # Approximate heart as two offset circles + a triangle
    hx, hy = 150, 490
    heart_d.ellipse([(hx-40, hy-40), (hx+10, hy+10)], fill=(220, 80, 60, 170))
    heart_d.ellipse([(hx-10, hy-40), (hx+60, hy+10)], fill=(220, 80, 60, 170))
    heart_d.polygon([
        (hx-48, hy-5), (hx+68, hy-5), (hx+10, hy+60)
    ], fill=(220, 80, 60, 160))
    base = comp(base, heart_l)

    # 6. Rust/teal secondary mountain — depth layer (rightmost hills)
    hill2_l = layer()
    hill2_d = ImageDraw.Draw(hill2_l)
    hill2_d.polygon([
        (600, H), (600, 400), (740, 320), (900, 410),
        (1060, 280), (1200, 370), (1200, H),
    ], fill=(18, 100, 110, 160), outline=(10, 60, 70, 180), width=3)
    base = comp(base, hill2_l)

    # 7. Scattered luminous dots — safety evals / data-point scatter
    scatter_l = layer()
    sc_d = ImageDraw.Draw(scatter_l)
    dot_palette = [
        (255, 220, 80, 190), (100, 220, 255, 180), (200, 255, 140, 175),
        (255, 160, 90, 185), (220, 200, 255, 170),
    ]
    for _ in range(55):
        dx = rng.randint(30, W - 30)
        dy = rng.randint(20, H - 20)
        dr = rng.randint(2, 8)
        dc = dot_palette[rng.randint(0, len(dot_palette) - 1)]
        sc_d.ellipse([(dx-dr, dy-dr), (dx+dr, dy+dr)], fill=dc)
    base = comp(base, scatter_l)

    return base


def img_seurat_20260827():
    """Georges Seurat pointillist style — cost analytics & feedback theme."""
    base = Image.new("RGB", (W, H), (14, 20, 50))   # deep navy

    draw = ImageDraw.Draw(base)

    # 1. Background dot field — faint scattered dots
    for _ in range(4000):
        x = rng.randint(0, W)
        y = rng.randint(0, H)
        r = rng.randint(1, 2)
        val = rng.randint(25, 70)
        draw.ellipse([(x-r, y-r), (x+r, y+r)], fill=(val, val+8, val+28))

    # 2. Central "cost gauge" — concentric rings of dots radiating outward
    cx, cy = 600, 290
    gauge_colours = [
        (255, 200, 40),   # gold — innermost
        (255, 140, 30),   # amber
        (240, 80, 40),    # coral
        (180, 50, 200),   # purple
        (60, 130, 255),   # blue
        (40, 200, 120),   # green — outermost
    ]
    for i, col in enumerate(gauge_colours):
        ring_r = 55 + i * 48
        gl = layer()
        gd = ImageDraw.Draw(gl)
        for _ in range(700):
            angle = rng.uniform(0, 2 * math.pi)
            dist = rng.gauss(ring_r, 10)
            dx = int(cx + dist * math.cos(angle))
            dy = int(cy + dist * math.sin(angle))
            dr = rng.randint(2, 5)
            alpha = rng.randint(140, 230)
            gd.ellipse([(dx-dr, dy-dr), (dx+dr, dy+dr)],
                       fill=(col[0], col[1], col[2], alpha))
        base = comp(base, gl)

    # 3. Three satellite "cost-centre" discs (left, right, upper)
    satellites = [
        (190, 420, (255, 90, 50)),    # coral-red — left
        (1010, 390, (80, 190, 255)),  # sky-blue — right
        (900, 120, (255, 220, 60)),   # gold — upper right
    ]
    for sx, sy, col in satellites:
        sl = layer()
        sd = ImageDraw.Draw(sl)
        for _ in range(500):
            angle = rng.uniform(0, 2 * math.pi)
            dist = rng.uniform(0, 65)
            dx = int(sx + dist * math.cos(angle))
            dy = int(sy + dist * math.sin(angle))
            dr = rng.randint(2, 5)
            alpha = int(200 * (1 - dist / 65))
            sd.ellipse([(dx-dr, dy-dr), (dx+dr, dy+dr)],
                       fill=(col[0], col[1], col[2], alpha))
        base = comp(base, sl)

    # 4. Radial scan lines — dot trails from centre to satellites (profiling beams)
    beam_pairs = [(cx, cy, sx, sy) for sx, sy, _ in satellites]
    beam_cols = [(255, 160, 80), (120, 210, 255), (255, 240, 100)]
    for (ax, ay, bx, by), col in zip(beam_pairs, beam_cols):
        bl = layer()
        bd = ImageDraw.Draw(bl)
        for t_i in range(180):
            t = t_i / 179
            mx = ax + (bx - ax) * t
            my = ay + (by - ay) * t
            dr = rng.randint(2, 4)
            alpha = int(160 * math.sin(math.pi * t))
            bd.ellipse([(mx-dr, my-dr), (mx+dr, my+dr)],
                       fill=(col[0], col[1], col[2], alpha))
        base = comp(base, bl)

    # 5. Foreground spectral scatter — bright accent dots
    spectral = [
        (255, 60, 60), (255, 160, 20), (255, 240, 0),
        (60, 230, 90), (60, 160, 255), (200, 80, 255),
    ]
    fl = layer()
    fd = ImageDraw.Draw(fl)
    for _ in range(1400):
        x = rng.randint(0, W)
        y = rng.randint(0, H)
        r = rng.randint(1, 4)
        col = rng.choice(spectral)
        fd.ellipse([(x-r, y-r), (x+r, y+r)],
                   fill=(col[0], col[1], col[2], rng.randint(50, 160)))
    base = comp(base, fl)

    return base


def img_kandinsky_20260828():
    """Wassily Kandinsky style — physical AI, MHS device network, hardware agents."""
    base = Image.new("RGB", (W, H), (18, 34, 72))   # prussian-blue bg

    draw = ImageDraw.Draw(base)

    # 1. Faint diagonal grid — thin lines across the canvas
    grid_col = (40, 65, 120)
    step = 60
    for i in range(-H, W + H, step):
        draw.line([(i, 0), (i + H, H)], fill=grid_col, width=1)
        draw.line([(i + H, 0), (i, H)], fill=grid_col, width=1)

    # 2. Central hub circle — gold, represents MHS device registry
    cx, cy = 600, 290
    hub_r = 72
    hl = layer()
    hd = ImageDraw.Draw(hl)
    hd.ellipse([(cx - hub_r, cy - hub_r), (cx + hub_r, cy + hub_r)],
               fill=(255, 210, 40, 230))
    # inner ring
    hd.ellipse([(cx - hub_r + 12, cy - hub_r + 12),
                (cx + hub_r - 12, cy + hub_r - 12)],
               fill=(255, 180, 20, 200))
    # centre dot
    hd.ellipse([(cx - 14, cy - 14), (cx + 14, cy + 14)],
               fill=(220, 120, 10, 255))
    base = comp(base, hl)

    # 3. Six peripheral device nodes (microscope, arm, liquid handler, etc.)
    device_nodes = [
        (190, 130, (220, 50, 50)),    # red — top-left
        (470, 80,  (80, 190, 255)),   # sky-blue — top-centre
        (880, 110, (80, 210, 80)),    # green — top-right
        (1040, 360, (200, 80, 220)),  # purple — right
        (820, 520,  (255, 130, 40)),  # orange — bottom-right
        (250, 500,  (60, 220, 200)),  # teal — bottom-left
    ]
    nl = layer()
    nd = ImageDraw.Draw(nl)
    for nx, ny, col in device_nodes:
        nr = 36
        nd.ellipse([(nx - nr, ny - nr), (nx + nr, ny + nr)],
                   fill=(col[0], col[1], col[2], 220))
        nd.ellipse([(nx - nr + 8, ny - nr + 8), (nx + nr - 8, ny + nr - 8)],
                   fill=(min(col[0] + 60, 255), min(col[1] + 60, 255),
                         min(col[2] + 60, 255), 180))
    base = comp(base, nl)

    # 4. Radiating arc connectors — from hub to each device node
    arc_colours = [(255, 230, 80), (120, 200, 255), (160, 240, 120),
                   (220, 120, 255), (255, 180, 80), (80, 240, 220)]
    for (nx, ny, _), arc_col in zip(device_nodes, arc_colours):
        al = layer()
        ad = ImageDraw.Draw(al)
        # draw 3 parallel lines (fat arc illusion)
        for offset in [-3, 0, 3]:
            dx, dy = nx - cx, ny - cy
            length = math.sqrt(dx * dx + dy * dy)
            ux, uy = dx / length, dy / length
            px, py = -uy * offset, ux * offset
            sx, sy = cx + ux * hub_r, cy + uy * hub_r
            ex, ey = nx - ux * 36, ny - uy * 36
            ad.line([(sx + px, sy + py), (ex + px, ey + py)],
                    fill=(arc_col[0], arc_col[1], arc_col[2], 170), width=2)
        base = comp(base, al)

    # 5. Bold geometric accent shapes — Kandinsky primaries
    gl = layer()
    gd = ImageDraw.Draw(gl)

    # Red triangle — upper-left region
    gd.polygon([(120, 250), (185, 155), (250, 250)],
               fill=(220, 40, 40, 200))

    # Blue rectangle — right region
    gd.rectangle([(950, 220), (1060, 310)], fill=(40, 80, 210, 190))

    # Yellow circle — lower-left
    gd.ellipse([(80, 420), (160, 500)], fill=(255, 220, 0, 200))

    # Black outlined circle — decorative, near top-right
    gd.ellipse([(970, 55), (1060, 145)], fill=(10, 10, 40, 220))
    gd.ellipse([(985, 70), (1045, 130)], fill=(255, 200, 40, 160))

    # Small red rectangle — lower-right accent
    gd.rectangle([(900, 450), (980, 500)], fill=(210, 50, 50, 180))

    base = comp(base, gl)

    # 6. Diagonal accent arcs — bold Kandinsky sweeps
    al2 = layer()
    ad2 = ImageDraw.Draw(al2)
    # Large arc sweeping upper-right to lower-left
    ad2.arc([(300, -100), (900, 500)], start=30, end=120,
            fill=(80, 160, 255, 140), width=8)
    # Smaller orange arc
    ad2.arc([(650, 200), (1100, 580)], start=200, end=290,
            fill=(255, 140, 40, 130), width=6)
    # Thin white arc accent
    ad2.arc([(50, 100), (450, 480)], start=340, end=70,
            fill=(255, 255, 255, 90), width=3)
    base = comp(base, al2)

    # 7. Small scatter — bright accent dots (Kandinsky texture)
    sl = layer()
    sd = ImageDraw.Draw(sl)
    accent_cols = [(255, 255, 80), (255, 80, 80), (80, 210, 255),
                   (200, 255, 80), (255, 160, 40), (200, 80, 255)]
    for _ in range(600):
        x = rng.randint(0, W)
        y = rng.randint(0, H)
        r = rng.randint(2, 6)
        col = rng.choice(accent_cols)
        alpha = rng.randint(40, 140)
        sd.ellipse([(x - r, y - r), (x + r, y + r)],
                   fill=(col[0], col[1], col[2], alpha))
    base = comp(base, sl)

    return base


def img_klee_20260829():
    """Paul Klee colour-grid style — automated alignment research and security patching theme."""
    # Dark warm background
    base = Image.new("RGB", (W, H), (28, 20, 12))

    # 1. Colour-field grid cells — mosaic of warm-to-cool hues representing 10 alignment categories
    grid_l = layer()
    gd = ImageDraw.Draw(grid_l)
    cols = 10
    rows = 6
    cw = W // cols
    ch = H // rows
    # 10 distinct hues — one per alignment failure category
    palette = [
        (215, 60,  40),   # deception — deep red
        (230, 120, 35),   # sycophancy — amber
        (215, 195, 45),   # privacy — gold
        (145, 210, 60),   # reward hacking — lime
        (55,  195, 110),  # jailbreaks — teal green
        (45,  165, 210),  # category 6 — sky blue
        (55,  90,  220),  # category 7 — cobalt
        (115, 55,  210),  # category 8 — violet
        (195, 55,  175),  # category 9 — magenta
        (215, 75,  115),  # category 10 — rose
    ]
    for ci in range(cols):
        base_col = palette[ci % len(palette)]
        for ri in range(rows):
            # Gradient from dim (top) to bright (bottom) — gap closure visualised as filling down
            brightness = int(80 + ri * 25 + rng.randint(0, 20))
            brightness = max(60, min(220, brightness))
            cell_col = tuple(min(255, int(c * brightness / 190)) for c in base_col)
            x0, y0 = ci * cw, ri * ch
            x1, y1 = x0 + cw - 2, y0 + ch - 2
            gd.rectangle([(x0, y0), (x1, y1)], fill=(cell_col[0], cell_col[1], cell_col[2], 200))
    base = comp(base, grid_l)

    # 2. Dark grid lines — structural skeleton
    lines_l = layer()
    ld = ImageDraw.Draw(lines_l)
    for ci in range(cols + 1):
        ld.line([(ci * cw, 0), (ci * cw, H)], fill=(16, 10, 4, 235), width=4)
    for ri in range(rows + 1):
        ld.line([(0, ri * ch), (W, ri * ch)], fill=(16, 10, 4, 235), width=4)
    base = comp(base, lines_l)

    # 3. White node circles at cell intersections — the monitoring agent checkpoints
    nodes_l = layer()
    nd = ImageDraw.Draw(nodes_l)
    # Highlight intersections at the "fixed" columns (all 10)
    for ci in range(1, cols):
        for ri in [2, 3, 4]:
            nx, ny = ci * cw, ri * ch
            r = 10 if ri == 3 else 7
            alpha = 230 if ri == 3 else 180
            nd.ellipse([(nx - r, ny - r), (nx + r, ny + r)],
                       fill=(255, 255, 255, alpha), outline=(16, 10, 4, 255), width=2)
    base = comp(base, nodes_l)

    # 4. Upward-pointing arrows in each column — gap closure arrows
    arrows_l = layer()
    ad = ImageDraw.Draw(arrows_l)
    for ci in range(cols):
        ax = ci * cw + cw // 2
        ay_base = 5 * ch - 10
        ay_tip  = 1 * ch + 15
        col = palette[ci]
        ad.line([(ax, ay_base), (ax, ay_tip)], fill=(col[0], col[1], col[2], 200), width=3)
        # arrowhead
        ad.polygon([(ax, ay_tip - 12), (ax - 7, ay_tip + 4), (ax + 7, ay_tip + 4)],
                   fill=(col[0], col[1], col[2], 210))
    base = comp(base, arrows_l)

    # 5. Scattered small dots — training examples (2000 examples)
    dots_l = layer()
    dd = ImageDraw.Draw(dots_l)
    accent_cols = [(255, 230, 180), (200, 255, 200), (180, 220, 255), (255, 190, 190)]
    for _ in range(80):
        dx = rng.randint(0, W)
        dy = rng.randint(0, H)
        dr = rng.randint(2, 4)
        dc = accent_cols[rng.randint(0, len(accent_cols) - 1)]
        dd.ellipse([(dx - dr, dy - dr), (dx + dr, dy + dr)], fill=(dc[0], dc[1], dc[2], 130))
    base = comp(base, dots_l)

    return base


def img_mondrian_20260830():
    """Piet Mondrian grid — Claudeforce CRM pipeline launch theme.
    Off-white background, vertical pipeline-stage columns in Salesforce blue,
    red accent blocks, yellow separator bands, bold black grid lines.
    """
    base = Image.new("RGB", (W, H), (242, 238, 222))  # off-white cream

    SFBLUE = (0, 112, 210)    # Salesforce blue
    RED    = (210, 35, 40)    # Mondrian red
    YELLOW = (240, 185, 20)   # Mondrian yellow

    # 1. Main horizontal spine lines
    spine_l = layer()
    sd = ImageDraw.Draw(spine_l)
    sd.line([(0, 200), (W, 200)], fill=(12, 12, 12, 255), width=10)
    sd.line([(0, 430), (W, 430)], fill=(12, 12, 12, 255), width=8)
    sd.line([(0, 320), (W, 320)], fill=(12, 12, 12, 255), width=4)
    base = comp(base, spine_l)

    # 2. Vertical stage dividers — 4 pipeline stages (Prospecting / Qualify / Propose / Close)
    stage_xs = [250, 510, 760, 1010]
    vstage_l = layer()
    vd = ImageDraw.Draw(vstage_l)
    for sx in stage_xs:
        vd.line([(sx, 0), (sx, H)], fill=(12, 12, 12, 255), width=8)
    base = comp(base, vstage_l)

    # 3. Colour fills — some cells left as off-white (classic Mondrian restraint)
    fill_l = layer()
    fd = ImageDraw.Draw(fill_l)

    # Row 1 (y=0..200): stages 1, 3 in Salesforce blue; last stage in red
    fd.rectangle([(0, 0), (250, 200)],
                 fill=(SFBLUE[0], SFBLUE[1], SFBLUE[2], 215))
    fd.rectangle([(510, 0), (760, 200)],
                 fill=(SFBLUE[0], SFBLUE[1], SFBLUE[2], 195))
    fd.rectangle([(1010, 0), (W, 200)],
                 fill=(RED[0], RED[1], RED[2], 180))

    # Row 2a (y=200..320): stage 2 yellow, stage 4 red
    fd.rectangle([(250, 200), (510, 320)],
                 fill=(YELLOW[0], YELLOW[1], YELLOW[2], 175))
    fd.rectangle([(760, 200), (1010, 320)],
                 fill=(RED[0], RED[1], RED[2], 160))

    # Row 2b (y=320..430): stage 1 yellow, stage 3 blue, last yellow
    fd.rectangle([(0, 320), (250, 430)],
                 fill=(YELLOW[0], YELLOW[1], YELLOW[2], 140))
    fd.rectangle([(510, 320), (760, 430)],
                 fill=(SFBLUE[0], SFBLUE[1], SFBLUE[2], 160))
    fd.rectangle([(1010, 320), (W, 430)],
                 fill=(YELLOW[0], YELLOW[1], YELLOW[2], 145))

    # Row 3 (y=430..H): stages 1-2 blue, stage 3 red, stage 4 blue
    fd.rectangle([(0, 430), (510, H)],
                 fill=(SFBLUE[0], SFBLUE[1], SFBLUE[2], 135))
    fd.rectangle([(510, 430), (760, H)],
                 fill=(RED[0], RED[1], RED[2], 120))
    fd.rectangle([(760, 430), (1010, H)],
                 fill=(SFBLUE[0], SFBLUE[1], SFBLUE[2], 148))

    base = comp(base, fill_l)

    # 4. Intersection markers — bold black squares at all grid crossings
    marker_l = layer()
    md = ImageDraw.Draw(marker_l)
    for ix in [0] + stage_xs + [W]:
        for iy in [200, 320, 430]:
            half = 9
            md.rectangle([(ix - half, iy - half), (ix + half, iy + half)],
                         fill=(12, 12, 12, 255))
    base = comp(base, marker_l)

    # 5. Fine dot scatter — Mondrian paper texture
    dot_l = layer()
    dd = ImageDraw.Draw(dot_l)
    for _ in range(90):
        x = rng.randint(5, W - 5)
        y = rng.randint(5, H - 5)
        r = rng.randint(1, 4)
        dd.ellipse([(x - r, y - r), (x + r, y + r)],
                   fill=(12, 12, 12, 38))
    base = comp(base, dot_l)

    return base


def img_lissitzky_20260831():
    """El Lissitzky Constructivism — personal API keys, Admin SDK, identity theme.
    Cream bg, three bold black vertical pillars (identity columns), large red rectangle
    upper-left, red accent circle lower-right (API endpoint motif), heavy horizontal
    beam crossing all pillars, diagonal hatching upper-right.
    """
    base = Image.new("RGB", (W, H), (244, 241, 230))  # cream bg

    # 1. Three bold black vertical pillars — identity/key columns
    pl = layer()
    pd = ImageDraw.Draw(pl)
    for x in [310, 620, 930]:
        pd.rectangle([(x - 22, 0), (x + 22, H)], fill=(15, 15, 15, 255))
    base = comp(base, pl)

    # 2. Large red rectangle — upper-left dominant focal element
    rl = layer()
    rd = ImageDraw.Draw(rl)
    rd.rectangle([(0, 0), (280, 320)], fill=(208, 22, 22, 230))
    base = comp(base, rl)

    # 3. Heavy black horizontal beam — structural rule crossing all pillars
    hl = layer()
    hd = ImageDraw.Draw(hl)
    hd.rectangle([(0, 340), (W, 390)], fill=(15, 15, 15, 255))
    base = comp(base, hl)

    # 4. Red accent circle lower-right — Proun / API endpoint motif
    cl = layer()
    cd = ImageDraw.Draw(cl)
    cd.ellipse([(970, 420), (1185, 620)], fill=(208, 22, 22, 210))
    base = comp(base, cl)

    # 5. Black hollow rectangle over red rectangle — key-in-lock motif
    kl = layer()
    kd = ImageDraw.Draw(kl)
    kd.rectangle([(40, 50), (230, 270)], fill=(15, 15, 15, 200))
    kd.rectangle([(75, 85), (195, 235)], fill=(244, 241, 230, 255))
    base = comp(base, kl)

    # 6. Diagonal hatching lines — upper-right constructivist tension
    ll = layer()
    ld = ImageDraw.Draw(ll)
    for i in range(8):
        x_off = i * 48
        ld.line([(970 + x_off, 0), (740 + x_off, 335)], fill=(15, 15, 15, 180), width=4)
    base = comp(base, ll)

    # 7. Small red accent bar — lower-left below beam
    al = layer()
    ad = ImageDraw.Draw(al)
    ad.rectangle([(0, 420), (130, 460)], fill=(208, 22, 22, 200))
    base = comp(base, al)

    # 8. Fine dot scatter — Lissitzky paper texture
    dl = layer()
    dd = ImageDraw.Draw(dl)
    for _ in range(70):
        x = rng.randint(5, W - 5)
        y = rng.randint(5, H - 5)
        r = rng.randint(1, 3)
        dd.ellipse([(x - r, y - r), (x + r, y + r)], fill=(15, 15, 15, 35))
    base = comp(base, dl)

    return base


def img_lissitzky_20260909():
    """El Lissitzky Constructivism — Claude Code plugin directories, developer tooling theme.
    Cream bg, bold red vertical bar left (plugin manifest column), black horizontal beams
    (tool-result cap lines), diagonal red tension bar upper-right, black dot scatter texture,
    yellow accent block lower-centre (session resume highlight).
    """
    base = Image.new("RGB", (W, H), (244, 241, 230))  # cream bg

    # 1. Bold red vertical bar — plugin manifest / identity column
    rl = layer()
    rd = ImageDraw.Draw(rl)
    rd.rectangle([(60, 0), (140, H)], fill=(208, 22, 22, 240))
    base = comp(base, rl)

    # 2. Three heavy black horizontal beams — tool-result cap / structured rule lines
    bl = layer()
    bd = ImageDraw.Draw(bl)
    for y in [160, 320, 490]:
        bd.rectangle([(0, y), (W, y + 28)], fill=(15, 15, 15, 250))
    base = comp(base, bl)

    # 3. Large black rectangle — upper-left anchor block
    al = layer()
    ad = ImageDraw.Draw(al)
    ad.rectangle([(0, 0), (330, 148)], fill=(15, 15, 15, 250))
    base = comp(base, al)

    # 4. Yellow accent block — lower-centre (session resume highlight)
    yl = layer()
    yd = ImageDraw.Draw(yl)
    yd.rectangle([(340, 350), (760, 480)], fill=(230, 185, 0, 210))
    base = comp(base, yl)

    # 5. Diagonal red tension bar — upper-right Constructivist energy
    dl = layer()
    dd = ImageDraw.Draw(dl)
    for i in range(6):
        off = i * 22
        dd.line([(820 + off, 0), (1190 + off, 310)], fill=(208, 22, 22, 200), width=16)
    base = comp(base, dl)

    # 6. Second thin red vertical stripe — right edge echo
    r2 = layer()
    r2d = ImageDraw.Draw(r2)
    r2d.rectangle([(1060, 0), (1090, H)], fill=(208, 22, 22, 180))
    base = comp(base, r2)

    # 7. Fine dot scatter — Lissitzky paper texture
    tl = layer()
    td = ImageDraw.Draw(tl)
    for _ in range(80):
        x = rng.randint(5, W - 5)
        y = rng.randint(5, H - 5)
        r = rng.randint(1, 3)
        td.ellipse([(x - r, y - r), (x + r, y + r)], fill=(15, 15, 15, 30))
    base = comp(base, tl)

    # 8. Small black square — lower-left Proun accent
    sl = layer()
    sd = ImageDraw.Draw(sl)
    sd.rectangle([(60, H - 110), (250, H - 30)], fill=(15, 15, 15, 220))
    base = comp(base, sl)

    return base


def img_rothko_20260901():
    """Mark Rothko colour field — music rights lawsuit, agent reach, and limits walk-back theme."""
    # Very deep near-black warm background — weight and gravity
    base = Image.new("RGB", (W, H), (16, 12, 18))

    def soft_band(img, y0, y1, colour, feather=68):
        """Soft-edged Rothko colour band with luminous feathered edges."""
        bl = layer()
        bd = ImageDraw.Draw(bl)
        r, g, b = colour
        # Solid core
        bd.rectangle([(55, y0 + feather), (W - 55, y1 - feather)], fill=(r, g, b, 210))
        # Feathered top edge
        for i in range(feather):
            alpha = int(185 * (i / feather))
            bd.rectangle([(55 + i, y0 + i), (W - 55 - i, y0 + i + 1)], fill=(r, g, b, alpha))
        # Feathered bottom edge
        for i in range(feather):
            alpha = int(185 * ((feather - i) / feather))
            bd.rectangle([(55 + i, y1 - i - 1), (W - 55 - i, y1 - i)], fill=(r, g, b, alpha))
        return comp(img, bl)

    # Top band — deep burgundy-crimson: the legal weight, the rights at stake
    base = soft_band(base, 18, 230, (112, 22, 38), feather=62)

    # Middle band — warm amber-coral: the platform reach, the active API surface
    base = soft_band(base, 205, 420, (196, 98, 42), feather=75)

    # Bottom band — midnight slate-blue: the infrastructure beneath, the limits floor
    base = soft_band(base, 390, 608, (28, 42, 98), feather=60)

    # Inner glow on top band — the burning legal core
    tg = layer()
    tgd = ImageDraw.Draw(tg)
    for i in range(42):
        alpha = int(55 * (1 - i / 42))
        tgd.rectangle([(160 + i, 70 + i), (W - 160 - i, 158 - i)], fill=(195, 55, 65, alpha))
    base = comp(base, tg)

    # Inner glow on middle band — warm luminous centre
    mg = layer()
    mgd = ImageDraw.Draw(mg)
    for i in range(52):
        alpha = int(72 * (1 - i / 52))
        mgd.rectangle([(170 + i, 265 + i), (W - 170 - i, 368 - i)], fill=(240, 155, 72, alpha))
    base = comp(base, mg)

    # Thin luminous seam between top and middle bands — the contested boundary
    sl = layer()
    sld = ImageDraw.Draw(sl)
    for i in range(18):
        alpha = int(88 * (1 - i / 18))
        sld.rectangle([(80, 218 + i), (W - 80, 219 + i)], fill=(230, 175, 100, alpha))
    base = comp(base, sl)

    return base


def img_leger_20260902():
    """Fernand Léger mechanical style — Fable 5.1 launch / compute infrastructure / self-hosted."""
    base = Image.new("RGB", (W, H), (14, 14, 20))

    # 1. Background grid — industrial blueprint lines
    gl = layer()
    gd = ImageDraw.Draw(gl)
    for x in range(0, W, 80):
        gd.line([(x, 0), (x, H)], fill=(40, 55, 80, 50), width=1)
    for y in range(0, H, 80):
        gd.line([(0, y), (W, y)], fill=(40, 55, 80, 50), width=1)
    base = comp(base, gl)

    # 2. Server rack towers — bold vertical cylinders (Léger's tubular forms as compute nodes)
    towers = [
        (100, 40, 200, 560, (210, 35, 35, 220)),    # red tower — left
        (320, 80, 420, 580, (235, 195, 0, 210)),     # yellow tower
        (540, 40, 640, 560, (30, 95, 210, 220)),     # blue tower
        (760, 80, 860, 580, (210, 35, 35, 190)),     # red tower
        (980, 40, 1080, 560, (30, 95, 210, 200)),    # blue tower — right
    ]
    for x0, y0, x1, y1, col in towers:
        tl = layer()
        td = ImageDraw.Draw(tl)
        td.rectangle([(x0, y0), (x1, y1)], fill=col, outline=(0, 0, 0, 255), width=6)
        # Highlight stripe — Léger's metallic sheen
        td.rectangle([(x0 + 8, y0 + 10), (x0 + 22, y1 - 10)], fill=(255, 255, 255, 55))
        base = comp(base, tl)

    # 3. Horizontal data-flow pipes crossing the towers
    pipes = [
        (0, 160, W, 195, (255, 255, 255, 140)),    # white pipe — top
        (0, 310, W, 345, (210, 35, 35, 160)),       # red pipe — mid
        (0, 450, W, 480, (235, 195, 0, 150)),       # yellow pipe — lower
    ]
    for x0, y0, x1, y1, col in pipes:
        pl = layer()
        pd = ImageDraw.Draw(pl)
        pd.rectangle([(x0, y0), (x1, y1)], fill=col, outline=(0, 0, 0, 200), width=3)
        base = comp(base, pl)

    # 4. Large mechanical gear / disc — Léger's signature industrial circle
    dl = layer()
    dd = ImageDraw.Draw(dl)
    dd.ellipse([(820, 50), (1160, 390)], fill=(30, 95, 210, 80),
               outline=(30, 95, 210, 240), width=10)
    # Inner ring
    dd.ellipse([(860, 90), (1120, 350)], fill=(0, 0, 0, 0),
               outline=(235, 195, 0, 180), width=5)
    # Spokes
    cx, cy = 990, 220
    for angle in range(0, 360, 45):
        rad = math.radians(angle)
        ex = cx + int(150 * math.cos(rad))
        ey = cy + int(150 * math.sin(rad))
        dd.line([(cx, cy), (ex, ey)], fill=(255, 255, 255, 90), width=3)
    base = comp(base, dl)

    # 5. Bolt / rivet dots at pipe-tower intersections — Léger's industrial texture
    bl = layer()
    bd = ImageDraw.Draw(bl)
    rivet_xs = [100, 200, 320, 420, 540, 640, 760, 860, 980, 1080]
    rivet_ys = [160, 310, 450]
    for rx in rivet_xs:
        for ry in rivet_ys:
            r = 9
            bd.ellipse([(rx - r, ry - r), (rx + r, ry + r)],
                       fill=(220, 215, 200, 200), outline=(0, 0, 0, 220), width=3)
    base = comp(base, bl)

    return base


def img_delaunay_20260903():
    """Robert Delaunay Orphism style — Claudeforce CRM integration / overlapping data spheres / G20 policy."""
    base = Image.new("RGB", (W, H), (12, 10, 28))

    # 1. Large overlapping spectral ring discs — CRM data intersecting with Claude reasoning
    discs = [
        (260, 240, 280),   # left-centre disc — large
        (680, 180, 240),   # upper-right disc
        (500, 420, 210),   # lower-centre disc
        (980, 340, 250),   # far-right disc
        (120, 480, 175),   # lower-left accent
    ]
    spectrum = [
        (200, 20, 20),    # deep red — outermost
        (220, 100, 0),    # orange
        (200, 200, 0),    # yellow
        (20, 180, 30),    # green
        (0, 90, 210),     # blue
        (110, 0, 200),    # violet — innermost
    ]
    for cx, cy, max_r in discs:
        for i, col in enumerate(reversed(spectrum)):
            r = max_r - i * (max_r // len(spectrum))
            if r <= 0:
                continue
            rl = layer()
            rd = ImageDraw.Draw(rl)
            alpha = 170 - i * 16
            rd.ellipse([(cx - r, cy - r), (cx + r, cy + r)], fill=col + (alpha,))
            base = comp(base, rl)

    # 2. White spark centres — data nodes
    wl = layer()
    wd = ImageDraw.Draw(wl)
    for cx, cy, _ in discs:
        wd.ellipse([(cx - 12, cy - 12), (cx + 12, cy + 12)], fill=(255, 255, 255, 230))
        wd.ellipse([(cx - 5,  cy - 5),  (cx + 5,  cy + 5)],  fill=(255, 240, 200, 255))
    base = comp(base, wl)

    # 3. Thin radiating lines from the two largest discs — signal propagation
    ll = layer()
    ld = ImageDraw.Draw(ll)
    for dcx, dcy, spoke_r in [(260, 240, 340), (680, 180, 300)]:
        for i in range(18):
            ang = i * (360 / 18)
            rad = math.radians(ang)
            ex = int(dcx + spoke_r * math.cos(rad))
            ey = int(dcy + spoke_r * math.sin(rad))
            ld.line([(dcx, dcy), (ex, ey)], fill=(255, 255, 255, 45), width=1)
    base = comp(base, ll)

    # 4. Connection arcs between disc centres — partnership data flows
    arc_layer = layer()
    ad = ImageDraw.Draw(arc_layer)
    connections = [
        (discs[0][:2], discs[1][:2], (200, 200, 0, 100)),
        (discs[1][:2], discs[3][:2], (0, 150, 210, 90)),
        (discs[0][:2], discs[2][:2], (110, 0, 200, 80)),
        (discs[2][:2], discs[4][:2], (200, 80, 0, 80)),
    ]
    for (x1, y1), (x2, y2), col in connections:
        ad.line([(x1, y1), (x2, y2)], fill=col, width=3)
    base = comp(base, arc_layer)

    # 5. Small scattered spectrum dots — ambient signal field
    dl = layer()
    dd = ImageDraw.Draw(dl)
    for _ in range(120):
        dx = rng.randint(0, W)
        dy = rng.randint(0, H)
        dr = rng.randint(2, 7)
        col = spectrum[rng.randint(0, len(spectrum) - 1)]
        dd.ellipse([(dx - dr, dy - dr), (dx + dr, dy + dr)], fill=col + (110,))
    base = comp(base, dl)

    return base


def img_calder_20260904():
    """Alexander Calder — flat primary shapes on thin black armature — outage recovery and resilience theme."""
    base = Image.new("RGB", (W, H), (248, 246, 242))  # warm off-white Calder canvas

    # 1. Light background grain — Calder canvas texture
    grain_l = layer(); grd = ImageDraw.Draw(grain_l)
    for i in range(0, W + H, 80):
        grd.line([(i, 0), (0, i)], fill=(175, 165, 150, 15), width=1)
        grd.line([(W - i, H), (W, H - i)], fill=(175, 165, 150, 10), width=1)
    base = comp(base, grain_l)

    # 2. Three-tier mobile armature — representing three topics (outage, research, resilience)
    arm_l = layer(); ad = ImageDraw.Draw(arm_l)
    # Top horizontal spine — widest
    ad.line([(80, 90), (1100, 90)], fill=(18, 18, 18, 245), width=6)
    # Central drop from spine
    ad.line([(590, 90), (590, 250)], fill=(18, 18, 18, 235), width=5)
    # Second-tier horizontal bar
    ad.line([(250, 250), (930, 250)], fill=(18, 18, 18, 225), width=4)
    # Left second-tier drop
    ad.line([(250, 250), (250, 420)], fill=(18, 18, 18, 210), width=3)
    # Right second-tier drop
    ad.line([(930, 250), (930, 390)], fill=(18, 18, 18, 210), width=3)
    # Far-left arm from spine — top left
    ad.line([(80, 90), (80, 200)], fill=(18, 18, 18, 205), width=3)
    ad.line([(20, 200), (180, 200)], fill=(18, 18, 18, 195), width=3)
    ad.line([(20, 200), (20, 370)], fill=(18, 18, 18, 180), width=2)
    ad.line([(180, 200), (180, 350)], fill=(18, 18, 18, 180), width=2)
    # Far-right arm from spine
    ad.line([(1100, 90), (1100, 195)], fill=(18, 18, 18, 205), width=3)
    ad.line([(1000, 195), (1100, 195)], fill=(18, 18, 18, 195), width=3)
    ad.line([(1000, 195), (1000, 355)], fill=(18, 18, 18, 180), width=2)
    # Third-tier from second-tier left drop
    ad.line([(250, 420), (250, 570)], fill=(18, 18, 18, 195), width=3)
    ad.line([(130, 570), (430, 570)], fill=(18, 18, 18, 185), width=3)
    ad.line([(130, 570), (130, 590)], fill=(18, 18, 18, 165), width=2)
    ad.line([(430, 570), (430, 590)], fill=(18, 18, 18, 165), width=2)
    base = comp(base, arm_l)

    # 3. Primary flat shapes — each colour represents a theme
    shapes = [
        # Large red disc — outage disruption (top-centre, dominant)
        ("ellipse", [(400, 18),  (780, 180)],  (210, 32, 38, 252),  (18, 18, 18, 255), 5),
        # Blue elongated shape — research institution (top-left spine)
        ("ellipse", [(10,  120), (250, 290)],  (24, 78, 200, 245),  (18, 18, 18, 255), 4),
        # Yellow disc — developer tools / resilience (top-right spine)
        ("ellipse", [(900, 100), (1180, 300)], (235, 192, 8, 238),  (18, 18, 18, 255), 4),
        # Red elongated shape — second-tier left (incident timeline)
        ("ellipse", [(145, 275), (375, 440)],  (210, 32, 38, 228),  (18, 18, 18, 255), 4),
        # Blue disc — second-tier right (API patterns)
        ("ellipse", [(795, 270), (1070, 450)], (24, 78, 200, 222),  (18, 18, 18, 255), 4),
        # Small yellow — far-left upper node
        ("ellipse", [(-18, 155), (135, 295)],  (235, 192, 8, 210),  (18, 18, 18, 255), 3),
        # Small red — far-left lower node
        ("ellipse", [(-10, 280), (135, 400)],  (210, 32, 38, 200),  (18, 18, 18, 255), 3),
        # Small blue — far-right node
        ("ellipse", [(910, 230), (1100, 360)], (24, 78, 200, 205),  (18, 18, 18, 255), 3),
        # Third-tier discs — small resilience nodes
        ("ellipse", [(68,  490), (210, 610)],  (24, 78, 200, 215),  (18, 18, 18, 255), 3),
        ("ellipse", [(350, 490), (490, 610)],  (235, 192, 8, 210),  (18, 18, 18, 255), 3),
    ]
    for kind, bbox, fill, outline, lw in shapes:
        # Clamp coords to valid range
        x0, y0 = max(0, bbox[0][0]), max(0, bbox[0][1])
        x1, y1 = min(W, bbox[1][0]), min(H, bbox[1][1])
        if x1 <= x0 or y1 <= y0:
            continue
        sl = layer(); sd = ImageDraw.Draw(sl)
        sd.ellipse([(x0, y0), (x1, y1)], fill=fill, outline=outline, width=lw)
        base = comp(base, sl)

    # 4. Black pivot dots at all armature junction points
    dots_l = layer(); dd = ImageDraw.Draw(dots_l)
    pivots = [
        (80, 90), (590, 90), (1100, 90),
        (250, 250), (590, 250), (930, 250),
        (80, 200), (20, 200), (180, 200),
        (1100, 195), (1000, 195),
        (250, 420), (250, 570), (130, 570), (430, 570),
    ]
    for px, py in pivots:
        dd.ellipse([(px - 8, py - 8), (px + 8, py + 8)], fill=(18, 18, 18, 255))
    base = comp(base, dots_l)

    # 5. Small weight dots hanging at the end of each terminal wire
    wt_l = layer(); wd = ImageDraw.Draw(wt_l)
    weights = [
        (20, 370, (210, 32, 38, 230)),
        (180, 350, (24, 78, 200, 225)),
        (1000, 355, (235, 192, 8, 215)),
        (130, 590, (24, 78, 200, 220)),
        (430, 590, (235, 192, 8, 215)),
    ]
    for wx, wy, wfill in weights:
        wd.ellipse([(wx - 18, wy - 18), (wx + 18, wy + 18)], fill=wfill, outline=(18, 18, 18, 255), width=3)
    base = comp(base, wt_l)

    return base


def img_klimt_20260905():
    """Gustav Klimt — dark bg, dense gold mosaics, teal/rust accents — enterprise privacy, developer tooling, wellbeing ethics theme."""
    base = Image.new("RGB", (W, H), (10, 6, 2))  # near-black bg

    # 1. Deep golden central glow — the 'vault' of EFS customer-held data at centre
    glow_l = layer()
    gd = ImageDraw.Draw(glow_l)
    gd.ellipse([(260, 40), (960, 590)], fill=(120, 82, 10, 40))
    gd.ellipse([(360, 110), (860, 520)], fill=(148, 108, 20, 48))
    gd.ellipse([(460, 190), (760, 430)], fill=(172, 130, 32, 38))
    base = comp(base, glow_l)

    # 2. Dense gold mosaic tile field — Klimt decorative language
    mosaic_l = layer()
    md = ImageDraw.Draw(mosaic_l)
    gold_shades = [
        (215, 178, 58), (198, 158, 42), (232, 200, 84),
        (176, 138, 36), (244, 214, 106), (258, 224, 64),
        (188, 150, 48), (166, 128, 30), (250, 208, 78),
    ]
    for _ in range(460):
        x = rng.randint(40, W - 40)
        y = rng.randint(25, H - 25)
        s = rng.randint(3, 18)
        shade = rng.choice(gold_shades)
        alpha = rng.randint(75, 215)
        shape = rng.randint(0, 3)
        if shape == 0:
            md.rectangle([(x, y), (x + s, y + s)], fill=(shade[0], shade[1], shade[2], alpha))
        elif shape == 1:
            md.ellipse([(x, y), (x + s, y + s)], fill=(shade[0], shade[1], shade[2], alpha))
        elif shape == 2:
            md.polygon([(x, y + s), (x + s // 2, y), (x + s, y + s)],
                       fill=(shade[0], shade[1], shade[2], alpha))
        else:
            md.rectangle([(x, y), (x + s * 2, y + s // 3)],
                         fill=(shade[0], shade[1], shade[2], alpha))
    base = comp(base, mosaic_l)

    # 3. Teal arc rings — three concentric data-sovereignty boundaries (EFS layered trust model)
    teal_l = layer()
    td = ImageDraw.Draw(teal_l)
    for cx, cy, radii in [
        (600, 315, range(80, 280, 38)),   # central vault — EFS
        (160, 480, range(50, 180, 32)),   # bottom-left node — developer tooling
        (1040, 140, range(40, 160, 28)),  # top-right node — wellbeing research
    ]:
        for r in radii:
            a_start = rng.randint(0, 60)
            a_end = rng.randint(175, 340)
            td.arc([(cx - r, cy - r), (cx + r, cy + r)],
                   start=a_start, end=a_end,
                   fill=(34, 152, 132, rng.randint(50, 130)), width=rng.randint(2, 5))
    base = comp(base, teal_l)

    # 4. Gold spiral swirls — Klimt constitutional-complexity motif
    spiral_l = layer()
    sd = ImageDraw.Draw(spiral_l)
    for cx, cy, maxr in [(200, 120, 160), (600, 315, 200), (980, 480, 145), (820, 80, 110)]:
        for r in range(16, maxr, 22):
            sd.arc([(cx - r, cy - r), (cx + r, cy + r)],
                   start=rng.randint(0, 90), end=rng.randint(160, 320),
                   fill=(215, 178, 58, rng.randint(60, 150)), width=rng.randint(2, 4))
    base = comp(base, spiral_l)

    # 5. Rust accent dots — human-in-the-loop / wellbeing warmth counterpoint
    rust_l = layer()
    rd = ImageDraw.Draw(rust_l)
    rust_shades = [(178, 68, 32), (196, 84, 40), (158, 54, 24), (210, 100, 52)]
    for _ in range(48):
        x = rng.randint(30, W - 30)
        y = rng.randint(30, H - 30)
        s = rng.randint(4, 14)
        shade = rng.choice(rust_shades)
        rd.ellipse([(x, y), (x + s, y + s)],
                   fill=(shade[0], shade[1], shade[2], rng.randint(100, 200)))
    base = comp(base, rust_l)

    return base


def img_kandinsky_20260906():
    """Wassily Kandinsky style — bold primaries, diagonal grid, circles + triangles — IPO milestone, browser launch, security research theme."""
    base = Image.new("RGB", (W, H), (18, 34, 72))  # prussian-blue bg

    draw = ImageDraw.Draw(base)

    # 1. Faint diagonal grid — characteristic Kandinsky scaffolding
    grid_col = (38, 62, 118)
    step = 58
    for i in range(-H, W + H, step):
        draw.line([(i, 0), (i + H, H)], fill=grid_col, width=1)
        draw.line([(i + H, 0), (i, H)], fill=grid_col, width=1)

    # 2. Large gold central circle — the IPO milestone / capital event
    ipo_l = layer()
    id_ = ImageDraw.Draw(ipo_l)
    cx, cy = 580, 295
    for r, alpha in [(140, 80), (115, 140), (90, 200), (65, 240), (38, 255)]:
        id_.ellipse([(cx - r, cy - r), (cx + r, cy + r)],
                    fill=(255, 210, 40, alpha))
    # inner dark centre — the unknown (private financials)
    id_.ellipse([(cx - 20, cy - 20), (cx + 20, cy + 20)],
                fill=(18, 34, 72, 255))
    base = comp(base, ipo_l)

    # 3. Bold red triangle — security alert / vulnerability detection
    tri_l = layer()
    td = ImageDraw.Draw(tri_l)
    td.polygon([(130, 480), (240, 290), (350, 480)], fill=(210, 42, 42, 220))
    # inner highlight
    td.polygon([(160, 465), (240, 320), (318, 465)], fill=(240, 80, 60, 120))
    base = comp(base, tri_l)

    # 4. Blue rectangle — browser window / sandboxed frame
    browser_l = layer()
    bd = ImageDraw.Draw(browser_l)
    bd.rectangle([(820, 140), (1080, 340)], fill=(40, 90, 210, 200))
    # address bar stripe
    bd.rectangle([(835, 155), (1065, 185)], fill=(70, 120, 240, 200))
    # tab nubs
    for tx in [835, 905, 975]:
        bd.rectangle([(tx, 145), (tx + 60, 160)], fill=(60, 110, 230, 180))
    # content lines
    for ly in [205, 225, 245, 265, 285, 305]:
        bd.rectangle([(840, ly), (1060, ly + 8)], fill=(140, 180, 255, 120))
    base = comp(base, browser_l)

    # 5. Arc connectors from circle to triangle and circle to browser — Kandinsky radiating lines
    arc_l = layer()
    ad = ImageDraw.Draw(arc_l)
    # IPO circle → security triangle apex
    for off in [-3, 0, 3]:
        ad.line([(cx - 90 + off, cy + 30), (240 + off, 300)],
                fill=(255, 210, 40, 160), width=2)
    # IPO circle → browser rect
    for off in [-3, 0, 3]:
        ad.line([(cx + 100, cy - 20 + off), (820, 240 + off)],
                fill=(120, 180, 255, 160), width=2)
    base = comp(base, arc_l)

    # 6. Scatter of small geometric accents — Kandinsky vocabulary
    acc_l = layer()
    acd = ImageDraw.Draw(acc_l)

    # Small yellow circle — top-left
    acd.ellipse([(90, 80), (170, 160)], fill=(255, 220, 0, 200))
    acd.ellipse([(108, 98), (152, 142)], fill=(255, 200, 20, 120))

    # Black + gold circle — upper-right corner
    acd.ellipse([(960, 60), (1060, 160)], fill=(10, 10, 40, 230))
    acd.ellipse([(978, 78), (1042, 142)], fill=(255, 200, 40, 160))

    # Red mini-rectangle — lower-right accent
    acd.rectangle([(900, 460), (980, 510)], fill=(200, 45, 45, 190))

    # Teal arc sweep — lower-left decorative
    acd.arc([(30, 360), (200, 530)], start=200, end=340, fill=(40, 200, 180, 200), width=6)

    # Small diagonal bar — upper-centre accent
    acd.rectangle([(500, 60), (620, 90)], fill=(255, 110, 20, 200))

    base = comp(base, acc_l)

    # 7. Fine dot scatter — energy texture across the canvas
    dot_l = layer()
    dd = ImageDraw.Draw(dot_l)
    dot_cols = [(255, 220, 40), (80, 140, 255), (220, 50, 50), (40, 200, 180), (255, 140, 40)]
    for _ in range(320):
        x = rng.randint(0, W)
        y = rng.randint(0, H)
        r = rng.randint(1, 4)
        col = rng.choice(dot_cols)
        dd.ellipse([(x - r, y - r), (x + r, y + r)],
                   fill=(col[0], col[1], col[2], rng.randint(60, 160)))
    base = comp(base, dot_l)

    return base


def img_klee_20260907():
    """Paul Klee colour-grid style — AI education, Claude Academy, and learning pathway theme.
    Warm-to-cool mosaic of course-module cells connected by node circles and path lines,
    representing structured learning journeys across AI literacy and developer skills.
    """
    base = Image.new("RGB", (W, H), (22, 16, 10))  # deep warm-brown bg

    # 1. Colour-grid cells — each cell = a learning module category
    grid_l = layer()
    gd = ImageDraw.Draw(grid_l)
    cols = 9
    rows = 5
    cw = W // cols
    ch = H // rows
    # 9 hues — one per learning domain (AI fluency, delegation, description, discernment,
    # diligence, build-with-claude, responsible-use, K-12, developer-agents)
    palette = [
        (210, 70,  50),   # AI fluency fundamentals — deep red
        (230, 130, 40),   # delegation — amber
        (220, 200, 50),   # description — gold
        (120, 210, 65),   # discernment — lime green
        (50,  195, 125),  # diligence — teal
        (45,  170, 215),  # build-with-claude — sky blue
        (60,  95,  225),  # responsible-use — cobalt
        (120, 55,  215),  # K-12 education — violet
        (205, 60,  170),  # developer-agents — magenta
    ]
    for ci in range(cols):
        base_col = palette[ci % len(palette)]
        for ri in range(rows):
            # Brightness ramps from dim (top-left) to bright (centre-bottom)
            brightness = int(70 + ri * 28 + ci * 8 + rng.randint(-10, 15))
            brightness = max(55, min(230, brightness))
            cell_col = tuple(min(255, int(c * brightness / 185)) for c in base_col)
            x0, y0 = ci * cw, ri * ch
            x1, y1 = x0 + cw - 3, y0 + ch - 3
            gd.rectangle([(x0, y0), (x1, y1)], fill=(cell_col[0], cell_col[1], cell_col[2], 195))
    base = comp(base, grid_l)

    # 2. Dark Klee grid lines — structural skeleton
    lines_l = layer()
    ld = ImageDraw.Draw(lines_l)
    for ci in range(cols + 1):
        ld.line([(ci * cw, 0), (ci * cw, H)], fill=(12, 7, 3, 240), width=5)
    for ri in range(rows + 1):
        ld.line([(0, ri * ch), (W, ri * ch)], fill=(12, 7, 3, 240), width=5)
    base = comp(base, lines_l)

    # 3. Learning path lines — diagonal connections across the grid
    path_l = layer()
    pd = ImageDraw.Draw(path_l)
    # Three curved-ish paths spanning the image (simulated with line segments)
    paths = [
        [(0, 3 * ch), (2 * cw, 2 * ch), (4 * cw, 1 * ch), (6 * cw, 2 * ch), (W, 1 * ch)],
        [(0, 5 * ch), (2 * cw, 3 * ch), (4 * cw, 4 * ch), (6 * cw, 2 * ch), (W, 3 * ch)],
        [(cw, 0),     (3 * cw, 2 * ch), (5 * cw, ch),     (7 * cw, 3 * ch), (W, 2 * ch)],
    ]
    path_colors = [
        (255, 230, 180, 160),
        (180, 240, 210, 140),
        (200, 210, 255, 130),
    ]
    for pts, col in zip(paths, path_colors):
        for i in range(len(pts) - 1):
            pd.line([pts[i], pts[i + 1]], fill=col, width=3)
    base = comp(base, path_l)

    # 4. White node circles at key grid intersections — course completion checkpoints
    nodes_l = layer()
    nd = ImageDraw.Draw(nodes_l)
    # "Completed" nodes: filled white; "future" nodes: outline only
    completed = [(1, 1), (2, 2), (3, 1), (4, 3), (5, 2), (6, 1), (7, 2)]
    future    = [(2, 4), (4, 4), (6, 3), (8, 2), (1, 3)]
    for ci, ri in completed:
        nx, ny = ci * cw, ri * ch
        r = 11
        nd.ellipse([(nx - r, ny - r), (nx + r, ny + r)],
                   fill=(255, 255, 240, 235), outline=(12, 7, 3, 255), width=2)
        # inner dot — a tiny coral pip indicating "done"
        nd.ellipse([(nx - 4, ny - 4), (nx + 4, ny + 4)], fill=(232, 115, 74, 220))
    for ci, ri in future:
        nx, ny = ci * cw, ri * ch
        r = 9
        nd.ellipse([(nx - r, ny - r), (nx + r, ny + r)],
                   fill=(0, 0, 0, 0), outline=(230, 230, 220, 180), width=2)
    base = comp(base, nodes_l)

    # 5. Scattered knowledge-spark dots — learning momentum texture
    sparks_l = layer()
    sd = ImageDraw.Draw(sparks_l)
    spark_cols = [(255, 240, 190), (200, 255, 215), (190, 215, 255), (255, 200, 215)]
    for _ in range(70):
        sx = rng.randint(0, W)
        sy = rng.randint(0, H)
        sr = rng.randint(2, 5)
        sc = spark_cols[rng.randint(0, len(spark_cols) - 1)]
        sd.ellipse([(sx - sr, sy - sr), (sx + sr, sy + sr)],
                   fill=(sc[0], sc[1], sc[2], rng.randint(70, 150)))
    base = comp(base, sparks_l)

    return base


def img_franzmarc_20260908():
    """Franz Marc — rich jewel-toned bg, stylised lab-instrument and organic shapes —
    MHS physical lab agents, mid-conversation tool changes, Admin API GA theme.
    Deep amethyst bg; stylised microscope / liquid-handler circles; robotic-arm arcs;
    jewel-toned particle field; central glow representing the hardware-AI interface.
    """
    base = Image.new("RGB", (W, H), (30, 12, 58))   # deep amethyst bg

    # 1. Background gradient wash — amethyst to deep teal-indigo
    bg_l = layer()
    bg_d = ImageDraw.Draw(bg_l)
    for y in range(0, H, 3):
        t = y / H
        r = int(30 + t * 10)
        g = int(12 + t * 42)
        b = int(58 + t * 60)
        bg_d.line([(0, y), (W, y)], fill=(r, g, b, 80))
    base = comp(base, bg_l)

    # 2. Large central hardware-interface glow — the MHS "connection point"
    glow_l = layer()
    gd = ImageDraw.Draw(glow_l)
    # Outer amber glow
    gd.ellipse([(380, 130), (820, 500)], fill=(190, 130, 20, 30))
    gd.ellipse([(430, 170), (770, 460)], fill=(210, 155, 30, 40))
    gd.ellipse([(480, 210), (720, 420)], fill=(230, 185, 55, 45))
    base = comp(base, glow_l)

    # 3. Stylised microscope eyepiece forms — concentric ring pairs (cobalt + teal)
    scope_l = layer()
    sd = ImageDraw.Draw(scope_l)
    scopes = [
        (200, 200, 120, (25, 100, 215), (15, 60, 140)),   # left microscope
        (600, 290, 155, (20, 155, 115), (10, 80, 65)),     # centre liquid handler
        (980, 180, 100, (135, 45, 195), (75, 20, 110)),    # right spectrometer
    ]
    for (cx, cy, r, fill_col, out_col) in scopes:
        # Outer ring
        sd.ellipse(
            [(cx - r, cy - r), (cx + r, cy + r)],
            outline=(out_col[0], out_col[1], out_col[2], 230), width=8
        )
        # Inner ring (eyepiece lens)
        ri = int(r * 0.58)
        sd.ellipse(
            [(cx - ri, cy - ri), (cx + ri, cy + ri)],
            fill=(fill_col[0], fill_col[1], fill_col[2], 120),
            outline=(fill_col[0], fill_col[1], fill_col[2], 200), width=5
        )
        # Centre pip — agent "eye"
        rp = 12
        sd.ellipse([(cx - rp, cy - rp), (cx + rp, cy + rp)],
                   fill=(255, 230, 120, 220))
    base = comp(base, scope_l)

    # 4. Robotic-arm sweep arcs — long curved paths connecting instruments
    arcs_l = layer()
    ad = ImageDraw.Draw(arcs_l)
    # Simulate arcs with polyline segments (smooth enough at this resolution)
    arm_paths = [
        # Left microscope → centre liquid handler
        [(200, 200), (310, 120), (450, 160), (600, 290)],
        # Centre liquid handler → right spectrometer
        [(600, 290), (730, 200), (850, 145), (980, 180)],
        # Right spectrometer → bottom right (data output)
        [(980, 180), (1060, 310), (1100, 440), (1060, 560)],
        # Left microscope → bottom left
        [(200, 200), (150, 350), (120, 490), (160, 590)],
    ]
    arm_colors = [
        (255, 180, 50, 160),    # amber
        (80, 220, 200, 150),    # teal
        (180, 100, 255, 140),   # violet
        (255, 140, 80, 130),    # coral-amber
    ]
    for pts, col in zip(arm_paths, arm_colors):
        for i in range(len(pts) - 1):
            ad.line([pts[i], pts[i + 1]], fill=col, width=4)
        # Small endpoint dot
        ex, ey = pts[-1]
        ad.ellipse([(ex - 7, ey - 7), (ex + 7, ey + 7)], fill=col)
    base = comp(base, arcs_l)

    # 5. Liquid-handler tube forms — vertical/diagonal rectangles (emerald + teal)
    tubes_l = layer()
    td = ImageDraw.Draw(tubes_l)
    tubes = [
        [(560, 80), (580, 290)],    # left tube pair
        [(590, 80), (610, 290)],
        [(620, 85), (640, 295)],
        [(880, 60), (900, 200)],    # right tube cluster
        [(910, 60), (930, 200)],
    ]
    tube_cols = [
        (20, 190, 130, 180), (20, 190, 130, 160), (20, 160, 110, 150),
        (90, 40, 200, 170), (90, 40, 200, 145),
    ]
    for (p0, p1), col in zip(tubes, tube_cols):
        td.rectangle([p0, p1], fill=col, outline=(255, 255, 255, 80), width=2)
    base = comp(base, tubes_l)

    # 6. Jewel-toned particle field — lab measurement data scatter
    particles_l = layer()
    pd = ImageDraw.Draw(particles_l)
    jewels = [
        (212, 175, 55),   # gold
        (30, 200, 155),   # emerald
        (100, 60, 220),   # violet
        (220, 80, 55),    # ruby
        (55, 155, 230),   # sapphire
        (190, 50, 165),   # amethyst
    ]
    for _ in range(180):
        px = rng.randint(0, W)
        py = rng.randint(0, H)
        pr = rng.randint(2, 7)
        pc = jewels[rng.randint(0, len(jewels) - 1)]
        pd.ellipse([(px - pr, py - pr), (px + pr, py + pr)],
                   fill=(pc[0], pc[1], pc[2], rng.randint(60, 170)))
    base = comp(base, particles_l)

    return base


def img_moholy_20260910():
    """László Moholy-Nagy Bauhaus style — transparent overlapping geometry, provable trust theme."""
    base = Image.new("RGB", (W, H), (248, 248, 244))  # near-white Bauhaus bg

    # 1. Large overlapping transparent primary circles
    circles_l = layer()
    cd = ImageDraw.Draw(circles_l)
    circles = [
        ((80,  60,  680, 560), (220, 40,  40,  90)),   # large red left
        ((300, 20,  950, 580), (30,  80,  210, 80)),    # large blue centre
        ((520, 100, 1160, 590), (255, 200, 20,  80)),   # large yellow right
        ((160, 200, 640, 590), (20,  160, 90,  70)),    # medium green overlap
    ]
    for bbox, fill in circles:
        cd.ellipse(bbox, fill=fill)
    base = comp(base, circles_l)

    # 2. Overlapping transparent rectangles — Bauhaus grid logic
    rects_l = layer()
    rd = ImageDraw.Draw(rects_l)
    rects = [
        ((0,   260, 420, 630), (220, 40,  40,  55)),   # red bar lower-left
        ((380, 0,   780, 320), (30,  80,  210, 60)),    # blue bar upper-mid
        ((700, 310, 1200, 630), (255, 200, 20,  50)),   # yellow bar lower-right
        ((500, 130, 900, 490), (20,  160, 90,  45)),    # green rectangle centre
    ]
    for bbox, fill in rects:
        rd.rectangle(bbox, fill=fill)
    base = comp(base, rects_l)

    # 3. Thin black structural lines — Bauhaus scaffold
    lines_l = layer()
    ld = ImageDraw.Draw(lines_l)
    structural = [
        ((0, 315), (W, 315)),      # horizontal midline
        ((600, 0), (600, H)),      # vertical midline
        ((0, 0), (600, 315)),      # top-left diagonal
        ((600, 315), (W, H)),      # bottom-right diagonal
        ((600, 0), (W, 315)),      # top-right diagonal
        ((0, 315), (600, H)),      # bottom-left diagonal
    ]
    for p1, p2 in structural:
        ld.line([p1, p2], fill=(20, 20, 20, 200), width=3)
    base = comp(base, lines_l)

    # 4. Small concentric circle pairs — Moholy-Nagy "light modulators"
    mods_l = layer()
    md = ImageDraw.Draw(mods_l)
    modulators = [
        (180, 158, 60, (220, 40, 40)),
        (600, 315, 90, (30, 80, 210)),
        (970, 200, 55, (255, 200, 20)),
        (430, 490, 45, (20, 160, 90)),
        (840, 480, 38, (160, 40, 200)),
    ]
    for (cx, cy, r, col) in modulators:
        for ring_r, alpha in [(r, 190), (int(r * 0.65), 150), (int(r * 0.32), 120)]:
            md.ellipse(
                [(cx - ring_r, cy - ring_r), (cx + ring_r, cy + ring_r)],
                outline=(col[0], col[1], col[2], alpha), width=4
            )
        # Centre pip
        rp = 7
        md.ellipse([(cx - rp, cy - rp), (cx + rp, cy + rp)],
                   fill=(col[0], col[1], col[2], 230))
    base = comp(base, mods_l)

    # 5. Fine grid overlay — Bauhaus systematic order
    grid_l = layer()
    gd = ImageDraw.Draw(grid_l)
    for x in range(0, W + 1, 120):
        gd.line([(x, 0), (x, H)], fill=(20, 20, 20, 18), width=1)
    for y in range(0, H + 1, 90):
        gd.line([(0, y), (W, y)], fill=(20, 20, 20, 18), width=1)
    base = comp(base, grid_l)

    # 6. Small primary-colour squares scattered — data nodes
    nodes_l = layer()
    nd = ImageDraw.Draw(nodes_l)
    node_palette = [
        (220, 40, 40, 180), (30, 80, 210, 180),
        (255, 200, 20, 200), (20, 160, 90, 170), (160, 40, 200, 160),
    ]
    positions = [
        (60, 80), (160, 520), (340, 350), (480, 220), (720, 80),
        (880, 380), (1050, 120), (1120, 550), (260, 70), (540, 570),
    ]
    sizes = [22, 18, 14, 20, 16, 24, 12, 18, 15, 20]
    for i, (px, py) in enumerate(positions):
        col = node_palette[i % len(node_palette)]
        s = sizes[i]
        nd.rectangle([(px - s, py - s), (px + s, py + s)],
                     fill=col, outline=(20, 20, 20, 160), width=2)
    base = comp(base, nodes_l)

    return base


def img_malevich_20260911():
    """Kazimir Malevich Suprematism — threat intelligence / distillation attacks theme.
    Warm cream bg, large tilted black wedge (threat actor mass), bold red X-cross
    (attack vectors), navy wide bar (firewall barrier), scattered yellow rectangles
    (detections/alerts), thin diagonal red lines (data exfiltration), white-framed
    black square (contained threat node).
    """
    base = Image.new("RGB", (W, H), (238, 234, 218))  # warm cream / Suprematist ground

    def rotated_rect(cx, cy, hw, hh, angle_deg):
        rad = math.radians(angle_deg)
        corners = [(-hw, -hh), (hw, -hh), (hw, hh), (-hw, hh)]
        return [(cx + p[0]*math.cos(rad) - p[1]*math.sin(rad),
                 cy + p[0]*math.sin(rad) + p[1]*math.cos(rad)) for p in corners]

    # 1. Large tilted black wedge (upper-left) — threat actor mass
    wl = layer()
    wd = ImageDraw.Draw(wl)
    wd.polygon(rotated_rect(195, 195, 225, 165, -22), fill=(16, 16, 16, 255))
    base = comp(base, wl)

    # 2. Bold red bar — attack vector 1 (shallow diagonal, lower-left to upper-right)
    r1 = layer()
    r1d = ImageDraw.Draw(r1)
    r1d.polygon(rotated_rect(600, 305, 530, 23, -8), fill=(212, 22, 22, 235))
    base = comp(base, r1)

    # 3. Bold red bar — attack vector 2 (steeper crossing diagonal)
    r2 = layer()
    r2d = ImageDraw.Draw(r2)
    r2d.polygon(rotated_rect(600, 275, 490, 20, 17), fill=(212, 22, 22, 215))
    base = comp(base, r2)

    # 4. Navy wide horizontal rectangle — firewall / defensive barrier
    nl = layer()
    nd = ImageDraw.Draw(nl)
    nd.polygon(rotated_rect(910, 468, 245, 46, -3), fill=(18, 30, 128, 248))
    base = comp(base, nl)

    # 5. Scattered yellow rectangles — detected threats / alert fragments
    yl = layer()
    yd = ImageDraw.Draw(yl)
    detections = [
        (725, 138, 52, 15, 13),
        (985, 198, 46, 13, -9),
        (835, 392, 56, 14, 19),
        (1058, 332, 50, 12, -6),
        (138, 434, 48, 14, 11),
        (382, 512, 54, 15, -15),
        (510, 162, 44, 12, 7),
    ]
    for cx, cy, hw, hh, ang in detections:
        yd.polygon(rotated_rect(cx, cy, hw, hh, ang), fill=(228, 188, 0, 232))
    base = comp(base, yl)

    # 6. White-framed black square — contained / neutralised threat node
    fl = layer()
    fd = ImageDraw.Draw(fl)
    fd.polygon(rotated_rect(1055, 98, 66, 66, 12), fill=(245, 242, 230, 210))
    fd.polygon(rotated_rect(1055, 98, 44, 44, 12), fill=(16, 16, 16, 230))
    base = comp(base, fl)

    # 7. Thin red diagonal lines (upper band) — data exfiltration traces
    ll = layer()
    ld = ImageDraw.Draw(ll)
    for i in range(6):
        x_off = i * 86
        ld.line([(48 + x_off, 22), (175 + x_off, 92)], fill=(212, 22, 22, 135), width=3)
    base = comp(base, ll)

    # 8. Small navy tilted rectangle — secondary structural accent (lower-right)
    al = layer()
    ad = ImageDraw.Draw(al)
    ad.polygon(rotated_rect(1080, 560, 105, 18, -8), fill=(18, 30, 128, 190))
    base = comp(base, al)

    return base


def img_seurat_20260912():
    """Georges Seurat pointillist style — plugin eval / quality scoring theme.
    Thousands of tiny scored dots accumulate into three overlapping score-disc forms —
    representing the plugin result, no-plugin baseline, and delta — on a deep midnight bg.
    Spectral dot trails connect the discs like CI pipeline edges.
    """
    base = Image.new("RGB", (W, H), (10, 14, 40))   # deep midnight navy

    draw = ImageDraw.Draw(base)

    # 1. Background dot field — faint blue-grey scatter across full canvas
    for _ in range(5000):
        x = rng.randint(0, W)
        y = rng.randint(0, H)
        r = rng.randint(1, 2)
        val = rng.randint(20, 65)
        draw.ellipse([(x-r, y-r), (x+r, y+r)], fill=(val, val+5, val+25))

    # 2. Three score discs: plugin result (left), baseline (right), delta (top-centre)
    discs = [
        (310, 340, [                               # plugin disc — warm amber/gold tones
            (255, 215, 40),   # gold core
            (255, 170, 30),   # amber
            (240, 110, 30),   # coral-orange
            (200, 60, 50),    # red outer
            (140, 30, 80),    # deep rose
        ]),
        (890, 340, [                               # baseline disc — cool blue tones
            (100, 210, 255),  # sky-blue core
            (60, 155, 235),   # azure
            (30, 100, 210),   # cobalt
            (20, 55, 170),    # deep blue
            (15, 25, 120),    # navy outer
        ]),
        (600, 160, [                               # delta disc — green positive diff
            (120, 255, 140),  # bright mint core
            (70, 210, 100),   # green
            (40, 160, 80),    # forest
            (20, 110, 60),    # dark green
            (10, 65, 40),     # deep green outer
        ]),
    ]

    for cx, cy, colours in discs:
        radii = [25, 58, 92, 126, 158]
        for ring_r, col in zip(radii, colours):
            rl = layer()
            rd = ImageDraw.Draw(rl)
            n_dots = 900 if ring_r < 60 else 1400
            for _ in range(n_dots):
                angle = rng.uniform(0, 2 * math.pi)
                dist = rng.gauss(ring_r, 9)
                dx = int(cx + dist * math.cos(angle))
                dy = int(cy + dist * math.sin(angle))
                dr = rng.randint(2, 5)
                alpha = int(220 * math.exp(-0.5 * ((dist - ring_r) / 9) ** 2))
                rd.ellipse([(dx-dr, dy-dr), (dx+dr, dy+dr)],
                           fill=(col[0], col[1], col[2], max(0, min(255, alpha))))
            base = comp(base, rl)

    # 3. CI pipeline dot trails connecting discs — spectral coloured arcs
    trail_specs = [
        (310, 340, 600, 160, (255, 180, 60)),    # plugin → delta  (amber)
        (890, 340, 600, 160, (80,  190, 255)),   # baseline → delta (blue)
        (310, 340, 890, 340, (160, 255, 180)),   # plugin → baseline (green)
    ]
    for ax, ay, bx, by, col in trail_specs:
        tl = layer()
        td = ImageDraw.Draw(tl)
        for t_i in range(220):
            t = t_i / 219
            bow = -55 * math.sin(math.pi * t)
            mx = ax + (bx - ax) * t
            my = ay + (by - ay) * t + bow
            dr = rng.randint(2, 5)
            alpha = int(190 * math.sin(math.pi * t))
            td.ellipse([(mx-dr, my-dr), (mx+dr, my+dr)],
                       fill=(col[0], col[1], col[2], alpha))
        base = comp(base, tl)

    # 4. Foreground score-scatter — bright spectral dots across lower half (raw data points)
    spectral = [
        (255, 70, 50),  (255, 150, 20), (255, 235, 0),
        (50,  225, 85), (50,  155, 255),(190, 80,  255),
    ]
    sl = layer()
    sd = ImageDraw.Draw(sl)
    for _ in range(2200):
        x = rng.randint(0, W)
        y = rng.randint(250, H)
        r = rng.randint(1, 3)
        col = rng.choice(spectral)
        sd.ellipse([(x-r, y-r), (x+r, y+r)],
                   fill=(col[0], col[1], col[2], rng.randint(35, 130)))
    base = comp(base, sl)

    return base


def img_rothko_20260913():
    """Mark Rothko colour field — three gravely luminous bands — nuclear safeguards, weapons evals, cyber incidents."""
    # Near-black background — weight and depth
    base = Image.new("RGB", (W, H), (14, 11, 18))

    def soft_band(img, y0, y1, colour, feather=65):
        """Soft-edged Rothko colour band with feathered top and bottom."""
        bl = layer()
        bd = ImageDraw.Draw(bl)
        r, g, b = colour
        # Core solid band
        bd.rectangle([(90, y0 + feather), (W - 90, y1 - feather)], fill=(r, g, b, 210))
        # Feathered top edge
        for i in range(feather):
            alpha = int(175 * (i / feather))
            bd.rectangle([(90 + i, y0 + i), (W - 90 - i, y0 + i + 1)], fill=(r, g, b, alpha))
        # Feathered bottom edge
        for i in range(feather):
            alpha = int(175 * ((feather - i) / feather))
            bd.rectangle([(90 + i, y1 - i - 1), (W - 90 - i, y1 - i)], fill=(r, g, b, alpha))
        return comp(img, bl)

    # Top band — deep government-slate blue: nuclear partnership and national security
    base = soft_band(base, 35,  235, (32, 62, 128),  feather=60)
    # Middle band — dark warning amber: dual-use capability signal, widest and most luminous
    base = soft_band(base, 210, 420, (178, 98, 22),  feather=70)
    # Bottom band — deep crimson-rust: gravity of cyber incidents and autonomous access
    base = soft_band(base, 395, 595, (122, 28, 38),  feather=58)

    # Inner glow on middle (amber) band — heightened tension, luminous core
    gl = layer()
    gd = ImageDraw.Draw(gl)
    for i in range(45):
        alpha = int(55 * (1 - i / 45))
        y0g, y1g = 275 + i, 360 - i
        if y1g <= y0g:
            break
        gd.rectangle([(220 + i, y0g), (W - 220 - i, y1g)], fill=(230, 170, 60, alpha))
    base = comp(base, gl)

    # Subtle luminous edge on top band — government authority glint
    tl = layer()
    td = ImageDraw.Draw(tl)
    for i in range(35):
        alpha = int(45 * (1 - i / 35))
        td.rectangle([(150 + i, 80 + i), (W - 150 - i, 100 + i)], fill=(100, 150, 230, alpha))
    base = comp(base, tl)

    # Faint vertical texture — sense of weight and gravitas
    vl = layer()
    vd = ImageDraw.Draw(vl)
    for _ in range(180):
        x = rng.randint(90, W - 90)
        y0v = rng.randint(0, H - 80)
        y1v = y0v + rng.randint(30, 120)
        alpha = rng.randint(4, 18)
        shade = rng.randint(30, 80)
        vd.rectangle([(x, y0v), (x + 1, y1v)], fill=(shade, shade + 10, shade + 30, alpha))
    base = comp(base, vl)

    return base


def img_leger_20260915():
    """Fernand Léger mechanical style — per-command sandboxing, financial platform integrations, EU governance."""
    base = Image.new("RGB", (W, H), (10, 12, 18))

    # 1. Background: subtle blueprint grid
    gl = layer()
    gd = ImageDraw.Draw(gl)
    for x in range(0, W, 70):
        gd.line([(x, 0), (x, H)], fill=(35, 50, 75, 45), width=1)
    for y in range(0, H, 70):
        gd.line([(0, y), (W, y)], fill=(35, 50, 75, 45), width=1)
    base = comp(base, gl)

    # 2. Nested "sandbox" container frames — security isolation metaphor
    containers = [
        # (outer rect, inner rect, border_colour, fill_colour)
        ((40,  40,  540, 560), (70,  70,  510, 530), (210, 35,  35,  200), (210, 35,  35,  18)),
        ((120, 110, 460, 490), (148, 138, 432, 462), (235, 190, 0,   180), (235, 190, 0,   15)),
        ((200, 175, 390, 425), (224, 200, 366, 400), (30,  110, 220, 200), (30,  110, 220, 18)),
    ]
    for (ox0, oy0, ox1, oy1), (ix0, iy0, ix1, iy1), bc, fc in containers:
        fl = layer()
        fd = ImageDraw.Draw(fl)
        fd.rectangle([(ox0, oy0), (ox1, oy1)], fill=fc, outline=bc, width=5)
        fd.rectangle([(ix0, iy0), (ix1, iy1)], fill=(0, 0, 0, 0), outline=bc, width=3)
        base = comp(base, fl)

    # 3. Diagonal data-flow bars crossing the containers (Léger's bold flat planes)
    bars = [
        [(600, 0),   (W, 0),    (W, 100),  (550, 100)],   # yellow band — top right
        [(580, 180), (W, 180),  (W, 290),  (530, 290)],   # red band
        [(560, 360), (W, 360),  (W, 470),  (510, 470)],   # blue band
        [(540, 530), (W, 530),  (W, H),    (490, H)],     # white band — bottom right
    ]
    bar_colours = [
        (235, 190, 0,  200),
        (210, 35,  35, 190),
        (30,  110, 220, 195),
        (230, 225, 210, 160),
    ]
    for pts, col in zip(bars, bar_colours):
        bl = layer()
        bd = ImageDraw.Draw(bl)
        bd.polygon(pts, fill=col, outline=(0, 0, 0, 220))
        base = comp(base, bl)

    # 4. Large industrial wheel / gear — financial machinery (right-centre)
    wl = layer()
    wd = ImageDraw.Draw(wl)
    cx, cy, r_outer, r_inner = 870, 310, 190, 120
    wd.ellipse([(cx - r_outer, cy - r_outer), (cx + r_outer, cy + r_outer)],
               fill=(30, 110, 220, 70), outline=(30, 110, 220, 230), width=10)
    wd.ellipse([(cx - r_inner, cy - r_inner), (cx + r_inner, cy + r_inner)],
               fill=(0, 0, 0, 0), outline=(235, 190, 0, 190), width=6)
    for angle in range(0, 360, 30):
        rad = math.radians(angle)
        sx = cx + int(r_inner * math.cos(rad))
        sy = cy + int(r_inner * math.sin(rad))
        ex = cx + int(r_outer * math.cos(rad))
        ey = cy + int(r_outer * math.sin(rad))
        wd.line([(sx, sy), (ex, ey)], fill=(255, 255, 255, 80), width=4)
    # Gear teeth (small rectangles at perimeter)
    for angle in range(0, 360, 24):
        rad = math.radians(angle)
        tx = cx + int((r_outer - 10) * math.cos(rad))
        ty = cy + int((r_outer - 10) * math.sin(rad))
        tr = 12
        wd.rectangle([(tx - tr, ty - tr), (tx + tr, ty + tr)],
                     fill=(210, 35, 35, 160), outline=(0, 0, 0, 200), width=2)
    base = comp(base, wl)

    # 5. Rivet / bolt dots at bar edges — Léger's industrial texture
    rl = layer()
    rd = ImageDraw.Draw(rl)
    rivet_positions = [
        (600, 50), (720, 50), (840, 50), (960, 50), (1080, 50), (1180, 50),
        (580, 235), (700, 235), (820, 235), (940, 235), (1060, 235), (1180, 235),
        (560, 415), (680, 415), (800, 415), (920, 415), (1040, 415), (1160, 415),
    ]
    for rx, ry in rivet_positions:
        rr = 8
        rd.ellipse([(rx - rr, ry - rr), (rx + rr, ry + rr)],
                   fill=(215, 210, 195, 200), outline=(0, 0, 0, 210), width=3)
    base = comp(base, rl)

    return base


def img_miro_20260916():
    """Joan Miró — deep indigo bg, biomorphic blobs + stars — Fermat proof & LLM gateway headers theme."""
    base = Image.new("RGB", (W, H), (14, 10, 40))

    # 1. Large primary biomorphic blobs (bold outlines, flat fills — Miró hallmarks)
    bl = layer()
    bd = ImageDraw.Draw(bl)
    # Red amorphous blob — top-left quadrant (mathematical structure)
    bd.ellipse([(55, 75), (340, 310)], fill=(215, 35, 55, 240), outline=(0, 0, 0, 255), width=6)
    bd.ellipse([(200, 190), (400, 370)], fill=(215, 35, 55, 190))   # extends blob organically
    # Yellow blob — upper-centre (proof node / theorem crown)
    bd.ellipse([(480, 45), (700, 250)], fill=(235, 195, 20, 240), outline=(0, 0, 0, 255), width=6)
    # Blue blob — right side (gateway / signal flow)
    bd.ellipse([(855, 195), (1140, 450)], fill=(35, 115, 205, 240), outline=(0, 0, 0, 255), width=6)
    # Small green accent — lower-left (Lean / formal system symbol)
    bd.ellipse([(80, 440), (220, 565)], fill=(55, 170, 95, 235), outline=(0, 0, 0, 255), width=4)
    # Small coral teardrop — lower-centre (connector endpoint)
    bd.ellipse([(540, 480), (660, 595)], fill=(232, 115, 74, 230), outline=(0, 0, 0, 255), width=4)
    base = comp(base, bl)

    # 2. Thin white connecting lines between blob centres (gateway header flow)
    ll = layer()
    ld = ImageDraw.Draw(ll)
    ld.line([(200, 195), (590, 148)], fill=(245, 242, 225, 200), width=3)   # red → yellow
    ld.line([(590, 148), (998, 322)], fill=(245, 242, 225, 200), width=3)   # yellow → blue
    ld.line([(150, 315), (150, 490)], fill=(245, 242, 225, 160), width=2)   # red → green (vertical)
    ld.line([(150, 490), (600, 537)], fill=(245, 242, 225, 140), width=2)   # green → coral
    base = comp(base, ll)

    # 3. Stars scattered across dark background (Miró's signature sky dots = proof steps)
    sl = layer()
    sd = ImageDraw.Draw(sl)
    star_coords = [
        (42, 38), (710, 68), (385, 165), (825, 98), (1158, 172),
        (330, 490), (565, 385), (1058, 535), (128, 548), (762, 518),
        (458, 572), (945, 58), (685, 438), (208, 382), (1115, 350),
        (895, 560), (468, 295), (1040, 245), (350, 52), (620, 580),
    ]
    for (sx, sy) in star_coords:
        r = rng.randint(3, 7)
        sd.ellipse([(sx - r, sy - r), (sx + r, sy + r)], fill=(245, 240, 220, 210))
    base = comp(base, sl)

    # 4. Small white circles with black outlines at line junction nodes (Miró's characteristic dots)
    dl = layer()
    dd = ImageDraw.Draw(dl)
    for (dx, dy) in [(200, 195), (590, 148), (998, 322), (150, 490), (600, 537)]:
        dd.ellipse([(dx - 13, dy - 13), (dx + 13, dy + 13)],
                   fill=(245, 240, 220, 235), outline=(0, 0, 0, 255), width=3)
    base = comp(base, dl)

    return base


def img_mondrian_20260914():
    """Piet Mondrian Broadway Boogie-Woogie — usage quotas, structured limits, declarative config."""
    base = Image.new("RGB", (W, H), (242, 238, 222))
    draw = ImageDraw.Draw(base)

    YELLOW = (255, 210, 0)
    RED    = (212, 32, 32)
    BLUE   = (22, 72, 196)
    BLACK  = (16, 16, 16)
    BW     = 18  # band width — slightly bolder than previous Mondrian entries

    # Uneven grid to reflect "changed proportions" — the quota story
    vx = [0, 95, 210, 350, 510, 660, 810, 950, 1090, W]
    hy = [0, 90, 195, 310, 420, 530, H]

    # 1. Yellow grid bands (the "quota grid" skeleton)
    for gx in vx[1:-1]:
        draw.rectangle([(gx - BW//2, 0), (gx + BW//2, H)], fill=YELLOW)
    for gy in hy[1:-1]:
        draw.rectangle([(0, gy - BW//2), (W, gy + BW//2)], fill=YELLOW)

    # 2. Filled coloured cells — asymmetric to echo "17% reduction"
    inset = BW // 2 + 2
    coloured = [
        (0, 0, RED),    (2, 1, BLUE),   (4, 0, RED),
        (6, 1, BLUE),   (1, 3, RED),    (3, 2, BLUE),
        (5, 3, RED),    (7, 0, BLUE),   (8, 2, RED),
        (0, 4, BLUE),   (2, 3, YELLOW), (4, 4, RED),
        (6, 3, BLUE),   (8, 4, RED),    (1, 5, BLUE),
        (3, 4, RED),    (5, 0, YELLOW),
    ]
    for ci, ri, col in coloured:
        if ci < len(vx) - 1 and ri < len(hy) - 1:
            x0 = vx[ci] + inset
            y0 = hy[ri] + inset
            x1 = vx[ci + 1] - inset
            y1 = hy[ri + 1] - inset
            if x1 > x0 and y1 > y0:
                draw.rectangle([(x0, y0), (x1, y1)], fill=col)

    # 3. Bold black structural lines (the "permanent" frame)
    for gx in vx[1:-1]:
        draw.line([(gx, 0), (gx, H)], fill=BLACK, width=3)
    for gy in hy[1:-1]:
        draw.line([(0, gy), (W, gy)], fill=BLACK, width=3)

    # 4. Intersection accent squares (Broadway Boogie detail — coloured nodes)
    node_cycle = [RED, BLUE, YELLOW, BLUE, RED, YELLOW]
    node_half = 7
    for i, gx in enumerate(vx[1:-1]):
        for j, gy in enumerate(hy[1:-1]):
            col = node_cycle[(i + j) % len(node_cycle)]
            draw.rectangle(
                [(gx - node_half, gy - node_half), (gx + node_half, gy + node_half)],
                fill=col
            )

    return base


def img_delaunay_20260917():
    """Robert Delaunay Orphism — dark bg, large overlapping spectral-ring discs — unified workspace, cross-surface signals theme."""
    base = Image.new("RGB", (W, H), (8, 6, 22))  # near-black deep indigo bg

    # 1. Large overlapping spectral disc rings — each disc = one Claude surface converging
    disc_configs = [
        # (cx, cy, max_r, hue_start_rgb, hue_end_rgb)
        (330, 280, 200, (220, 40, 80),   (255, 130, 30)),   # red-orange — Chat
        (620, 200, 180, (40, 160, 240),  (100, 220, 120)),  # blue-green — Cowork / Docs
        (870, 310, 190, (200, 60, 220),  (60, 180, 255)),   # violet-blue — Slides / Design
        (520, 390, 140, (240, 210, 20),  (240, 100, 40)),   # gold-amber — background tasks
        (750, 160, 120, (40, 220, 200),  (80, 255, 160)),   # teal-mint — Inference Hooks
    ]
    for (cx, cy, max_r, c_inner, c_outer) in disc_configs:
        dl = layer()
        dd = ImageDraw.Draw(dl)
        steps = 18
        for i in range(steps, 0, -1):
            r = int(max_r * i / steps)
            t = i / steps  # 1 = outer, 0 = inner
            col = (
                int(c_outer[0] * t + c_inner[0] * (1 - t)),
                int(c_outer[1] * t + c_inner[1] * (1 - t)),
                int(c_outer[2] * t + c_inner[2] * (1 - t)),
                int(60 + 120 * (1 - t)),  # brighter toward centre
            )
            dd.ellipse([(cx - r, cy - r), (cx + r, cy + r)], fill=col)
        base = comp(base, dl)

    # 2. Concentric ring outlines on each disc — Delaunay's signature circular scaffolding
    rl = layer()
    rd = ImageDraw.Draw(rl)
    ring_centres = [(330, 280), (620, 200), (870, 310), (520, 390), (750, 160)]
    ring_radii   = [200, 180, 190, 140, 120]
    for (cx, cy), mr in zip(ring_centres, ring_radii):
        for frac in [0.85, 0.65, 0.40, 0.20]:
            r = int(mr * frac)
            rd.ellipse([(cx - r, cy - r), (cx + r, cy + r)],
                       outline=(255, 255, 255, 40), width=1)
    base = comp(base, rl)

    # 3. Radial colour-band slices — full rainbow sweeping around the primary disc
    sl = layer()
    sd = ImageDraw.Draw(sl)
    # Rainbow arc wedges around the central Chat disc (330, 280)
    cx, cy, R = 330, 280, 195
    hues = [
        (230, 40, 40),   # red
        (230, 120, 30),  # orange
        (220, 205, 20),  # yellow
        (60, 195, 60),   # green
        (30, 150, 230),  # blue
        (140, 50, 220),  # violet
    ]
    arc_step = 360 // len(hues)
    for i, hue in enumerate(hues):
        a0 = i * arc_step - 15
        a1 = a0 + arc_step + 15
        sd.pieslice([(cx - R, cy - R), (cx + R, cy + R)],
                    start=a0, end=a1,
                    fill=(*hue, 55))
    base = comp(base, sl)

    # 4. Bright intersection halos — where disc edges overlap (unified surface meeting points)
    hl = layer()
    hd = ImageDraw.Draw(hl)
    intersections = [
        (490, 250, 42),  # Chat ∩ Cowork
        (740, 255, 38),  # Cowork ∩ Design
        (690, 310, 32),  # Cowork ∩ Tasks
        (800, 230, 28),  # Design ∩ Teal
        (430, 335, 30),  # Chat ∩ Tasks
    ]
    for (hx, hy, hr) in intersections:
        for r, a in [(hr, 90), (int(hr * 0.65), 160), (int(hr * 0.35), 220)]:
            hd.ellipse([(hx - r, hy - r), (hx + r, hy + r)],
                       fill=(255, 252, 230, a))
    base = comp(base, hl)

    # 5. Fine radial lines from unified centre — Delaunay's solar ray motif
    ll = layer()
    ld = ImageDraw.Draw(ll)
    centre_x, centre_y = 580, 285  # geometric centre of the composition
    for angle_deg in range(0, 360, 18):
        angle_rad = math.radians(angle_deg)
        ex = int(centre_x + math.cos(angle_rad) * 310)
        ey = int(centre_y + math.sin(angle_rad) * 250)
        ld.line([(centre_x, centre_y), (ex, ey)],
                fill=(255, 240, 210, 22), width=1)
    base = comp(base, ll)

    return base


def img_kandinsky_20260918():
    """Wassily Kandinsky style — bold primaries, diagonal grid, circles + arcs — AI self-direction, recursive R&D automation theme."""
    base = Image.new("RGB", (W, H), (18, 34, 72))  # prussian-blue bg

    draw = ImageDraw.Draw(base)

    # 1. Faint diagonal grid — Kandinsky's compositional scaffolding
    grid_col = (38, 62, 118)
    step = 55
    for i in range(-H, W + H, step):
        draw.line([(i, 0), (i + H, H)], fill=grid_col, width=1)
        draw.line([(i + H, 0), (i, H)], fill=grid_col, width=1)

    # 2. Large gold outer ring + bright inner disc — the 26% milestone / recursive capability
    rl = layer()
    rd = ImageDraw.Draw(rl)
    cx, cy = 540, 275
    # outer glow rings
    for r, a in [(195, 40), (170, 80), (145, 130), (118, 180), (88, 220), (60, 255)]:
        rd.ellipse([(cx - r, cy - r), (cx + r, cy + r)],
                   fill=(255, 210, 40, a))
    # hollow centre — the unknown future (recursive improvement)
    rd.ellipse([(cx - 32, cy - 32), (cx + 32, cy + 32)],
               fill=(18, 34, 72, 255))
    # inner gold ring
    for r, a in [(28, 200), (18, 255)]:
        rd.ellipse([(cx - r, cy - r), (cx + r, cy + r)],
                   fill=(255, 230, 80, a))
    base = comp(base, rl)

    # 3. Bold red triangle — sharp capability jump (< 1% → 26%)
    tl = layer()
    td = ImageDraw.Draw(tl)
    td.polygon([(90, 510), (215, 300), (340, 510)], fill=(215, 40, 40, 220))
    td.polygon([(118, 494), (215, 328), (312, 494)], fill=(240, 80, 60, 110))
    base = comp(base, tl)

    # 4. Blue rectangle — the R&D lab / structured research workflow
    bl = layer()
    bd = ImageDraw.Draw(bl)
    bd.rectangle([(830, 130), (1110, 360)], fill=(38, 88, 210, 210))
    # header bar
    bd.rectangle([(830, 130), (1110, 168)], fill=(60, 115, 240, 230))
    # tab nubs
    for tx in [845, 920, 995]:
        bd.rectangle([(tx, 134), (tx + 65, 150)], fill=(80, 135, 250, 200))
    # content rows — research task lines
    for ly in [188, 210, 232, 254, 276, 298, 318, 340]:
        w_frac = rng.uniform(0.45, 0.88)
        bd.rectangle([(848, ly), (848 + int(240 * w_frac), ly + 9)],
                     fill=(140, 185, 255, 130))
    base = comp(base, bl)

    # 5. Arc connectors — Kandinsky radiating lines linking shapes
    al = layer()
    ad = ImageDraw.Draw(al)
    # gold circle → red triangle apex
    for off in [-3, 0, 3]:
        ad.line([(cx - 100 + off, cy + 40), (215 + off, 308)],
                fill=(255, 210, 40, 150), width=2)
    # gold circle → blue lab rect
    for off in [-3, 0, 3]:
        ad.line([(cx + 110, cy - 15 + off), (830, 250 + off)],
                fill=(120, 175, 255, 140), width=2)
    # arc sweep connecting triangle to rect corner
    ad.arc([(200, 300), (830, 520)], start=220, end=340,
           fill=(200, 80, 80, 80), width=2)
    base = comp(base, al)

    # 6. Geometric accent vocabulary — Kandinsky's small shapes
    acc = layer()
    acd = ImageDraw.Draw(acc)

    # Small yellow circle — top-left accent
    acd.ellipse([(80, 70), (165, 155)], fill=(255, 220, 0, 210))
    acd.ellipse([(98, 88), (147, 137)], fill=(18, 34, 72, 255))
    acd.ellipse([(108, 98), (137, 127)], fill=(255, 200, 30, 200))

    # Black + teal circle — upper-right
    acd.ellipse([(970, 55), (1075, 160)], fill=(10, 10, 40, 240))
    acd.ellipse([(990, 75), (1055, 140)], fill=(40, 200, 185, 180))

    # Coral diagonal bar — upper centre
    acd.rectangle([(490, 50), (625, 82)], fill=(232, 115, 74, 210))

    # Teal arc sweep — lower-left decorative
    acd.arc([(25, 375), (200, 545)], start=195, end=345,
            fill=(40, 200, 185, 200), width=6)

    # Small red mini-rectangle — lower-right
    acd.rectangle([(910, 455), (998, 508)], fill=(200, 45, 45, 200))

    # Tiny black triangle — mid-left accent
    acd.polygon([(42, 240), (90, 190), (138, 240)],
                fill=(10, 10, 40, 200))

    base = comp(base, acc)

    # 7. Fine energy-dot scatter — Kandinsky's vibratory texture
    dl = layer()
    dd = ImageDraw.Draw(dl)
    dot_cols = [(255, 220, 40), (80, 145, 255), (220, 50, 50),
                (40, 200, 185), (255, 140, 40), (180, 60, 220)]
    for _ in range(360):
        x = rng.randint(0, W)
        y = rng.randint(0, H)
        r = rng.randint(1, 4)
        col = rng.choice(dot_cols)
        dd.ellipse([(x - r, y - r), (x + r, y + r)],
                   fill=(col[0], col[1], col[2], rng.randint(55, 165)))
    base = comp(base, dl)

    return base


def img_klee_20260919():
    """Paul Klee colour-grid style — parallel agent threads, coordinator, shared memory theme.
    Grid of distinct-hued cells representing parallel agent threads, dark skeleton lines,
    bold white coordinator node at centre, diagonal thread-path lines, and scatter sparks.
    """
    base = Image.new("RGB", (W, H), (18, 12, 8))  # deep warm-brown bg

    # 1. Colour-grid cells — each column = one parallel agent thread
    grid_l = layer()
    gd = ImageDraw.Draw(grid_l)
    cols = 8
    rows = 5
    cw = W // cols
    ch = H // rows
    # 8 hues — one per thread lane
    palette = [
        (200, 55,  45),   # thread 0 — crimson
        (225, 120, 35),   # thread 1 — amber
        (215, 195, 45),   # thread 2 — gold
        (90,  200, 60),   # thread 3 — lime
        (45,  190, 130),  # thread 4 — teal
        (40,  165, 215),  # thread 5 — sky blue
        (70,  85,  220),  # thread 6 — cobalt
        (195, 55,  165),  # thread 7 — magenta
    ]
    for ci in range(cols):
        base_col = palette[ci % len(palette)]
        for ri in range(rows):
            brightness = int(65 + ri * 30 + rng.randint(-8, 12))
            brightness = max(50, min(220, brightness))
            cell_col = tuple(min(255, int(c * brightness / 180)) for c in base_col)
            x0, y0 = ci * cw, ri * ch
            x1, y1 = x0 + cw - 4, y0 + ch - 4
            gd.rectangle([(x0, y0), (x1, y1)], fill=(cell_col[0], cell_col[1], cell_col[2], 190))
    base = comp(base, grid_l)

    # 2. Dark Klee grid lines — structural thread boundaries
    lines_l = layer()
    ld = ImageDraw.Draw(lines_l)
    for ci in range(cols + 1):
        ld.line([(ci * cw, 0), (ci * cw, H)], fill=(10, 6, 2, 245), width=6)
    for ri in range(rows + 1):
        ld.line([(0, ri * ch), (W, ri * ch)], fill=(10, 6, 2, 245), width=6)
    base = comp(base, lines_l)

    # 3. Thread-path lines — diagonal coordinator routing across the grid
    path_l = layer()
    pd = ImageDraw.Draw(path_l)
    paths = [
        [(0, 2 * ch), (2 * cw, ch),     (4 * cw, 2 * ch), (6 * cw, ch),     (W, 2 * ch)],
        [(0, 4 * ch), (cw,     3 * ch), (3 * cw, 4 * ch), (5 * cw, 3 * ch), (W, 4 * ch)],
        [(cw, 0),     (3 * cw, 2 * ch), (5 * cw, ch),     (7 * cw, 3 * ch), (W, 2 * ch)],
        [(0, 3 * ch), (2 * cw, 4 * ch), (4 * cw, 3 * ch), (W, 3 * ch)],
    ]
    path_colors = [
        (255, 230, 180, 155),
        (180, 245, 210, 135),
        (200, 215, 255, 125),
        (255, 195, 210, 115),
    ]
    for pts, col in zip(paths, path_colors):
        for i in range(len(pts) - 1):
            pd.line([pts[i], pts[i + 1]], fill=col, width=3)
    base = comp(base, path_l)

    # 4. Coordinator node — large bright circle at grid centre (all threads converge here)
    coord_l = layer()
    cd = ImageDraw.Draw(coord_l)
    cx, cy = W // 2, H // 2
    # outer glow rings
    for r, a in [(68, 35), (54, 70), (42, 120), (30, 185), (20, 240)]:
        cd.ellipse([(cx - r, cy - r), (cx + r, cy + r)], fill=(255, 252, 230, a))
    # solid white core
    cd.ellipse([(cx - 14, cy - 14), (cx + 14, cy + 14)], fill=(255, 255, 245, 255))
    # coral pip inside
    cd.ellipse([(cx - 6, cy - 6), (cx + 6, cy + 6)], fill=(232, 115, 74, 255))
    base = comp(base, coord_l)

    # 5. Thread node circles at key grid intersections (completed vs pending)
    nodes_l = layer()
    nd = ImageDraw.Draw(nodes_l)
    completed = [(1, 1), (2, 2), (3, 1), (5, 2), (6, 1), (7, 3)]
    pending   = [(1, 4), (3, 3), (5, 4), (7, 2), (0, 3)]
    for ci, ri in completed:
        nx, ny = ci * cw, ri * ch
        r = 10
        nd.ellipse([(nx - r, ny - r), (nx + r, ny + r)],
                   fill=(255, 255, 240, 230), outline=(10, 6, 2, 255), width=2)
        nd.ellipse([(nx - 4, ny - 4), (nx + 4, ny + 4)], fill=(232, 115, 74, 220))
    for ci, ri in pending:
        nx, ny = ci * cw, ri * ch
        r = 8
        nd.ellipse([(nx - r, ny - r), (nx + r, ny + r)],
                   fill=(0, 0, 0, 0), outline=(225, 220, 210, 170), width=2)
    base = comp(base, nodes_l)

    # 6. Scatter sparks — activity texture across the parallel thread grid
    sparks_l = layer()
    sd = ImageDraw.Draw(sparks_l)
    spark_cols = [(255, 238, 188), (188, 255, 210), (188, 212, 255), (255, 196, 210)]
    for _ in range(80):
        sx = rng.randint(0, W)
        sy = rng.randint(0, H)
        sr = rng.randint(2, 5)
        sc = spark_cols[rng.randint(0, len(spark_cols) - 1)]
        sd.ellipse([(sx - sr, sy - sr), (sx + sr, sy + sr)],
                   fill=(sc[0], sc[1], sc[2], rng.randint(60, 145)))
    base = comp(base, sparks_l)

    return base


def img_lissitzky_20260920():
    """El Lissitzky Constructivism — IPO structures, API compaction, agentic safety theme.
    Cream bg, bold red diagonal wedge, heavy black structural bars, red circle focal point,
    white negative-space squares, constructivist grid tension lines, and red accent parallels.
    """
    # Cream/off-white background
    base = Image.new("RGB", (W, H), (244, 241, 230))

    # 1. Large bold red diagonal wedge — Lissitzky's signature Proun shape
    rl = layer()
    rd = ImageDraw.Draw(rl)
    rd.polygon([(0, H), (0, 360), (520, 0), (640, 0), (120, H)], fill=(208, 22, 22, 245))
    base = comp(base, rl)

    # 2. Heavy black horizontal bar — constructivist structural anchor
    bl = layer()
    bd = ImageDraw.Draw(bl)
    bd.rectangle([(0, 290), (1200, 342)], fill=(14, 12, 10, 255))
    base = comp(base, bl)

    # 3. Bold black vertical bar — right-side structural column
    vl = layer()
    vd = ImageDraw.Draw(vl)
    vd.rectangle([(860, 0), (916, 630)], fill=(14, 12, 10, 255))
    base = comp(base, vl)

    # 4. Large red circle focal point — upper-right quadrant
    cl = layer()
    cd = ImageDraw.Draw(cl)
    cd.ellipse([(968, 52), (1168, 252)], fill=(208, 22, 22, 228))
    base = comp(base, cl)

    # 5. Thin constructivist diagonal tension lines — mid-field grid
    ll = layer()
    ld = ImageDraw.Draw(ll)
    for i in range(7):
        x_off = i * 55
        ld.line([(680 + x_off, 0), (680 + x_off - 200, 290)], fill=(14, 12, 10, 195), width=3)
    base = comp(base, ll)

    # 6. Black framed square with white core — geometric punctuation (top-left)
    sl = layer()
    sd = ImageDraw.Draw(sl)
    sd.rectangle([(52, 52), (212, 212)], fill=(14, 12, 10, 255))
    sd.rectangle([(82, 82), (182, 182)], fill=(244, 241, 230, 255))
    # inner red pip — nesting: structure within structure
    sd.rectangle([(112, 112), (152, 152)], fill=(208, 22, 22, 240))
    base = comp(base, sl)

    # 7. Second smaller white-core square — lower-left balance
    s2 = layer()
    s2d = ImageDraw.Draw(s2)
    s2d.rectangle([(52, 380), (160, 488)], fill=(14, 12, 10, 255))
    s2d.rectangle([(72, 400), (140, 468)], fill=(244, 241, 230, 255))
    base = comp(base, s2)

    # 8. Red accent parallel lines — lower right, echoing the wedge angle
    al = layer()
    ad = ImageDraw.Draw(al)
    for i in range(6):
        y_off = i * 28
        ad.line([(930, 370 + y_off), (1190, 450 + y_off)], fill=(208, 22, 22, 175), width=3)
    base = comp(base, al)

    # 9. Small black diamonds — scatter punctuation along the horizontal bar
    dl = layer()
    dd = ImageDraw.Draw(dl)
    diamond_xs = [240, 380, 500, 650, 750]
    for dx in diamond_xs:
        dy = 316
        r = 12
        dd.polygon([(dx, dy - r), (dx + r, dy), (dx, dy + r), (dx - r, dy)],
                   fill=(244, 241, 230, 230))
    base = comp(base, dl)

    return base


def img_malevich_20260921():
    """Kazimir Malevich Suprematism — embedded AI evaluation / safety oversight theme.
    Warm cream bg, large tilted black square (model under scrutiny), bold red ring
    (evaluator's watchful lens), navy authority bar crossing top-right, yellow alert
    fragments scattered mid-field, white-framed black square (bounded instance),
    and thin red diagonal scrutiny lines overlaying the whole composition.
    """
    base = Image.new("RGB", (W, H), (238, 234, 218))  # warm cream Suprematist ground

    def rotated_rect(cx, cy, hw, hh, angle_deg):
        rad = math.radians(angle_deg)
        corners = [(-hw, -hh), (hw, -hh), (hw, hh), (-hw, hh)]
        return [(cx + p[0]*math.cos(rad) - p[1]*math.sin(rad),
                 cy + p[0]*math.sin(rad) + p[1]*math.cos(rad)) for p in corners]

    # 1. Large tilted black square (slightly off-square) — the model under evaluation
    ml = layer()
    md = ImageDraw.Draw(ml)
    md.polygon(rotated_rect(310, 290, 195, 185, -14), fill=(14, 12, 10, 255))
    base = comp(base, ml)

    # 2. Bold red ellipse (evaluator's lens) — upper-right, partially overlapping the bar
    el = layer()
    ed = ImageDraw.Draw(el)
    ed.ellipse([(820, 68), (1140, 338)], fill=(208, 22, 22, 0))
    ed.ellipse([(820, 68), (1140, 338)], outline=(208, 22, 22, 245), width=28)
    base = comp(base, el)

    # 3. Inner ellipse fill (semi-transparent red) — depth of scrutiny
    il = layer()
    id_ = ImageDraw.Draw(il)
    id_.ellipse([(854, 102), (1106, 304)], fill=(208, 22, 22, 55))
    base = comp(base, il)

    # 4. Navy diagonal authority bar — top-right to mid-left (independent reporting line)
    nl = layer()
    nd = ImageDraw.Draw(nl)
    nd.polygon(rotated_rect(760, 162, 520, 30, -19), fill=(18, 28, 128, 242))
    base = comp(base, nl)

    # 5. Second navy bar (perpendicular offset) — dual oversight channel
    n2 = layer()
    n2d = ImageDraw.Draw(n2)
    n2d.polygon(rotated_rect(900, 510), fill=(18, 28, 128, 0)) if False else None
    n2d.rectangle([(0, 470), (1200, 510)], fill=(18, 28, 128, 210))
    base = comp(base, n2)

    # 6. Yellow alert / finding fragments — scattered audit signals
    yl = layer()
    yd = ImageDraw.Draw(yl)
    alerts = [
        (630, 108, 56, 14, 11),
        (745, 385, 50, 13, -8),
        (1060, 390, 58, 15, 17),
        (1105, 210, 44, 12, -4),
        (188, 486, 52, 14, 9),
        (468, 540, 46, 13, -13),
        (82, 138, 48, 12, 6),
    ]
    for cx, cy, hw, hh, ang in alerts:
        yd.polygon(rotated_rect(cx, cy, hw, hh, ang), fill=(228, 188, 0, 235))
    base = comp(base, yl)

    # 7. White-framed black square — bounded, contained model instance (lower-right)
    fl = layer()
    fd = ImageDraw.Draw(fl)
    fd.polygon(rotated_rect(1068, 92, 58, 58, 8), fill=(238, 234, 218, 210))
    fd.polygon(rotated_rect(1068, 92, 38, 38, 8), fill=(14, 12, 10, 232))
    base = comp(base, fl)

    # 8. Thin red scrutiny diagonals — lines of review crossing the composition
    ll = layer()
    ld = ImageDraw.Draw(ll)
    for i in range(5):
        x_off = i * 95
        ld.line([(52 + x_off, 16), (200 + x_off, 105)], fill=(208, 22, 22, 128), width=3)
    base = comp(base, ll)

    # 9. Small black tilted rectangles — embedded evaluator entities in the field
    bl = layer()
    bd = ImageDraw.Draw(bl)
    evaluators = [
        (560, 412, 34, 10, -7),
        (700, 330, 30, 9,  14),
        (835, 430, 32, 10, -3),
        (990, 456, 36, 11,  9),
    ]
    for cx, cy, hw, hh, ang in evaluators:
        bd.polygon(rotated_rect(cx, cy, hw, hh, ang), fill=(14, 12, 10, 200))
    base = comp(base, bl)

    return base


def img_klimt_20260922():
    """Gustav Klimt — deep plum-black bg, gold lattice web, teal node rings, rust flame dots — threat intelligence, SMB ecosystem, developer billing theme."""
    base = Image.new("RGB", (W, H), (12, 4, 18))  # deep plum-black bg

    # 1. Radiant gold centre glow — knowledge at the heart of the threat report
    glow_l = layer()
    gd = ImageDraw.Draw(glow_l)
    for r, a in [(290, 28), (210, 38), (140, 46), (85, 36)]:
        gd.ellipse([(W//2 - r, H//2 - r), (W//2 + r, H//2 + r)], fill=(168, 126, 22, a))
    base = comp(base, glow_l)

    # 2. Gold lattice web — threat-actor network mapped by the report
    web_l = layer()
    wd = ImageDraw.Draw(web_l)
    nodes = [
        (600, 315), (160, 120), (1040, 100), (80, 540), (1120, 490),
        (380, 480), (820, 490), (300, 200), (900, 160), (550, 80), (640, 550),
        (200, 380), (1000, 280), (460, 310),
    ]
    for i, (x1, y1) in enumerate(nodes):
        for j, (x2, y2) in enumerate(nodes):
            if j > i and rng.random() < 0.35:
                alpha = rng.randint(35, 105)
                wd.line([(x1, y1), (x2, y2)],
                        fill=(198, 162, 48, alpha), width=rng.randint(1, 2))
    base = comp(base, web_l)

    # 3. Gold mosaic fragments — Klimt decorative skin over the lattice
    mosaic_l = layer()
    md = ImageDraw.Draw(mosaic_l)
    gold_shades = [
        (215, 178, 58), (198, 158, 42), (232, 200, 84),
        (176, 138, 36), (244, 214, 106), (188, 150, 48),
    ]
    for _ in range(400):
        x = rng.randint(0, W)
        y = rng.randint(0, H)
        s = rng.randint(2, 15)
        shade = rng.choice(gold_shades)
        alpha = rng.randint(50, 165)
        shape = rng.randint(0, 2)
        if shape == 0:
            md.rectangle([(x, y), (x+s, y+s)], fill=(shade[0], shade[1], shade[2], alpha))
        elif shape == 1:
            md.ellipse([(x, y), (x+s, y+s)], fill=(shade[0], shade[1], shade[2], alpha))
        else:
            md.polygon([(x, y+s), (x+s//2, y), (x+s, y+s)],
                       fill=(shade[0], shade[1], shade[2], alpha))
    base = comp(base, mosaic_l)

    # 4. Teal concentric rings — SMB ecosystem hubs (6 city/integration nodes)
    teal_l = layer()
    td = ImageDraw.Draw(teal_l)
    smb_nodes = [(160, 120), (1040, 100), (80, 540), (1120, 490), (380, 480), (820, 490)]
    for cx, cy in smb_nodes:
        for r in range(18, 72, 18):
            td.ellipse([(cx-r, cy-r), (cx+r, cy+r)],
                       outline=(34, 152, 132, rng.randint(80, 155)), width=rng.randint(2, 4))
    base = comp(base, teal_l)

    # 5. Gold spiral swirls — Klimt constitutional-complexity motif
    spiral_l = layer()
    sd = ImageDraw.Draw(spiral_l)
    for cx, cy, maxr in [(600, 315, 185), (200, 300, 125), (1000, 350, 105), (700, 80, 90)]:
        for r in range(14, maxr, 22):
            sd.arc([(cx-r, cy-r), (cx+r, cy+r)],
                   start=rng.randint(0, 90), end=rng.randint(160, 320),
                   fill=(215, 178, 58, rng.randint(48, 128)), width=rng.randint(2, 4))
    base = comp(base, spiral_l)

    # 6. Rust flame drops — disrupted threat-actor operations scattered across the field
    rust_l = layer()
    rd = ImageDraw.Draw(rust_l)
    rust_shades = [(188, 60, 28), (208, 80, 38), (168, 50, 22), (220, 96, 48)]
    for _ in range(58):
        x = rng.randint(30, W - 30)
        y = rng.randint(30, H - 30)
        s = rng.randint(3, 13)
        shade = rng.choice(rust_shades)
        rd.ellipse([(x, y), (x+s, y+s)],
                   fill=(shade[0], shade[1], shade[2], rng.randint(95, 190)))
    base = comp(base, rust_l)

    return base


def img_calder_20260923():
    """Alexander Calder mobile — adaptive thinking & model tiers — Opus 5.5 launch theme."""
    base = Image.new("RGB", (W, H), (248, 246, 242))  # warm off-white Calder canvas

    # 1. Canvas texture — subtle diagonal grain
    grain_l = layer(); grd = ImageDraw.Draw(grain_l)
    for i in range(0, W + H, 80):
        grd.line([(i, 0), (0, i)], fill=(175, 165, 150, 14), width=1)
        grd.line([(W - i, H), (W, H - i)], fill=(175, 165, 150, 9), width=1)
    base = comp(base, grain_l)

    # 2. Four-tier mobile armature — representing model tier / adaptive balance
    arm_l = layer(); ad = ImageDraw.Draw(arm_l)
    # Top horizontal spine
    ad.line([(100, 80), (1080, 80)], fill=(18, 18, 18, 245), width=7)
    # Central vertical drop from spine
    ad.line([(590, 80), (590, 230)], fill=(18, 18, 18, 235), width=5)
    # Second-tier bar
    ad.line([(300, 230), (880, 230)], fill=(18, 18, 18, 225), width=5)
    # Left drop from second tier
    ad.line([(300, 230), (300, 410)], fill=(18, 18, 18, 210), width=4)
    # Right drop from second tier
    ad.line([(880, 230), (880, 380)], fill=(18, 18, 18, 210), width=4)
    # Left sub-bar (third tier)
    ad.line([(150, 410), (450, 410)], fill=(18, 18, 18, 195), width=3)
    ad.line([(150, 410), (150, 560)], fill=(18, 18, 18, 180), width=3)
    ad.line([(450, 410), (450, 535)], fill=(18, 18, 18, 180), width=3)
    # Far-left drop from spine
    ad.line([(100, 80), (100, 185)], fill=(18, 18, 18, 205), width=3)
    ad.line([(40,  185), (190, 185)], fill=(18, 18, 18, 195), width=3)
    ad.line([(40,  185), (40,  340)], fill=(18, 18, 18, 175), width=2)
    ad.line([(190, 185), (190, 320)], fill=(18, 18, 18, 175), width=2)
    # Far-right drop from spine
    ad.line([(1080, 80), (1080, 190)], fill=(18, 18, 18, 205), width=3)
    ad.line([(990,  190), (1080, 190)], fill=(18, 18, 18, 195), width=3)
    ad.line([(990,  190), (990,  355)], fill=(18, 18, 18, 175), width=2)
    base = comp(base, arm_l)

    # 3. Primary flat shapes — each represents an Opus 5.5 capability / tier
    shapes = [
        # Large red oval — Opus 5.5 / adaptive thinking (dominant, top centre)
        ("ellipse", [(380, 10),  (800, 180)], (210, 32, 38, 252),  (18, 18, 18, 255), 5),
        # Blue disc — 1M context window (top-left spine)
        ("ellipse", [(18,  100), (220, 295)], (24, 78, 200, 245),  (18, 18, 18, 255), 4),
        # Yellow oval — cost reduction / efficiency (top-right spine)
        ("ellipse", [(880, 95),  (1140, 295)], (235, 192, 8, 238), (18, 18, 18, 255), 4),
        # Large blue disc — second-tier left (Bedrock / cloud platforms)
        ("ellipse", [(160, 250), (440, 450)], (24, 78, 200, 228),  (18, 18, 18, 255), 4),
        # Red disc — second-tier right (usage caps removed)
        ("ellipse", [(755, 245), (1010, 445)], (210, 32, 38, 222), (18, 18, 18, 255), 4),
        # Small yellow — far-left upper node
        ("ellipse", [(-5,  148), (120, 275)], (235, 192, 8, 210),  (18, 18, 18, 255), 3),
        # Small red — far-left lower node
        ("ellipse", [(-5,  265), (108, 375)], (210, 32, 38, 200),  (18, 18, 18, 255), 3),
        # Small blue — far-right node
        ("ellipse", [(892, 238), (1065, 380)], (24, 78, 200, 205), (18, 18, 18, 255), 3),
        # Third-tier: inline tools (blue) and model switch fix (yellow)
        ("ellipse", [(68,  440), (236, 600)], (24, 78, 200, 215),  (18, 18, 18, 255), 3),
        ("ellipse", [(372, 422), (528, 578)], (235, 192, 8, 210),  (18, 18, 18, 255), 3),
    ]
    for kind, bbox, fill, outline, lw in shapes:
        x0, y0 = max(0, bbox[0][0]), max(0, bbox[0][1])
        x1, y1 = min(W, bbox[1][0]), min(H, bbox[1][1])
        if x1 <= x0 or y1 <= y0:
            continue
        sl = layer(); sd = ImageDraw.Draw(sl)
        sd.ellipse([(x0, y0), (x1, y1)], fill=fill, outline=outline, width=lw)
        base = comp(base, sl)

    # 4. Black pivot dots at armature junctions
    dots_l = layer(); dd = ImageDraw.Draw(dots_l)
    pivots = [
        (100, 80), (590, 80), (1080, 80),
        (300, 230), (590, 230), (880, 230),
        (100, 185), (40, 185), (190, 185),
        (1080, 190), (990, 190),
        (300, 410), (150, 410), (450, 410),
    ]
    for px, py in pivots:
        dd.ellipse([(px - 8, py - 8), (px + 8, py + 8)], fill=(18, 18, 18, 255))
    base = comp(base, dots_l)

    # 5. Terminal weight dots at wire ends
    wt_l = layer(); wd = ImageDraw.Draw(wt_l)
    weights = [
        (40,  340, (235, 192, 8,  230)),
        (190, 320, (210, 32,  38, 225)),
        (990, 355, (24,  78,  200, 215)),
        (150, 560, (24,  78,  200, 220)),
        (450, 535, (235, 192, 8,  215)),
    ]
    for wx, wy, wfill in weights:
        wd.ellipse([(wx - 18, wy - 18), (wx + 18, wy + 18)],
                   fill=wfill, outline=(18, 18, 18, 255), width=3)
    base = comp(base, wt_l)

    return base


def img_moholy_20260925():
    """László Moholy-Nagy Bauhaus style — connector flows, API transparency, cache clarity theme."""
    base = Image.new("RGB", (W, H), (250, 248, 245))  # warm near-white Bauhaus bg

    # 1. Large overlapping transparent circles — signal flows / connector channels
    circles_l = layer()
    cd = ImageDraw.Draw(circles_l)
    circles = [
        ((20,  -40, 580, 520),  (18,  108, 195, 75)),   # large deep-blue left
        ((260,  40, 820, 590),  (18,  170, 130, 65)),    # large teal centre
        ((500,  20, 1140, 560), (220, 140,  20, 70)),    # large amber right
        ((80,  200, 520, 590),  (180,  50, 210, 55)),    # medium violet lower-left
    ]
    for bbox, fill in circles:
        cd.ellipse(bbox, fill=fill)
    base = comp(base, circles_l)

    # 2. Horizontal pipeline bars — API request/response flow
    pipe_l = layer()
    pd = ImageDraw.Draw(pipe_l)
    pipes = [
        ((0,  175, W, 215), (18,  108, 195, 50)),   # blue pipe top
        ((0,  295, W, 335), (18,  170, 130, 45)),   # teal pipe mid-upper
        ((0,  415, W, 445), (220, 140,  20, 40)),   # amber pipe mid-lower
        ((0,  535, W, 560), (180,  50, 210, 45)),   # violet pipe base
    ]
    for bbox, fill in pipes:
        pd.rectangle(bbox, fill=fill)
    base = comp(base, pipe_l)

    # 3. Thin black structural lines — Bauhaus scaffold
    lines_l = layer()
    ld = ImageDraw.Draw(lines_l)
    structural = [
        ((0, 315),   (W, 315)),      # horizontal midline
        ((580, 0),   (580, H)),      # vertical midline
        ((0, 0),     (580, 315)),    # top-left diagonal
        ((580, 315), (W, H)),        # bottom-right diagonal
        ((580, 0),   (W, 315)),      # top-right diagonal
        ((0, 315),   (580, H)),      # bottom-left diagonal
    ]
    for p1, p2 in structural:
        ld.line([p1, p2], fill=(18, 18, 18, 180), width=2)
    base = comp(base, lines_l)

    # 4. Concentric ring clusters — cache nodes / diagnostics opt-in points
    rings_l = layer()
    rd = ImageDraw.Draw(rings_l)
    nodes = [
        (160, 148, 68, (18,  108, 195)),   # blue node upper-left
        (580, 315, 95, (18,  170, 130)),   # teal node centre
        (990, 180, 58, (220, 140,  20)),   # amber node upper-right
        (390, 500, 48, (180,  50, 210)),   # violet node lower
        (840, 490, 42, (18,  108, 195)),   # blue node lower-right
    ]
    for (cx, cy, r, col) in nodes:
        for ring_r, alpha in [(r, 200), (int(r * 0.67), 155), (int(r * 0.34), 120)]:
            rd.ellipse(
                [(cx - ring_r, cy - ring_r), (cx + ring_r, cy + ring_r)],
                outline=(col[0], col[1], col[2], alpha), width=4
            )
        # Centre pip
        rp = 8
        rd.ellipse([(cx - rp, cy - rp), (cx + rp, cy + rp)],
                   fill=(col[0], col[1], col[2], 230))
    base = comp(base, rings_l)

    # 5. Fine Bauhaus grid — systematic order / structured API schema
    grid_l = layer()
    gd = ImageDraw.Draw(grid_l)
    for x in range(0, W + 1, 116):
        gd.line([(x, 0), (x, H)], fill=(18, 18, 18, 16), width=1)
    for y in range(0, H + 1, 87):
        gd.line([(0, y), (W, y)], fill=(18, 18, 18, 16), width=1)
    base = comp(base, grid_l)

    # 6. Small rectangular data-packet scatter along pipeline bands
    packets_l = layer()
    pkd = ImageDraw.Draw(packets_l)
    packet_palette = [
        (18,  108, 195, 160),
        (18,  170, 130, 155),
        (220, 140,  20, 150),
        (180,  50, 210, 145),
    ]
    packet_ys = [195, 315, 430, 547]
    for py in packet_ys:
        for _ in range(14):
            px = rng.randint(20, W - 20)
            pw = rng.randint(8, 22)
            ph = rng.randint(5, 14)
            col = packet_palette[rng.randint(0, 3)]
            pkd.rectangle([(px, py - ph // 2), (px + pw, py + ph // 2)], fill=col)
    base = comp(base, packets_l)

    return base


def img_franzmarc_20260924():
    """Franz Marc — jewel-toned organic forms — marketplace ecosystem, enzyme discovery, humanitarian science."""
    base = Image.new("RGB", (W, H), (12, 30, 72))  # deep cobalt background

    # 1. Large emerald organic body — DNA/enzyme discovery, life science
    body_l = layer(); bd = ImageDraw.Draw(body_l)
    bd.ellipse([(30, 80), (460, 500)], fill=(18, 125, 75, 220))
    # Inner highlight — cellular core
    bd.ellipse([(100, 160), (360, 420)], fill=(28, 165, 100, 170))
    base = comp(base, body_l)

    # 2. DNA-like spiral arcs — ART enzyme / CRISPR-like repeats
    dna_l = layer(); dd = ImageDraw.Draw(dna_l)
    for i in range(6):
        y_c = 110 + i * 75
        x_shift = 30 * (1 if i % 2 == 0 else -1)
        dd.arc([(180 + x_shift, y_c), (340 + x_shift, y_c + 60)],
               start=0, end=180, fill=(245, 215, 55, 200), width=5)
        dd.arc([(190 - x_shift, y_c + 30), (350 - x_shift, y_c + 90)],
               start=180, end=360, fill=(245, 215, 55, 160), width=3)
    base = comp(base, dna_l)

    # 3. Cobalt network hub — marketplace connections / 2000+ connectors
    hub_l = layer(); hd = ImageDraw.Draw(hub_l)
    hub_x, hub_y = 820, 200
    hd.ellipse([(hub_x - 80, hub_y - 80), (hub_x + 80, hub_y + 80)], fill=(38, 65, 210, 235))
    hd.ellipse([(hub_x - 48, hub_y - 48), (hub_x + 48, hub_y + 48)], fill=(65, 95, 240, 200))
    # Spoke lines radiating to partner nodes
    spoke_targets = [(680, 100), (970, 80), (1100, 220), (980, 360), (660, 340)]
    for tx, ty in spoke_targets:
        hd.line([(hub_x, hub_y), (tx, ty)], fill=(100, 140, 255, 140), width=3)
    base = comp(base, hub_l)

    # 4. Partner nodes around the hub — connectors / ecosystem partners
    node_l = layer(); nd = ImageDraw.Draw(node_l)
    node_data = [
        (680, 100, 28, (210, 68, 28, 225)),   # rust — Atlassian/Google
        (970, 80,  24, (232, 185, 20, 230)),   # gold — Microsoft/Notion
        (1100, 220, 30, (28, 155, 98, 220)),   # emerald — Salesforce
        (980, 360, 26, (210, 68, 28, 215)),    # rust
        (660, 340, 22, (232, 185, 20, 210)),   # gold
    ]
    for nx, ny, nr, nfill in node_data:
        nd.ellipse([(nx - nr, ny - nr), (nx + nr, ny + nr)], fill=nfill)
    base = comp(base, node_l)

    # 5. Teal humanitarian landscape — Ebola DRC / crisis response rolling hills
    hill_l = layer(); hld = ImageDraw.Draw(hill_l)
    hld.polygon([(0, 530), (280, 420), (550, 475), (820, 400), (1060, 445), (1200, 415), (1200, 630), (0, 630)],
                fill=(16, 100, 108, 215))
    # Lighter band above hills
    hld.polygon([(0, 570), (350, 490), (700, 530), (1000, 480), (1200, 505), (1200, 630), (0, 630)],
                fill=(22, 128, 138, 160))
    base = comp(base, hill_l)

    # 6. Gold sun disc — discovery / enzyme breakthrough
    sun_l = layer(); sd = ImageDraw.Draw(sun_l)
    sd.ellipse([(860, 330), (1120, 590)], fill=(205, 168, 22, 220))
    sd.ellipse([(900, 370), (1080, 550)], fill=(238, 205, 50, 175))
    base = comp(base, sun_l)

    # 7. Star scatter — 950 parallel agents
    star_l = layer(); std = ImageDraw.Draw(star_l)
    for _ in range(42):
        sx = rng.randint(490, 1160)
        sy = rng.randint(20, 380)
        sr = rng.randint(1, 4)
        std.ellipse([(sx - sr, sy - sr), (sx + sr, sy + sr)],
                    fill=(245, 238, 210, rng.randint(120, 210)))
    base = comp(base, star_l)

    return base


def img_seurat_20260926():
    """Georges Seurat pointillist style — nine-loop particle physics amplitude, quantum computation theme.
    Millions of tiny dots accumulate into nested loop rings — each concentric band one loop level —
    radiating from a bright quantum-white core on a deep space-navy background, with spectral
    dot trails suggesting Feynman diagram paths between interaction vertices.
    """
    base = Image.new("RGB", (W, H), (8, 12, 38))   # deep space navy

    draw = ImageDraw.Draw(base)

    # 1. Background quantum vacuum — faint scattered dots across full canvas
    for _ in range(6000):
        x = rng.randint(0, W)
        y = rng.randint(0, H)
        r = rng.randint(1, 2)
        val = rng.randint(15, 55)
        b_extra = rng.randint(0, 30)
        draw.ellipse([(x-r, y-r), (x+r, y+r)], fill=(val, val, val + b_extra))

    # 2. Nine concentric loop rings — one per loop level, spectral gradient
    #    Centre of amplitude computation
    cx, cy = 600, 295
    loop_colours = [
        (255, 255, 220),   # loop 1 — near-white inner core
        (255, 240, 100),   # loop 2 — warm gold
        (255, 190, 40),    # loop 3 — amber
        (255, 130, 30),    # loop 4 — orange
        (240, 70,  50),    # loop 5 — coral-red
        (200, 50, 130),    # loop 6 — magenta
        (140, 50, 210),    # loop 7 — violet
        (60,  90, 230),    # loop 8 — deep blue
        (30, 160, 255),    # loop 9 — outer cyan (record-breaking)
    ]
    radii = [22, 50, 82, 116, 152, 188, 224, 260, 296]

    for ring_r, col in zip(radii, loop_colours):
        rl = layer()
        rd = ImageDraw.Draw(rl)
        n_dots = 600 + ring_r * 8
        sigma = max(6, ring_r * 0.07)
        for _ in range(n_dots):
            angle = rng.uniform(0, 2 * math.pi)
            dist = rng.gauss(ring_r, sigma)
            dx = int(cx + dist * math.cos(angle))
            dy = int(cy + dist * math.sin(angle))
            dr = rng.randint(2, 5)
            alpha = int(230 * math.exp(-0.5 * ((dist - ring_r) / sigma) ** 2))
            rd.ellipse([(dx-dr, dy-dr), (dx+dr, dy+dr)],
                       fill=(col[0], col[1], col[2], max(0, min(255, alpha))))
        base = comp(base, rl)

    # 3. Feynman-path dot trails — 6 arcing paths between interaction vertices
    vertices = [
        (cx + int(310 * math.cos(i * math.pi / 3)),
         cy + int(310 * math.sin(i * math.pi / 3)))
        for i in range(6)
    ]
    path_cols = [
        (255, 215, 80),  (255, 110, 50),  (180, 60, 220),
        (50,  140, 255), (60,  220, 140), (255, 60, 130),
    ]
    for (ax, ay), pcol in zip(vertices, path_cols):
        pl = layer()
        pd = ImageDraw.Draw(pl)
        for t_i in range(180):
            t = t_i / 179
            bow = -80 * math.sin(math.pi * t)
            mx = cx + (ax - cx) * t
            my = cy + (ay - cy) * t + bow
            dr = rng.randint(2, 4)
            alpha = int(170 * math.sin(math.pi * t))
            pd.ellipse([(mx-dr, my-dr), (mx+dr, my+dr)],
                       fill=(pcol[0], pcol[1], pcol[2], alpha))
        base = comp(base, pl)

    # 4. Outer spectral scatter — bright dots in lower third suggest raw data / Smart Reports
    spectral = [
        (255, 60, 50),  (255, 160, 20), (255, 240, 0),
        (50, 230, 90),  (50, 160, 255), (200, 80, 255),
    ]
    sl = layer()
    sd = ImageDraw.Draw(sl)
    for _ in range(2400):
        x = rng.randint(0, W)
        y = rng.randint(300, H)
        r = rng.randint(1, 3)
        col = rng.choice(spectral)
        sd.ellipse([(x-r, y-r), (x+r, y+r)],
                   fill=(col[0], col[1], col[2], rng.randint(25, 110)))
    base = comp(base, sl)

    return base


def img_kandinsky_20260929():
    """Wassily Kandinsky style — Sonnet 5.5 launch, IPO governance structure, Life Sciences program theme.
    Prussian-blue bg, diagonal grid scaffolding, large radiant gold circle (new model capability),
    red triangle (founder voting control apex), blue rectangle (LSVP structured access tiers),
    arc connectors and geometric accents — bold primaries throughout.
    """
    base = Image.new("RGB", (W, H), (18, 34, 72))  # prussian-blue bg

    # 1. Faint diagonal grid — Kandinsky's compositional scaffolding
    grid_col = (38, 62, 118)
    step = 58
    draw = ImageDraw.Draw(base)
    for i in range(-H, W + H, step):
        draw.line([(i, 0), (i + H, H)], fill=grid_col, width=1)
        draw.line([(i + H, 0), (i, H)], fill=grid_col, width=1)

    # 2. Large radiant gold disc (centre-left) — Sonnet 5.5 capability launch
    rl = layer()
    rd = ImageDraw.Draw(rl)
    cx, cy = 460, 280
    for r, a in [(210, 30), (185, 60), (160, 100), (132, 145), (100, 185), (70, 220), (42, 255)]:
        rd.ellipse([(cx - r, cy - r), (cx + r, cy + r)], fill=(255, 210, 30, a))
    # hollow core — unknown further capability
    rd.ellipse([(cx - 28, cy - 28), (cx + 28, cy + 28)], fill=(18, 34, 72, 255))
    for r, a in [(22, 200), (12, 255)]:
        rd.ellipse([(cx - r, cy - r), (cx + r, cy + r)], fill=(255, 235, 90, a))
    base = comp(base, rl)

    # 3. Bold red upward triangle — founder governance / voting power apex
    tl = layer()
    td = ImageDraw.Draw(tl)
    td.polygon([(100, 540), (245, 290), (390, 540)], fill=(215, 35, 35, 220))
    td.polygon([(128, 522), (245, 318), (362, 522)], fill=(240, 80, 55, 100))
    base = comp(base, tl)

    # 4. Deep blue rectangle (right) — LSVP structured access tiers
    bl = layer()
    bd = ImageDraw.Draw(bl)
    bd.rectangle([(810, 110), (1110, 420)], fill=(28, 72, 200, 210))
    bd.rectangle([(810, 110), (1110, 155)], fill=(50, 100, 230, 230))
    # Tier bars inside — Standard Use + High-Risk Use
    for ly, col in [(175, (255, 210, 30)), (225, (255, 210, 30)),
                    (275, (210, 35, 35)), (325, (210, 35, 35)),
                    (375, (80, 200, 130))]:
        bd.rectangle([(830, ly), (830 + int(240 * rng.uniform(0.55, 0.92)), ly + 10)],
                     fill=col + (140,))
    # Tab dividers — two tier sections
    bd.line([(810, 255), (1110, 255)], fill=(255, 255, 255, 60), width=2)
    base = comp(base, bl)

    # 5. Arc connectors linking the three forms
    al = layer()
    ad = ImageDraw.Draw(al)
    # gold disc → triangle apex
    for off in [-3, 0, 3]:
        ad.line([(cx - 115 + off, cy + 55), (245 + off, 300)],
                fill=(255, 210, 30, 140), width=2)
    # gold disc → blue rect
    for off in [-3, 0, 3]:
        ad.line([(cx + 125, cy - 10 + off), (810, 265 + off)],
                fill=(100, 155, 255, 130), width=2)
    # sweeping arc — triangle top to rect left edge
    ad.arc([(200, 270), (820, 560)], start=225, end=345,
           fill=(200, 75, 75, 70), width=3)
    base = comp(base, al)

    # 6. Small geometric accent vocabulary — Kandinsky's corner details
    acc = layer()
    acd = ImageDraw.Draw(acc)

    # Yellow concentric ring — top-left
    acd.ellipse([(55, 55), (155, 155)], fill=(255, 220, 0, 215))
    acd.ellipse([(75, 75), (135, 135)], fill=(18, 34, 72, 255))
    acd.ellipse([(88, 88), (122, 122)], fill=(255, 200, 25, 205))

    # Teal ring — upper-right
    acd.ellipse([(960, 45), (1075, 160)], fill=(10, 10, 40, 240))
    acd.ellipse([(978, 63), (1057, 142)], fill=(40, 195, 180, 190))
    acd.ellipse([(996, 81), (1039, 124)], fill=(10, 10, 40, 255))

    # Coral diagonal bar — upper centre
    acd.rectangle([(470, 42), (620, 74)], fill=(232, 115, 74, 215))

    # Small red mini-triangle — lower-right accent
    acd.polygon([(960, 490), (1060, 490), (1010, 420)], fill=(215, 35, 35, 160))

    # White arc — lower-left (life sciences / biology curve motif)
    acd.arc([(30, 380), (220, 570)], start=190, end=350,
            fill=(255, 255, 255, 130), width=5)

    base = comp(base, acc)

    return base


def img_leger_20260928():
    """Fernand Léger mechanical style — Akamai computing deal, infrastructure, edge network theme.
    Dark bg, bold industrial cable/pipeline forms, distributed node grid representing
    Akamai's 4000+ PoP edge network, flat primary planes, rivet/bolt industrial texture.
    """
    base = Image.new("RGB", (W, H), (8, 10, 16))

    # 1. Subtle blueprint dot-grid background
    gl = layer()
    gd = ImageDraw.Draw(gl)
    for x in range(0, W + 60, 60):
        for y in range(0, H + 60, 60):
            gd.ellipse([(x - 1, y - 1), (x + 1, y + 1)], fill=(40, 60, 90, 60))
    base = comp(base, gl)

    # 2. Bold horizontal pipeline bars — Léger's flat industrial planes
    bars = [
        # (y_centre, height, colour, alpha)
        (90,  52, (235, 190, 0),   210),   # yellow — top pipeline
        (235, 48, (210, 35,  35),  200),   # red
        (375, 52, (30,  110, 220), 205),   # blue
        (510, 46, (50,  185, 95),  190),   # green — bottom pipeline
    ]
    for yc, h, col, alpha in bars:
        bl = layer()
        bd = ImageDraw.Draw(bl)
        bd.rectangle([(0, yc - h // 2), (W, yc + h // 2)],
                     fill=col + (alpha,), outline=(0, 0, 0, 240))
        base = comp(base, bl)

    # 3. Rivet dots along pipeline edges (industrial texture)
    rl = layer()
    rd = ImageDraw.Draw(rl)
    rivet_y_positions = [90 - 26, 90 + 26, 235 - 24, 235 + 24,
                         375 - 26, 375 + 26, 510 - 23, 510 + 23]
    for ry in rivet_y_positions:
        for rx in range(30, W, 90):
            rd.ellipse([(rx - 6, ry - 6), (rx + 6, ry + 6)],
                       fill=(215, 210, 195, 200), outline=(0, 0, 0, 220), width=2)
    base = comp(base, rl)

    # 4. Large mechanical wheel (right side) — network hub
    wl = layer()
    wd = ImageDraw.Draw(wl)
    cx, cy = 900, 315
    r_outer, r_mid, r_inner = 200, 140, 60
    wd.ellipse([(cx - r_outer, cy - r_outer), (cx + r_outer, cy + r_outer)],
               fill=(30, 110, 220, 55), outline=(30, 110, 220, 220), width=12)
    wd.ellipse([(cx - r_mid, cy - r_mid), (cx + r_mid, cy + r_mid)],
               fill=(0, 0, 0, 0), outline=(235, 190, 0, 200), width=7)
    wd.ellipse([(cx - r_inner, cy - r_inner), (cx + r_inner, cy + r_inner)],
               fill=(210, 35, 35, 180), outline=(0, 0, 0, 240), width=5)
    # Spokes
    for angle in range(0, 360, 45):
        rad = math.radians(angle)
        sx = cx + int(r_inner * math.cos(rad))
        sy = cy + int(r_inner * math.sin(rad))
        ex = cx + int(r_mid * math.cos(rad))
        ey = cy + int(r_mid * math.sin(rad))
        wd.line([(sx, sy), (ex, ey)], fill=(255, 255, 255, 110), width=5)
    # Gear teeth
    for angle in range(0, 360, 20):
        rad = math.radians(angle)
        tx = cx + int((r_outer - 12) * math.cos(rad))
        ty = cy + int((r_outer - 12) * math.sin(rad))
        tr = 11
        wd.rectangle([(tx - tr, ty - tr), (tx + tr, ty + tr)],
                     fill=(50, 185, 95, 170), outline=(0, 0, 0, 210), width=2)
    base = comp(base, wl)

    # 5. Small node circles on the pipelines — distributed PoP locations
    nl = layer()
    nd = ImageDraw.Draw(nl)
    node_specs = [
        # (x, y_bar_index, colour)
        (120, 0, (255, 255, 255)),
        (290, 0, (210, 35, 35)),
        (500, 1, (255, 255, 255)),
        (680, 1, (235, 190, 0)),
        (200, 2, (235, 190, 0)),
        (430, 2, (255, 255, 255)),
        (650, 3, (30, 110, 220)),
        (350, 3, (255, 255, 255)),
    ]
    bar_centres = [90, 235, 375, 510]
    for nx, bi, nc in node_specs:
        ny = bar_centres[bi]
        r = 16
        nd.ellipse([(nx - r, ny - r), (nx + r, ny + r)],
                   fill=nc + (230,), outline=(0, 0, 0, 240), width=4)
    base = comp(base, nl)

    # 6. Vertical connector pipes between horizontal bars (left half)
    cl = layer()
    cd = ImageDraw.Draw(cl)
    connector_xs = [120, 200, 290, 350, 430, 500, 650, 680]
    bar_y_pairs = [(90, 235), (235, 375), (375, 510)]
    for vx in connector_xs[:5]:
        for y1, y2 in bar_y_pairs:
            cd.rectangle([(vx - 6, y1 + 26), (vx + 6, y2 - 23)],
                         fill=(180, 175, 160, 120), outline=(0, 0, 0, 160), width=2)
    base = comp(base, cl)

    return base


def img_mondrian_20260927():
    """Piet Mondrian Neo-Plasticism — Riemann zeta critical-line theme.
    Off-white bg, dense yellow grid bands representing the infinite zeta-function
    grid, red and blue rectangles marking proven critical-line zero clusters,
    bold black structural lines, and node squares at intersections that
    visualise the advancing 67.2% lower-bound frontier.
    """
    base = Image.new("RGB", (W, H), (245, 240, 225))   # warm off-white bg
    draw = ImageDraw.Draw(base)

    YELLOW = (255, 205, 0)
    RED    = (208, 28, 28)
    BLUE   = (18, 68, 190)
    BLACK  = (14, 14, 14)
    BW     = 16   # band width

    # Uneven vertical & horizontal grid — the "critical strip" Re(s)=1/2
    # Denser columns near the centre to emphasise Re(s)=1/2 zone
    vx = [0, 80, 185, 290, 390, 500, 600, 700, 800, 905, 1030, 1150, W]
    hy = [0, 75, 170, 265, 355, 445, H]

    # 1. Yellow grid bands — the skeleton of the zeta-function grid
    for gx in vx[1:-1]:
        draw.rectangle([(gx - BW//2, 0), (gx + BW//2, H)], fill=YELLOW)
    for gy in hy[1:-1]:
        draw.rectangle([(0, gy - BW//2), (W, gy + BW//2)], fill=YELLOW)

    # 2. Coloured cell fills — red = proven critical-line region (67.2% frontier),
    #    blue = unproven region, yellow = transition zones
    inset = BW // 2 + 2
    coloured = [
        # (col_idx, row_idx, colour) — asymmetric, weighted to the left (proven side)
        (0, 0, RED),   (1, 1, RED),   (2, 0, BLUE),
        (3, 2, RED),   (4, 0, RED),   (5, 1, BLUE),
        (6, 2, RED),   (7, 0, BLUE),  (8, 1, RED),
        (9, 3, RED),   (10, 0, BLUE), (11, 2, RED),
        (0, 3, BLUE),  (1, 4, RED),   (2, 3, RED),
        (3, 4, BLUE),  (4, 3, RED),   (5, 4, YELLOW),
        (6, 0, RED),   (7, 3, BLUE),  (8, 4, RED),
        (9, 1, RED),   (10, 3, YELLOW),(11, 4, BLUE),
        (0, 5, RED),   (2, 5, BLUE),  (4, 5, RED),
        (6, 5, RED),   (8, 5, BLUE),  (10, 5, RED),
    ]
    for ci, ri, col in coloured:
        if ci < len(vx) - 1 and ri < len(hy) - 1:
            x0 = vx[ci] + inset
            y0 = hy[ri] + inset
            x1 = vx[ci + 1] - inset
            y1 = hy[ri + 1] - inset
            if x1 > x0 and y1 > y0:
                draw.rectangle([(x0, y0), (x1, y1)], fill=col)

    # 3. Bold black structural lines — the absolute "laws" of the composition
    for gx in vx[1:-1]:
        draw.line([(gx, 0), (gx, H)], fill=BLACK, width=4)
    for gy in hy[1:-1]:
        draw.line([(0, gy), (W, gy)], fill=BLACK, width=4)

    # 4. Intersection node squares — highlight the 67.2% frontier crossing
    #    Alternate RED/BLUE/YELLOW at intersections; RED-heavy to show advancing bound
    node_cycle = [RED, RED, BLUE, YELLOW, RED, BLUE]
    node_half = 8
    for i, gx in enumerate(vx[1:-1]):
        for j, gy in enumerate(hy[1:-1]):
            col = node_cycle[(i * 3 + j * 2) % len(node_cycle)]
            draw.rectangle(
                [(gx - node_half, gy - node_half), (gx + node_half, gy + node_half)],
                fill=col
            )

    return base


def img_rothko_20260930():
    """Mark Rothko colour field — safety milestone, phase closure, provable inference theme."""
    # Very deep warm near-black — the weight of a closed chapter
    base = Image.new("RGB", (W, H), (14, 10, 16))

    def soft_band(img, y0, y1, colour, feather=72):
        """Soft-edged Rothko colour band with luminous feathered edges."""
        bl = layer()
        bd = ImageDraw.Draw(bl)
        r, g, b = colour
        # Solid core
        bd.rectangle([(50, y0 + feather), (W - 50, y1 - feather)], fill=(r, g, b, 215))
        # Feathered top edge
        for i in range(feather):
            alpha = int(190 * (i / feather))
            bd.rectangle([(50 + i, y0 + i), (W - 50 - i, y0 + i + 1)], fill=(r, g, b, alpha))
        # Feathered bottom edge
        for i in range(feather):
            alpha = int(190 * ((feather - i) / feather))
            bd.rectangle([(50 + i, y1 - i - 1), (W - 50 - i, y1 - i)], fill=(r, g, b, alpha))
        return comp(img, bl)

    # Top band — deep cerulean-indigo: the cryptographic proof layer, the absolute
    base = soft_band(base, 14, 215, (28, 52, 128), feather=65)

    # Middle band — warm amber-gold: the milestone achieved, the phase closing
    base = soft_band(base, 192, 435, (188, 130, 22), feather=80)

    # Bottom band — forest emerald: the compliance and trust that follows
    base = soft_band(base, 408, 614, (22, 88, 58), feather=66)

    # Inner luminous glow on top band — the attestation light
    tg = layer()
    tgd = ImageDraw.Draw(tg)
    for i in range(44):
        alpha = int(62 * (1 - i / 44))
        tgd.rectangle([(140 + i, 60 + i), (W - 140 - i, 148 - i)], fill=(80, 120, 220, alpha))
    base = comp(base, tg)

    # Inner luminous glow on middle band — warm milestone radiance
    mg = layer()
    mgd = ImageDraw.Draw(mg)
    for i in range(55):
        alpha = int(58 * (1 - i / 55))
        mgd.rectangle([(100 + i, 255 + i), (W - 100 - i, 370 - i)], fill=(240, 190, 60, alpha))
    base = comp(base, mg)

    # Thin luminous seam between top and middle — the cryptographic boundary
    sl = layer()
    sld = ImageDraw.Draw(sl)
    seam_y = 215
    for i in range(22):
        alpha = int(120 * (1 - abs(i - 11) / 11))
        sld.rectangle([(0, seam_y - 11 + i), (W, seam_y - 10 + i)], fill=(210, 210, 255, alpha))
    base = comp(base, sl)

    # Fine noise texture — the granular depth of a Rothko canvas
    nl = layer()
    nld = ImageDraw.Draw(nl)
    for _ in range(2200):
        x = rng.randint(0, W - 1)
        y = rng.randint(0, H - 1)
        alpha = rng.randint(4, 18)
        nld.point([(x, y)], fill=(200, 200, 200, alpha))
    base = comp(base, nl)

    return base


def img_klimt_20261002():
    """Gustav Klimt — deep indigo-black bg, gold lattice of six signatory nodes, teal ring seals,
    rust founding-flame drops — White House AI accord, IPO investor day, founders' governance theme."""
    base = Image.new("RGB", (W, H), (10, 6, 22))  # deep indigo-black bg

    # 1. Central gold radiance — the accord seal, the "morally binding" centre
    glow_l = layer()
    gd = ImageDraw.Draw(glow_l)
    for r, a in [(310, 22), (230, 34), (155, 46), (95, 52), (50, 38)]:
        gd.ellipse([(W//2 - r, H//2 - r), (W//2 + r, H//2 + r)], fill=(168, 130, 24, a))
    base = comp(base, glow_l)

    # 2. Six signatory nodes — Anthropic, OpenAI, Google, Meta, xAI, Nvidia — arranged in a hex
    import math as _math
    hex_cx, hex_cy, hex_r = W // 2, H // 2, 210
    node_positions = [
        (int(hex_cx + hex_r * _math.cos(_math.radians(90 + 60 * i))),
         int(hex_cy + hex_r * _math.sin(_math.radians(90 + 60 * i))))
        for i in range(6)
    ]
    # Gold lattice lines between nodes
    web_l = layer()
    wd = ImageDraw.Draw(web_l)
    all_nodes = node_positions + [(W//2, H//2)]
    for i, (x1, y1) in enumerate(all_nodes):
        for j, (x2, y2) in enumerate(all_nodes):
            if j > i:
                alpha = rng.randint(30, 90)
                wd.line([(x1, y1), (x2, y2)], fill=(200, 160, 42, alpha), width=rng.randint(1, 2))
    base = comp(base, web_l)

    # 3. Teal concentric rings at each signatory node — the institutional seals
    teal_l = layer()
    td = ImageDraw.Draw(teal_l)
    for cx, cy in node_positions:
        for r in range(14, 58, 14):
            td.ellipse([(cx-r, cy-r), (cx+r, cy+r)],
                       outline=(30, 148, 138, rng.randint(75, 155)), width=rng.randint(2, 4))
    base = comp(base, teal_l)

    # 4. Gold mosaic fragments — Klimt constitutional-complexity skin
    mosaic_l = layer()
    md = ImageDraw.Draw(mosaic_l)
    gold_shades = [
        (218, 180, 58), (200, 160, 42), (236, 205, 88),
        (178, 140, 36), (248, 218, 108), (190, 154, 48),
    ]
    for _ in range(450):
        x = rng.randint(0, W)
        y = rng.randint(0, H)
        s = rng.randint(2, 16)
        shade = rng.choice(gold_shades)
        alpha = rng.randint(45, 160)
        shape = rng.randint(0, 2)
        if shape == 0:
            md.rectangle([(x, y), (x+s, y+s)], fill=(*shade, alpha))
        elif shape == 1:
            md.ellipse([(x, y), (x+s, y+s)], fill=(*shade, alpha))
        else:
            md.polygon([(x, y+s), (x+s//2, y), (x+s, y+s)], fill=(*shade, alpha))
    base = comp(base, mosaic_l)

    # 5. Gold spiral swirls — governance complexity, the founders' constitutional intent
    spiral_l = layer()
    spd = ImageDraw.Draw(spiral_l)
    spiral_centres = [(W//2, H//2, 175), (node_positions[0][0], node_positions[0][1], 100),
                      (node_positions[3][0], node_positions[3][1], 95)]
    for cx, cy, maxr in spiral_centres:
        for r in range(14, maxr, 20):
            spd.arc([(cx-r, cy-r), (cx+r, cy+r)],
                    start=rng.randint(0, 90), end=rng.randint(160, 340),
                    fill=(215, 178, 58, rng.randint(45, 130)), width=rng.randint(2, 4))
    base = comp(base, spiral_l)

    # 6. Rust founding-flame drops — founders' stakes, the moral commitment
    rust_l = layer()
    rd = ImageDraw.Draw(rust_l)
    rust_shades = [(192, 62, 30), (212, 82, 40), (172, 52, 22), (224, 98, 50)]
    for _ in range(65):
        x = rng.randint(30, W - 30)
        y = rng.randint(30, H - 30)
        s = rng.randint(3, 14)
        shade = rng.choice(rust_shades)
        rd.ellipse([(x, y), (x+s, y+s)], fill=(*shade, rng.randint(90, 185)))
    base = comp(base, rust_l)

    # 7. Fine noise texture — the depth of a Klimt canvas
    nl = layer()
    nld = ImageDraw.Draw(nl)
    for _ in range(1800):
        x = rng.randint(0, W - 1)
        y = rng.randint(0, H - 1)
        alpha = rng.randint(4, 18)
        nld.point([(x, y)], fill=(200, 200, 200, alpha))
    base = comp(base, nl)

    return base


def img_lissitzky_20261003():
    """El Lissitzky Constructivism — developer tooling / Claude Code Mods theme.
    Cream bg, bold red diagonal wedge, heavy black structural bars, red circle focal point,
    grid of small red module squares (suggesting a plugin/mod registry)."""
    base = Image.new("RGB", (W, H), (245, 242, 232))  # Lissitzky cream bg

    # 1. Bold red diagonal wedge — signature Lissitzky red-wedge composition
    rl = layer()
    rd = ImageDraw.Draw(rl)
    rd.polygon([(0, H), (0, 390), (540, 0), (650, 0)], fill=(210, 25, 25, 245))
    base = comp(base, rl)

    # 2. Heavy black horizontal bar — constructivist structure / the command line
    bl = layer()
    bd = ImageDraw.Draw(bl)
    bd.rectangle([(0, 295), (W, 348)], fill=(15, 15, 15, 255))
    base = comp(base, bl)

    # 3. Bold black vertical bar — right-side anchor / the pipe
    vl = layer()
    vd = ImageDraw.Draw(vl)
    vd.rectangle([(870, 0), (930, H)], fill=(15, 15, 15, 255))
    base = comp(base, vl)

    # 4. Large red circle — the focal plugin node, upper right
    cl = layer()
    cd = ImageDraw.Draw(cl)
    cd.ellipse([(975, 48), (1175, 248)], fill=(210, 25, 25, 235))
    # White inner circle — negative space / the hook event passing through
    cd.ellipse([(1020, 93), (1130, 203)], fill=(245, 242, 232, 255))
    base = comp(base, cl)

    # 5. Grid of small red squares — representing mods/plugins in a registry
    ml = layer()
    md_draw = ImageDraw.Draw(ml)
    for row in range(6):
        for col in range(5):
            x = 960 + col * 38
            y = 310 + row * 48
            if x + 22 < W and y + 24 < H:
                alpha = rng.randint(140, 220)
                md_draw.rectangle([(x, y), (x + 22, y + 24)], fill=(210, 25, 25, alpha))
    base = comp(base, ml)

    # 6. Thin diagonal tension lines — upper centre, constructivist grid
    ll = layer()
    ld = ImageDraw.Draw(ll)
    for i in range(7):
        x_off = i * 55
        ld.line([(680 + x_off, 0), (680 + x_off - 200, 295)], fill=(15, 15, 15, 190), width=3)
    base = comp(base, ll)

    # 7. Small black square with white negative-space inner — top-left module icon
    sl = layer()
    sd = ImageDraw.Draw(sl)
    sd.rectangle([(48, 50), (200, 202)], fill=(15, 15, 15, 255))
    sd.rectangle([(78, 80), (170, 172)], fill=(245, 242, 232, 255))
    # Small red accent square inside the inner white space — the mod hook point
    sd.rectangle([(108, 110), (140, 142)], fill=(210, 25, 25, 255))
    base = comp(base, sl)

    # 8. Red diagonal accent stripes — lower right, energy / velocity
    al = layer()
    ad = ImageDraw.Draw(al)
    for i in range(6):
        y_off = i * 28
        ad.line([(940, 390 + y_off), (W, 462 + y_off)], fill=(210, 25, 25, 170), width=3)
    base = comp(base, al)

    return base


def img_delaunay_20261001():
    """Robert Delaunay Orphism — enterprise reach, investor signals, user voices theme.
    Dark near-black bg, large overlapping spectral-ring discs — three converging
    signal sources: Barclays enterprise adoption, IPO roadshow, user research voices."""
    base = Image.new("RGB", (W, H), (6, 8, 24))  # near-black deep navy bg

    # 1. Three primary spectral discs — enterprise, investor, user voice signals
    disc_configs = [
        # (cx, cy, max_r, hue_inner, hue_outer)
        (290, 255, 210, (240, 80, 30),   (255, 200, 40)),   # amber-red — enterprise/Barclays
        (740, 190, 195, (30, 160, 255),  (100, 230, 140)),  # blue-green — IPO/investor flow
        (560, 400, 165, (200, 50, 220),  (80, 200, 255)),   # violet-blue — user voices
        (450, 200, 120, (50, 220, 180),  (240, 220, 60)),   # teal-gold — convergence zone
        (850, 360, 130, (240, 100, 180), (60, 180, 255)),   # pink-blue — market reach
    ]
    for (cx, cy, max_r, c_inner, c_outer) in disc_configs:
        dl = layer()
        dd = ImageDraw.Draw(dl)
        steps = 20
        for i in range(steps, 0, -1):
            r = int(max_r * i / steps)
            t = i / steps  # 1 = outer, 0 = inner
            col = (
                int(c_outer[0] * t + c_inner[0] * (1 - t)),
                int(c_outer[1] * t + c_inner[1] * (1 - t)),
                int(c_outer[2] * t + c_inner[2] * (1 - t)),
                int(55 + 130 * (1 - t)),  # brighter toward centre
            )
            dd.ellipse([(cx - r, cy - r), (cx + r, cy + r)], fill=col)
        base = comp(base, dl)

    # 2. Concentric ring outlines — Delaunay's signature circular scaffolding
    rl = layer()
    rd = ImageDraw.Draw(rl)
    for (cx, cy, mr, _, __) in disc_configs:
        for frac in [0.92, 0.70, 0.48, 0.24]:
            r = int(mr * frac)
            rd.ellipse([(cx - r, cy - r), (cx + r, cy + r)],
                       outline=(255, 255, 255, 35), width=1)
    base = comp(base, rl)

    # 3. Full-spectrum rainbow arc slices around the enterprise disc (290, 255)
    sl = layer()
    sd = ImageDraw.Draw(sl)
    cx, cy, R = 290, 255, 205
    hues = [
        (230, 40,  40),   # red
        (230, 125, 30),   # orange
        (215, 210, 18),   # yellow
        (50,  195, 60),   # green
        (28,  145, 235),  # blue
        (145, 48,  225),  # violet
        (220, 40,  150),  # magenta
    ]
    arc_step = 360 // len(hues)
    for i, hue in enumerate(hues):
        a0 = i * arc_step - 12
        a1 = a0 + arc_step + 12
        sd.pieslice([(cx - R, cy - R), (cx + R, cy + R)],
                    start=a0, end=a1,
                    fill=(*hue, 50))
    base = comp(base, sl)

    # 4. Bright intersection halos — signal convergence points
    hl = layer()
    hd = ImageDraw.Draw(hl)
    intersections = [
        (490, 235, 46),   # enterprise ∩ IPO
        (660, 310, 40),   # IPO ∩ user voices
        (430, 340, 36),   # enterprise ∩ user voices
        (790, 280, 30),   # IPO ∩ market reach
        (520, 310, 28),   # triple-overlap zone
    ]
    for (hx, hy, hr) in intersections:
        for r, a in [(hr, 85), (int(hr * 0.62), 155), (int(hr * 0.32), 220)]:
            hd.ellipse([(hx - r, hy - r), (hx + r, hy + r)],
                       fill=(255, 252, 235, a))
    base = comp(base, hl)

    # 5. Fine radial spokes from enterprise centre — signal transmission lines
    spoke_l = layer()
    spoke_d = ImageDraw.Draw(spoke_l)
    import math
    ex, ey = 290, 255
    for angle_deg in range(0, 360, 24):
        angle = math.radians(angle_deg)
        x1 = int(ex + 215 * math.cos(angle))
        y1 = int(ey + 215 * math.sin(angle))
        spoke_d.line([(ex, ey), (x1, y1)], fill=(255, 240, 200, 22), width=1)
    base = comp(base, spoke_l)

    # 6. Fine grain noise for depth
    nl = layer()
    nld = ImageDraw.Draw(nl)
    for _ in range(1800):
        x = rng.randint(0, W - 1)
        y = rng.randint(0, H - 1)
        alpha = rng.randint(5, 20)
        nld.point([(x, y)], fill=(180, 200, 255, alpha))
    base = comp(base, nl)

    return base


def img_klee_20261004():
    """Paul Klee Magic Squares — Claude Frontier Academy / engineer training / government adoption theme.
    Warm→cool colour grid cells, dark grid lines, white node circles at intersections
    representing engineers graduating from cohorts; a subtle certificate-badge shape overlay."""
    base = Image.new("RGB", (W, H), (20, 16, 28))

    CELL_W, CELL_H = 80, 56
    cols_n = W // CELL_W + 1
    rows_n = H // CELL_H + 1

    # Palette: warm enterprise tones at bottom, cooler government blues at top
    warm_palette = [
        (200, 80, 30), (210, 120, 35), (225, 160, 45), (195, 65, 80),
        (215, 100, 50), (190, 145, 55), (200, 55, 95), (180, 130, 45),
    ]
    mid_palette = [
        (65, 120, 175), (80, 145, 160), (55, 100, 185), (90, 165, 145),
        (70, 130, 190), (100, 155, 75), (60, 110, 170), (85, 140, 160),
    ]
    cool_palette = [
        (35, 75, 155), (50, 95, 170), (30, 65, 145), (45, 115, 160),
        (55, 80, 180), (30, 105, 145), (45, 90, 165), (60, 120, 155),
    ]

    draw = ImageDraw.Draw(base)
    for row in range(rows_n):
        y0 = row * CELL_H
        y_c = y0 + CELL_H // 2
        if y_c > H * 2 // 3:
            palette = warm_palette
        elif y_c > H // 3:
            palette = mid_palette
        else:
            palette = cool_palette
        for col in range(cols_n):
            x0 = col * CELL_W
            idx = (row * 3 + col * 2) % len(palette)
            base_col = palette[idx]
            r = max(0, min(255, base_col[0] + rng.randint(-12, 12)))
            g = max(0, min(255, base_col[1] + rng.randint(-12, 12)))
            b = max(0, min(255, base_col[2] + rng.randint(-12, 12)))
            draw.rectangle([(x0, y0), (x0 + CELL_W, y0 + CELL_H)], fill=(r, g, b))

    # Dark grid lines — Klee's signature cell boundaries
    for col in range(cols_n + 1):
        draw.line([(col * CELL_W, 0), (col * CELL_W, H)], fill=(12, 10, 18), width=2)
    for row in range(rows_n + 1):
        draw.line([(0, row * CELL_H), (W, row * CELL_H)], fill=(12, 10, 18), width=2)

    # White node circles at intersections — representing graduating engineers
    node_layer = layer()
    nd = ImageDraw.Draw(node_layer)
    node_positions = [
        (2, 1), (4, 2), (7, 1), (10, 3), (12, 2),
        (3, 4), (6, 5), (9, 4), (11, 6), (5, 7),
        (1, 8), (8, 8), (13, 5),
    ]
    for (nc, nr) in node_positions:
        nx = nc * CELL_W
        ny = nr * CELL_H
        r_n = rng.randint(9, 14)
        nd.ellipse([(nx - r_n, ny - r_n), (nx + r_n, ny + r_n)],
                   fill=(255, 255, 255, 220), outline=(180, 180, 180, 180), width=2)
    base = comp(base, node_layer)

    # Connection lines between nodes — cohort progression network
    conn_layer = layer()
    cld = ImageDraw.Draw(conn_layer)
    connections = [
        (0, 1), (1, 2), (2, 3), (3, 4),   # top tier chain
        (5, 6), (6, 7), (7, 8),             # mid tier chain
        (9, 10), (10, 11),                  # lower tier
        (1, 5), (3, 7), (8, 11),            # cross-tier links (cohort progression)
    ]
    node_coords = [(nc * CELL_W, nr * CELL_H) for (nc, nr) in node_positions]
    for i, j in connections:
        if i < len(node_coords) and j < len(node_coords):
            cld.line([node_coords[i], node_coords[j]], fill=(255, 255, 255, 55), width=1)
    base = comp(base, conn_layer)

    # Certificate badge — large rounded square overlay, lower right, warm gold tone
    cert_layer = layer()
    cert_d = ImageDraw.Draw(cert_layer)
    cert_d.rounded_rectangle([(850, 390), (1130, 590)], radius=16,
                              fill=(220, 175, 40, 55), outline=(220, 175, 40, 120), width=3)
    # Inner seal ring
    cert_d.ellipse([(910, 420), (1060, 560)], fill=(0, 0, 0, 0),
                   outline=(220, 175, 40, 90), width=2)
    base = comp(base, cert_layer)

    return base


def img_miro_20261005():
    """Joan Miró — deep indigo bg, biomorphic blobs + network lines — community Mods / wellbeing grants theme."""
    base = Image.new("RGB", (W, H), (14, 10, 40))

    # 1. Large primary biomorphic blobs — community network nodes
    bl = layer()
    bd = ImageDraw.Draw(bl)
    # Yellow blob — upper-left (community hub / lead researcher node)
    bd.ellipse([(60, 55), (320, 280)], fill=(235, 195, 20, 240), outline=(0, 0, 0, 255), width=6)
    bd.ellipse([(180, 190), (370, 345)], fill=(235, 195, 20, 170))   # organic extension
    # Red blob — centre-right (active development energy / Mods momentum)
    bd.ellipse([(700, 130), (980, 390)], fill=(215, 35, 55, 235), outline=(0, 0, 0, 255), width=6)
    # Blue blob — lower-centre-left (foundation / wellbeing research depth)
    bd.ellipse([(250, 375), (560, 590)], fill=(35, 115, 205, 235), outline=(0, 0, 0, 255), width=5)
    # Small green accent — upper-right (health / wellbeing signal)
    bd.ellipse([(1020, 62), (1158, 210)], fill=(55, 170, 95, 230), outline=(0, 0, 0, 255), width=4)
    # Coral teardrop — lower-right (individual mod builder node)
    bd.ellipse([(920, 458), (1060, 582)], fill=(232, 115, 74, 225), outline=(0, 0, 0, 255), width=4)
    base = comp(base, bl)

    # 2. Thin white connecting lines between blob centres (community network flow)
    ll = layer()
    ld = ImageDraw.Draw(ll)
    ld.line([(245, 165), (840, 260)], fill=(245, 242, 225, 200), width=3)   # yellow hub → red node
    ld.line([(245, 165), (405, 483)], fill=(245, 242, 225, 190), width=2)   # yellow hub → blue foundation
    ld.line([(840, 260), (1089, 136)], fill=(245, 242, 225, 170), width=2)  # red node → green wellbeing
    ld.line([(405, 483), (990, 520)], fill=(245, 242, 225, 150), width=2)   # blue → coral builder
    ld.line([(840, 260), (990, 520)], fill=(245, 242, 225, 110), width=1)   # red → coral (cross-link)
    base = comp(base, ll)

    # 3. Stars scattered across dark background (Miró sky dots = grant applicants / hook events)
    sl = layer()
    sd = ImageDraw.Draw(sl)
    star_coords = [
        (30, 150), (430, 82), (618, 40), (872, 52), (1175, 285),
        (155, 490), (482, 228), (692, 497), (1082, 395), (357, 143),
        (762, 342), (1142, 512), (507, 572), (90, 332), (962, 187),
        (627, 567), (287, 28), (1022, 307), (162, 582), (757, 118),
        (512, 397), (1162, 93), (67, 455), (780, 595),
    ]
    for (sx, sy) in star_coords:
        r = rng.randint(3, 7)
        sd.ellipse([(sx - r, sy - r), (sx + r, sy + r)], fill=(245, 240, 220, 210))
    base = comp(base, sl)

    # 4. White node circles at line junction points (Miró's characteristic dots)
    dl = layer()
    dd = ImageDraw.Draw(dl)
    for (dx, dy) in [(245, 165), (840, 260), (405, 483), (1089, 136), (990, 520)]:
        dd.ellipse([(dx - 13, dy - 13), (dx + 13, dy + 13)],
                   fill=(245, 240, 220, 235), outline=(0, 0, 0, 255), width=3)
    base = comp(base, dl)

    return base


def img_moholy_20261006():
    """László Moholy-Nagy Bauhaus style — transparency, trust, open reporting, eval-network isolation theme."""
    base = Image.new("RGB", (W, H), (248, 246, 242))  # warm near-white Bauhaus ground

    # 1. Four large overlapping translucent circles — open transparency / network layers
    circles_l = layer()
    cd = ImageDraw.Draw(circles_l)
    circles = [
        ((-60,  -80, 480, 460),  (18,  100, 200, 68)),   # deep-blue — open-source mission
        ((280,  30,  860, 550),  (18,  160, 120, 60)),   # teal — eval infrastructure
        ((580, -40, 1220, 500),  (200,  50,  40, 55)),   # deep-red — incident transparency
        ((160, 280, 700, 660),   (180,  60, 200, 50)),   # violet — safety assurance
    ]
    for bbox, fill in circles:
        cd.ellipse(bbox, fill=fill)
    base = comp(base, circles_l)

    # 2. Horizontal structural bands — layered network-isolation policy strata
    bands_l = layer()
    bnd = ImageDraw.Draw(bands_l)
    bands = [
        ((0, 155, W, 193), (18,  100, 200, 45)),   # blue — hypervisor layer
        ((0, 265, W, 303), (18,  160, 120, 40)),   # teal — container layer
        ((0, 375, W, 405), (200,  50,  40, 38)),   # red  — corpus-scan layer
        ((0, 480, W, 508), (180,  60, 200, 38)),   # violet — package-mirror layer
    ]
    for bbox, fill in bands:
        bnd.rectangle(bbox, fill=fill)
    base = comp(base, bands_l)

    # 3. Thin black Bauhaus scaffold lines
    lines_l = layer()
    ld = ImageDraw.Draw(lines_l)
    structural = [
        ((0, 315), (W, 315)),      # primary horizontal axis
        ((600, 0), (600, H)),      # primary vertical axis
        ((0, 0),   (600, 315)),    # top-left diagonal
        ((600, 315),(W, H)),       # bottom-right diagonal
        ((600, 0), (W, 315)),      # top-right diagonal
        ((0, 315), (600, H)),      # bottom-left diagonal
    ]
    for p1, p2 in structural:
        ld.line([p1, p2], fill=(20, 20, 20, 165), width=2)
    base = comp(base, lines_l)

    # 4. Concentric ring nodes — eval environment boundary points
    rings_l = layer()
    rd = ImageDraw.Draw(rings_l)
    nodes = [
        (148, 132, 72, (18,  100, 200)),   # blue — DNS exfil incident
        (600, 315, 98, (18,  160, 120)),   # teal — PyPI bypass incident
        (980, 165, 60, (200,  50,  40)),   # red  — prompt-injection incident
        (370, 510, 50, (180,  60, 200)),   # violet — mitigation node
        (860, 480, 44, (18,  100, 200)),   # blue — Cohort 1 launch node
    ]
    for (cx, cy, r, col) in nodes:
        for ring_r, alpha in [(r, 205), (int(r * 0.67), 160), (int(r * 0.34), 125)]:
            rd.ellipse(
                [(cx - ring_r, cy - ring_r), (cx + ring_r, cy + ring_r)],
                outline=(col[0], col[1], col[2], alpha), width=4
            )
        rp = 8
        rd.ellipse([(cx - rp, cy - rp), (cx + rp, cy + rp)],
                   fill=(col[0], col[1], col[2], 235))
    base = comp(base, rings_l)

    # 5. Fine Bauhaus grid — systematic rigour / inspection protocol
    grid_l = layer()
    gd = ImageDraw.Draw(grid_l)
    for x in range(0, W + 1, 120):
        gd.line([(x, 0), (x, H)], fill=(20, 20, 20, 14), width=1)
    for y in range(0, H + 1, 90):
        gd.line([(0, y), (W, y)], fill=(20, 20, 20, 14), width=1)
    base = comp(base, grid_l)

    # 6. Small rectangular data-packet scatter along band lines — network traffic events
    packets_l = layer()
    pkd = ImageDraw.Draw(packets_l)
    packet_palette = [
        (18,  100, 200, 155),
        (18,  160, 120, 150),
        (200,  50,  40, 145),
        (180,  60, 200, 140),
    ]
    packet_ys = [174, 284, 390, 494]
    for py in packet_ys:
        for _ in range(14):
            px = rng.randint(20, W - 20)
            pw = rng.randint(8, 22)
            ph = rng.randint(5, 14)
            col = packet_palette[rng.randint(0, 3)]
            pkd.rectangle([(px, py - ph // 2), (px + pw, py + ph // 2)], fill=col)
    base = comp(base, packets_l)

    return base


def img_malevich_20261007():
    """Kazimir Malevich Suprematism — Cyber Verification Program tiered access / security structure theme.
    Cream bg, three stacked bold tilted rectangles in black/red/navy (the three CVP tiers),
    a large red circle (the verification lens), yellow alert fragments (threat signals),
    and thin diagonal scrutiny lines — strict geometric order representing controlled trusted access.
    """
    base = Image.new("RGB", (W, H), (238, 234, 218))  # warm cream Suprematist ground

    def rotated_rect(cx, cy, hw, hh, angle_deg):
        rad = math.radians(angle_deg)
        corners = [(-hw, -hh), (hw, -hh), (hw, hh), (-hw, hh)]
        return [(cx + p[0]*math.cos(rad) - p[1]*math.sin(rad),
                 cy + p[0]*math.sin(rad) + p[1]*math.cos(rad)) for p in corners]

    # 1. Tier 1 — large black rectangle (Defence, the broadest base)
    t1l = layer()
    t1d = ImageDraw.Draw(t1l)
    t1d.polygon(rotated_rect(420, 200, 340, 52, -8), fill=(14, 12, 10, 255))
    base = comp(base, t1l)

    # 2. Tier 2 — bold red rectangle (Red Team, narrower mid-tier)
    t2l = layer()
    t2d = ImageDraw.Draw(t2l)
    t2d.polygon(rotated_rect(560, 320, 260, 44, -8), fill=(210, 25, 25, 245))
    base = comp(base, t2l)

    # 3. Tier 3 — navy rectangle (Research Access, narrowest / highest trust)
    t3l = layer()
    t3d = ImageDraw.Draw(t3l)
    t3d.polygon(rotated_rect(680, 425, 190, 38, -8), fill=(18, 28, 128, 248))
    base = comp(base, t3l)

    # 4. Verification lens — large red ring upper-right (CVP approval circle)
    vl = layer()
    vd = ImageDraw.Draw(vl)
    vd.ellipse([(840, 50), (1160, 320)], fill=(210, 25, 25, 0))
    vd.ellipse([(840, 50), (1160, 320)], outline=(210, 25, 25, 240), width=26)
    base = comp(base, vl)
    # semi-transparent inner fill
    il = layer()
    id_ = ImageDraw.Draw(il)
    id_.ellipse([(872, 82), (1128, 288)], fill=(210, 25, 25, 48))
    base = comp(base, il)

    # 5. Cross-bar (authority divider) — horizontal band separating tiers from lens
    cb = layer()
    cbd = ImageDraw.Draw(cb)
    cbd.polygon(rotated_rect(600, 488, 580, 22, -3), fill=(14, 12, 10, 210))
    base = comp(base, cb)

    # 6. Yellow alert fragments — threat signals / findings
    yl = layer()
    yd = ImageDraw.Draw(yl)
    alerts = [
        (108, 108, 54, 13, 7),
        (198, 510, 50, 12, -5),
        (1060, 420, 52, 13, 14),
        (1110, 190, 44, 11, -3),
        (480, 555, 48, 12, 10),
        (72, 400, 46, 11, -9),
        (950, 545, 52, 13, 6),
    ]
    for cx, cy, hw, hh, ang in alerts:
        yd.polygon(rotated_rect(cx, cy, hw, hh, ang), fill=(235, 200, 0, 240))
    base = comp(base, yl)

    # 7. Thin diagonal scrutiny lines across the whole field
    sl = layer()
    sd = ImageDraw.Draw(sl)
    for i in range(0, W + H, 85):
        sd.line([(i, 0), (0, i)], fill=(20, 20, 20, 28), width=1)
        sd.line([(W - i, 0), (W, i)], fill=(20, 20, 20, 18), width=1)
    base = comp(base, sl)

    return base


def img_balla_20261008():
    """Giacomo Balla Futurism — radiating coloured planes from top-right VP, motion arcs rushing
    outward and downward — Haiku 5.5 speed / product-launch velocity theme.
    Near-black bg, nine spectral wedge planes erupting from upper-right corner,
    bold horizontal speed bars across the lower half, and a velocity-dot scatter
    dense at the source and thinning toward the left edge.
    """
    base = Image.new("RGB", (W, H), (4, 6, 20))  # very deep navy-black Futurist ground

    vp = (W - 80, 60)  # vanishing point: upper-right corner

    plane_tips = [
        (-60,  -40),
        (-60,  160),
        (-60,  340),
        (-60,  520),
        ( 80,  H + 40),
        (340,  H + 40),
        (600,  H + 40),
        (860,  H + 40),
        (200,  -40),
    ]
    plane_colours = [
        (230,  45,  20, 155),   # crimson
        (235, 120,   0, 148),   # amber
        (200, 215,   0, 142),   # chartreuse
        (  0, 200,  75, 150),   # emerald
        (  0, 145, 235, 148),   # cobalt
        (120,   0, 240, 140),   # violet
        (230,  55, 165, 138),   # magenta
        (240, 195,   0, 132),   # gold
        (  0, 225, 210, 128),   # teal
    ]
    for i, (tx, ty) in enumerate(plane_tips):
        col = plane_colours[i % len(plane_colours)]
        spread = 30 + i * 10
        dx = tx - vp[0]
        dy = ty - vp[1]
        length = math.hypot(dx, dy) or 1
        perp_x = -dy / length * spread
        perp_y =  dx / length * spread
        poly = [
            vp,
            (tx + perp_x, ty + perp_y),
            (tx - perp_x, ty - perp_y),
        ]
        pl = layer()
        pd = ImageDraw.Draw(pl)
        pd.polygon(poly, fill=col)
        base = comp(base, pl)

    # 2. Sweeping motion arcs radiating from the VP (Futurist speed lines)
    ml = layer()
    md = ImageDraw.Draw(ml)
    for i in range(20):
        r = 160 + i * 55
        bbox = [(vp[0] - r, vp[1] - r), (vp[0] + r, vp[1] + r)]
        alpha = max(12, 55 - i * 2)
        md.arc(bbox, start=100, end=260,
               fill=(255, 255, 255, alpha), width=2)
    base = comp(base, ml)

    # 3. Bold horizontal speed bars — three tiers of product launches
    bl = layer()
    bd = ImageDraw.Draw(bl)
    bar_specs = [
        (240, 248, (230, 45,  20, 100), 16),   # Haiku 5.5 — crimson
        (330, 338, (  0, 145, 235, 88), 12),   # Workspace — cobalt
        (415, 423, (200, 215,  0,  78),  8),   # Startups  — chartreuse
    ]
    for y0, y1, col, _ in bar_specs:
        bd.rectangle([(0, y0), (vp[0] - 40, y1)], fill=col)
    base = comp(base, bl)

    # 4. Velocity-dot scatter — dense near VP (upper-right), sparse toward lower-left
    dl = layer()
    dd = ImageDraw.Draw(dl)
    for _ in range(380):
        # Bias x toward right (near VP) using reflected triangular distribution
        x = int(W - rng.triangular(0, W, 160))
        y = rng.randint(0, H)
        r = rng.randint(1, 4)
        alpha = rng.randint(55, 190)
        hue_choice = rng.choice(plane_colours)
        dd.ellipse([(x - r, y - r), (x + r, y + r)],
                   fill=(hue_choice[0], hue_choice[1], hue_choice[2], alpha))
    base = comp(base, dl)

    return base


def img_seurat_20261009():
    """Georges Seurat pointillist style — UV sky map theme.
    Thousands of tiny spectral dots accumulate into the shape of the Milky Way
    galactic plane sweeping across a deep space-black background, with bright
    UV-emission cores in electric violet, cobalt, and white, fading to sparse
    infrared-red dots at the map edges. Feynman-style arc trails connect four
    bright survey-region hotspots.
    """
    base = Image.new("RGB", (W, H), (5, 4, 18))   # very deep space black-violet

    draw = ImageDraw.Draw(base)

    # 1. Cosmic background — faint scattered dots across full canvas
    for _ in range(8000):
        x = rng.randint(0, W)
        y = rng.randint(0, H)
        r = 1
        val = rng.randint(10, 45)
        b_extra = rng.randint(0, 40)
        draw.ellipse([(x-r, y-r), (x+r, y+r)], fill=(val, val, val + b_extra))

    # 2. Galactic plane sweep — horizontal band of dense UV emission dots
    #    The band arcs gently across the image (centred at y=310, ±90 px sigma)
    band_colours = [
        (220, 200, 255),  # near-UV white-violet
        (180, 100, 255),  # deep violet
        (80,  140, 255),  # cobalt blue
        (40,  220, 230),  # teal-cyan (hot gas)
        (255, 255, 200),  # near-white stellar core
        (100, 60,  200),  # indigo
        (200, 50,  220),  # magenta-UV
    ]
    for _ in range(22000):
        x = rng.randint(0, W)
        # Galactic plane: Gaussian band centred at y=310, tilted ±30px across width
        tilt = -30 + 60 * (x / W)
        centre_y = 310 + tilt
        y_offset = rng.gauss(0, 70)
        y = int(centre_y + y_offset)
        if y < 0 or y >= H:
            continue
        # Density peaks toward centre of band
        density = math.exp(-0.5 * (y_offset / 70) ** 2)
        if rng.random() > density:
            continue
        r = rng.randint(1, 4)
        col = rng.choice(band_colours)
        alpha = int(rng.uniform(80, 220) * density)
        bl = layer()
        bd = ImageDraw.Draw(bl)
        bd.ellipse([(x-r, y-r), (x+r, y+r)],
                   fill=(col[0], col[1], col[2], min(255, alpha)))
        base = comp(base, bl)

    # 3. Four bright UV-emission survey hotspots (survey-region intensity peaks)
    hotspots = [
        (220,  280, 55, (230, 210, 255)),  # UV bright region 1
        (580,  290, 70, (255, 255, 240)),  # galactic centre (brightest)
        (920,  320, 50, (140, 100, 255)),  # region 3
        (1050, 200, 38, (80,  180, 255)),  # region 4 — high-latitude plume
    ]
    for hx, hy, hr, hcol in hotspots:
        for ring_r in range(hr, 0, -5):
            hl = layer()
            hd = ImageDraw.Draw(hl)
            n_dots = 180 + ring_r * 6
            sigma = max(4, ring_r * 0.12)
            for _ in range(n_dots):
                angle = rng.uniform(0, 2 * math.pi)
                dist = rng.gauss(ring_r * 0.5, sigma * 2)
                dx = int(hx + dist * math.cos(angle))
                dy = int(hy + dist * math.sin(angle))
                dr = rng.randint(2, 5)
                alpha = int(200 * math.exp(-0.5 * ((dist - ring_r * 0.5) / (sigma * 2)) ** 2))
                hd.ellipse([(dx-dr, dy-dr), (dx+dr, dy+dr)],
                           fill=(hcol[0], hcol[1], hcol[2], max(0, min(255, alpha))))
            base = comp(base, hl)

    # 4. Arc trails between survey regions — instrument scan paths
    arc_pairs = [
        (hotspots[0], hotspots[1], (160, 100, 255)),
        (hotspots[1], hotspots[2], (80,  200, 255)),
        (hotspots[2], hotspots[3], (200,  80, 255)),
    ]
    for (ax, ay, *_), (bx, by, *_), pcol in arc_pairs:
        pl = layer()
        pd = ImageDraw.Draw(pl)
        for t_i in range(120):
            t = t_i / 119
            bow = -50 * math.sin(math.pi * t)
            mx = ax + (bx - ax) * t
            my = ay + (by - ay) * t + bow
            dr = rng.randint(1, 3)
            alpha = int(100 * math.sin(math.pi * t))
            pd.ellipse([(mx-dr, my-dr), (mx+dr, my+dr)],
                       fill=(pcol[0], pcol[1], pcol[2], alpha))
        base = comp(base, pl)

    # 5. Missing-region inpainting hint — sparse dots in upper/lower void areas
    for _ in range(3000):
        x = rng.randint(0, W)
        y = rng.choice(
            [rng.randint(0, 160), rng.randint(450, H)]
        )
        r = 1
        col = rng.choice([(60, 40, 120), (80, 60, 100), (40, 20, 80)])
        draw.ellipse([(x-r, y-r), (x+r, y+r)], fill=col)

    return base


def img_leger_20261011():
    """Fernand Léger Constructivist style — SDK & API infrastructure theme.
    Dark charcoal background, bold mechanical cylindrical shapes with black
    outlines, flat primary-colour fills, industrial gear-like circles, and
    diagonal dynamic stripes evoking the rhythm of API call loops.
    """
    base = Image.new("RGB", (W, H), (28, 26, 30))  # near-black charcoal

    # 1. Background diagonal stripes — subtle dark-on-dark rhythm
    stripe_l = layer()
    sd = ImageDraw.Draw(stripe_l)
    stripe_col = (45, 42, 48, 60)
    for offset in range(-H, W + H, 80):
        sd.line([(offset, 0), (offset + H, H)], fill=stripe_col, width=18)
    base = comp(base, stripe_l)

    # 2. Large central cylinder (horizontal) — main "pipe" form
    cyl_l = layer()
    cd = ImageDraw.Draw(cyl_l)
    # Body — flat red rectangle
    cd.rectangle([(80, 220), (950, 390)], fill=(205, 35, 40, 245))
    cd.rectangle([(80, 220), (950, 390)], outline=(10, 10, 10, 255), width=8)
    # Left cap — dark ellipse
    cd.ellipse([(40, 200), (130, 410)], fill=(140, 25, 28, 240), outline=(10, 10, 10, 255), width=8)
    # Right cap — slightly lighter ellipse for perspective
    cd.ellipse([(900, 200), (990, 410)], fill=(180, 30, 34, 240), outline=(10, 10, 10, 255), width=8)
    # Highlight stripe along top of cylinder
    cd.rectangle([(130, 222), (900, 258)], fill=(230, 80, 70, 160))
    base = comp(base, cyl_l)

    # 3. Vertical cylinder (left) — yellow/gold
    vcyl_l = layer()
    vd = ImageDraw.Draw(vcyl_l)
    vd.rectangle([(60, 60), (210, 580)], fill=(245, 185, 20, 240))
    vd.rectangle([(60, 60), (210, 580)], outline=(10, 10, 10, 255), width=8)
    # Top cap
    vd.ellipse([(40, 40), (230, 110)], fill=(200, 150, 15, 240), outline=(10, 10, 10, 255), width=8)
    # Bottom cap
    vd.ellipse([(40, 545), (230, 600)], fill=(200, 150, 15, 200), outline=(10, 10, 10, 255), width=8)
    # Highlight stripe left side
    vd.rectangle([(62, 115), (95, 545)], fill=(255, 215, 80, 130))
    base = comp(base, vcyl_l)

    # 4. Gear-circle (upper right) — blue mechanical wheel
    gear_l = layer()
    gd = ImageDraw.Draw(gear_l)
    cx, cy, r = 980, 160, 175
    gd.ellipse([(cx-r, cy-r), (cx+r, cy+r)], fill=(30, 90, 205, 235), outline=(10, 10, 10, 255), width=10)
    # Inner ring
    gd.ellipse([(cx-r+35, cy-r+35), (cx+r-35, cy+r-35)], fill=(20, 65, 155, 255), outline=(10, 10, 10, 255), width=6)
    # Hub circle
    gd.ellipse([(cx-38, cy-38), (cx+38, cy+38)], fill=(245, 185, 20, 255), outline=(10, 10, 10, 255), width=5)
    # Gear teeth — 8 rectangles radiating outward
    for i in range(8):
        angle = math.radians(i * 45)
        tx = cx + int((r - 10) * math.cos(angle))
        ty = cy + int((r - 10) * math.sin(angle))
        gd.ellipse([(tx-16, ty-16), (tx+16, ty+16)], fill=(30, 90, 205, 220), outline=(10, 10, 10, 255), width=5)
    base = comp(base, gear_l)

    # 5. Small accent cylinder (lower right) — white/cream horizontal
    sc_l = layer()
    scd = ImageDraw.Draw(sc_l)
    scd.rectangle([(820, 460), (1180, 545)], fill=(235, 228, 200, 240))
    scd.rectangle([(820, 460), (1180, 545)], outline=(10, 10, 10, 255), width=7)
    scd.ellipse([(795, 448), (856, 557)], fill=(190, 185, 160, 240), outline=(10, 10, 10, 255), width=7)
    scd.ellipse([(1140, 448), (1200, 557)], fill=(215, 208, 180, 200), outline=(10, 10, 10, 255), width=7)
    base = comp(base, sc_l)

    # 6. Bold black outline accents — Léger's characteristic thick contours
    accent_l = layer()
    ad = ImageDraw.Draw(accent_l)
    # Horizontal divider bar
    ad.rectangle([(0, 415), (W, 432)], fill=(10, 10, 10, 220))
    # Vertical accent bar (right side of yellow cylinder)
    ad.rectangle([(205, 60), (220, 580)], fill=(10, 10, 10, 220))
    base = comp(base, accent_l)

    # 7. Small scatter — bolts/rivets: dark circles with bright centres
    rivet_l = layer()
    rd = ImageDraw.Draw(rivet_l)
    rivet_positions = [
        (130, 235), (220, 235), (350, 235), (500, 235), (650, 235), (800, 235), (900, 235),
        (130, 375), (220, 375), (350, 375), (500, 375), (650, 375), (800, 375), (900, 375),
        (900, 470), (960, 470), (1020, 470), (1080, 470), (1140, 470),
    ]
    for rx, ry in rivet_positions:
        rd.ellipse([(rx-9, ry-9), (rx+9, ry+9)], fill=(10, 10, 10, 220))
        rd.ellipse([(rx-4, ry-4), (rx+4, ry+4)], fill=(245, 240, 220, 220))
    base = comp(base, rivet_l)

    return base


def img_mondrian_20261010():
    """Piet Mondrian grid — Claude Dashboards launch theme.
    An asymmetric grid of off-white cells, yellow grid bands, and
    red/blue/yellow filled rectangles evokes a live dashboard layout:
    columns of different widths like KPI tiles, rows like data layers,
    and primary-colour fills for highlighted metrics.
    """
    base = Image.new("RGB", (W, H), (242, 238, 220))   # classic off-white
    draw = ImageDraw.Draw(base)

    YELLOW = (255, 210,   0)
    RED    = (215,  35,  35)
    BLUE   = ( 25,  75, 195)
    BLACK  = ( 15,  15,  15)

    # Asymmetric column positions — wider left columns like KPI tiles
    gx = [0, 160, 310, 520, 700, 870, 1050, W]
    # Asymmetric row positions — header row thinner, body rows varied
    gy = [0, 75, 210, 380, 495, H]

    bw = 16   # grid-line half-width

    # Yellow grid bands (horizontal + vertical)
    for x in gx[1:-1]:
        draw.rectangle([(x - bw//2, 0), (x + bw//2, H)], fill=YELLOW)
    for y in gy[1:-1]:
        draw.rectangle([(0, y - bw//2), (W, y + bw//2)], fill=YELLOW)

    # Colour fills — dashboard KPI tiles in primary colours
    # (col-index, row-index, colour) — both 0-based
    cells = [
        (0, 0, RED),
        (2, 1, BLUE),
        (4, 0, RED),
        (6, 2, BLUE),
        (1, 2, RED),
        (5, 3, BLUE),
        (3, 3, RED),
        (0, 3, YELLOW),
        (4, 2, YELLOW),
        (2, 3, BLUE),
        (6, 0, RED),
        (1, 0, BLUE),
    ]
    for ci, cj, col in cells:
        if ci + 1 < len(gx) and cj + 1 < len(gy):
            x0 = gx[ci] + bw//2 + 3
            y0 = gy[cj] + bw//2 + 3
            x1 = gx[ci+1] - bw//2 - 3
            y1 = gy[cj+1] - bw//2 - 3
            if x1 > x0 and y1 > y0:
                draw.rectangle([(x0, y0), (x1, y1)], fill=col)

    # Black intersection squares
    for x in gx[1:-1]:
        for y in gy[1:-1]:
            draw.rectangle(
                [(x - bw//2, y - bw//2), (x + bw//2, y + bw//2)],
                fill=BLACK
            )

    return base


def img_lissitzky_20261012():
    """El Lissitzky Constructivism — API credits / machine-readable capabilities theme.
    Cream bg, bold red diagonal wedge (upper-left), heavy black horizontal bar,
    stacked concentric rectangles (credit tiers), red circle focal point,
    and a fine diagonal tension grid in the upper-right quadrant."""
    base = Image.new("RGB", (W, H), (245, 242, 232))  # Lissitzky cream bg

    # 1. Bold red diagonal wedge — upper-left, signature Lissitzky form
    rl = layer()
    rd = ImageDraw.Draw(rl)
    rd.polygon([(0, 0), (480, 0), (0, 380)], fill=(210, 25, 25, 245))
    base = comp(base, rl)

    # 2. Heavy black horizontal dividing bar — the constructivist horizon
    bl = layer()
    bd = ImageDraw.Draw(bl)
    bd.rectangle([(0, 310), (W, 358)], fill=(15, 15, 15, 255))
    base = comp(base, bl)

    # 3. Bold black vertical bar — right-side anchor / the API column
    vl = layer()
    vd = ImageDraw.Draw(vl)
    vd.rectangle([(855, 0), (910, H)], fill=(15, 15, 15, 255))
    base = comp(base, vl)

    # 4. Stacked concentric outset rectangles — the credit tiers ($100/$200/$500)
    tl = layer()
    td = ImageDraw.Draw(tl)
    cx, cy = 1050, 175
    for i, alpha in enumerate([230, 180, 110]):
        pad = i * 38
        td.rectangle(
            [(cx - 100 - pad, cy - 65 - pad), (cx + 100 + pad, cy + 65 + pad)],
            outline=(210, 25, 25, alpha), width=6
        )
    # Fill innermost rectangle solid red
    td.rectangle([(cx - 100, cy - 65), (cx + 100, cy + 65)], fill=(210, 25, 25, 235))
    # White $ symbol in centre — the credit motif
    td.ellipse([(cx - 38, cy - 38), (cx + 38, cy + 38)], fill=(245, 242, 232, 255))
    base = comp(base, tl)

    # 5. Fine diagonal tension lines — upper-right zone
    ll = layer()
    ld = ImageDraw.Draw(ll)
    for i in range(8):
        x_off = i * 52
        ld.line([(620 + x_off, 0), (620 + x_off - 220, 310)], fill=(15, 15, 15, 150), width=2)
    base = comp(base, ll)

    # 6. Small black square with white inner — top-left module icon / capability node
    sl = layer()
    sd = ImageDraw.Draw(sl)
    sd.rectangle([(52, 420), (185, 553)], fill=(15, 15, 15, 255))
    sd.rectangle([(82, 450), (155, 523)], fill=(245, 242, 232, 255))
    sd.rectangle([(107, 475), (130, 498)], fill=(210, 25, 25, 255))
    base = comp(base, sl)

    # 7. Red diagonal accent stripes — lower right, constructivist energy
    al = layer()
    ad = ImageDraw.Draw(al)
    for i in range(6):
        y_off = i * 30
        ad.line([(920, 400 + y_off), (W, 475 + y_off)], fill=(210, 25, 25, 165), width=3)
    base = comp(base, al)

    return base


def img_klee_20261013():
    """Paul Klee Magic Squares — distillation defenses + IoT self-replication theme.
    Cooler teal/indigo grid cells, dark grid lines, white node circles arranged in
    a distributed-network topology; some nodes carry a red 'shield ring' (protected API
    accounts); thin horizontal lines connect shards across the grid like pipeline-
    parallelism; a cluster of smaller nodes in the lower-right represents IoT devices."""
    base = Image.new("RGB", (W, H), (14, 18, 30))

    CELL_W, CELL_H = 72, 50
    cols_n = W // CELL_W + 2
    rows_n = H // CELL_H + 2

    # Palette: deep indigo → teal → cool grey (security / hardware tones)
    deep_palette = [
        (20, 40, 110), (25, 55, 135), (15, 45, 100), (30, 60, 120),
        (18, 50, 108), (28, 48, 130), (22, 38, 115), (32, 65, 125),
    ]
    mid_palette = [
        (30, 95, 130), (40, 110, 145), (25, 90, 120), (50, 120, 140),
        (35, 100, 135), (45, 115, 125), (28, 85, 128), (55, 105, 138),
    ]
    warm_edge = [
        (60, 130, 110), (50, 140, 100), (70, 120, 115), (45, 135, 105),
        (65, 125, 118), (55, 145, 95),  (72, 115, 120), (48, 138, 108),
    ]

    draw = ImageDraw.Draw(base)
    for row in range(rows_n):
        y0 = row * CELL_H
        y_c = y0 + CELL_H // 2
        if y_c < H // 3:
            palette = deep_palette
        elif y_c < H * 2 // 3:
            palette = mid_palette
        else:
            palette = warm_edge
        for col in range(cols_n):
            x0 = col * CELL_W
            idx = (row * 5 + col * 3) % len(palette)
            base_col = palette[idx]
            r = max(0, min(255, base_col[0] + rng.randint(-10, 10)))
            g = max(0, min(255, base_col[1] + rng.randint(-10, 10)))
            b = max(0, min(255, base_col[2] + rng.randint(-10, 10)))
            draw.rectangle([(x0, y0), (x0 + CELL_W - 1, y0 + CELL_H - 1)], fill=(r, g, b))

    # Dark grid lines — Klee signature cell boundaries
    for col in range(cols_n + 1):
        draw.line([(col * CELL_W, 0), (col * CELL_W, H)], fill=(8, 10, 16), width=2)
    for row in range(rows_n + 1):
        draw.line([(0, row * CELL_H), (W, row * CELL_H)], fill=(8, 10, 16), width=2)

    # ── Main cluster nodes (large server / API nodes)
    main_nodes = [
        (2, 2), (5, 2), (9, 2), (13, 2),
        (1, 5), (4, 5), (7, 5), (11, 5), (14, 5),
        (3, 8), (6, 8), (10, 8),
        (2, 11), (8, 11), (13, 11),
    ]
    # Shield nodes — API accounts with preserved-thinking protection (red ring)
    shield_nodes = {(5, 2), (7, 5), (11, 5), (8, 11)}

    node_layer = layer()
    nd = ImageDraw.Draw(node_layer)
    for (nc, nr) in main_nodes:
        nx = nc * CELL_W
        ny = nr * CELL_H
        r_n = rng.randint(10, 15)
        nd.ellipse([(nx - r_n, ny - r_n), (nx + r_n, ny + r_n)],
                   fill=(255, 255, 255, 225), outline=(190, 190, 190, 180), width=2)
        if (nc, nr) in shield_nodes:
            # Red shield ring — "preserved thinking" protection marker
            nd.ellipse([(nx - r_n - 7, ny - r_n - 7), (nx + r_n + 7, ny + r_n + 7)],
                       fill=(0, 0, 0, 0), outline=(210, 55, 45, 210), width=3)
    base = comp(base, node_layer)

    # ── IoT device cluster — lower right, many small nodes in a tight cluster
    iot_layer = layer()
    id_ = ImageDraw.Draw(iot_layer)
    iot_positions = [
        (860 + rng.randint(-18, 18), 380 + rng.randint(-14, 14)) for _ in range(15)
    ]
    for (ix, iy) in iot_positions:
        r_i = rng.randint(5, 8)
        id_.ellipse([(ix - r_i, iy - r_i), (ix + r_i, iy + r_i)],
                    fill=(190, 220, 210, 200), outline=(100, 170, 150, 160), width=1)
    # Faint cluster boundary
    id_.ellipse([(800, 330), (1020, 460)],
                fill=(0, 0, 0, 0), outline=(80, 160, 140, 80), width=2)
    base = comp(base, iot_layer)

    # ── Pipeline-parallelism sharding lines — horizontal spans across mid section
    shard_layer = layer()
    sd = ImageDraw.Draw(shard_layer)
    node_coords = {(nc, nr): (nc * CELL_W, nr * CELL_H) for (nc, nr) in main_nodes}
    shard_connections = [
        ((2, 2), (5, 2)), ((5, 2), (9, 2)), ((9, 2), (13, 2)),
        ((1, 5), (4, 5)), ((4, 5), (7, 5)), ((7, 5), (11, 5)), ((11, 5), (14, 5)),
        ((3, 8), (6, 8)), ((6, 8), (10, 8)),
        ((2, 2), (1, 5)), ((5, 2), (4, 5)), ((9, 2), (7, 5)), ((13, 2), (11, 5)),
        ((1, 5), (3, 8)), ((4, 5), (6, 8)), ((11, 5), (10, 8)),
        ((3, 8), (2, 11)), ((6, 8), (8, 11)), ((10, 8), (13, 11)),
    ]
    for (a, b) in shard_connections:
        if a in node_coords and b in node_coords:
            sd.line([node_coords[a], node_coords[b]], fill=(160, 200, 220, 60), width=1)
    # IoT cluster connection lines — thin dimmer links to a mid node
    anchor = node_coords.get((8, 11), (8 * CELL_W, 11 * CELL_H))
    for (ix, iy) in iot_positions[:8]:
        sd.line([anchor, (ix, iy)], fill=(100, 170, 150, 40), width=1)
    base = comp(base, shard_layer)

    return base


def img_kandinsky_20261014():
    """Wassily Kandinsky style — Anthropic IPO Investor Day, open-source risk debate,
    dynamic workflows theme. Prussian-blue bg, diagonal grid scaffolding, large
    concentric amber rings (IPO revenue milestone), bold red chevron (open-source
    risk warning), horizontal phase bars (dynamic workflow stages), fan of small
    blue sub-agent circles, and arc connectors linking all forms.
    """
    base = Image.new("RGB", (W, H), (18, 34, 72))  # prussian-blue bg

    # 1. Faint diagonal grid — Kandinsky compositional scaffolding
    draw = ImageDraw.Draw(base)
    grid_col = (35, 58, 115)
    step = 62
    for i in range(-H, W + H, step):
        draw.line([(i, 0), (i + H, H)], fill=grid_col, width=1)
        draw.line([(i + H, 0), (i, H)], fill=grid_col, width=1)

    # 2. Large concentric amber rings (centre) — IPO revenue growth / milestone
    rl = layer()
    rd = ImageDraw.Draw(rl)
    cx, cy = 500, 295
    ring_data = [
        (220, 22), (195, 40), (170, 65), (148, 95),
        (124, 130), (98, 165), (72, 200), (46, 230), (22, 250),
    ]
    amber_pairs = [
        (255, 195, 20), (255, 215, 45), (255, 185, 10), (255, 225, 55),
        (255, 200, 30), (255, 210, 40), (255, 190, 15), (255, 220, 50), (255, 230, 70),
    ]
    for (r, a), col in zip(ring_data, amber_pairs):
        rd.ellipse([(cx - r, cy - r), (cx + r, cy + r)], fill=col + (a,))
    # Hollow prussian core — the "unknown" ahead of the listing
    rd.ellipse([(cx - 16, cy - 16), (cx + 16, cy + 16)], fill=(18, 34, 72, 255))
    rd.ellipse([(cx - 8, cy - 8), (cx + 8, cy + 8)], fill=(255, 230, 80, 240))
    base = comp(base, rl)

    # 3. Bold red chevron (upper-left) — open-source risk warning
    cl = layer()
    cd = ImageDraw.Draw(cl)
    # Two overlapping right-pointing chevrons — "danger ahead" motif
    chevron1 = [(80, 120), (230, 220), (80, 320), (115, 320), (265, 220), (115, 120)]
    chevron2 = [(145, 140), (295, 220), (145, 300), (178, 300), (328, 220), (178, 140)]
    cd.polygon(chevron1, fill=(215, 35, 35, 210))
    cd.polygon(chevron2, fill=(235, 65, 50, 165))
    base = comp(base, cl)

    # 4. Horizontal phase bars (right) — dynamic workflow stages / phases
    bl = layer()
    bd = ImageDraw.Draw(bl)
    phase_cols = [
        (40, 110, 220, 200),   # phase 1 — deep blue
        (60, 155, 240, 185),   # phase 2 — lighter blue
        (80, 195, 255, 165),   # phase 3 — cyan-blue
        (255, 210, 30, 150),   # phase 4 — gold (results merge)
    ]
    bar_y = 130
    bar_heights = [52, 52, 52, 52]
    for i, (col, bh) in enumerate(zip(phase_cols, bar_heights)):
        y0 = bar_y + i * 68
        w_frac = rng.uniform(0.52, 0.88)
        bar_w = int(290 * w_frac)
        bd.rectangle([(820, y0), (820 + bar_w, y0 + bh)], fill=col)
        # Phase label tick
        bd.rectangle([(812, y0 + 20), (820, y0 + 32)], fill=(255, 255, 255, 140))
    # Outer border for the phase block
    bd.rectangle([(818, 128), (1120, 414)], fill=(0, 0, 0, 0),
                 outline=(80, 140, 220, 90), width=2)
    base = comp(base, bl)

    # 5. Fan of small blue sub-agent circles (lower-centre) — dynamic sub-agent spawning
    fl = layer()
    fd = ImageDraw.Draw(fl)
    fan_cx, fan_cy = 500, 540
    fan_r_base = 110
    n_agents = 9
    for i in range(n_agents):
        angle = math.pi * (0.15 + 0.7 * i / (n_agents - 1))
        ax = int(fan_cx + fan_r_base * math.cos(angle))
        ay = int(fan_cy - fan_r_base * math.sin(angle))
        r_a = rng.randint(9, 15)
        fd.ellipse([(ax - r_a, ay - r_a), (ax + r_a, ay + r_a)],
                   fill=(80, 175, 255, 210), outline=(150, 210, 255, 160), width=2)
        # Connector from fan centre to each circle
        fd.line([(fan_cx, fan_cy), (ax, ay)], fill=(80, 160, 240, 70), width=1)
    # Hub circle
    fd.ellipse([(fan_cx - 12, fan_cy - 12), (fan_cx + 12, fan_cy + 12)],
               fill=(255, 255, 255, 230))
    base = comp(base, fl)

    # 6. Arc connectors — Kandinsky linking vocabulary
    al = layer()
    ad = ImageDraw.Draw(al)
    # Amber ring → chevron
    for off in [-2, 0, 2]:
        ad.line([(cx - 195 + off, cy - 30), (255, 200 + off)],
                fill=(255, 210, 35, 130), width=2)
    # Amber ring → phase bars
    for off in [-2, 0, 2]:
        ad.line([(cx + 190, cy - 20 + off), (820, 215 + off)],
                fill=(80, 150, 240, 115), width=2)
    # Sweep arc: chevron base to fan hub
    ad.arc([(120, 300), (540, 590)], start=195, end=315,
           fill=(215, 35, 35, 60), width=3)
    # White arc: upper tying ring to phase top
    ad.arc([(340, 60), (880, 310)], start=330, end=30,
           fill=(255, 255, 255, 55), width=2)
    base = comp(base, al)

    # 7. Small Kandinsky accent vocabulary
    acc = layer()
    acd = ImageDraw.Draw(acc)
    # Teal ring — upper-right corner
    acd.ellipse([(990, 38), (1110, 158)], fill=(10, 10, 40, 245))
    acd.ellipse([(1008, 56), (1092, 140)], fill=(30, 185, 175, 185))
    acd.ellipse([(1028, 76), (1072, 120)], fill=(10, 10, 40, 255))
    # Coral diagonal bar — lower-left
    acd.rectangle([(42, 430), (195, 460)], fill=(232, 115, 74, 210))
    # Yellow concentric ring — upper-left corner
    acd.ellipse([(28, 28), (118, 118)], fill=(255, 220, 0, 200))
    acd.ellipse([(48, 48), (98, 98)], fill=(18, 34, 72, 255))
    acd.ellipse([(60, 60), (86, 86)], fill=(255, 205, 20, 210))
    # White accent bar — right edge, horizontal
    acd.rectangle([(1120, 310), (1185, 322)], fill=(255, 255, 255, 140))
    base = comp(base, acc)

    return base


def img_delaunay_20261015():
    """Robert Delaunay Orphism style — Singapore office, global expansion, election safeguards,
    Scion VCS theme. Dark bg, three large overlapping spectral-ring disc stacks with full
    rainbow arcs, smaller accent discs, and thin arc connectors evoking global signal reach.
    """
    base = Image.new("RGB", (W, H), (10, 12, 28))  # deep near-black bg

    # 1. Three large spectral disc stacks — overlapping translucent Delaunay rings
    #    Disc A: left-centre (Singapore / APAC node)
    #    Disc B: right-centre (US midterms / voter data node)
    #    Disc C: upper-centre (Scion / engineering node)
    disc_defs = [
        # (cx, cy, max_r, hue_start_deg)
        (310,  360, 255, 0),     # A — warm spectrum (red → yellow)
        (880,  340, 235, 120),   # B — cool spectrum (green → blue)
        (600,  155, 200, 240),   # C — violet-to-orange arc
    ]
    for cx, cy, max_r, h0 in disc_defs:
        dl = layer()
        dd = ImageDraw.Draw(dl)
        n_rings = 10
        for i in range(n_rings, 0, -1):
            r = int(max_r * i / n_rings)
            # Rotate hue through spectrum
            hue = (h0 + (n_rings - i) * 32) % 360
            # Convert HSV → RGB (S=0.85, V=0.9)
            h_i = hue / 60.0
            f = h_i - int(h_i)
            v, s = 230, 0.85
            p = int(v * (1 - s))
            q = int(v * (1 - s * f))
            t = int(v * (1 - s * (1 - f)))
            hi = int(h_i) % 6
            rgb_map = [(v, t, p), (q, v, p), (p, v, t), (p, q, v), (t, p, v), (v, p, q)]
            r_, g_, b_ = rgb_map[hi]
            alpha = 55 + int(35 * (1 - i / n_rings))   # inner rings slightly more opaque
            dd.ellipse([(cx - r, cy - r), (cx + r, cy + r)], fill=(r_, g_, b_, alpha))
        base = comp(base, dl)

    # 2. White node circles at disc centres — Delaunay's luminous focal points
    nl = layer()
    nd = ImageDraw.Draw(nl)
    for cx, cy, _, _ in disc_defs:
        nd.ellipse([(cx - 18, cy - 18), (cx + 18, cy + 18)], fill=(255, 255, 255, 220))
        nd.ellipse([(cx - 8,  cy - 8),  (cx + 8,  cy + 8)],  fill=(10, 12, 28, 255))
    base = comp(base, nl)

    # 3. Arc connectors — great-circle arcs linking the three disc nodes (global connectivity)
    acl = layer()
    acd = ImageDraw.Draw(acl)
    # A → B (APAC → US): long sweeping arc below centre
    acd.arc([(240, 290), (950, 560)], start=180, end=355, fill=(255, 230, 180, 80), width=3)
    # A → C (APAC → engineering): short arc upper-left
    acd.arc([( 80,  60), (660, 400)], start=310, end=  5, fill=(180, 220, 255, 70), width=2)
    # B → C (US → engineering): short arc upper-right
    acd.arc([(480,  20), (980, 400)], start=158, end=248, fill=(200, 255, 200, 65), width=2)
    base = comp(base, acl)

    # 4. Smaller accent discs — secondary Delaunay satellite rings scattered across canvas
    sal = layer()
    sad = ImageDraw.Draw(sal)
    accents = [
        (110,  95, 72, 60),    # top-left — small cool disc
        (1090, 115, 80, 300),  # top-right — violet disc
        (170,  540, 60, 40),   # bottom-left — warm disc
        (1050, 490, 68, 180),  # bottom-right — teal disc
        (620,  490, 50, 90),   # bottom-centre — yellow-green disc
    ]
    for ax, ay, ar, ah in accents:
        for i in range(5, 0, -1):
            r = int(ar * i / 5)
            hue = (ah + i * 28) % 360
            h_i = hue / 60.0
            f = h_i - int(h_i)
            v, s = 210, 0.80
            p = int(v * (1 - s));  q = int(v * (1 - s * f));  t = int(v * (1 - s * (1 - f)))
            hi = int(h_i) % 6
            rgb_map = [(v, t, p), (q, v, p), (p, v, t), (p, q, v), (t, p, v), (v, p, q)]
            r_, g_, b_ = rgb_map[hi]
            sad.ellipse([(ax - r, ay - r), (ax + r, ay + r)], fill=(r_, g_, b_, 60))
    base = comp(base, sal)

    # 5. Fine radial lines from each main disc centre — Delaunay light-ray scatter
    rll = layer()
    rld = ImageDraw.Draw(rll)
    for cx, cy, max_r, _ in disc_defs:
        for angle_deg in range(0, 360, 15):
            angle = math.radians(angle_deg)
            x2 = cx + int(max_r * 1.2 * math.cos(angle))
            y2 = cy + int(max_r * 1.2 * math.sin(angle))
            rld.line([(cx, cy), (x2, y2)], fill=(255, 255, 255, 18), width=1)
    base = comp(base, rll)

    return base


def img_franzmarc_20261016():
    """Franz Marc jewel tones — independent AI safety evaluators, oversight, accountability."""
    base = Image.new("RGB", (W, H), (14, 28, 68))  # deep cobalt background

    # 1. Large emerald shield body — independent oversight / safe harbour
    shield_l = layer(); sd = ImageDraw.Draw(shield_l)
    sd.polygon([(180, 55), (510, 55), (610, 175), (345, 525), (80, 175)],
               fill=(18, 120, 80, 210))
    sd.polygon([(220, 90), (470, 90), (555, 185), (345, 475), (140, 185)],
               fill=(28, 158, 102, 155))
    base = comp(base, shield_l)

    # 2. Gold radiant rays — transparency emanating outward
    ray_l = layer(); rd = ImageDraw.Draw(ray_l)
    cx, cy = 345, 290
    for i in range(14):
        angle = math.radians(i * (360 / 14))
        x2 = cx + int(440 * math.cos(angle))
        y2 = cy + int(440 * math.sin(angle))
        rd.line([(cx, cy), (x2, y2)], fill=(238, 192, 38, 55), width=2)
    base = comp(base, ray_l)

    # 3. Three-tier evaluation nodes (cobalt/rust/amber) + connecting lines
    net_l = layer(); nd = ImageDraw.Draw(net_l)
    tier_data = [
        (780, 115, (38, 80, 222, 235)),
        (970, 290, (185, 58, 28, 220)),
        (780, 455, (32, 148, 92, 220)),
        (590, 290, (205, 172, 28, 220)),
    ]
    # Connect tiers first (draw below nodes)
    for i in range(len(tier_data)):
        ax, ay, _ = tier_data[i]
        bx, by, _ = tier_data[(i + 1) % len(tier_data)]
        nd.line([(ax, ay), (bx, by)], fill=(180, 205, 255, 95), width=3)
    # Cross-connections
    nd.line([(780, 115), (780, 455)], fill=(180, 205, 255, 60), width=2)
    nd.line([(970, 290), (590, 290)], fill=(180, 205, 255, 60), width=2)
    for tx, ty, (tr, tg, tb, ta) in tier_data:
        nd.ellipse([(tx - 42, ty - 42), (tx + 42, ty + 42)], fill=(tr, tg, tb, ta))
        nd.ellipse([(tx - 22, ty - 22), (tx + 22, ty + 22)], fill=(255, 255, 255, 80))
    base = comp(base, net_l)

    # 4. Stylised Franz Marc deer — cobalt + violet, bottom-left
    deer_l = layer(); dd = ImageDraw.Draw(deer_l)
    dd.ellipse([(40, 375), (310, 560)], fill=(110, 42, 158, 195))   # body
    dd.ellipse([(258, 310), (360, 412)], fill=(140, 55, 185, 205))   # head
    dd.arc([(270, 225), (348, 320)], start=195, end=355, fill=(195, 75, 225, 185), width=5)  # antler L
    dd.arc([(305, 205), (390, 305)], start=180, end=340, fill=(195, 75, 225, 140), width=3)  # antler R
    dd.line([(310, 412), (285, 555)], fill=(125, 50, 168, 160), width=6)   # front leg
    dd.line([(258, 430), (235, 558)], fill=(125, 50, 168, 140), width=5)   # rear leg
    base = comp(base, deer_l)

    # 5. Jewel-dot scatter — evaluation data points
    dots_l = layer(); dotd = ImageDraw.Draw(dots_l)
    dot_cols = [(255, 200, 60), (60, 205, 185), (220, 80, 120), (100, 180, 255), (235, 145, 30)]
    for _ in range(65):
        dx = rng.randint(0, W)
        dy = rng.randint(0, H)
        dr = rng.randint(2, 7)
        dc = dot_cols[rng.randint(0, len(dot_cols) - 1)]
        dotd.ellipse([(dx - dr, dy - dr), (dx + dr, dy + dr)], fill=(*dc, 145))
    base = comp(base, dots_l)

    return base


def img_franzmarc_20261028():
    """Franz Marc jewel tones — drug lab, molecular biology, life-sciences research theme."""
    base = Image.new("RGB", (W, H), (8, 22, 55))  # deep cobalt night bg

    # 1. Large emerald cell body — primary biological form
    cell_l = layer(); cd = ImageDraw.Draw(cell_l)
    cd.ellipse([(60, 80), (560, 540)], fill=(14, 105, 68, 200))
    cd.ellipse([(120, 150), (490, 470)], fill=(22, 148, 95, 140))
    base = comp(base, cell_l)

    # 2. Nucleus — warm amber/gold centre glow
    nuc_l = layer(); nd = ImageDraw.Draw(nuc_l)
    nd.ellipse([(230, 220), (410, 390)], fill=(200, 158, 28, 230))
    nd.ellipse([(268, 258), (372, 352)], fill=(240, 200, 60, 180))
    nd.ellipse([(298, 288), (342, 332)], fill=(255, 230, 100, 140))
    base = comp(base, nuc_l)

    # 3. Gold radiant filaments — molecular pathways emanating from nucleus
    fil_l = layer(); fd = ImageDraw.Draw(fil_l)
    cx, cy = 320, 305
    for i in range(18):
        angle = math.radians(i * (360 / 18) + 5)
        r_inner = 80
        r_outer = rng.randint(160, 310)
        x1 = cx + int(r_inner * math.cos(angle))
        y1 = cy + int(r_inner * math.sin(angle))
        x2 = cx + int(r_outer * math.cos(angle))
        y2 = cy + int(r_outer * math.sin(angle))
        fd.line([(x1, y1), (x2, y2)], fill=(230, 185, 40, 80), width=2)
    base = comp(base, fil_l)

    # 4. Franz Marc stylised animal — cobalt horse form, right side
    horse_l = layer(); hd = ImageDraw.Draw(horse_l)
    hd.ellipse([(720, 140), (1120, 430)], fill=(38, 68, 195, 210))   # body
    hd.ellipse([(1050, 80), (1170, 195)], fill=(55, 92, 230, 215))    # head
    hd.arc([(1055, 20), (1165, 110)], start=200, end=355, fill=(120, 145, 255, 180), width=6)  # neck arc
    hd.line([(785, 430), (760, 570)], fill=(45, 75, 210, 175), width=9)   # front leg
    hd.line([(870, 435), (850, 570)], fill=(45, 75, 210, 155), width=8)   # mid leg
    hd.line([(1000, 430), (990, 568)], fill=(45, 75, 210, 145), width=8)  # rear leg
    hd.line([(1075, 420), (1078, 562)], fill=(45, 75, 210, 135), width=7) # tail leg
    base = comp(base, horse_l)

    # 5. Antibody Y-shapes — scattered small molecular icons
    ab_l = layer(); abd = ImageDraw.Draw(ab_l)
    ab_positions = [(620, 95), (670, 490), (590, 290), (1130, 310), (700, 380), (640, 190)]
    for (ax, ay) in ab_positions:
        # Y-shape: vertical stem + two diagonal arms
        abd.line([(ax, ay + 22), (ax, ay + 55)], fill=(60, 215, 175, 195), width=4)
        abd.line([(ax, ay + 22), (ax - 20, ay)], fill=(60, 215, 175, 185), width=3)
        abd.line([(ax, ay + 22), (ax + 20, ay)], fill=(60, 215, 175, 185), width=3)
        abd.ellipse([(ax - 6, ay + 48), (ax + 6, ay + 60)], fill=(100, 240, 200, 180))
    base = comp(base, ab_l)

    # 6. Jewel scatter — data points / assay results
    dots_l = layer(); dotd = ImageDraw.Draw(dots_l)
    dot_cols = [(255, 200, 60), (60, 215, 175), (220, 80, 160), (140, 195, 255), (235, 145, 30)]
    for _ in range(75):
        dx = rng.randint(0, W)
        dy = rng.randint(0, H)
        dr = rng.randint(2, 6)
        dc = dot_cols[rng.randint(0, len(dot_cols) - 1)]
        dotd.ellipse([(dx - dr, dy - dr), (dx + dr, dy + dr)], fill=(*dc, 130))
    base = comp(base, dots_l)

    return base


def img_rothko_20261017():
    """Mark Rothko colour field — AI expectations gap, two-population divergence theme.
    Two luminous bands (electric indigo above, warm ochre below) separated by a razor-white seam
    representing the chasm between insider AI forecasts and public expectations."""
    base = Image.new("RGB", (W, H), (10, 8, 18))  # near-black void bg

    def soft_band(img, y0, y1, colour, feather=78):
        """Rothko soft-edged luminous colour band."""
        bl = layer()
        bd = ImageDraw.Draw(bl)
        r, g, b = colour
        bd.rectangle([(44, y0 + feather), (W - 44, y1 - feather)], fill=(r, g, b, 218))
        for i in range(feather):
            alpha = int(195 * (i / feather))
            bd.rectangle([(44 + i, y0 + i), (W - 44 - i, y0 + i + 1)], fill=(r, g, b, alpha))
        for i in range(feather):
            alpha = int(195 * ((feather - i) / feather))
            bd.rectangle([(44 + i, y1 - i - 1), (W - 44 - i, y1 - i)], fill=(r, g, b, alpha))
        return comp(img, bl)

    # Top band — deep electric indigo-blue: Anthropic insiders' sky-high expectations
    base = soft_band(base, 10, 248, (32, 28, 148), feather=72)

    # Inner luminous core of top band — the confidence glow
    tg = layer(); tgd = ImageDraw.Draw(tg)
    for i in range(52):
        alpha = int(68 * (1 - i / 52))
        tgd.rectangle([(130 + i, 58 + i), (W - 130 - i, 168 - i)], fill=(80, 100, 255, alpha))
    base = comp(base, tg)

    # Thin luminous seam — the gap itself, gleaming white between the worlds
    sl = layer(); sld = ImageDraw.Draw(sl)
    seam_y = 255
    for i in range(28):
        alpha = int(165 * (1 - abs(i - 14) / 14))
        sld.rectangle([(0, seam_y - 14 + i), (W, seam_y - 13 + i)], fill=(240, 238, 255, alpha))
    base = comp(base, sl)

    # Bottom band — warm amber-ochre: grounded public expectations
    base = soft_band(base, 248, 490, (168, 110, 18), feather=76)

    # Inner luminous core of bottom band — the warmth of the median
    bg = layer(); bgd = ImageDraw.Draw(bg)
    for i in range(48):
        alpha = int(62 * (1 - i / 48))
        bgd.rectangle([(110 + i, 298 + i), (W - 110 - i, 432 - i)], fill=(230, 165, 45, alpha))
    base = comp(base, bg)

    # Narrow deep earth accent at bottom — anchoring the ground reality
    base = soft_band(base, 472, 618, (72, 38, 10), feather=58)

    # Fine noise — Rothko canvas grain
    nl = layer(); nld = ImageDraw.Draw(nl)
    for _ in range(2400):
        x = rng.randint(0, W - 1)
        y = rng.randint(0, H - 1)
        alpha = rng.randint(3, 16)
        nld.point([(x, y)], fill=(200, 200, 200, alpha))
    base = comp(base, nl)

    return base


def img_calder_20261018():
    """Alexander Calder mobile — financial balance theme — Q3 revenue milestone vs IPO valuation debate.
    A weighted balance-beam mobile: bull and bear sides tipped by flat primary shapes,
    with a dominant red disc (profit milestone) and blue oval (growth) above the fulcrum."""
    base = Image.new("RGB", (W, H), (248, 246, 242))  # warm off-white Calder canvas

    # 1. Canvas texture — subtle diagonal grain
    grain_l = layer(); grd = ImageDraw.Draw(grain_l)
    for i in range(0, W + H, 80):
        grd.line([(i, 0), (0, i)], fill=(175, 165, 150, 14), width=1)
        grd.line([(W - i, H), (W, H - i)], fill=(175, 165, 150, 9), width=1)
    base = comp(base, grain_l)

    # 2. Balance-beam mobile armature — fulcrum at top-centre
    arm_l = layer(); ad = ImageDraw.Draw(arm_l)
    # Top suspension wire
    ad.line([(W // 2, 18), (W // 2, 110)], fill=(18, 18, 18, 245), width=5)
    # Main horizontal balance beam (slightly off-centre — bull side heavier)
    ad.line([(88, 118), (1108, 110)], fill=(18, 18, 18, 245), width=8)
    # Left arm drops (bear side — lighter, higher)
    ad.line([(88, 118), (88, 250)], fill=(18, 18, 18, 225), width=4)
    ad.line([(32, 250), (260, 250)], fill=(18, 18, 18, 215), width=4)
    ad.line([(32, 250), (32, 420)], fill=(18, 18, 18, 195), width=3)
    ad.line([(260, 250), (260, 390)], fill=(18, 18, 18, 195), width=3)
    # Right arm drops (bull side — heavier, lower)
    ad.line([(1108, 110), (1108, 270)], fill=(18, 18, 18, 225), width=4)
    ad.line([(860, 270), (1160, 275)], fill=(18, 18, 18, 215), width=4)
    ad.line([(860, 270), (860, 455)], fill=(18, 18, 18, 195), width=3)
    ad.line([(1160, 275), (1160, 420)], fill=(18, 18, 18, 195), width=3)
    # Central drop — IPO valuation centre bar
    ad.line([(590, 110), (590, 295)], fill=(18, 18, 18, 220), width=5)
    ad.line([(390, 295), (790, 295)], fill=(18, 18, 18, 210), width=5)
    ad.line([(390, 295), (390, 490)], fill=(18, 18, 18, 185), width=3)
    ad.line([(790, 295), (790, 470)], fill=(18, 18, 18, 185), width=3)
    base = comp(base, arm_l)

    # 3. Primary flat shapes — each represents a financial theme
    shape_defs = [
        # Big red disc — Q3 adjusted profit milestone (dominant, top left of beam)
        ("ellipse", [(300, 12), (900, 230)], (210, 32, 38, 252), (18, 18, 18, 255), 6),
        # Blue oval — 85% gross margin / revenue growth (right top)
        ("ellipse", [(860, 22), (1160, 198)], (24, 78, 200, 242), (18, 18, 18, 255), 5),
        # Yellow disc — $110B annualised run rate (centre-left mid)
        ("ellipse", [(310, 268), (590, 490)], (235, 192, 8, 238), (18, 18, 18, 255), 4),
        # Red oval — bull valuation ($2T+) right mid
        ("ellipse", [(720, 258), (980, 455)], (210, 32, 38, 225), (18, 18, 18, 255), 4),
        # Small blue — bear case ($1.5T) far-left upper
        ("ellipse", [(-20, 165), (190, 330)], (24, 78, 200, 210), (18, 18, 18, 255), 3),
        # Small yellow — bear-side lower arm
        ("ellipse", [(-20, 340), (120, 470)], (235, 192, 8, 205), (18, 18, 18, 255), 3),
        # Small red — left arm lower
        ("ellipse", [(175, 305), (340, 450)], (210, 32, 38, 200), (18, 18, 18, 255), 3),
        # Small yellow — far-right upper node
        ("ellipse", [(1060, 138), (1200, 320)], (235, 192, 8, 205), (18, 18, 18, 255), 3),
        # Small blue — far-right lower node
        ("ellipse", [(980, 330), (1195, 490)], (24, 78, 200, 205), (18, 18, 18, 255), 3),
        # Large yellow — inference cost coverage / cash-flow positive (centre bottom)
        ("ellipse", [(370, 400), (640, 608)], (235, 192, 8, 232), (18, 18, 18, 255), 4),
        # Red disc — Claude Code / developer growth (right bottom)
        ("ellipse", [(668, 388), (896, 580)], (210, 32, 38, 215), (18, 18, 18, 255), 3),
    ]
    for kind, bbox, fill, outline, lw in shape_defs:
        x0, y0 = max(0, bbox[0][0]), max(0, bbox[0][1])
        x1, y1 = min(W, bbox[1][0]), min(H, bbox[1][1])
        if x1 <= x0 or y1 <= y0:
            continue
        sl = layer(); sd = ImageDraw.Draw(sl)
        sd.ellipse([(x0, y0), (x1, y1)], fill=fill, outline=outline, width=lw)
        base = comp(base, sl)

    # 4. Black pivot dots at armature junctions
    dots_l = layer(); dd = ImageDraw.Draw(dots_l)
    pivots = [
        (W // 2, 18), (W // 2, 110),
        (88, 118), (1108, 110), (590, 110),
        (32, 250), (260, 250), (88, 250),
        (860, 270), (1160, 275), (1108, 270),
        (390, 295), (790, 295), (590, 295),
        (390, 490), (790, 470), (32, 420), (260, 390),
        (1160, 420), (860, 455),
    ]
    for px, py in pivots:
        if 0 <= px <= W and 0 <= py <= H:
            r = 9
            dd.ellipse([(px - r, py - r), (px + r, py + r)], fill=(18, 18, 18, 255))
    base = comp(base, dots_l)

    return base


def img_moholy_20261019():
    """László Moholy-Nagy Bauhaus style — public benefit fund, shared equity, social transparency theme.
    Warm off-white ground, four large overlapping semi-transparent primary-colour circles (shareholders,
    public, workers, mission), horizontal structural bands representing governance tiers, Bauhaus scaffold
    lines, concentric ring nodes for stakeholder intersections, and a fine grid for systematic rigour.
    """
    base = Image.new("RGB", (W, H), (246, 244, 238))  # warm near-white Bauhaus ground

    # 1. Four large overlapping translucent circles — shareholders, public, workers, mission
    circles_l = layer()
    cd = ImageDraw.Draw(circles_l)
    circles = [
        ((-80, -100,  460,  470), (18,  90, 190, 62)),   # deep-blue  — shareholder sphere
        ((300,  20,   880,  560), (18, 155,  80, 56)),   # teal-green — public benefit sphere
        ((580, -60,  1240,  480), (195, 50,  30, 52)),   # deep-red   — worker impact sphere
        ((140, 260,   720,  670), (170, 55, 195, 48)),   # violet     — mission sphere
    ]
    for bbox, fill in circles:
        cd.ellipse(bbox, fill=fill)
    base = comp(base, circles_l)

    # 2. Horizontal governance bands — public benefit fund tiers
    bands_l = layer()
    bnd = ImageDraw.Draw(bands_l)
    bands = [
        ((0, 148, W, 182), (18,  90, 190, 42)),   # blue   — 5% initial commitment
        ((0, 256, W, 290), (18, 155,  80, 38)),   # teal   — escalation clause layer
        ((0, 368, W, 396), (195, 50,  30, 36)),   # red    — labour market fund
        ((0, 474, W, 502), (170, 55, 195, 36)),   # violet — no-lobbying constraint
    ]
    for bbox, fill in bands:
        bnd.rectangle(bbox, fill=fill)
    base = comp(base, bands_l)

    # 3. Thin black Bauhaus scaffold lines
    lines_l = layer()
    ld = ImageDraw.Draw(lines_l)
    structural = [
        ((0, 315), (W, 315)),       # primary horizontal axis
        ((600, 0), (600, H)),       # primary vertical axis
        ((0, 0),   (600, 315)),     # top-left diagonal
        ((600, 315),(W, H)),        # bottom-right diagonal
        ((600, 0), (W, 315)),       # top-right diagonal
        ((0, 315), (600, H)),       # bottom-left diagonal
    ]
    for p1, p2 in structural:
        ld.line([p1, p2], fill=(18, 18, 18, 160), width=2)
    base = comp(base, lines_l)

    # 4. Concentric ring nodes — stakeholder intersection points
    rings_l = layer()
    rd = ImageDraw.Draw(rings_l)
    nodes = [
        (160, 140, 78, (18,  90, 190)),   # blue  — initial 5% stake node
        (600, 315, 96, (18, 155,  80)),   # teal  — central public good node
        (970, 170, 62, (195, 50,  30)),   # red   — worker distribution node
        (380, 505, 52, (170, 55, 195)),   # violet— mission governance node
        (850, 490, 44, (18,  90, 190)),   # blue  — escalation trigger node
    ]
    for (cx, cy, r, col) in nodes:
        for ring_r, alpha in [(r, 200), (int(r * 0.67), 158), (int(r * 0.34), 122)]:
            rd.ellipse(
                [(cx - ring_r, cy - ring_r), (cx + ring_r, cy + ring_r)],
                outline=(col[0], col[1], col[2], alpha), width=4
            )
        rp = 8
        rd.ellipse([(cx - rp, cy - rp), (cx + rp, cy + rp)],
                   fill=(col[0], col[1], col[2], 232))
    base = comp(base, rings_l)

    # 5. Fine Bauhaus grid — systematic governance / equity accounting rigour
    grid_l = layer()
    gd = ImageDraw.Draw(grid_l)
    for x in range(0, W + 1, 120):
        gd.line([(x, 0), (x, H)], fill=(18, 18, 18, 13), width=1)
    for y in range(0, H + 1, 90):
        gd.line([(0, y), (W, y)], fill=(18, 18, 18, 13), width=1)
    base = comp(base, grid_l)

    # 6. Small rectangular equity-packet scatter along governance bands
    packets_l = layer()
    pkd = ImageDraw.Draw(packets_l)
    packet_palette = [
        (18,  90, 190, 150),
        (18, 155,  80, 145),
        (195, 50,  30, 142),
        (170, 55, 195, 138),
    ]
    packet_ys = [165, 273, 382, 488]
    for py in packet_ys:
        for _ in range(14):
            px = rng.randint(20, W - 20)
            pw = rng.randint(8, 24)
            ph = rng.randint(5, 14)
            col = packet_palette[rng.randint(0, 3)]
            pkd.rectangle([(px, py - ph // 2), (px + pw, py + ph // 2)], fill=col)
    base = comp(base, packets_l)

    return base


def img_balla_20261020():
    """Giacomo Balla Futurism — usage policy & speed theme.
    Near-black bg, spectral wedge planes radiating from the upper-LEFT vanishing
    point (contrast with Oct 8 entry's upper-right VP), three bold horizontal
    'policy boundary' bars dividing the canvas into rule strata, sweeping motion
    arcs emanating from the VP, and a velocity-dot scatter that thins from the
    source toward the lower-right edge.
    """
    base = Image.new("RGB", (W, H), (6, 4, 22))  # very deep violet-black ground

    vp = (80, 55)  # vanishing point: upper-left corner

    plane_tips = [
        (W + 60,  -40),
        (W + 60,  160),
        (W + 60,  340),
        (W + 60,  520),
        (W - 80,  H + 40),
        (600,     H + 40),
        (340,     H + 40),
        (100,     H + 40),
        (W - 200, -40),
    ]
    plane_colours = [
        (240,  30,  60, 155),   # crimson
        (235, 110,   0, 148),   # amber
        (210, 220,   0, 142),   # chartreuse
        (  0, 205,  80, 150),   # emerald
        (  0, 150, 240, 148),   # cobalt
        (140,   0, 245, 140),   # violet
        (235,  50, 170, 138),   # magenta
        (245, 200,   0, 132),   # gold
        (  0, 230, 215, 128),   # teal
    ]
    for i, (tx, ty) in enumerate(plane_tips):
        col = plane_colours[i % len(plane_colours)]
        spread = 28 + i * 12
        dx = tx - vp[0]
        dy = ty - vp[1]
        length = math.hypot(dx, dy) or 1
        perp_x = -dy / length * spread
        perp_y =  dx / length * spread
        poly = [
            vp,
            (tx + perp_x, ty + perp_y),
            (tx - perp_x, ty - perp_y),
        ]
        pl = layer()
        pd = ImageDraw.Draw(pl)
        pd.polygon(poly, fill=col)
        base = comp(base, pl)

    # 2. Sweeping motion arcs from the VP
    ml = layer()
    md = ImageDraw.Draw(ml)
    for i in range(18):
        r = 140 + i * 60
        bbox = [(vp[0] - r, vp[1] - r), (vp[0] + r, vp[1] + r)]
        alpha = max(10, 50 - i * 2)
        md.arc(bbox, start=340, end=145,
               fill=(255, 255, 255, alpha), width=2)
    base = comp(base, ml)

    # 3. Three bold horizontal "policy boundary" bars
    bl = layer()
    bd = ImageDraw.Draw(bl)
    bar_specs = [
        (195, 204, (240,  30,  60, 110), 18),   # deceptive campaigns — crimson
        (310, 319, (  0, 150, 240,  92), 13),   # elections reframe   — cobalt
        (420, 428, (210, 220,   0,  82),  9),   # weapons / hardware  — chartreuse
    ]
    for y0, y1, col, _ in bar_specs:
        bd.rectangle([(vp[0] + 30, y0), (W, y1)], fill=col)
    base = comp(base, bl)

    # 4. Velocity-dot scatter — dense near VP (upper-left), sparse toward lower-right
    dl = layer()
    dd = ImageDraw.Draw(dl)
    for _ in range(360):
        x = int(rng.triangular(0, W, 120))
        y = int(rng.triangular(0, H, 80))
        r = rng.randint(1, 4)
        alpha = rng.randint(50, 185)
        hue_choice = rng.choice(plane_colours)
        dd.ellipse([(x - r, y - r), (x + r, y + r)],
                   fill=(hue_choice[0], hue_choice[1], hue_choice[2], alpha))
    base = comp(base, dl)

    return base


def img_lissitzky_20261021():
    """El Lissitzky Constructivism — S-1 IPO filing, financial disclosure theme.
    Cream bg, bold red diagonal wedge from upper-left (the announcement),
    heavy black horizontal rule dividing GAAP-loss upper zone from
    adjusted-positive lower zone, stacked concentric outset rectangles
    (revenue tiers), a red circle focal point (the balance pivot),
    and fine diagonal tension lines upper-right."""
    base = Image.new("RGB", (W, H), (245, 242, 232))  # Lissitzky cream bg

    # 1. Bold red diagonal wedge — upper-left: the IPO filing announcement
    rl = layer()
    rd = ImageDraw.Draw(rl)
    rd.polygon([(0, 0), (520, 0), (0, 410)], fill=(210, 25, 25, 240))
    base = comp(base, rl)

    # 2. Heavy black horizontal dividing bar — GAAP vs adjusted boundary
    bl = layer()
    bd = ImageDraw.Draw(bl)
    bd.rectangle([(0, 338), (W, 390)], fill=(15, 15, 15, 255))
    base = comp(base, bl)

    # 3. Thin secondary black bar — below the main bar, revenue-mix row
    b2l = layer()
    b2d = ImageDraw.Draw(b2l)
    b2d.rectangle([(0, 490), (W, 510)], fill=(15, 15, 15, 200))
    base = comp(base, b2l)

    # 4. Bold vertical black pillar on far right — the document spine
    vl = layer()
    vd = ImageDraw.Draw(vl)
    vd.rectangle([(1115, 0), (1165, H)], fill=(15, 15, 15, 255))
    base = comp(base, vl)

    # 5. Stacked concentric outset rectangles — the revenue tiers
    tl = layer()
    td = ImageDraw.Draw(tl)
    cx, cy = 870, 205
    for i, alpha in enumerate([240, 185, 120]):
        pad = i * 42
        td.rectangle(
            [(cx - 108 - pad, cy - 72 - pad), (cx + 108 + pad, cy + 72 + pad)],
            outline=(210, 25, 25, alpha), width=7
        )
    # Solid red innermost box — the core revenue block
    td.rectangle([(cx - 108, cy - 72), (cx + 108, cy + 72)], fill=(210, 25, 25, 235))
    # White "$" ellipse inside — financial document marker
    td.ellipse([(cx - 42, cy - 42), (cx + 42, cy + 42)], fill=(245, 242, 232, 255))
    # Red dot at exact centre
    td.ellipse([(cx - 12, cy - 12), (cx + 12, cy + 12)], fill=(210, 25, 25, 255))
    base = comp(base, tl)

    # 6. Red circle focal point — the balance / pivot between GAAP and adjusted
    cl = layer()
    cd = ImageDraw.Draw(cl)
    cd.ellipse([(580, 430), (720, 570)], outline=(210, 25, 25, 220), width=9)
    cd.ellipse([(610, 460), (690, 540)], fill=(210, 25, 25, 180))
    base = comp(base, cl)

    # 7. Fine diagonal tension lines — upper-right quadrant, data-relationship cues
    ll = layer()
    ld = ImageDraw.Draw(ll)
    for i in range(9):
        x_off = i * 55
        ld.line([(590 + x_off, 0), (590 + x_off - 240, 338)],
                fill=(15, 15, 15, 130), width=2)
    base = comp(base, ll)

    # 8. Small constructivist module — lower-left, operator risk-factor marker
    sl = layer()
    sd = ImageDraw.Draw(sl)
    sd.rectangle([(40, 430), (185, 575)], fill=(15, 15, 15, 255))
    sd.rectangle([(72, 462), (153, 543)], fill=(245, 242, 232, 255))
    sd.rectangle([(98,  488), (127, 517)], fill=(210, 25, 25, 255))
    base = comp(base, sl)

    # 9. Red diagonal accent stripes — lower-right energy
    al = layer()
    ad = ImageDraw.Draw(al)
    for i in range(7):
        y_off = i * 28
        ad.line([(920, 415 + y_off), (1115, 490 + y_off)],
                fill=(210, 25, 25, 155), width=3)
    base = comp(base, al)

    return base


def img_miro_20261022():
    """Joan Miró — deep indigo bg, biomorphic agent blobs + proactive loop arcs — Claude Duet / proactive agent theme.
    Large primary biomorphic shapes represent the Duet agent nodes (morning brief, monitoring,
    task completion); sweeping arc lines trace the proactive loops connecting them;
    scattered star dots evoke notification events surfacing from the background.
    """
    base = Image.new("RGB", (W, H), (12, 8, 42))  # deep indigo Miró sky

    # 1. Large biomorphic blobs — the three Duet agent nodes
    bl = layer()
    bd = ImageDraw.Draw(bl)
    # Yellow blob — upper-left: morning brief / daily summary node
    bd.ellipse([(40, 35), (330, 275)], fill=(240, 200, 18, 238), outline=(0, 0, 0, 255), width=6)
    bd.ellipse([(180, 200), (390, 350)], fill=(240, 200, 18, 160))   # organic tail
    # Red blob — centre-right: continuous monitoring energy
    bd.ellipse([(680, 110), (970, 400)], fill=(215, 38, 55, 232), outline=(0, 0, 0, 255), width=6)
    # Blue blob — lower-centre: background task completion depth
    bd.ellipse([(220, 390), (560, 610)], fill=(28, 108, 210, 232), outline=(0, 0, 0, 255), width=5)
    # Green accent — upper-right: proactive notification dot
    bd.ellipse([(1000, 45), (1155, 200)], fill=(42, 175, 85, 228), outline=(0, 0, 0, 255), width=4)
    # Coral teardrop — lower-right: approval gate node
    bd.ellipse([(900, 460), (1060, 598)], fill=(232, 115, 74, 222), outline=(0, 0, 0, 255), width=4)
    base = comp(base, bl)

    # 2. Sweeping arc lines — proactive feedback loops between agent nodes
    al = layer()
    ad = ImageDraw.Draw(al)
    # Wide arc from yellow brief node to red monitor node
    ad.arc([(120, 20), (900, 420)], start=340, end=50, fill=(245, 242, 220, 200), width=3)
    # Loop arc from monitor node down to blue task node
    ad.arc([(420, 200), (950, 620)], start=60, end=190, fill=(245, 242, 220, 180), width=2)
    # Return arc from task node back toward morning brief (closing the loop)
    ad.arc([(30, 200), (640, 620)], start=200, end=330, fill=(245, 242, 220, 150), width=2)
    base = comp(base, al)

    # 3. Thin white connecting lines — approval gate signals
    ll = layer()
    ld = ImageDraw.Draw(ll)
    ld.line([(240, 155), (825, 255)], fill=(245, 242, 225, 195), width=3)   # brief → monitor
    ld.line([(825, 255), (1078, 123)], fill=(245, 242, 225, 165), width=2)  # monitor → notif
    ld.line([(390, 390), (980, 529)], fill=(245, 242, 225, 145), width=2)   # task → gate
    ld.line([(825, 255), (980, 529)], fill=(245, 242, 225, 110), width=1)   # monitor → gate
    base = comp(base, ll)

    # 4. Scattered star dots — notification events emerging from background
    sl = layer()
    sd = ImageDraw.Draw(sl)
    star_coords = [
        (28, 165), (440, 78), (622, 38), (870, 55), (1178, 295),
        (148, 508), (490, 235), (690, 500), (1085, 405), (360, 140),
        (770, 345), (1145, 518), (510, 580), (88, 340), (960, 192),
        (632, 572), (285, 32), (1028, 315), (165, 592), (752, 112),
        (522, 402), (1165, 88), (62, 462), (785, 600), (415, 320),
    ]
    for (sx, sy) in star_coords:
        r = rng.randint(3, 7)
        sd.ellipse([(sx - r, sy - r), (sx + r, sy + r)], fill=(245, 240, 220, 215))
    base = comp(base, sl)

    # 5. White junction circles at node-centre intersections (Miró's characteristic dots)
    dl = layer()
    dd = ImageDraw.Draw(dl)
    for (dx, dy) in [(240, 155), (825, 255), (390, 500), (1078, 123), (980, 529)]:
        dd.ellipse([(dx - 14, dy - 14), (dx + 14, dy + 14)],
                   fill=(245, 240, 220, 232), outline=(0, 0, 0, 255), width=3)
    base = comp(base, dl)

    return base


def img_mondrian_20261023():
    """Piet Mondrian grid — open standards / commons / modular platform theme.
    An asymmetric grid of off-white cells represents the many platforms in the
    Agent Skills ecosystem; wide yellow grid bands mark the AAIF governance
    boundary; bold primary-colour fills flag the three co-founding organisations
    (Anthropic/red, OpenAI/blue, Block/yellow) and the 70+ integrated platforms.
    A second denser inner grid in the bottom-right quadrant evokes the 280 million
    skill installs clustering into cells.
    """
    base = Image.new("RGB", (W, H), (242, 238, 220))   # classic Mondrian off-white
    draw = ImageDraw.Draw(base)

    YELLOW = (255, 210,   0)
    RED    = (215,  35,  35)
    BLUE   = ( 25,  75, 195)
    BLACK  = ( 15,  15,  15)

    # 1. Primary asymmetric grid — platform ecosystem cells
    gx = [0, 130, 290, 480, 650, 840, 1020, W]
    gy = [0, 90, 220, 370, 490, H]
    bw = 18   # grid-line half-width

    # Yellow grid bands (the AAIF governance layer)
    for x in gx[1:-1]:
        draw.rectangle([(x - bw//2, 0), (x + bw//2, H)], fill=YELLOW)
    for y in gy[1:-1]:
        draw.rectangle([(0, y - bw//2), (W, y + bw//2)], fill=YELLOW)

    # Primary colour fills — founding orgs + key platform tiles
    cells = [
        (0, 0, RED),     # Anthropic
        (2, 1, BLUE),    # OpenAI
        (4, 0, YELLOW),  # Block
        (6, 2, RED),
        (1, 2, BLUE),
        (5, 3, RED),
        (3, 3, BLUE),
        (0, 3, BLUE),
        (4, 2, RED),
        (2, 3, YELLOW),
        (6, 0, BLUE),
        (1, 0, RED),
        (5, 1, YELLOW),
        (3, 1, RED),
    ]
    for ci, cj, col in cells:
        if ci + 1 < len(gx) and cj + 1 < len(gy):
            x0 = gx[ci] + bw//2 + 3
            y0 = gy[cj] + bw//2 + 3
            x1 = gx[ci+1] - bw//2 - 3
            y1 = gy[cj+1] - bw//2 - 3
            if x1 > x0 and y1 > y0:
                draw.rectangle([(x0, y0), (x1, y1)], fill=col)

    # 2. Black intersection squares — standard nodes
    for x in gx[1:-1]:
        for y in gy[1:-1]:
            draw.rectangle(
                [(x - bw//2, y - bw//2), (x + bw//2, y + bw//2)],
                fill=BLACK
            )

    # 3. Dense inner micro-grid — lower-right quadrant: the 280M installs
    mgx = list(range(840, W + 1, 36))
    mgy = list(range(370, H + 1, 38))
    mbw = 5
    for mx in mgx[1:]:
        draw.rectangle([(mx - mbw//2, 370), (mx + mbw//2, H)], fill=BLACK)
    for my in mgy[1:]:
        draw.rectangle([(840, my - mbw//2), (W, my + mbw//2)], fill=BLACK)
    # Spot-colour a few micro-cells red/blue
    micro_fills = [
        (0, 0, RED), (1, 2, BLUE), (3, 1, RED), (2, 3, BLUE),
        (4, 0, RED), (0, 2, BLUE), (3, 3, RED),
    ]
    for mci, mcj, col in micro_fills:
        if mci + 1 < len(mgx) and mcj + 1 < len(mgy):
            mx0 = mgx[mci] + mbw//2 + 1
            my0 = mgy[mcj] + mbw//2 + 1
            mx1 = mgx[mci+1] - mbw//2 - 1
            my1 = mgy[mcj+1] - mbw//2 - 1
            if mx1 > mx0 and my1 > my0:
                draw.rectangle([(mx0, my0), (mx1, my1)], fill=col)

    return base


def img_kandinsky_20261024():
    """Wassily Kandinsky style — IPO roadshow, investor tour, collaborative workspaces,
    hooks debugger theme. Prussian-blue bg, radiating spoke lines from an off-centre hub
    (the roadshow launch moment), three bold primary triangles aimed outward (investor
    city nodes), concentric arc bands sweeping the canvas (the 14-city tour arc), a
    scattered cluster of small audience circles (institutional investors), and Kandinsky
    accent vocabulary: teal ring, diagonal coral bar, yellow corner ring.
    """
    base = Image.new("RGB", (W, H), (18, 34, 72))   # prussian-blue bg

    # 1. Radiating spoke lines from hub — roadshow pitch momentum
    sl = layer()
    sd = ImageDraw.Draw(sl)
    hub_x, hub_y = 420, 290
    n_spokes = 24
    spoke_cols = [
        (255, 215, 30, 90),   # amber
        (80,  160, 245, 70),  # blue
        (215,  35,  35, 80),  # red
        (255, 255, 255, 50),  # white
    ]
    for i in range(n_spokes):
        angle = 2 * math.pi * i / n_spokes
        length = rng.randint(310, 490)
        ex = int(hub_x + length * math.cos(angle))
        ey = int(hub_y + length * math.sin(angle))
        col = spoke_cols[i % len(spoke_cols)]
        sd.line([(hub_x, hub_y), (ex, ey)], fill=col, width=2)
    base = comp(base, sl)

    # 2. Three bold primary-colour triangles — investor city nodes (NY, London, Tokyo)
    tl = layer()
    td = ImageDraw.Draw(tl)
    # Triangle A (red) — pointing upper-right: New York
    td.polygon([(140, 480), (370, 80), (600, 480)], fill=(215, 35, 35, 200))
    # Triangle B (blue) — pointing left-centre: London
    td.polygon([(850, 60), (1170, 300), (850, 540)], fill=(25, 75, 195, 175))
    # Triangle C (yellow) — pointing lower-right: Tokyo
    td.polygon([(60, 60), (280, 200), (60, 340)], fill=(255, 210, 0, 190))
    base = comp(base, tl)

    # 3. Concentric arc bands sweeping across canvas — the 14-city tour arc
    al = layer()
    ad = ImageDraw.Draw(al)
    arc_defs = [
        # (bbox_x0, bbox_y0, bbox_x1, bbox_y1, start_angle, end_angle, colour, width)
        (-200, -150, 900, 730,  340,  70, (80, 155, 240, 110), 4),
        (-160, -100, 860, 680,  340,  70, (255, 215, 30, 80),  3),
        (-120,  -50, 820, 630,  340,  70, (80, 155, 240, 60),  2),
        ( 100,  -80, 1100, 700, 200, 340, (215, 35, 35, 90),   3),
        ( 140,  -40, 1060, 660, 200, 340, (255, 255, 255, 50), 2),
    ]
    for x0, y0, x1, y1, sa, ea, col, wid in arc_defs:
        ad.arc([(x0, y0), (x1, y1)], start=sa, end=ea, fill=col, width=wid)
    base = comp(base, al)

    # 4. Scattered investor audience circles — institutional investor nodes
    cl = layer()
    cd = ImageDraw.Draw(cl)
    investor_zones = [
        (680, 150, 12),   # upper-right cluster
        (750, 200, 10),
        (720, 170, 8),
        (700, 220, 9),
        (760, 140, 7),
        (940, 440, 11),   # lower-right cluster
        (980, 400, 9),
        (950, 470, 8),
        (1010, 430, 10),
        (970, 460, 7),
        (250, 390, 10),   # lower-left cluster
        (220, 430, 8),
        (280, 410, 9),
        (240, 460, 7),
        (300, 380, 6),
    ]
    for ix, iy, ir in investor_zones:
        cd.ellipse([(ix - ir, iy - ir), (ix + ir, iy + ir)],
                   fill=(255, 255, 255, 170), outline=(180, 215, 255, 120), width=1)
    # Hub circle at roadshow focal point
    cd.ellipse([(hub_x - 18, hub_y - 18), (hub_x + 18, hub_y + 18)],
               fill=(255, 215, 30, 255))
    cd.ellipse([(hub_x - 8,  hub_y - 8),  (hub_x + 8,  hub_y + 8)],
               fill=(18, 34, 72, 255))
    base = comp(base, cl)

    # 5. Kandinsky accent vocabulary
    acc = layer()
    acd = ImageDraw.Draw(acc)
    # Teal ring — upper-right corner
    acd.ellipse([(1010, 30), (1130, 150)], fill=(10, 10, 40, 245))
    acd.ellipse([(1028, 48), (1112, 132)], fill=(30, 185, 175, 185))
    acd.ellipse([(1048, 68), (1092, 112)], fill=(10, 10, 40, 255))
    # Coral diagonal bar — lower-left
    acd.rectangle([(38, 555), (195, 582)], fill=(232, 115, 74, 210))
    # Yellow corner ring — lower-right
    acd.ellipse([(1080, 490), (1170, 580)], fill=(255, 220, 0, 200))
    acd.ellipse([(1098, 508), (1152, 562)], fill=(18, 34, 72, 255))
    acd.ellipse([(1110, 520), (1140, 550)], fill=(255, 205, 20, 210))
    # White accent bar — left edge
    acd.rectangle([(15, 280), (27, 310)], fill=(255, 255, 255, 140))
    base = comp(base, acc)

    return base


def img_leger_20261025():
    """Fernand Léger style — API breaking changes, enterprise platform, pre-IPO departures.
    Near-black background, bold mechanical shapes with thick dark outlines, flat
    primaries (red, blue, yellow, white). Industrial vocabulary: pipes, connection
    nodes, blocked segments (the breaking API change), and unified enterprise blocks.
    """
    base = Image.new("RGB", (W, H), (12, 12, 20))  # near-black bg

    # 1. Large flat industrial rectangles — Léger's bold colour blocks
    bl = layer()
    bd = ImageDraw.Draw(bl)
    # Red block — upper-left zone (breaking change danger signal)
    bd.rectangle([(40, 60), (420, 280)], fill=(210, 30, 30, 200))
    # Blue block — right zone (enterprise platform)
    bd.rectangle([(580, 80), (1160, 350)], fill=(25, 80, 185, 190))
    # Yellow block — lower-left (departures / human element)
    bd.rectangle([(40, 340), (320, 580)], fill=(240, 195, 0, 190))
    # White block — centre bridge (API connection)
    bd.rectangle([(380, 200), (620, 420)], fill=(240, 240, 230, 170))
    base = comp(base, bl)

    # 2. Thick dark outlines — Léger's defining characteristic
    ol = layer()
    od = ImageDraw.Draw(ol)
    outline_col = (8, 8, 15, 230)
    lw = 7
    # Outline the blocks
    od.rectangle([(40, 60), (420, 280)], outline=outline_col, width=lw)
    od.rectangle([(580, 80), (1160, 350)], outline=outline_col, width=lw)
    od.rectangle([(40, 340), (320, 580)], outline=outline_col, width=lw)
    od.rectangle([(380, 200), (620, 420)], outline=outline_col, width=lw)
    base = comp(base, ol)

    # 3. Industrial pipe system — horizontal + vertical segments with caps
    pl = layer()
    pd = ImageDraw.Draw(pl)
    # Main horizontal pipe — runs across mid-canvas (API pipeline)
    pd.rectangle([(40, 295), (1160, 330)], fill=(195, 195, 185, 210))
    pd.rectangle([(40, 295), (1160, 330)], outline=(8, 8, 15, 220), width=4)
    # Vertical pipe — left side connector
    pd.rectangle([(185, 60), (225, 600)], fill=(195, 195, 185, 160))
    pd.rectangle([(185, 60), (225, 600)], outline=(8, 8, 15, 200), width=3)
    # Vertical pipe — right side connector
    pd.rectangle([(950, 80), (990, 580)], fill=(195, 195, 185, 150))
    pd.rectangle([(950, 80), (990, 580)], outline=(8, 8, 15, 190), width=3)
    # Pipe cap circles (Léger's cylindrical end caps)
    pd.ellipse([(160, 270), (250, 360)], fill=(160, 160, 150, 220))
    pd.ellipse([(160, 270), (250, 360)], outline=(8, 8, 15, 220), width=5)
    pd.ellipse([(925, 270), (1015, 360)], fill=(160, 160, 150, 220))
    pd.ellipse([(925, 270), (1015, 360)], outline=(8, 8, 15, 220), width=5)
    base = comp(base, pl)

    # 4. Breaking change cross mark — X through the white centre block
    xl = layer()
    xd = ImageDraw.Draw(xl)
    # Bold red X stripes crossing the white bridge (API params removed)
    xd.line([(385, 205), (615, 415)], fill=(210, 30, 30, 200), width=12)
    xd.line([(615, 205), (385, 415)], fill=(210, 30, 30, 200), width=12)
    base = comp(base, xl)

    # 5. Scattered mechanical bolts / connection nodes — Léger's industrial detail
    nl = layer()
    nd = ImageDraw.Draw(nl)
    bolt_positions = [
        (90, 100), (370, 100), (90, 240), (370, 240),   # red block corners
        (630, 120), (1120, 120), (630, 310), (1120, 310), # blue block corners
        (70, 375), (295, 375), (70, 555), (295, 555),   # yellow block corners
        (490, 330),                                       # centre-pipe junction
    ]
    for bx, by in bolt_positions:
        nd.ellipse([(bx-12, by-12), (bx+12, by+12)], fill=(240, 240, 230, 230))
        nd.ellipse([(bx-12, by-12), (bx+12, by+12)], outline=(8, 8, 15, 220), width=3)
        nd.ellipse([(bx-5, by-5), (bx+5, by+5)], fill=(8, 8, 15, 200))
    base = comp(base, nl)

    # 6. Léger accent — large bold circle upper-right (enterprise unified node)
    cl = layer()
    cd = ImageDraw.Draw(cl)
    cd.ellipse([(820, 380), (1140, 590)], fill=(240, 195, 0, 185))
    cd.ellipse([(820, 380), (1140, 590)], outline=(8, 8, 15, 230), width=8)
    cd.ellipse([(900, 430), (1060, 540)], fill=(12, 12, 20, 220))
    base = comp(base, cl)

    return base


def img_seurat_20261026():
    """Georges Seurat pointillist style — aggregate data, voter counts, autonomous agent theme.
    Deep navy background. Thousands of tiny spectral dots build up three visual zones:
    a dense cluster of red/white/blue civic-palette dots forming a ballot-like column on
    the left; a diffuse emerald-and-gold haze of 'data stream' dots flowing across the
    centre; and a tight bright-white cluster of locked/forbidden dots on the right,
    ringed by an amber warning halo. Feynman-style arc trails connect the zones.
    """
    base = Image.new("RGB", (W, H), (8, 12, 38))   # deep navy

    draw = ImageDraw.Draw(base)

    # 1. Background noise — faint scattered dust dots across full canvas
    for _ in range(6000):
        x = rng.randint(0, W)
        y = rng.randint(0, H)
        r = 1
        val = rng.randint(12, 40)
        b_extra = rng.randint(0, 30)
        draw.ellipse([(x-r, y-r), (x+r, y+r)], fill=(val, val + b_extra // 2, val + b_extra))

    # 2. Civic palette cluster (left zone) — red/white/blue ballot-column dots
    civic_cols = [
        (210, 35, 45),    # red
        (240, 240, 245),  # white
        (35, 80, 195),    # blue
        (220, 180, 50),   # gold accent
        (180, 40, 50),    # deep red
        (80, 130, 215),   # lighter blue
    ]
    for _ in range(18000):
        # Dense vertical band centred at x=260, y=315
        x_off = rng.gauss(0, 100)
        y_off = rng.gauss(0, 160)
        x = int(260 + x_off)
        y = int(315 + y_off)
        if x < 0 or x >= W or y < 0 or y >= H:
            continue
        density = math.exp(-0.5 * ((x_off / 100) ** 2 + (y_off / 160) ** 2))
        if rng.random() > density:
            continue
        r = rng.randint(2, 5)
        col = rng.choice(civic_cols)
        alpha = int(rng.uniform(100, 230) * density)
        bl = layer()
        bd = ImageDraw.Draw(bl)
        bd.ellipse([(x-r, y-r), (x+r, y+r)], fill=(col[0], col[1], col[2], min(255, alpha)))
        base = comp(base, bl)

    # 3. Data stream haze (centre zone) — emerald/gold/teal dots flowing diagonally
    stream_cols = [
        (40, 200, 130),   # emerald
        (230, 190, 45),   # gold
        (50, 210, 200),   # teal
        (150, 240, 130),  # light green
        (200, 220, 60),   # yellow-green
    ]
    for _ in range(12000):
        # Diagonal band from (350,500) to (900,130)
        t = rng.uniform(0, 1)
        cx = int(350 + t * 550)
        cy = int(500 - t * 370)
        x_off = rng.gauss(0, 55)
        y_off = rng.gauss(0, 55)
        x = int(cx + x_off)
        y = int(cy + y_off)
        if x < 0 or x >= W or y < 0 or y >= H:
            continue
        density = math.exp(-0.5 * ((x_off / 55) ** 2 + (y_off / 55) ** 2))
        if rng.random() > density * 0.7:
            continue
        r = rng.randint(1, 4)
        col = rng.choice(stream_cols)
        alpha = int(rng.uniform(80, 200) * density)
        sl = layer()
        sd = ImageDraw.Draw(sl)
        sd.ellipse([(x-r, y-r), (x+r, y+r)], fill=(col[0], col[1], col[2], min(255, alpha)))
        base = comp(base, sl)

    # 4. Locked/forbidden cluster (right zone) — bright white core, amber warning halo
    # First the amber warning halo (outer ring of dots)
    amber_cols = [(240, 160, 20), (255, 140, 0), (230, 200, 40), (255, 200, 50)]
    for ring_pass in range(2):
        halo_r = 130 - ring_pass * 50
        for _ in range(3000):
            angle = rng.uniform(0, 2 * math.pi)
            dist = rng.gauss(halo_r, 20)
            x = int(960 + dist * math.cos(angle))
            y = int(280 + dist * math.sin(angle))
            if x < 0 or x >= W or y < 0 or y >= H:
                continue
            r = rng.randint(2, 4)
            col = rng.choice(amber_cols)
            alpha = int(180 * math.exp(-0.5 * ((dist - halo_r) / 20) ** 2))
            al = layer()
            ad = ImageDraw.Draw(al)
            ad.ellipse([(x-r, y-r), (x+r, y+r)], fill=(col[0], col[1], col[2], max(0, min(255, alpha))))
            base = comp(base, al)

    # Bright white core (the paywalled data)
    for _ in range(8000):
        angle = rng.uniform(0, 2 * math.pi)
        dist = rng.gauss(0, 42)
        x = int(960 + dist * math.cos(angle))
        y = int(280 + dist * math.sin(angle))
        if x < 0 or x >= W or y < 0 or y >= H:
            continue
        density = math.exp(-0.5 * (dist / 42) ** 2)
        if rng.random() > density:
            continue
        r = rng.randint(2, 5)
        val = rng.randint(200, 255)
        bl = rng.randint(220, 255)
        alpha = int(rng.uniform(150, 240) * density)
        wl = layer()
        wd = ImageDraw.Draw(wl)
        wd.ellipse([(x-r, y-r), (x+r, y+r)], fill=(val, val, bl, min(255, alpha)))
        base = comp(base, wl)

    # 5. Arc trails connecting zones (agent scan paths)
    arc_pairs = [
        ((260, 315), (625, 315)),   # left cluster → centre stream
        ((625, 315), (960, 280)),   # centre stream → right cluster
    ]
    for (ax, ay), (bx, by) in arc_pairs:
        for i in range(120):
            t = i / 119.0
            mx = int(ax + t * (bx - ax))
            bulge = int(-60 * math.sin(math.pi * t))
            my = int(ay + t * (by - ay) + bulge)
            r = 2
            alpha = int(130 * math.sin(math.pi * t))
            tl = layer()
            td = ImageDraw.Draw(tl)
            td.ellipse([(mx-r, my-r), (mx+r, my+r)], fill=(200, 200, 255, max(0, min(255, alpha))))
            base = comp(base, tl)

    return base


def img_malevich_20261027():
    """Kazimir Malevich Suprematism — internal evaluation safety / internet suspension theme.
    Warm cream ground. A dominant black rectangle (the severed network / blocked internet)
    slashed diagonally across the upper canvas. A bold red prohibition disc overlaps its
    right edge (the hard stop). A navy bar below represents the sandboxed evaluation
    boundary. Yellow warning shards scatter at the break point. Thin diagonal scrutiny
    lines cross the whole field. Pure structure, absolute restriction.
    """
    import math as _math
    base = Image.new("RGB", (W, H), (237, 232, 214))  # warm cream Suprematist ground

    def rotated_rect(cx, cy, hw, hh, angle_deg):
        rad = _math.radians(angle_deg)
        corners = [(-hw, -hh), (hw, -hh), (hw, hh), (-hw, hh)]
        return [(cx + p[0]*_math.cos(rad) - p[1]*_math.sin(rad),
                 cy + p[0]*_math.sin(rad) + p[1]*_math.cos(rad)) for p in corners]

    # 1. Black dominant bar — the severed external network (diagonal, upper canvas)
    nb = layer()
    nd = ImageDraw.Draw(nb)
    nd.polygon(rotated_rect(430, 195, 420, 56, -11), fill=(12, 10, 8, 255))
    base = comp(base, nb)

    # 2. A second black fragment — dangling disconnected segment
    fb = layer()
    fd = ImageDraw.Draw(fb)
    fd.polygon(rotated_rect(980, 340, 140, 34, -11), fill=(12, 10, 8, 230))
    base = comp(base, fb)

    # 3. Bold red prohibition disc — the hard stop / suspension order
    rl = layer()
    rd = ImageDraw.Draw(rl)
    rd.ellipse([(730, 60), (1040, 370)], fill=(215, 20, 20, 0))
    rd.ellipse([(730, 60), (1040, 370)], outline=(215, 20, 20, 255), width=30)
    base = comp(base, rl)
    # semi-transparent interior
    ri = layer()
    rid = ImageDraw.Draw(ri)
    rid.ellipse([(760, 90), (1010, 340)], fill=(215, 20, 20, 38))
    base = comp(base, ri)
    # horizontal prohibition bar inside disc
    pb = layer()
    pbd = ImageDraw.Draw(pb)
    pbd.polygon(rotated_rect(885, 215, 130, 24, -8), fill=(215, 20, 20, 220))
    base = comp(base, pb)

    # 4. Navy sandbox boundary bar (lower canvas — the safe evaluation zone)
    sb = layer()
    sbd = ImageDraw.Draw(sb)
    sbd.polygon(rotated_rect(580, 490, 540, 28, -4), fill=(18, 24, 128, 248))
    base = comp(base, sb)

    # 5. Small navy box — evaluation container / sandboxed environment
    eb = layer()
    ebd = ImageDraw.Draw(eb)
    ebd.polygon(rotated_rect(165, 440, 88, 56, -4), fill=(18, 24, 128, 220))
    base = comp(base, eb)

    # 6. Yellow warning shards — break point / injection alert fragments
    yl = layer()
    yd = ImageDraw.Draw(yl)
    shards = [
        (590, 158, 46, 10, 15),
        (680, 108, 38, 9, -7),
        (548, 238, 42, 10, 25),
        (110, 340, 40, 9, -12),
        (1090, 450, 44, 10, 8),
        (1130, 185, 36, 9, -4),
        (420, 530, 40, 9, 18),
        (78, 168, 34, 8, -9),
        (970, 520, 38, 9, 12),
    ]
    for cx, cy, hw, hh, ang in shards:
        yd.polygon(rotated_rect(cx, cy, hw, hh, ang), fill=(232, 196, 0, 238))
    base = comp(base, yl)

    # 7. Thin diagonal scrutiny lines across whole field
    sl = layer()
    sd = ImageDraw.Draw(sl)
    for i in range(0, W + H, 90):
        sd.line([(i, 0), (0, i)], fill=(20, 20, 20, 22), width=1)
        sd.line([(W - i, 0), (W, i)], fill=(20, 20, 20, 14), width=1)
    base = comp(base, sl)

    return base


def img_lissitzky_20261030():
    """El Lissitzky Constructivism — Usage Analytics API and Legal Artifacts theme.
    Cream bg, stacked bold red horizontal bars (analytics bar-chart),
    heavy black vertical left pillar (data column spine),
    diagonal red wedge upper-right (the API launch announcement),
    concentric rectangle cluster (artifact gallery modules),
    and fine horizontal rule grid lines (measurement tick marks)."""
    base = Image.new("RGB", (W, H), (245, 242, 232))  # Lissitzky cream bg

    # 1. Heavy black vertical pillar — left margin, data column spine
    vl = layer()
    vd = ImageDraw.Draw(vl)
    vd.rectangle([(0, 0), (52, H)], fill=(15, 15, 15, 255))
    base = comp(base, vl)

    # 2. Red diagonal wedge upper-right — the API launch announcement
    rl = layer()
    rd = ImageDraw.Draw(rl)
    rd.polygon([(W, 0), (W - 480, 0), (W, 370)], fill=(210, 25, 25, 235))
    base = comp(base, rl)

    # 3. Stacked bold red horizontal bars — analytics bar chart (5 bars, varying widths)
    bl = layer()
    bd = ImageDraw.Draw(bl)
    bar_data = [
        (80,  80, 720, 134),   # widest bar — highest usage period
        (80, 158, 560, 212),
        (80, 236, 820, 290),
        (80, 314, 460, 368),
        (80, 392, 680, 446),
    ]
    for x0, y0, x1, y1 in bar_data:
        bd.rectangle([(x0, y0), (x1, y1)], fill=(210, 25, 25, 230))
    base = comp(base, bl)

    # 4. Thin black horizontal tick-mark grid lines (measurement marks)
    gl = layer()
    gd = ImageDraw.Draw(gl)
    for i in range(9):
        y = 70 + i * 78
        gd.line([(52, y), (W - 10, y)], fill=(15, 15, 15, 60), width=1)
    # Bold zero baseline
    gd.rectangle([(52, 462), (W, 470)], fill=(15, 15, 15, 200))
    base = comp(base, gl)

    # 5. Concentric rectangle cluster — artifact gallery modules (lower-right)
    tl = layer()
    td = ImageDraw.Draw(tl)
    cx, cy = 960, 555
    for i, alpha in enumerate([230, 175, 110]):
        pad = i * 36
        td.rectangle(
            [(cx - 92 - pad, cy - 56 - pad), (cx + 92 + pad, cy + 56 + pad)],
            outline=(15, 15, 15, alpha), width=5
        )
    # Solid red innermost rectangle — the core artifact
    td.rectangle([(cx - 92, cy - 56), (cx + 92, cy + 56)], fill=(210, 25, 25, 220))
    # Cream cross inside — document/artifact marker
    td.rectangle([(cx - 8, cy - 48), (cx + 8, cy + 48)], fill=(245, 242, 232, 255))
    td.rectangle([(cx - 72, cy - 8), (cx + 72, cy + 8)], fill=(245, 242, 232, 255))
    base = comp(base, tl)

    # 6. Small black module — lower-left, endpoint marker
    sl = layer()
    sd = ImageDraw.Draw(sl)
    sd.rectangle([(62, 486), (190, 614)], fill=(15, 15, 15, 255))
    sd.rectangle([(88, 512), (164, 588)], fill=(245, 242, 232, 255))
    sd.rectangle([(110, 534), (142, 566)], fill=(210, 25, 25, 255))
    base = comp(base, sl)

    # 7. Thin secondary vertical rule — column separator
    v2l = layer()
    v2d = ImageDraw.Draw(v2l)
    v2d.rectangle([(840, 0), (850, 462)], fill=(15, 15, 15, 180))
    base = comp(base, v2l)

    # 8. Red accent stripes — diagonal energy lower-right
    al = layer()
    ad = ImageDraw.Draw(al)
    for i in range(6):
        y_off = i * 24
        ad.line([(852, 380 + y_off), (1000, 440 + y_off)],
                fill=(210, 25, 25, 140), width=3)
    base = comp(base, al)

    return base


def img_delaunay_20261029():
    """Robert Delaunay Orphism style — enterprise ROI reports, analytics, budget signals theme.
    Dark near-black bg, three large overlapping spectral-ring disc stacks (representing Smart
    Reports, Surveys, and Pooled Budgets) with full rainbow arcs, thin budget-bar indicators,
    and white node focal points evoking data measurement and signal overlap."""
    base = Image.new("RGB", (W, H), (10, 12, 28))  # deep near-black bg

    # 1. Three large spectral disc stacks — one per new enterprise feature
    #    Disc A: left-centre (Smart Reports — warm spectrum)
    #    Disc B: right-centre (Pooled Budgets — cool spectrum)
    #    Disc C: upper-right (In-App Surveys — violet-to-yellow)
    disc_defs = [
        (290, 370, 260, 10),    # A — warm red → yellow (Smart Reports)
        (900, 330, 240, 140),   # B — green → blue (Pooled Budgets)
        (650, 140, 210, 250),   # C — violet → orange (Surveys)
    ]
    for cx, cy, max_r, h0 in disc_defs:
        dl = layer()
        dd = ImageDraw.Draw(dl)
        n_rings = 11
        for i in range(n_rings, 0, -1):
            r = int(max_r * i / n_rings)
            hue = (h0 + (n_rings - i) * 30) % 360
            h_i = hue / 60.0
            f = h_i - int(h_i)
            v, s = 225, 0.88
            p = int(v * (1 - s))
            q = int(v * (1 - s * f))
            t = int(v * (1 - s * (1 - f)))
            hi = int(h_i) % 6
            rgb_map = [(v, t, p), (q, v, p), (p, v, t), (p, q, v), (t, p, v), (v, p, q)]
            r_, g_, b_ = rgb_map[hi]
            alpha = 50 + int(40 * (1 - i / n_rings))
            dd.ellipse([(cx - r, cy - r), (cx + r, cy + r)], fill=(r_, g_, b_, alpha))
        base = comp(base, dl)

    # 2. White node circles at disc centres — luminous focal points
    nl = layer()
    nd = ImageDraw.Draw(nl)
    for cx, cy, _, _ in disc_defs:
        nd.ellipse([(cx - 20, cy - 20), (cx + 20, cy + 20)], fill=(255, 255, 255, 225))
        nd.ellipse([(cx - 9,  cy - 9),  (cx + 9,  cy + 9)],  fill=(10, 12, 28, 255))
    base = comp(base, nl)

    # 3. Arc connectors — great-circle lines linking the three disc nodes
    acl = layer()
    acd = ImageDraw.Draw(acl)
    acd.arc([(210, 280), (970, 560)], start=185, end=350, fill=(255, 235, 160, 75), width=3)
    acd.arc([( 70,  50), (680, 420)], start=305, end=  5, fill=(180, 220, 255, 65), width=2)
    acd.arc([(490,  15), (1000, 400)], start=155, end=245, fill=(210, 255, 200, 60), width=2)
    base = comp(base, acl)

    # 4. Budget-bar indicators — thin horizontal bars evoking spend gauges (bottom-right quadrant)
    bbl = layer()
    bbd = ImageDraw.Draw(bbl)
    bar_data = [
        (780, 430, 0.50, (255, 210, 60)),    # 50% alert — amber
        (780, 455, 0.75, (255, 155, 55)),    # 75% alert — orange
        (780, 480, 0.95, (235, 80,  60)),    # 95% alert — coral-red
        (780, 505, 1.00, (200, 50,  40)),    # 100% exhausted — deep red
    ]
    bar_w_max = 250
    for bx, by, pct, col in bar_data:
        # Background track
        bbd.rectangle([(bx, by), (bx + bar_w_max, by + 14)], fill=(*col, 30))
        # Fill bar
        fill_w = int(bar_w_max * pct)
        bbd.rectangle([(bx, by), (bx + fill_w, by + 14)], fill=(*col, 170))
        # End cap dot
        bbd.ellipse([(bx + fill_w - 5, by + 2), (bx + fill_w + 5, by + 12)], fill=(*col, 220))
    base = comp(base, bbl)

    # 5. Satellite accent discs — small secondary rings scattered around the canvas
    sal = layer()
    sad = ImageDraw.Draw(sal)
    accents = [
        (110,  90, 65, 50),    # top-left — warm disc
        (1090, 110, 75, 310),  # top-right — violet disc
        (155,  545, 55, 35),   # bottom-left — red-orange disc
        (1045, 495, 62, 190),  # bottom-right — teal disc
        (580,  510, 45, 100),  # bottom-centre — yellow-green
    ]
    for ax, ay, ar, ah in accents:
        for i in range(5, 0, -1):
            r = int(ar * i / 5)
            hue = (ah + i * 25) % 360
            h_i = hue / 60.0
            f = h_i - int(h_i)
            v, s = 210, 0.80
            p = int(v * (1 - s))
            q = int(v * (1 - s * f))
            t = int(v * (1 - s * (1 - f)))
            hi = int(h_i) % 6
            rgb_map = [(v, t, p), (q, v, p), (p, v, t), (p, q, v), (t, p, v), (v, p, q)]
            r_, g_, b_ = rgb_map[hi]
            sad.ellipse([(ax - r, ay - r), (ax + r, ay + r)], fill=(r_, g_, b_, 45))
    base = comp(base, sal)

    # 6. Fine dot scatter — data density texture
    dotl = layer()
    dotd = ImageDraw.Draw(dotl)
    dot_cols = [(255, 200, 60), (80, 215, 175), (210, 90, 160), (145, 200, 255), (240, 145, 35)]
    for _ in range(90):
        dx = rng.randint(0, W)
        dy = rng.randint(0, H)
        dr = rng.randint(2, 5)
        dc = dot_cols[rng.randint(0, len(dot_cols) - 1)]
        dotd.ellipse([(dx - dr, dy - dr), (dx + dr, dy + dr)], fill=(*dc, 110))
    base = comp(base, dotl)

    return base


def img_klimt_20261031():
    """Gustav Klimt — near-black velvet bg, gold lattice of 22 connector nodes,
    teal verification rings, rust warning drops, dense mosaic fragments —
    financial-advisor trust networks and training-monitor safety research theme."""
    import math as _math
    base = Image.new("RGB", (W, H), (9, 5, 18))  # deep near-black velvet bg

    # 1. Central luminous glow — the trust centre
    glow_l = layer()
    gd = ImageDraw.Draw(glow_l)
    for r, a in [(320, 18), (240, 28), (160, 40), (100, 50), (55, 42)]:
        gd.ellipse([(W//2 - r, H//2 - r), (W//2 + r, H//2 + r)], fill=(168, 128, 22, a))
    base = comp(base, glow_l)

    # 2. 22 connector nodes arranged in two concentric rings (inner 8, outer 14)
    inner_r, outer_r = 165, 280
    inner_n, outer_n = 8, 14
    inner_nodes = [
        (int(W//2 + inner_r * _math.cos(_math.radians(90 + 360 * i / inner_n))),
         int(H//2 + inner_r * _math.sin(_math.radians(90 + 360 * i / inner_n))))
        for i in range(inner_n)
    ]
    outer_nodes = [
        (int(W//2 + outer_r * _math.cos(_math.radians(90 + 360 * i / outer_n))),
         int(H//2 + outer_r * _math.sin(_math.radians(90 + 360 * i / outer_n))))
        for i in range(outer_n)
    ]
    all_nodes = inner_nodes + outer_nodes + [(W//2, H//2)]

    # 3. Gold lattice lines connecting nodes
    web_l = layer()
    wd = ImageDraw.Draw(web_l)
    for i, (x1, y1) in enumerate(all_nodes):
        for j, (x2, y2) in enumerate(all_nodes):
            if j > i:
                dist = _math.hypot(x2 - x1, y2 - y1)
                if dist < 310:
                    alpha = rng.randint(25, 85)
                    wd.line([(x1, y1), (x2, y2)], fill=(200, 158, 40, alpha), width=rng.randint(1, 2))
    base = comp(base, web_l)

    # 4. Teal concentric verification rings at each inner node
    teal_l = layer()
    td = ImageDraw.Draw(teal_l)
    for cx, cy in inner_nodes:
        for r in range(10, 48, 12):
            td.ellipse([(cx-r, cy-r), (cx+r, cy+r)],
                       outline=(28, 145, 134, rng.randint(65, 145)), width=rng.randint(1, 3))
    # Larger safety seal at centre
    for r in range(16, 80, 18):
        td.ellipse([(W//2-r, H//2-r), (W//2+r, H//2+r)],
                   outline=(42, 168, 155, rng.randint(55, 130)), width=rng.randint(2, 4))
    base = comp(base, teal_l)

    # 5. Gold mosaic fragments — Klimt constitutional-complexity skin
    mosaic_l = layer()
    md = ImageDraw.Draw(mosaic_l)
    gold_shades = [
        (218, 178, 56), (198, 158, 40), (234, 202, 84),
        (176, 138, 34), (246, 216, 106), (188, 152, 46),
    ]
    for _ in range(520):
        x = rng.randint(0, W)
        y = rng.randint(0, H)
        s = rng.randint(2, 18)
        shade = rng.choice(gold_shades)
        alpha = rng.randint(40, 150)
        shape = rng.randint(0, 2)
        if shape == 0:
            md.rectangle([(x, y), (x+s, y+s)], fill=(*shade, alpha))
        elif shape == 1:
            md.ellipse([(x, y), (x+s, y+s)], fill=(*shade, alpha))
        else:
            md.polygon([(x, y+s), (x+s//2, y), (x+s, y+s)], fill=(*shade, alpha))
    base = comp(base, mosaic_l)

    # 6. Gold spiral arcs — interconnected trust, governance depth
    spiral_l = layer()
    spd = ImageDraw.Draw(spiral_l)
    spiral_centres = [
        (W//2, H//2, 160),
        (inner_nodes[0][0], inner_nodes[0][1], 80),
        (inner_nodes[4][0], inner_nodes[4][1], 85),
        (outer_nodes[2][0], outer_nodes[2][1], 60),
        (outer_nodes[9][0], outer_nodes[9][1], 58),
    ]
    for cx, cy, maxr in spiral_centres:
        for r in range(12, maxr, 18):
            spd.arc([(cx-r, cy-r), (cx+r, cy+r)],
                    start=rng.randint(0, 90), end=rng.randint(180, 350),
                    fill=(212, 175, 55, rng.randint(40, 125)), width=rng.randint(2, 4))
    base = comp(base, spiral_l)

    # 7. Rust warning drops — safety monitor flags
    rust_l = layer()
    rd = ImageDraw.Draw(rust_l)
    rust_shades = [(190, 60, 28), (210, 80, 38), (170, 50, 20), (222, 96, 48)]
    for _ in range(75):
        x = rng.randint(30, W - 30)
        y = rng.randint(30, H - 30)
        s = rng.randint(3, 13)
        shade = rng.choice(rust_shades)
        rd.ellipse([(x, y), (x+s, y+s)], fill=(*shade, rng.randint(85, 180)))
    base = comp(base, rust_l)

    # 8. Fine gold noise texture — depth of a Klimt canvas
    nl = layer()
    nld = ImageDraw.Draw(nl)
    for _ in range(2000):
        nx = rng.randint(0, W)
        ny = rng.randint(0, H)
        nr = rng.randint(1, 3)
        nld.ellipse([(nx-nr, ny-nr), (nx+nr, ny+nr)],
                    fill=(210, 170, 50, rng.randint(8, 35)))
    base = comp(base, nl)

    return base


def img_mondrian_20261101():
    """Piet Mondrian grid — API model lifecycle migration theme.
    A structured grid encodes the model deprecation table: wide columns for
    active models (blue), narrower columns for deprecated (red), thin slices
    for retired (black). Bright yellow grid bands represent the 30-day and
    60-day notice windows. A dense inner micro-grid in the lower-right quadrant
    evokes the audit CSV — dozens of API-key/model combinations needing updates.
    """
    base = Image.new("RGB", (W, H), (242, 238, 220))   # classic Mondrian off-white
    draw = ImageDraw.Draw(base)

    YELLOW = (255, 210,   0)
    RED    = (208,  35,  35)
    BLUE   = ( 20,  72, 192)
    BLACK  = ( 15,  15,  15)
    BW     = 18   # primary grid-line half-width

    # 1. Primary asymmetric grid — columns encode model lifecycle status
    #    Wide = active; medium = deprecated; narrow = retired
    gx = [0, 160, 310, 440, 540, 680, 840, 980, W]   # 8 columns
    gy = [0, 100, 230, 380, 500, H]                   # 5 rows

    # Draw yellow grid bands (the notice-window layer)
    for x in gx[1:-1]:
        draw.rectangle([(x - BW//2, 0), (x + BW//2, H)], fill=YELLOW)
    for y in gy[1:-1]:
        draw.rectangle([(0, y - BW//2), (W, y + BW//2)], fill=YELLOW)

    # 2. Cell fills — lifecycle status palette
    #    BLUE = active model   RED = deprecated model   BLACK = retired
    cells = [
        (0, 0, BLUE),   # active — large cell
        (2, 0, BLUE),
        (4, 1, BLUE),
        (6, 0, BLUE),
        (1, 2, BLUE),
        (5, 2, BLUE),
        (7, 1, BLUE),
        (0, 3, BLUE),
        (3, 3, BLUE),
        (6, 3, BLUE),
        (2, 1, RED),    # deprecated — medium cells
        (4, 0, RED),
        (1, 3, RED),
        (7, 3, RED),
        (5, 0, RED),
        (3, 2, RED),
        (0, 1, BLACK),  # retired — small tiles
        (6, 2, BLACK),
        (7, 0, BLACK),
        (2, 3, BLACK),
        (4, 3, BLACK),
    ]
    for ci, cj, col in cells:
        if ci + 1 < len(gx) and cj + 1 < len(gy):
            x0 = gx[ci] + BW//2 + 3
            y0 = gy[cj] + BW//2 + 3
            x1 = gx[ci+1] - BW//2 - 3
            y1 = gy[cj+1] - BW//2 - 3
            if x1 > x0 and y1 > y0:
                draw.rectangle([(x0, y0), (x1, y1)], fill=col)

    # 3. Black intersection squares — API version nodes
    for x in gx[1:-1]:
        for y in gy[1:-1]:
            draw.rectangle(
                [(x - BW//2, y - BW//2), (x + BW//2, y + BW//2)],
                fill=BLACK
            )

    # 4. Dense inner micro-grid — lower-right quadrant: audit CSV rows
    mgx = list(range(840, W + 1, 40))
    mgy = list(range(380, H + 1, 40))
    mbw = 5
    for mx in mgx[1:]:
        draw.rectangle([(mx - mbw//2, 380), (mx + mbw//2, H)], fill=BLACK)
    for my in mgy[1:]:
        draw.rectangle([(840, my - mbw//2), (W, my + mbw//2)], fill=BLACK)
    # Spot-colour micro-cells red/blue for deprecated entries in the audit
    micro_fills = [
        (0, 0, RED), (2, 1, BLUE), (1, 2, RED), (3, 0, BLUE),
        (0, 2, RED), (2, 3, BLUE), (3, 2, RED),
    ]
    for mci, mcj, col in micro_fills:
        if mci + 1 < len(mgx) and mcj + 1 < len(mgy):
            mx0 = mgx[mci] + mbw//2 + 1
            my0 = mgy[mcj] + mbw//2 + 1
            mx1 = mgx[mci+1] - mbw//2 - 1
            my1 = mgy[mcj+1] - mbw//2 - 1
            if mx1 > mx0 and my1 > my0:
                draw.rectangle([(mx0, my0), (mx1, my1)], fill=col)

    return base


def img_kandinsky_20261102():
    """Wassily Kandinsky style — Anthropic IPO pricing, Agent SDK v1.0, FSF v3 thresholds.
    Prussian-blue background. A large central amber disc (the pricing event / valuation
    moment) radiates concentric arcs outward (oversubscription rings). Three bold triangles
    point INWARD from three edges — investor demand converging on the price. A vertical
    yellow bar (the price range bracket) bisects the centre. Small white circles scattered
    across the mid-field represent institutional investors. Kandinsky accents: teal ring
    corner, coral diagonal slash, white accent tick.
    """
    base = Image.new("RGB", (W, H), (18, 34, 72))   # prussian-blue bg

    # 1. Central amber pricing disc — the valuation moment
    dl = layer()
    dd = ImageDraw.Draw(dl)
    cx, cy = 600, 310
    # Outer glow ring
    dd.ellipse([(cx - 220, cy - 220), (cx + 220, cy + 220)],
               fill=(255, 195, 20, 60))
    # Main disc
    dd.ellipse([(cx - 160, cy - 160), (cx + 160, cy + 160)],
               fill=(255, 200, 25, 210))
    # Inner dark ring (tension / uncertainty at the price)
    dd.ellipse([(cx - 85,  cy - 85),  (cx + 85,  cy + 85)],
               fill=(18, 34, 72, 240))
    # Inner dot (deal struck)
    dd.ellipse([(cx - 30,  cy - 30),  (cx + 30,  cy + 30)],
               fill=(255, 210, 40, 255))
    base = comp(base, dl)

    # 2. Concentric arcs radiating out — oversubscription rings (demand > supply)
    al = layer()
    ad = ImageDraw.Draw(al)
    arc_params = [
        (240, (80, 160, 245, 120), 3),   # r=240, blue, width=3
        (300, (215,  35,  35,  90), 2),  # r=300, red
        (360, (255, 215,  30,  70), 2),  # r=360, amber
        (420, (80,  160, 245,  50), 2),  # r=420, blue faint
        (480, (255, 255, 255,  35), 1),  # r=480, white ghost
    ]
    for r, col, wid in arc_params:
        ad.arc([(cx - r, cy - r), (cx + r, cy + r)],
               start=0, end=360, fill=col, width=wid)
    base = comp(base, al)

    # 3. Three bold triangles pointing inward — investor demand converging
    tl = layer()
    td = ImageDraw.Draw(tl)
    # Triangle A (red, top) — pointing downward toward centre
    td.polygon([(200, 0), (1000, 0), (cx, cy - 170)],
               fill=(215, 35, 35, 180))
    # Triangle B (blue, lower-right) — pointing upper-left toward centre
    td.polygon([(W, 330), (W, H), (cx + 150, cy + 120)],
               fill=(25, 75, 195, 165))
    # Triangle C (yellow, lower-left) — pointing upper-right toward centre
    td.polygon([(0, 380), (0, H), (cx - 145, cy + 110)],
               fill=(255, 210, 0, 165))
    base = comp(base, tl)

    # 4. Vertical price-range bracket — yellow bar bisecting the centre
    pl = layer()
    pd = ImageDraw.Draw(pl)
    bx = cx + 190
    pd.rectangle([(bx - 6, cy - 130), (bx + 6, cy + 130)],
                 fill=(255, 215, 0, 220))
    pd.rectangle([(bx - 22, cy - 130), (bx + 22, cy - 124)],
                 fill=(255, 215, 0, 220))
    pd.rectangle([(bx - 22, cy + 124), (bx + 22, cy + 130)],
                 fill=(255, 215, 0, 220))
    base = comp(base, pl)

    # 5. Scattered institutional investor circles
    cl = layer()
    cd = ImageDraw.Draw(cl)
    investor_pts = [
        (130, 120, 7), (165, 95, 5),  (100, 150, 6),  (155, 155, 4),
        (980, 100, 8), (1050, 80, 5), (1010, 130, 6), (1080, 115, 4),
        (90,  450, 6), (120, 490, 5), (65,  510, 7),
        (1090, 430, 6),(1120, 470, 5),(1060, 490, 7),
        (420, 540, 5), (790, 555, 6), (510, 570, 4), (710, 545, 5),
    ]
    for ix, iy, ir in investor_pts:
        cd.ellipse([(ix - ir, iy - ir), (ix + ir, iy + ir)],
                   fill=(255, 255, 255, 160), outline=(180, 215, 255, 100), width=1)
    base = comp(base, cl)

    # 6. Kandinsky accent vocabulary
    acc = layer()
    acd = ImageDraw.Draw(acc)
    # Teal ring — upper-left corner
    acd.ellipse([(30, 25), (145, 140)],   fill=(10, 10, 40, 245))
    acd.ellipse([(48, 43), (127, 122)],   fill=(30, 185, 175, 185))
    acd.ellipse([(66, 61), (109, 104)],   fill=(10, 10, 40, 255))
    # Coral diagonal slash — upper-right
    acd.polygon([(1050, 30), (1175, 30), (1145, 68), (1020, 68)],
                fill=(232, 115, 74, 210))
    # White accent tick — right edge mid
    acd.rectangle([(W - 20, cy - 18), (W - 8, cy + 18)],
                  fill=(255, 255, 255, 130))
    base = comp(base, acc)

    return base


def img_moholy_20261103():
    """László Moholy-Nagy Bauhaus style — AI watermarking / transparency / trust theme.
    Warm near-white ground, large overlapping semi-transparent circles representing
    signal layers (model output, watermark pattern, detection access, compliance scope),
    thin Bauhaus structural lines, concentric ring nodes for intersection points,
    and a fine background grid for systematic rigour.
    """
    base = Image.new("RGB", (W, H), (245, 243, 237))  # warm off-white Bauhaus ground

    # 1. Four large overlapping translucent circles — output layer, watermark signal,
    #    detector access ring, compliance scope
    cl = layer()
    cd = ImageDraw.Draw(cl)
    circles = [
        ((-120, -80,   440,  480), (20,  100, 200, 58)),   # deep-blue  — model output layer
        (( 280,  -40,  860,  540), (20,  170,  90, 52)),   # teal-green — watermark signal field
        (( 600,   40, 1280,  600), (190,  50,  30, 48)),   # crimson    — detector access ring
        (( 100,  220,  700,  670), (140,  50, 195, 44)),   # violet     — compliance scope
    ]
    for bbox, fill in circles:
        cd.ellipse(bbox, fill=fill)
    base = comp(base, cl)

    # 2. Horizontal governance bands — EU AI Act tiers and detection layers
    bl = layer()
    bd = ImageDraw.Draw(bl)
    bands = [
        ((0, 138, W, 168), (20,  100, 200, 38)),   # blue   — model sampling layer
        ((0, 248, W, 278), (20,  170,  90, 34)),   # teal   — token-bias embedding band
        ((0, 358, W, 384), (190,  50,  30, 32)),   # red    — regulated-detector band
        ((0, 464, W, 490), (140,  50, 195, 30)),   # violet — global compliance band
    ]
    for bbox, fill in bands:
        bd.rectangle(bbox, fill=fill)
    base = comp(base, bl)

    # 3. Thin black Bauhaus scaffold lines
    ll = layer()
    ld = ImageDraw.Draw(ll)
    structural = [
        ((0, 315),   (W, 315)),       # primary horizontal axis
        ((600, 0),   (600, H)),       # primary vertical axis
        ((0, 0),     (600, 315)),     # top-left diagonal
        ((600, 315), (W, H)),         # bottom-right diagonal
        ((600, 0),   (W, 315)),       # top-right diagonal
        ((0, 315),   (600, H)),       # bottom-left diagonal
    ]
    for p1, p2 in structural:
        ld.line([p1, p2], fill=(18, 18, 18, 155), width=2)
    base = comp(base, ll)

    # 4. Concentric ring nodes — watermark / detection intersection markers
    rl = layer()
    rd = ImageDraw.Draw(rl)
    nodes = [
        (145, 130, 76, (20,  100, 200)),   # blue  — model output origin
        (600, 315, 98, (20,  170,  90)),   # teal  — watermark embedding centroid
        (990, 165, 60, (190,  50,  30)),   # red   — detector access gate
        (370, 510, 50, (140,  50, 195)),   # violet— compliance boundary node
        (870, 500, 42, (20,  100, 200)),   # blue  — Bedrock rollout node
    ]
    for (cx, cy, r, col) in nodes:
        for ring_r, alpha in [(r, 200), (int(r * 0.67), 155), (int(r * 0.34), 118)]:
            rd.ellipse(
                [(cx - ring_r, cy - ring_r), (cx + ring_r, cy + ring_r)],
                outline=(col[0], col[1], col[2], alpha), width=4
            )
        rp = 8
        rd.ellipse([(cx - rp, cy - rp), (cx + rp, cy + rp)],
                   fill=(col[0], col[1], col[2], 230))
    base = comp(base, rl)

    # 5. Fine Bauhaus grid — token-level precision, systematic rigour
    gl = layer()
    gd = ImageDraw.Draw(gl)
    for x in range(0, W + 1, 120):
        gd.line([(x, 0), (x, H)], fill=(18, 18, 18, 12), width=1)
    for y in range(0, H + 1, 90):
        gd.line([(0, y), (W, y)], fill=(18, 18, 18, 12), width=1)
    base = comp(base, gl)

    # 6. Small rectangular signal-packet scatter along the band lines
    sl = layer()
    sd = ImageDraw.Draw(sl)
    packet_cols = [
        (20,  100, 200, 130),
        (20,  170,  90, 120),
        (190,  50,  30, 110),
        (140,  50, 195, 110),
    ]
    band_ys = [153, 263, 371, 477]
    for band_y, pcol in zip(band_ys, packet_cols):
        for _ in range(18):
            px = rng.randint(20, W - 20)
            pw = rng.randint(14, 38)
            ph = rng.randint(6, 14)
            sd.rectangle([(px - pw, band_y - ph), (px + pw, band_y + ph)], fill=pcol)
    base = comp(base, sl)

    return base


def img_calder_20261104():
    """Alexander Calder mobile — talent & change theme — Cat Wu exit, Message Threads latency win, Residency opens.
    Off-white ground, an asymmetric three-tier mobile armature: left side carries departures
    (dark shapes tipping down), right side carries new capabilities (bright primaries rising),
    central pendulum holds a coral disc representing continuity."""
    base = Image.new("RGB", (W, H), (246, 244, 240))  # warm off-white Calder canvas

    # 1. Canvas texture — subtle warm grain
    grain_l = layer(); grd = ImageDraw.Draw(grain_l)
    for i in range(0, W + H, 70):
        grd.line([(i, 0), (0, i)], fill=(168, 158, 142, 12), width=1)
        grd.line([(W - i, H), (W, H - i)], fill=(168, 158, 142, 8), width=1)
    base = comp(base, grain_l)

    # 2. Mobile armature — suspension wire + three tiers of balance beams
    arm_l = layer(); ad = ImageDraw.Draw(arm_l)
    ink = (22, 20, 18, 250)
    # Ceiling suspension wire
    ad.line([(W // 2, 10), (W // 2, 85)], fill=ink, width=6)
    # Tier-1 beam — wide, slightly left-heavy (departures side)
    ad.line([(120, 92), (1080, 85)], fill=ink, width=9)
    # Left drop (departures)
    ad.line([(120, 92), (120, 215)], fill=ink, width=5)
    ad.line([(50, 215), (310, 215)], fill=ink, width=5)
    ad.line([(50, 215), (50, 400)], fill=ink, width=3)
    ad.line([(310, 215), (310, 370)], fill=ink, width=3)
    # Right drop (new capabilities)
    ad.line([(1080, 85), (1080, 230)], fill=ink, width=5)
    ad.line([(840, 230), (1148, 235)], fill=ink, width=5)
    ad.line([(840, 230), (840, 430)], fill=ink, width=3)
    ad.line([(1148, 235), (1148, 390)], fill=ink, width=3)
    # Central pendulum — continuity axis
    ad.line([(600, 85), (600, 290)], fill=ink, width=6)
    ad.line([(420, 290), (780, 290)], fill=ink, width=5)
    ad.line([(420, 290), (420, 510)], fill=ink, width=3)
    ad.line([(780, 290), (780, 480)], fill=ink, width=3)
    base = comp(base, arm_l)

    # 3. Primary flat shapes — each named to a theme
    shape_defs = [
        # Dark grey rounded-rect — departures weight (left-top, pressing down)
        ("rect",    [(30,  110), (200, 230)],  (58, 54, 50, 238),   (22, 20, 18, 255), 5),
        # Smaller dark triangle proxy (rect) — second departure
        ("rect",    [(130, 220), (280, 320)],  (90, 85, 80, 220),   (22, 20, 18, 255), 4),
        # Tiny dark dot (third departure)
        ("ellipse", [(20,  370), (115, 455)],  (72, 68, 64, 215),   (22, 20, 18, 255), 3),
        # Bright red disc — Message Threads latency win (right-top, rising)
        ("ellipse", [(900, 20),  (1148, 220)], (214, 32, 36, 248),  (22, 20, 18, 255), 6),
        # Golden yellow oval — Residency programme (right mid)
        ("ellipse", [(780, 230), (1058, 410)], (232, 190, 12, 240), (22, 20, 18, 255), 5),
        # Small blue disc — public beta signal (far right lower)
        ("ellipse", [(1030, 310),(1190, 455)], (18, 72, 198, 232),  (22, 20, 18, 255), 4),
        # Coral disc — continuity / Claude itself (central pendulum, top)
        ("ellipse", [(460, 100), (740, 300)],  (232, 115, 74, 245), (22, 20, 18, 255), 6),
        # Red oval — developer community (central pendulum, left lower)
        ("ellipse", [(360, 310), (570, 490)],  (214, 32, 36, 230),  (22, 20, 18, 255), 4),
        # Yellow disc — Anthropic momentum (central pendulum, right lower)
        ("ellipse", [(640, 300), (860, 475)],  (232, 190, 12, 228), (22, 20, 18, 255), 4),
        # Small blue oval — API beta (left mid, below departure tier)
        ("ellipse", [(28,  480), (175, 598)],  (18, 72, 198, 215),  (22, 20, 18, 255), 3),
        # Small red — lower right accent
        ("ellipse", [(1060,415), (1198, 580)], (214, 32, 36, 210),  (22, 20, 18, 255), 3),
    ]
    for kind, bbox, fill, outline, lw in shape_defs:
        sl = layer(); sd = ImageDraw.Draw(sl)
        x0, y0 = max(0, bbox[0][0]), max(0, bbox[0][1])
        x1, y1 = min(W, bbox[1][0]), min(H, bbox[1][1])
        if x1 <= x0 or y1 <= y0:
            continue
        if kind == "ellipse":
            sd.ellipse([(x0, y0), (x1, y1)], fill=fill, outline=outline, width=lw)
        else:
            sd.rounded_rectangle([(x0, y0), (x1, y1)], radius=12, fill=fill, outline=outline, width=lw)
        base = comp(base, sl)

    # 4. Black pivot dots at armature junctions
    dots_l = layer(); dd = ImageDraw.Draw(dots_l)
    pivots = [
        (W // 2, 10), (W // 2, 85),
        (120, 92), (1080, 85), (600, 85),
        (50, 215), (310, 215), (120, 215),
        (840, 230), (1148, 235), (1080, 230),
        (420, 290), (780, 290), (600, 290),
        (50, 400), (310, 370), (420, 510), (780, 480),
        (840, 430), (1148, 390),
    ]
    for px, py in pivots:
        if 0 <= px <= W and 0 <= py <= H:
            r = 8
            dd.ellipse([(px - r, py - r), (px + r, py + r)],
                       fill=(22, 20, 18, 255))
    base = comp(base, dots_l)

    return base


def img_malevich_20261105():
    """Kazimir Malevich Suprematism — election integrity / policy absolutes theme.
    Warm cream ground. A dominant black diagonal bar sweeps across the upper canvas
    (the absolute rule / ballot boundary). A bold red disc anchors the centre-right
    (the ballot / democratic process). A navy rectangle anchors the lower left
    (the enforcement zone). Yellow warning shards mark the classification break points.
    Thin diagonal scrutiny lines traverse the whole field. Pure structure, hard limits."""
    import math as _math
    base = Image.new("RGB", (W, H), (237, 232, 214))  # warm cream Suprematist ground

    def rotated_rect(cx, cy, hw, hh, angle_deg):
        rad = _math.radians(angle_deg)
        corners = [(-hw, -hh), (hw, -hh), (hw, hh), (-hw, hh)]
        return [(cx + p[0]*_math.cos(rad) - p[1]*_math.sin(rad),
                 cy + p[0]*_math.sin(rad) + p[1]*_math.cos(rad)) for p in corners]

    # 1. Dominant black bar — the absolute rule / ballot boundary (diagonal, upper canvas)
    nb = layer(); nd = ImageDraw.Draw(nb)
    nd.polygon(rotated_rect(480, 180, 460, 60, -13), fill=(12, 10, 8, 255))
    base = comp(base, nb)

    # 2. Second black fragment — a severed prohibition shard (lower right)
    fb = layer(); fd = ImageDraw.Draw(fb)
    fd.polygon(rotated_rect(1010, 390, 150, 36, -13), fill=(12, 10, 8, 230))
    base = comp(base, fb)

    # 3. Bold red disc — the ballot / democratic process (centre-right)
    rl = layer(); rd = ImageDraw.Draw(rl)
    rd.ellipse([(680, 80), (1040, 420)], fill=(215, 20, 20, 0))
    rd.ellipse([(680, 80), (1040, 420)], outline=(215, 20, 20, 255), width=32)
    base = comp(base, rl)
    # semi-transparent interior
    ri = layer(); rid = ImageDraw.Draw(ri)
    rid.ellipse([(714, 114), (1006, 386)], fill=(215, 20, 20, 36))
    base = comp(base, ri)
    # horizontal check-mark bar inside disc — the approval / verification mark
    pb = layer(); pbd = ImageDraw.Draw(pb)
    pbd.polygon(rotated_rect(860, 250, 140, 26, -10), fill=(215, 20, 20, 215))
    base = comp(base, pb)

    # 4. Navy enforcement rectangle — lower left, the policy compliance zone
    sb = layer(); sbd = ImageDraw.Draw(sb)
    sbd.polygon(rotated_rect(190, 490, 170, 56, -5), fill=(18, 24, 128, 248))
    base = comp(base, sb)

    # 5. Smaller navy bar — the platform boundary line (bottom sweep)
    bb = layer(); bbd = ImageDraw.Draw(bb)
    bbd.polygon(rotated_rect(560, 530, 480, 26, -5), fill=(18, 24, 128, 232))
    base = comp(base, bb)

    # 6. Yellow warning shards — classification flags / break-point markers
    yl = layer(); yd = ImageDraw.Draw(yl)
    shards = [
        (600, 148, 48, 11, 16),
        (710, 95,  40, 10, -6),
        (540, 240, 44, 11, 28),
        (95,  370, 42, 10, -14),
        (1100, 460, 46, 11, 9),
        (1140, 200, 38, 10, -5),
        (430, 540, 42, 10, 20),
        (68,  180, 36, 9,  -11),
        (980, 540, 40, 10, 14),
        (340, 320, 38, 9,  22),
    ]
    for cx, cy, hw, hh, ang in shards:
        yd.polygon(rotated_rect(cx, cy, hw, hh, ang), fill=(232, 196, 0, 238))
    base = comp(base, yl)

    # 7. Thin diagonal scrutiny lines across the whole field
    sl = layer(); sd = ImageDraw.Draw(sl)
    for i in range(0, W + H, 90):
        sd.line([(i, 0), (0, i)], fill=(90, 85, 70, 18), width=1)
        sd.line([(W - i, H), (W, H - i)], fill=(90, 85, 70, 14), width=1)
    base = comp(base, sl)

    return base


def img_seurat_20261106():
    """Georges Seurat pointillist style — finance data & trust theme.
    Deep teal ground. Three golden node clusters represent financial hubs,
    built up from thousands of tiny warm dots. Cyan data-flow trails arc
    between the nodes. A broad spectral scatter across the whole field
    suggests the density of transaction analytics. Rich dot texture."""
    base = Image.new("RGB", (W, H), (8, 28, 42))   # deep teal-navy

    draw = ImageDraw.Draw(base)

    # 1. Background texture — faint cool-teal scatter
    for _ in range(4000):
        x = rng.randint(0, W)
        y = rng.randint(0, H)
        r = rng.randint(1, 3)
        g = rng.randint(28, 70)
        b = rng.randint(55, 100)
        draw.ellipse([(x-r, y-r), (x+r, y+r)], fill=(rng.randint(5, g//2), g, b))

    # 2. Three golden node clusters — financial hubs
    nodes = [(220, 420), (600, 160), (1000, 400)]
    hub_palettes = [
        # gold / amber cluster
        [(200, 160, 20), (230, 190, 50), (255, 220, 100), (255, 240, 180)],
        # green / emerald cluster (money / growth)
        [(20, 140, 70), (50, 180, 100), (100, 220, 140), (180, 255, 200)],
        # coral / rust cluster (trust / warmth)
        [(200, 80, 30), (230, 120, 50), (255, 160, 90), (255, 210, 160)],
    ]
    for (nx, ny), palette in zip(nodes, hub_palettes):
        for radius, col in zip([130, 85, 50, 22], palette):
            nl = layer()
            nd = ImageDraw.Draw(nl)
            dot_count = 700 if radius > 80 else 400
            for _ in range(dot_count):
                angle = rng.uniform(0, 2 * math.pi)
                dist = rng.uniform(0, radius)
                dx = int(nx + dist * math.cos(angle))
                dy = int(ny + dist * math.sin(angle))
                dr = rng.randint(1, 5)
                alpha = int(200 * (1 - dist / radius))
                nd.ellipse([(dx-dr, dy-dr), (dx+dr, dy+dr)],
                           fill=(col[0], col[1], col[2], alpha))
            base = comp(base, nl)

    # 3. Curved data-flow trails between nodes
    arc_pairs = [(nodes[0], nodes[1]), (nodes[1], nodes[2]), (nodes[0], nodes[2])]
    trail_colours = [(100, 220, 255), (160, 255, 180), (255, 200, 80)]
    for idx, ((ax, ay), (bx, by)) in enumerate(arc_pairs):
        tl = layer()
        td = ImageDraw.Draw(tl)
        bow = -80 if idx % 2 == 0 else 80
        for t_i in range(240):
            t = t_i / 239
            mx = ax + (bx - ax) * t
            my = ay + (by - ay) * t + bow * math.sin(math.pi * t)
            dr = rng.randint(2, 5)
            col = trail_colours[idx]
            alpha = int(190 * math.sin(math.pi * t))
            td.ellipse([(mx-dr, my-dr), (mx+dr, my+dr)],
                       fill=(col[0], col[1], col[2], alpha))
        base = comp(base, tl)

    # 4. Mid-field data-density grid — faint rows of dots suggesting transaction table
    gl = layer()
    gd = ImageDraw.Draw(gl)
    for row in range(60, H - 60, 22):
        for col_x in range(60, W - 60, 18):
            jx = rng.randint(-4, 4)
            jy = rng.randint(-4, 4)
            r = rng.randint(1, 3)
            brightness = rng.randint(60, 110)
            gd.ellipse([(col_x+jx-r, row+jy-r), (col_x+jx+r, row+jy+r)],
                       fill=(brightness//3, brightness//2, brightness, rng.randint(20, 55)))
    base = comp(base, gl)

    # 5. Foreground spectral scatter — vivid surface dots across full canvas
    spectral = [
        (255, 220, 30), (50, 230, 120), (60, 190, 255),
        (230, 90, 50), (200, 70, 240), (255, 140, 60),
    ]
    fl = layer()
    fd = ImageDraw.Draw(fl)
    for _ in range(1400):
        x = rng.randint(0, W)
        y = rng.randint(0, H)
        r = rng.randint(1, 4)
        col = rng.choice(spectral)
        fd.ellipse([(x-r, y-r), (x+r, y+r)],
                   fill=(col[0], col[1], col[2], rng.randint(50, 160)))
    base = comp(base, fl)

    return base


def img_leger_20261107():
    """Fernand Léger mechanical style — election scale, developer tools, team collaboration."""
    base = Image.new("RGB", (W, H), (12, 12, 18))

    # 1. Blueprint grid — industrial precision / structured data
    gl = layer()
    gd = ImageDraw.Draw(gl)
    for x in range(0, W, 70):
        gd.line([(x, 0), (x, H)], fill=(35, 50, 75, 45), width=1)
    for y in range(0, H, 70):
        gd.line([(0, y), (W, y)], fill=(35, 50, 75, 45), width=1)
    base = comp(base, gl)

    # 2. Five bold vertical columns — server-rack / ballot-tower forms
    columns = [
        (60,  30, 180, 580, (210, 40, 40, 215)),    # red — far left
        (270, 60, 390, 570, (235, 200, 0, 205)),     # yellow
        (480, 25, 600, 580, (30,  100, 215, 215)),   # blue — centre
        (710, 55, 830, 570, (210, 40, 40, 190)),     # red — right-centre
        (950, 30, 1070, 580, (30, 100, 215, 200)),   # blue — far right
    ]
    for x0, y0, x1, y1, col in columns:
        cl = layer()
        cd = ImageDraw.Draw(cl)
        cd.rectangle([(x0, y0), (x1, y1)], fill=col, outline=(0, 0, 0, 255), width=6)
        # Metallic highlight strip
        cd.rectangle([(x0 + 7, y0 + 8), (x0 + 20, y1 - 8)], fill=(255, 255, 255, 50))
        base = comp(base, cl)

    # 3. Three horizontal pipes — data-flow bands connecting the columns
    pipes = [
        (0, 150, W, 182, (255, 255, 255, 135)),   # white — top band
        (0, 310, W, 342, (210, 40, 40, 150)),      # red — mid band
        (0, 465, W, 492, (235, 200, 0, 140)),      # yellow — lower band
    ]
    for x0, y0, x1, y1, col in pipes:
        pl = layer()
        pd = ImageDraw.Draw(pl)
        pd.rectangle([(x0, y0), (x1, y1)], fill=col, outline=(0, 0, 0, 190), width=3)
        base = comp(base, pl)

    # 4. Large industrial gear disc — Léger's signature mechanical circle (upper right)
    dl = layer()
    dd = ImageDraw.Draw(dl)
    cx, cy, R = 970, 190, 185
    dd.ellipse([(cx - R, cy - R), (cx + R, cy + R)],
               fill=(30, 100, 215, 70), outline=(30, 100, 215, 230), width=10)
    dd.ellipse([(cx - R + 35, cy - R + 35), (cx + R - 35, cy + R - 35)],
               fill=(0, 0, 0, 0), outline=(235, 200, 0, 170), width=5)
    for ang in range(0, 360, 40):
        rad = math.radians(ang)
        ex = cx + int((R - 10) * math.cos(rad))
        ey = cy + int((R - 10) * math.sin(rad))
        dd.line([(cx, cy), (ex, ey)], fill=(255, 255, 255, 80), width=3)
    base = comp(base, dl)

    # 5. Smaller accent gear — lower left
    al = layer()
    ad = ImageDraw.Draw(al)
    ax, ay, AR = 155, 460, 110
    ad.ellipse([(ax - AR, ay - AR), (ax + AR, ay + AR)],
               fill=(210, 40, 40, 60), outline=(210, 40, 40, 200), width=7)
    ad.ellipse([(ax - AR + 25, ay - AR + 25), (ax + AR - 25, ay + AR - 25)],
               fill=(0, 0, 0, 0), outline=(255, 255, 255, 100), width=4)
    for ang in range(0, 360, 60):
        rad = math.radians(ang)
        ex = ax + int((AR - 8) * math.cos(rad))
        ey = ay + int((AR - 8) * math.sin(rad))
        ad.line([(ax, ay), (ex, ey)], fill=(255, 255, 255, 65), width=2)
    base = comp(base, al)

    # 6. Rivet dots at pipe-column intersections — Léger's industrial texture
    bl = layer()
    bd = ImageDraw.Draw(bl)
    rivet_xs = [60, 180, 270, 390, 480, 600, 710, 830, 950, 1070]
    rivet_ys = [150, 310, 465]
    for rx in rivet_xs:
        for ry in rivet_ys:
            r = 9
            bd.ellipse([(rx - r, ry - r), (rx + r, ry + r)],
                       fill=(220, 215, 200, 195), outline=(0, 0, 0, 215), width=3)
    base = comp(base, bl)

    return base


def img_rothko_20261108():
    """Mark Rothko Colour Field style — IPO anticipation and agent dreaming theme.
    Three luminous soft-edged horizontal bands: deep amber-gold at the top (IPO
    anticipation, capital momentum), a rich indigo-violet centre (the dreaming
    depth, memory consolidation), and a warm dark-crimson base (foundational
    compute infrastructure). Hazy glowing edges between bands evoke Rothko's
    characteristic luminosity. Fine scatter of radiant motes drifts across
    the surface, suggesting tokens and data points resolving into meaning."""

    # ── Band colours ────────────────────────────────────────────────────────
    # Top band — amber/gold: IPO, capital, anticipation
    TOP_COL    = (148, 82, 18)
    TOP_GLOW   = (220, 155, 60)
    # Mid band — indigo/violet: Dreaming, memory depth
    MID_COL    = (28, 18, 90)
    MID_GLOW   = (100, 68, 200)
    # Bottom band — dark crimson: compute foundation, infrastructure
    BOT_COL    = (88, 12, 28)
    BOT_GLOW   = (200, 55, 80)

    base = Image.new("RGB", (W, H), (8, 6, 12))
    draw = ImageDraw.Draw(base)

    # 1. Top amber band — y 0..250
    for y in range(0, 260):
        t = y / 260.0
        r = int(TOP_COL[0] + (TOP_GLOW[0] - TOP_COL[0]) * (1 - t) * 0.85)
        g = int(TOP_COL[1] + (TOP_GLOW[1] - TOP_COL[1]) * (1 - t) * 0.85)
        b = int(TOP_COL[2] + (TOP_GLOW[2] - TOP_COL[2]) * (1 - t) * 0.85)
        draw.rectangle([(0, y), (W, y)], fill=(r, g, b))

    # 2. Mid indigo band — y 220..420
    for y in range(220, 430):
        # peaks in brightness at centre ~y=320
        t = abs(y - 325) / 110.0
        glow = max(0.0, 1.0 - t)
        r = int(MID_COL[0] + (MID_GLOW[0] - MID_COL[0]) * glow * 0.9)
        g = int(MID_COL[1] + (MID_GLOW[1] - MID_COL[1]) * glow * 0.9)
        b = int(MID_COL[2] + (MID_GLOW[2] - MID_COL[2]) * glow * 0.9)
        draw.rectangle([(0, y), (W, y)], fill=(r, g, b))

    # 3. Bottom crimson band — y 400..630
    for y in range(400, H):
        t = (y - 400) / (H - 400)
        r = int(BOT_GLOW[0] + (BOT_COL[0] - BOT_GLOW[0]) * t * 0.8)
        g = int(BOT_GLOW[1] + (BOT_COL[1] - BOT_GLOW[1]) * t * 0.8)
        b = int(BOT_GLOW[2] + (BOT_COL[2] - BOT_GLOW[2]) * t * 0.8)
        draw.rectangle([(0, y), (W, y)], fill=(r, g, b))

    # 4. Soft luminous edge between top and mid bands (~y=250) — amber glow bleeds down
    el1 = layer()
    ed1 = ImageDraw.Draw(el1)
    for dy in range(40):
        alpha = int(120 * (1 - dy / 40.0) ** 2)
        ed1.rectangle([(0, 250 + dy), (W, 251 + dy)], fill=(220, 150, 50, alpha))
    base = comp(base, el1)

    # 5. Soft luminous edge between mid and bottom bands (~y=415) — violet lifts into crimson
    el2 = layer()
    ed2 = ImageDraw.Draw(el2)
    for dy in range(40):
        alpha = int(100 * (1 - dy / 40.0) ** 2)
        ed2.rectangle([(0, 415 + dy), (W, 416 + dy)], fill=(130, 60, 180, alpha))
    base = comp(base, el2)

    # 6. Fine luminous mote scatter — tokens resolving into meaning
    ml = layer()
    md = ImageDraw.Draw(ml)
    mote_palettes = [
        (255, 220, 110),   # gold — top zone
        (140, 100, 255),   # violet — mid zone
        (255, 90,  110),   # rose — bottom zone
        (255, 255, 220),   # near-white — crossing zones
    ]
    for _ in range(900):
        mx = rng.randint(0, W)
        my = rng.randint(0, H)
        mr = rng.randint(1, 4)
        col = rng.choice(mote_palettes)
        alpha = rng.randint(30, 140)
        md.ellipse([(mx-mr, my-mr), (mx+mr, my+mr)],
                   fill=(col[0], col[1], col[2], alpha))
    base = comp(base, ml)

    # 7. Faint horizontal texture lines — Rothko's canvas grain
    tl = layer()
    td = ImageDraw.Draw(tl)
    for y in range(0, H, rng.randint(3, 8)):
        alpha = rng.randint(4, 18)
        td.line([(0, y), (W, y)], fill=(255, 255, 255, alpha), width=1)
    base = comp(base, tl)

    return base


def img_balla_20261109():
    """Giacomo Balla Futurist style — power infrastructure, enterprise velocity, IPO momentum."""
    base = Image.new("RGB", (W, H), (8, 6, 14))  # near-black bg

    # 1. Radiating force-planes from lower-left VP — industrial energy burst
    vp_x, vp_y = -80, H + 60   # vanishing point: off lower-left
    ray_colours = [
        (220, 60, 20, 180),    # hot orange-red — combustion
        (255, 180, 0, 160),    # amber — electrical charge
        (60, 160, 240, 150),   # electric blue — data current
        (255, 240, 60, 130),   # yellow — voltage
        (200, 30, 80, 140),    # crimson — power grid
        (80, 230, 160, 120),   # green — financial pulse
        (240, 100, 220, 110),  # violet — IPO energy
    ]
    for i, col in enumerate(ray_colours):
        angle = math.radians(-15 + i * 28)
        far_x = vp_x + int(math.cos(angle) * 2200)
        far_y = vp_y + int(math.sin(angle) * 2200)
        # Wedge — draw 3 overlapping lines of decreasing alpha for plane feel
        for width, alpha_mul in [(38, 1.0), (22, 0.6), (10, 0.3)]:
            pl = layer()
            pd = ImageDraw.Draw(pl)
            a = int(col[3] * alpha_mul)
            pd.line([(vp_x, vp_y), (far_x, far_y)],
                    fill=(col[0], col[1], col[2], a), width=width)
            base = comp(base, pl)

    # 2. Secondary burst from upper-right — counter-thrust (IPO momentum)
    vp2_x, vp2_y = W + 100, -80
    burst2 = [
        (255, 200, 20, 140),   # gold
        (220, 80, 30, 120),    # orange
        (60, 200, 255, 110),   # cyan
        (255, 60, 120, 100),   # rose
    ]
    for i, col in enumerate(burst2):
        angle = math.radians(160 + i * 22)
        far_x = vp2_x + int(math.cos(angle) * 1800)
        far_y = vp2_y + int(math.sin(angle) * 1800)
        for width, alpha_mul in [(28, 1.0), (16, 0.55), (7, 0.25)]:
            pl = layer()
            pd = ImageDraw.Draw(pl)
            a = int(col[3] * alpha_mul)
            pd.line([(vp2_x, vp2_y), (far_x, far_y)],
                    fill=(col[0], col[1], col[2], a), width=width)
            base = comp(base, pl)

    # 3. Motion-arc lines — Balla's signature speed curves (concentric arcs)
    al = layer()
    ad = ImageDraw.Draw(al)
    arc_cx, arc_cy = W // 2 + 80, H // 2 - 40
    for r in range(80, 420, 55):
        col_idx = (r // 55) % len(ray_colours)
        col = ray_colours[col_idx]
        ad.arc([(arc_cx - r, arc_cy - r), (arc_cx + r, arc_cy + r)],
               start=200, end=340,
               fill=(col[0], col[1], col[2], 100), width=4)
    base = comp(base, al)

    # 4. Central energy node — generator core (bright concentric rings)
    nl = layer()
    nd = ImageDraw.Draw(nl)
    nx, ny = W // 2 + 60, H // 2 - 20
    for r, col, alpha in [
        (95,  (255, 220, 80),  180),
        (68,  (255, 160, 20),  200),
        (44,  (255, 240, 140), 220),
        (22,  (255, 255, 220), 240),
        (8,   (255, 255, 255), 255),
    ]:
        nd.ellipse([(nx - r, ny - r), (nx + r, ny + r)],
                   fill=(col[0], col[1], col[2], alpha),
                   outline=(0, 0, 0, 180), width=2)
    base = comp(base, nl)

    # 5. Kinetic particle scatter — tokens and watts in motion
    pl2 = layer()
    pd2 = ImageDraw.Draw(pl2)
    particle_cols = [
        (255, 200, 60), (60, 200, 255), (220, 60, 20),
        (255, 80, 150), (80, 230, 140), (255, 255, 180),
    ]
    for _ in range(1600):
        px = rng.randint(0, W)
        py = rng.randint(0, H)
        pr = rng.randint(1, 5)
        col = rng.choice(particle_cols)
        alpha = rng.randint(25, 130)
        pd2.ellipse([(px - pr, py - pr), (px + pr, py + pr)],
                    fill=(col[0], col[1], col[2], alpha))
    base = comp(base, pl2)

    return base


def img_balla_20261118():
    """Giacomo Balla Futurist style — IPO pricing night, historic market moment.
    Near-black background. Radiating force-planes burst from a vanishing point
    at the upper-right (the Nasdaq bell), sweeping left and downward in gold,
    white, electric-blue and crimson. Concentric speed arcs curve across the
    lower half. A dense particle scatter fills the field with kinetic energy.
    """
    base = Image.new("RGB", (W, H), (6, 4, 10))  # near-black ground

    # 1. Primary burst from upper-right VP — the IPO pricing announcement
    vp_x, vp_y = W + 60, -40  # off upper-right corner
    ray_colours = [
        (255, 200, 20,  200),  # gold — market value
        (255, 255, 180, 170),  # pale yellow — exchange floor lights
        (40,  160, 255, 170),  # electric blue — data ticker
        (220, 50,  30,  160),  # hot red — price surge
        (200, 240, 60,  140),  # chartreuse — oversubscription energy
        (255, 100, 180, 130),  # rose — celebration
        (60,  220, 180, 120),  # teal — tech sector
    ]
    for i, col in enumerate(ray_colours):
        angle = math.radians(145 + i * 25)
        far_x = vp_x + int(math.cos(angle) * 2000)
        far_y = vp_y + int(math.sin(angle) * 2000)
        for width, alpha_mul in [(42, 1.0), (26, 0.60), (12, 0.28)]:
            pl = layer()
            pd = ImageDraw.Draw(pl)
            a = int(col[3] * alpha_mul)
            pd.line([(vp_x, vp_y), (far_x, far_y)],
                    fill=(col[0], col[1], col[2], a), width=width)
            base = comp(base, pl)

    # 2. Secondary counter-burst from lower-left — market demand wave
    vp2_x, vp2_y = -60, H + 40
    burst2 = [
        (255, 180, 10,  150),  # amber
        (220, 70,  20,  130),  # orange-red
        (60,  180, 255, 110),  # blue
        (255, 240, 100, 100),  # yellow
    ]
    for i, col in enumerate(burst2):
        angle = math.radians(-30 + i * 24)
        far_x = vp2_x + int(math.cos(angle) * 1800)
        far_y = vp2_y + int(math.sin(angle) * 1800)
        for width, alpha_mul in [(32, 1.0), (18, 0.55), (8, 0.25)]:
            pl = layer()
            pd = ImageDraw.Draw(pl)
            a = int(col[3] * alpha_mul)
            pd.line([(vp2_x, vp2_y), (far_x, far_y)],
                    fill=(col[0], col[1], col[2], a), width=width)
            base = comp(base, pl)

    # 3. Concentric speed arcs — Balla's motion signature, centred mid-frame
    al = layer()
    ad = ImageDraw.Draw(al)
    arc_cx, arc_cy = W // 2 - 40, H // 2 + 20
    for r in range(90, 480, 60):
        col_idx = (r // 60) % len(ray_colours)
        col = ray_colours[col_idx]
        ad.arc([(arc_cx - r, arc_cy - r), (arc_cx + r, arc_cy + r)],
               start=210, end=350,
               fill=(col[0], col[1], col[2], 110), width=4)
    base = comp(base, al)

    # 4. Bright gold flash at VP origin — the bell rings
    fl = layer()
    fd = ImageDraw.Draw(fl)
    for r, a in [(90, 30), (60, 55), (38, 90), (20, 160), (9, 230)]:
        fd.ellipse([(vp_x - r, vp_y - r), (vp_x + r, vp_y + r)],
                   fill=(255, 230, 60, a))
    base = comp(base, fl)

    # 5. Kinetic particle scatter — market data points in motion
    pl2 = layer()
    pd2 = ImageDraw.Draw(pl2)
    particle_cols = [
        (255, 200, 20), (60, 200, 255), (220, 50, 30),
        (200, 240, 60), (255, 100, 180), (255, 255, 200),
    ]
    for _ in range(1800):
        px = rng.randint(0, W)
        py = rng.randint(0, H)
        pr = rng.randint(1, 4)
        col = rng.choice(particle_cols)
        alpha = rng.randint(20, 110)
        pd2.ellipse([(px - pr, py - pr), (px + pr, py + pr)],
                    fill=(col[0], col[1], col[2], alpha))
    base = comp(base, pl2)

    return base


def img_klimt_20261110():
    """Gustav Klimt — near-black velvet bg, golden orbital rings radiating from
    a luminous model-launch core, interlocking spiral fragments, ruby velocity
    arcs for fast-mode speed, teal cognition nodes — New Frontiers theme."""
    import math as _math
    base = Image.new("RGB", (W, H), (8, 4, 16))  # near-black deep velvet bg

    # 1. Central luminous launch core — the new model emerges
    glow_l = layer()
    gd = ImageDraw.Draw(glow_l)
    cx, cy = W // 2, H // 2
    for r, a in [(360, 12), (280, 20), (200, 32), (130, 44), (75, 50), (38, 44)]:
        gd.ellipse([(cx - r, cy - r), (cx + r, cy + r)], fill=(190, 148, 28, a))
    base = comp(base, glow_l)

    # 2. Five concentric gold orbital rings — model capability bands
    ring_l = layer()
    rd = ImageDraw.Draw(ring_l)
    for band_r, alpha in [(310, 55), (245, 70), (185, 80), (130, 90), (80, 85)]:
        rd.ellipse([(cx - band_r, cy - band_r), (cx + band_r, cy + band_r)],
                   outline=(212, 172, 48, alpha), width=rng.randint(2, 4))
    base = comp(base, ring_l)

    # 3. 16 cognition nodes arranged on the 245-radius ring, teal glow
    teal_l = layer()
    td = ImageDraw.Draw(teal_l)
    node_r = 245
    n_nodes = 16
    nodes = [
        (int(cx + node_r * _math.cos(_math.radians(360 * i / n_nodes))),
         int(cy + node_r * _math.sin(_math.radians(360 * i / n_nodes))))
        for i in range(n_nodes)
    ]
    for nx, ny in nodes:
        for nr in range(6, 28, 7):
            td.ellipse([(nx - nr, ny - nr), (nx + nr, ny + nr)],
                       outline=(32, 155, 140, rng.randint(60, 130)), width=rng.randint(1, 3))
    # Central teal seal for the core
    for nr in range(10, 60, 14):
        td.ellipse([(cx - nr, cy - nr), (cx + nr, cy + nr)],
                   outline=(40, 170, 155, rng.randint(55, 120)), width=rng.randint(2, 4))
    base = comp(base, teal_l)

    # 4. Gold lattice spokes from centre to each node — Klimt web structure
    web_l = layer()
    wd = ImageDraw.Draw(web_l)
    for nx, ny in nodes:
        alpha = rng.randint(35, 90)
        wd.line([(cx, cy), (nx, ny)], fill=(205, 165, 44, alpha), width=rng.randint(1, 2))
    # Cross-links between adjacent nodes
    for i in range(n_nodes):
        nx1, ny1 = nodes[i]
        nx2, ny2 = nodes[(i + 1) % n_nodes]
        wd.line([(nx1, ny1), (nx2, ny2)], fill=(190, 155, 38, rng.randint(28, 70)), width=1)
    base = comp(base, web_l)

    # 5. Ruby velocity arcs — fast mode speed lines sweeping diagonally
    ruby_l = layer()
    rbd = ImageDraw.Draw(ruby_l)
    arc_colours = [(180, 32, 48), (200, 48, 60), (165, 28, 42), (220, 56, 72)]
    for i in range(14):
        arc_cx = rng.randint(cx - 220, cx + 220)
        arc_cy = rng.randint(cy - 180, cy + 180)
        arc_r  = rng.randint(55, 180)
        start_a = rng.randint(0, 360)
        span    = rng.randint(28, 90)
        col = arc_colours[rng.randint(0, len(arc_colours) - 1)]
        rbd.arc([(arc_cx - arc_r, arc_cy - arc_r), (arc_cx + arc_r, arc_cy + arc_r)],
                start=start_a, end=start_a + span,
                fill=(col[0], col[1], col[2], rng.randint(55, 115)), width=rng.randint(2, 5))
    base = comp(base, ruby_l)

    # 6. Dense Klimt mosaic fragments — small gold/rust/teal polygons scattered
    mosaic_l = layer()
    md = ImageDraw.Draw(mosaic_l)
    palette = [
        (218, 178, 56), (200, 158, 42), (236, 204, 88),
        (176, 138, 36), (158, 118, 28), (246, 218, 108),
        (28, 148, 136),  (42, 165, 150),
        (155, 42, 58),   (175, 56, 72),
    ]
    for _ in range(380):
        mx = rng.randint(0, W)
        my = rng.randint(0, H)
        mw = rng.randint(4, 18)
        mh = rng.randint(4, 14)
        angle = rng.randint(0, 180)
        col = palette[rng.randint(0, len(palette) - 1)]
        alpha = rng.randint(28, 80)
        cosA = _math.cos(_math.radians(angle))
        sinA = _math.sin(_math.radians(angle))
        pts = [
            (mx + cosA * mw - sinA * mh, my + sinA * mw + cosA * mh),
            (mx - cosA * mw - sinA * mh, my - sinA * mw + cosA * mh),
            (mx - cosA * mw + sinA * mh, my - sinA * mw - cosA * mh),
            (mx + cosA * mw + sinA * mh, my + sinA * mw - cosA * mh),
        ]
        md.polygon(pts, fill=(col[0], col[1], col[2], alpha))
    base = comp(base, mosaic_l)

    # 7. Spiral arms unwinding from centre — Klimt golden coils
    spiral_l = layer()
    sd = ImageDraw.Draw(spiral_l)
    for arm in range(4):
        base_angle = 90 * arm
        pts = []
        for step in range(180):
            theta = _math.radians(base_angle + step * 2.2)
            radius = 12 + step * 1.55
            if radius > 290:
                break
            pts.append((int(cx + radius * _math.cos(theta)),
                         int(cy + radius * _math.sin(theta))))
        for k in range(len(pts) - 1):
            alpha = int(28 + (k / max(len(pts), 1)) * 60)
            sd.line([pts[k], pts[k + 1]], fill=(220, 180, 52, alpha), width=rng.randint(1, 2))
    base = comp(base, spiral_l)

    return base


def img_klee_20261111():
    """Paul Klee colour-cell grid — Claude Cowork Suite launch: interconnected
    productivity cells (Meetings, Whiteboards, Sheets, Data) in warm amber,
    teal, violet, and green zones with white hub nodes."""
    import math as _math
    base = Image.new("RGB", (W, H), (12, 15, 28))
    draw = ImageDraw.Draw(base)

    # 1. Klee-style colour-cell grid — four zone palette transitions
    cell_w, cell_h = 80, 65
    cols_n = _math.ceil(W / cell_w) + 1
    rows_n = _math.ceil(H / cell_h) + 1

    amber_p  = [(195, 110, 30), (220, 140, 50), (240, 160, 60),
                (200, 120, 40), (215, 150, 55), (185, 100, 28)]
    teal_p   = [(25,  110, 120), (40, 140, 155), (55, 160, 175),
                (30,  125, 135), (50, 150, 165), (20,  95, 108)]
    violet_p = [(100,  55, 160), (125,  70, 190), (145,  85, 210),
                (110,  60, 175), (130,  80, 200), (90,   48, 148)]
    green_p  = [(40,  140,  70), (55, 165,  90), (70, 185, 110),
                (45,  150,  80), (65, 175, 100), (35, 125,  60)]

    for row in range(rows_n):
        y0 = row * cell_h
        for col in range(cols_n):
            x0 = col * cell_w
            x_frac = (x0 + cell_w / 2) / W
            if x_frac < 0.25:
                palette = amber_p
            elif x_frac < 0.50:
                palette = teal_p
            elif x_frac < 0.75:
                palette = violet_p
            else:
                palette = green_p
            idx = (row * 3 + col * 7) % len(palette)
            bc = palette[idx]
            r = max(0, min(255, bc[0] + rng.randint(-18, 18)))
            g = max(0, min(255, bc[1] + rng.randint(-18, 18)))
            b = max(0, min(255, bc[2] + rng.randint(-18, 18)))
            draw.rectangle([(x0, y0), (x0 + cell_w - 2, y0 + cell_h - 2)],
                           fill=(r, g, b))

    # 2. Dark Klee grid lines
    for col in range(cols_n + 1):
        draw.line([(col * cell_w, 0), (col * cell_w, H)],
                  fill=(6, 8, 18), width=2)
    for row in range(rows_n + 1):
        draw.line([(0, row * cell_h), (W, row * cell_h)],
                  fill=(6, 8, 18), width=2)

    # 3. White hub nodes at grid intersections — the four Cowork tools + connectors
    hub_positions = [
        (160, 130), (400, 130), (640, 130), (880, 130), (1120, 130),
        (80,  260), (320, 260), (560, 260), (800, 260), (1040, 260),
        (160, 390), (400, 390), (640, 390), (880, 390), (1120, 390),
        (80,  520), (320, 520), (560, 520), (800, 520), (1040, 520),
    ]
    for nx, ny in hub_positions:
        r_n = rng.randint(10, 20)
        nl = layer()
        nd = ImageDraw.Draw(nl)
        nd.ellipse([(nx - r_n, ny - r_n), (nx + r_n, ny + r_n)],
                   fill=(255, 255, 255, 195), outline=(220, 220, 220, 140), width=2)
        base = comp(base, nl)

    # 4. Connection lines between adjacent hub nodes (tool inter-links)
    connections = [
        (0, 1), (1, 2), (2, 3), (3, 4),
        (5, 6), (6, 7), (7, 8), (8, 9),
        (10, 11), (11, 12), (12, 13), (13, 14),
        (15, 16), (16, 17), (17, 18), (18, 19),
        (0, 5),  (1, 6),  (2, 7),  (3, 8),  (4, 9),
        (5, 10), (6, 11), (7, 12), (8, 13), (9, 14),
        (10, 15), (11, 16), (12, 17), (13, 18), (14, 19),
        (1, 7), (2, 8), (6, 12), (7, 13), (11, 17), (12, 18),
    ]
    cl = layer()
    cd = ImageDraw.Draw(cl)
    for a, b_i in connections:
        if a < len(hub_positions) and b_i < len(hub_positions):
            cd.line([hub_positions[a], hub_positions[b_i]],
                    fill=(255, 255, 255, 48), width=1)
    base = comp(base, cl)

    return base


def img_franz_marc_20261112():
    """Franz Marc jewel-tone style — AI safety policy and model welfare:
    rich cobalt background, stylised protective animal forms in emerald and
    amber, golden halos, forest-green geometric framing shapes."""
    import math as _math
    base = Image.new("RGB", (W, H), (18, 32, 95))   # deep cobalt blue

    # 1. Textured cobalt bg — subtle darker/lighter cobalt wash patches
    tex_l = layer()
    td = ImageDraw.Draw(tex_l)
    for _ in range(55):
        tx = rng.randint(0, W)
        ty = rng.randint(0, H)
        tr = rng.randint(60, 220)
        alpha = rng.randint(10, 36)
        col = (rng.randint(10, 38), rng.randint(28, 60), rng.randint(100, 155))
        td.ellipse([(tx - tr, ty - tr), (tx + tr, ty + tr)],
                   fill=(col[0], col[1], col[2], alpha))
    base = comp(base, tex_l)

    # 2. Forest-green geometric framing arcs — Franz Marc's nature geometry
    arc_l = layer()
    ad = ImageDraw.Draw(arc_l)
    green_shades = [
        (28, 118, 72), (38, 148, 92), (22, 96, 58),
        (50, 165, 105), (18, 82, 50), (60, 180, 115),
    ]
    for i in range(14):
        cx = rng.randint(0, W)
        cy = rng.randint(0, H)
        r  = rng.randint(80, 320)
        sa = rng.randint(0, 360)
        ea = sa + rng.randint(45, 160)
        col = green_shades[i % len(green_shades)]
        alpha = rng.randint(55, 115)
        w = rng.randint(3, 9)
        ad.arc([(cx - r, cy - r), (cx + r, cy + r)],
               start=sa, end=ea,
               fill=(col[0], col[1], col[2], alpha), width=w)
    base = comp(base, arc_l)

    # 3. Large stylised stag form (central protective figure) — emerald body
    stag_l = layer()
    sd = ImageDraw.Draw(stag_l)
    # Body — large rounded emerald ellipse, slightly tilted
    bx, by = 540, 290
    sd.ellipse([(bx - 170, by - 100), (bx + 170, by + 100)],
               fill=(30, 142, 88, 185))
    # Head — smaller circle, upper right
    hx, hy = bx + 155, by - 115
    sd.ellipse([(hx - 65, hy - 65), (hx + 65, hy + 65)],
               fill=(34, 155, 95, 190))
    # Neck connecting body to head
    sd.polygon([
        (bx + 95, by - 60), (bx + 115, by - 85),
        (hx - 48, hy + 42), (hx - 65, hy + 20),
    ], fill=(32, 148, 90, 175))
    # Antler left
    ax1, ay1 = hx - 18, hy - 60
    sd.line([(ax1, ay1), (ax1 - 38, ay1 - 72)],
            fill=(22, 108, 65, 200), width=8)
    sd.line([(ax1 - 20, ay1 - 38), (ax1 - 58, ay1 - 60)],
            fill=(22, 108, 65, 185), width=6)
    # Antler right
    ax2, ay2 = hx + 18, hy - 55
    sd.line([(ax2, ay2), (ax2 + 42, ay2 - 68)],
            fill=(22, 108, 65, 200), width=8)
    sd.line([(ax2 + 22, ay2 - 35), (ax2 + 60, ay2 - 55)],
            fill=(22, 108, 65, 185), width=6)
    # Four amber legs
    for lx in [bx - 115, bx - 48, bx + 48, bx + 115]:
        sd.line([(lx, by + 85), (lx + rng.randint(-8, 8), by + 175)],
                fill=(195, 128, 32, 165), width=10)
    base = comp(base, stag_l)

    # 4. Golden halo / protective ring around the stag — safety aura
    halo_l = layer()
    hd = ImageDraw.Draw(halo_l)
    for radius, alpha in [(230, 22), (210, 32), (192, 42), (175, 52), (160, 38)]:
        hd.ellipse([(bx - radius, by - radius), (bx + radius, by + radius)],
                   outline=(212, 172, 48, alpha), width=rng.randint(3, 7))
    base = comp(base, halo_l)

    # 5. Secondary figure: small fox form lower-left — amber and rust
    fox_l = layer()
    fd = ImageDraw.Draw(fox_l)
    fx, fy = 195, 445
    # Fox body
    fd.ellipse([(fx - 72, fy - 42), (fx + 72, fy + 42)],
               fill=(195, 95, 28, 178))
    # Fox head
    fd.ellipse([(fx + 52, fy - 60), (fx + 115, fy + 5)],
               fill=(210, 110, 35, 182))
    # Bushy tail
    fd.ellipse([(fx - 148, fy - 28), (fx - 55, fy + 48)],
               fill=(188, 82, 22, 160))
    fd.ellipse([(fx - 142, fy - 20), (fx - 68, fy + 38)],
               fill=(240, 230, 220, 90))
    base = comp(base, fox_l)

    # 6. Scattered amber leaf-like shapes — Franz Marc's nature fragments
    leaf_l = layer()
    ld = ImageDraw.Draw(leaf_l)
    amber_tones = [
        (220, 160, 42), (200, 138, 32), (235, 178, 55),
        (175, 115, 25), (245, 195, 72),
    ]
    for _ in range(42):
        lx = rng.randint(0, W)
        ly = rng.randint(0, H)
        lw = rng.randint(12, 48)
        lh = rng.randint(6, 24)
        angle = rng.randint(0, 180)
        col = amber_tones[rng.randint(0, len(amber_tones) - 1)]
        alpha = rng.randint(38, 95)
        cosA = _math.cos(_math.radians(angle))
        sinA = _math.sin(_math.radians(angle))
        pts = [
            (lx + cosA * lw, ly + sinA * lw),
            (lx - sinA * lh, ly + cosA * lh),
            (lx - cosA * lw, ly - sinA * lw),
            (lx + sinA * lh, ly - cosA * lh),
        ]
        ld.polygon(pts, fill=(col[0], col[1], col[2], alpha))
    base = comp(base, leaf_l)

    # 7. Jewel-tone accent dots scattered — emerald, cobalt, amber
    dot_l = layer()
    dd = ImageDraw.Draw(dot_l)
    dot_palette = [
        (38, 165, 105), (48, 185, 120),   # emerald
        (22, 68, 180),  (38, 90, 210),    # cobalt
        (218, 165, 42), (235, 185, 60),   # amber
        (155, 32, 72),  (175, 48, 90),    # ruby
    ]
    for _ in range(90):
        dx = rng.randint(0, W)
        dy = rng.randint(0, H)
        dr = rng.randint(3, 10)
        col = dot_palette[rng.randint(0, len(dot_palette) - 1)]
        alpha = rng.randint(80, 185)
        dd.ellipse([(dx - dr, dy - dr), (dx + dr, dy + dr)],
                   fill=(col[0], col[1], col[2], alpha))
    base = comp(base, dot_l)

    return base


def img_delaunay_20261113():
    """Robert Delaunay Orphism style — Claude Meetings signals, cross-platform communication theme.
    Deep near-black bg, four large overlapping spectral-ring disc stacks representing
    meeting streams and IPO signal channels, arc connectors linking focal nodes,
    scattered satellite discs and data-dot texture."""
    base = Image.new("RGB", (W, H), (8, 10, 25))  # deep near-black bg

    # 1. Four large spectral disc stacks — meetings + signals + IPO channels
    disc_defs = [
        (280, 320, 240,  0),   # A — warm red→yellow (meetings/calls)
        (870, 290, 220, 140),  # B — green→blue (IPO signal)
        (590, 155, 190, 250),  # C — violet→orange (code mode)
        (680, 490, 175,  60),  # D — yellow→cyan (platform)
    ]
    for cx, cy, max_r, h0 in disc_defs:
        dl = layer()
        dd = ImageDraw.Draw(dl)
        n_rings = 12
        for i in range(n_rings, 0, -1):
            r = int(max_r * i / n_rings)
            hue = (h0 + (n_rings - i) * 28) % 360
            h_i = hue / 60.0
            f = h_i - int(h_i)
            v, s = 220, 0.87
            p = int(v * (1 - s))
            q = int(v * (1 - s * f))
            t = int(v * (1 - s * (1 - f)))
            hi = int(h_i) % 6
            rgb_map = [(v, t, p), (q, v, p), (p, v, t), (p, q, v), (t, p, v), (v, p, q)]
            r_, g_, b_ = rgb_map[hi]
            alpha = 45 + int(45 * (1 - i / n_rings))
            dd.ellipse([(cx - r, cy - r), (cx + r, cy + r)], fill=(r_, g_, b_, alpha))
        base = comp(base, dl)

    # 2. White luminous node circles at disc centres
    nl = layer()
    nd = ImageDraw.Draw(nl)
    for cx, cy, _, _ in disc_defs:
        nd.ellipse([(cx - 22, cy - 22), (cx + 22, cy + 22)], fill=(255, 255, 255, 220))
        nd.ellipse([(cx - 10, cy - 10), (cx + 10, cy + 10)], fill=(8, 10, 25, 255))
    base = comp(base, nl)

    # 3. Arc connectors — linking the four disc nodes
    acl = layer()
    acd = ImageDraw.Draw(acl)
    acd.arc([(180, 230), (990, 500)], start=200, end=355, fill=(255, 240, 160, 70), width=3)
    acd.arc([(60,  40),  (700, 440)], start=310, end=  10, fill=(180, 225, 255, 60), width=2)
    acd.arc([(480,  10), (1050, 420)], start=150, end=250, fill=(210, 255, 195, 55), width=2)
    acd.arc([(350, 300), (900, 590)], start=185, end=360, fill=(255, 190, 220, 50), width=2)
    base = comp(base, acl)

    # 4. Satellite accent discs — small secondary rings at canvas corners and edges
    sal = layer()
    sad = ImageDraw.Draw(sal)
    accents = [
        (100,  80, 60,  45),   # top-left — warm disc
        (1100, 95, 70, 300),   # top-right — violet disc
        (160, 555, 52,  30),   # bottom-left — red-orange
        (1050, 510, 65, 185),  # bottom-right — teal
        (560,  525, 48, 110),  # bottom-centre — yellow-green
        (990,  420, 40, 220),  # mid-right — indigo
    ]
    for ax, ay, ar, ah in accents:
        for i in range(5, 0, -1):
            r = int(ar * i / 5)
            hue = (ah + i * 28) % 360
            h_i = hue / 60.0
            f = h_i - int(h_i)
            v, s = 205, 0.80
            p = int(v * (1 - s))
            q = int(v * (1 - s * f))
            t = int(v * (1 - s * (1 - f)))
            hi = int(h_i) % 6
            rgb_map = [(v, t, p), (q, v, p), (p, v, t), (p, q, v), (t, p, v), (v, p, q)]
            r_, g_, b_ = rgb_map[hi]
            sad.ellipse([(ax - r, ay - r), (ax + r, ay + r)], fill=(r_, g_, b_, 42))
    base = comp(base, sal)

    # 5. Fine dot scatter — signal density texture across the full canvas
    dotl = layer()
    dotd = ImageDraw.Draw(dotl)
    dot_cols = [(255, 205, 60), (75, 215, 175), (215, 88, 165), (140, 200, 255), (240, 148, 32)]
    for _ in range(100):
        dx = rng.randint(0, W)
        dy = rng.randint(0, H)
        dr = rng.randint(2, 5)
        dc = dot_cols[rng.randint(0, len(dot_cols) - 1)]
        dotd.ellipse([(dx - dr, dy - dr), (dx + dr, dy + dr)], fill=(*dc, 105))
    base = comp(base, dotl)

    return base


def img_lissitzky_20261114():
    """El Lissitzky Constructivism — Cowork GA rollout and security hardening theme.
    Cream bg, solid red left panel (GA launches), bold black centre pillar
    (security/stability), right panel with concentric-square bullseye
    (the security patch target), fine measurement rules, cream diagonal slash
    cutting the red panel, and a small module endpoint marker."""
    base = Image.new("RGB", (W, H), (245, 242, 232))  # classic Lissitzky cream

    # 1. Solid red left panel — Cowork GA rollout energy
    rl = layer()
    rd = ImageDraw.Draw(rl)
    rd.rectangle([(0, 0), (500, H)], fill=(210, 25, 25, 240))
    base = comp(base, rl)

    # 2. Central black spine — security / stability pillar
    vl = layer()
    vd = ImageDraw.Draw(vl)
    vd.rectangle([(500, 0), (560, H)], fill=(15, 15, 15, 255))
    base = comp(base, vl)

    # 3. Cream diagonal slash across red panel — product launch announcement
    dl = layer()
    dd = ImageDraw.Draw(dl)
    dd.polygon([(0, 0), (320, 0), (0, 480)], fill=(245, 242, 232, 200))
    base = comp(base, dl)

    # 4. Black horizontal baseline at bottom-right panel
    bl = layer()
    bd = ImageDraw.Draw(bl)
    bd.rectangle([(560, H - 50), (W, H)], fill=(15, 15, 15, 255))
    base = comp(base, bl)

    # 5. Concentric square bullseye — security patch target (right panel centre)
    tl = layer()
    td = ImageDraw.Draw(tl)
    cx, cy = 900, 290
    for s, col in zip(
        [170, 130, 90, 50, 20],
        [(15,15,15,230),(245,242,232,255),(15,15,15,230),(210,25,25,235),(245,242,232,255)]
    ):
        td.rectangle([(cx - s, cy - s), (cx + s, cy + s)], fill=col)
    base = comp(base, tl)

    # 6. Horizontal measurement rules (right panel)
    ml = layer()
    md = ImageDraw.Draw(ml)
    for i in range(8):
        y = 55 + i * 62
        md.rectangle([(580, y), (760, y + 3)], fill=(15, 15, 15, 100))
        md.rectangle([(580, y - 2), (592, y + 5)], fill=(15, 15, 15, 160))
    base = comp(base, ml)

    # 7. Small black square module — lower-right endpoint marker
    sl = layer()
    sd = ImageDraw.Draw(sl)
    sd.rectangle([(600, 520), (680, 600)], fill=(15, 15, 15, 255))
    sd.rectangle([(618, 538), (662, 582)], fill=(245, 242, 232, 255))
    sd.rectangle([(632, 552), (648, 568)], fill=(210, 25, 25, 255))
    base = comp(base, sl)

    # 8. Thin right-side vertical rule — right margin separator
    v2l = layer()
    v2d = ImageDraw.Draw(v2l)
    v2d.rectangle([(1100, 0), (1108, H - 50)], fill=(15, 15, 15, 160))
    base = comp(base, v2l)

    return base


def img_kandinsky_20261115():
    """Wassily Kandinsky style — Boris Cherny / Claude Code profile; IPO S-1/A pricing; Claude for Teachers.
    Prussian-blue background. A large white circle centre-right represents the engineer at the
    focal point of Anthropic's IPO moment. Radiating diagonal grid lines evoke a codebase under
    construction. Three bold coloured shapes (amber triangle = IPO pricing bracket; red arc =
    education reach; teal disc = Claude Code) converge toward the circle. Scattered small white
    dots represent 2 million educator accounts. Kandinsky accents: coral slash, black arcs, vivid
    primary scatter.
    """
    base = Image.new("RGB", (W, H), (18, 34, 72))   # prussian-blue

    # 1. Diagonal grid — codebase / engineering foundation
    gl = layer()
    gd = ImageDraw.Draw(gl)
    step = 70
    lc = (255, 255, 255, 18)
    for offset in range(-H, W + H, step):
        gd.line([(offset, 0), (offset + H, H)], fill=lc, width=1)
    for offset in range(0, W + H + step, step):
        gd.line([(offset, 0), (offset - H, H)], fill=lc, width=1)
    base = comp(base, gl)

    # 2. Central white disc — the engineer, the focal human
    dl = layer()
    dd = ImageDraw.Draw(dl)
    cx, cy = 760, 290
    dd.ellipse([(cx - 180, cy - 180), (cx + 180, cy + 180)],
               fill=(255, 255, 255, 50))
    dd.ellipse([(cx - 120, cy - 120), (cx + 120, cy + 120)],
               fill=(255, 255, 255, 180))
    dd.ellipse([(cx - 50,  cy - 50),  (cx + 50,  cy + 50)],
               fill=(18, 34, 72, 220))
    dd.ellipse([(cx - 18,  cy - 18),  (cx + 18,  cy + 18)],
               fill=(255, 255, 255, 255))
    base = comp(base, dl)

    # 3. Amber triangle — IPO pricing bracket converging from upper-left
    tl = layer()
    td = ImageDraw.Draw(tl)
    td.polygon([(0, 0), (500, 0), (cx - 100, cy - 100)],
               fill=(255, 200, 20, 170))
    base = comp(base, tl)

    # 4. Red bold arc — education reach, 2M educators
    al = layer()
    ad = ImageDraw.Draw(al)
    ad.arc([(cx - 340, cy - 340), (cx + 340, cy + 340)],
           start=140, end=230, fill=(215, 38, 50, 210), width=12)
    ad.arc([(cx - 400, cy - 400), (cx + 400, cy + 400)],
           start=145, end=225, fill=(215, 38, 50, 110), width=5)
    base = comp(base, al)

    # 5. Teal filled disc — Claude Code, lower-left
    cl = layer()
    cd = ImageDraw.Draw(cl)
    cd.ellipse([(60, 340), (340, 590)],
               fill=(30, 190, 190, 200), outline=(0, 0, 0, 255), width=5)
    # Inner dark dot
    cd.ellipse([(165, 430), (235, 500)],
               fill=(18, 34, 72, 230))
    base = comp(base, cl)

    # 6. Coral diagonal slash — Kandinsky tension line
    sl = layer()
    sd = ImageDraw.Draw(sl)
    sd.line([(380, 580), (680, 20)], fill=(232, 115, 74, 230), width=7)
    base = comp(base, sl)

    # 7. Scattered educator dots — 2 million accounts
    pl = layer()
    pd = ImageDraw.Draw(pl)
    edu_pts = [
        (50, 100), (110, 60), (170, 130), (230, 85), (290, 55), (350, 110),
        (40, 200), (95, 240), (155, 190), (220, 230), (280, 170), (340, 220),
        (900, 80), (950, 50), (1010, 90), (1070, 55), (1130, 80), (1170, 120),
        (920, 180), (980, 160), (1040, 200), (1100, 170), (1150, 200),
        (60, 460), (120, 500), (180, 540), (240, 480), (300, 520),
        (500, 560), (560, 530), (620, 570), (680, 545),
        (1030, 450), (1090, 490), (1150, 460), (1170, 530),
        (430, 90), (490, 60), (550, 95), (610, 65), (670, 100),
    ]
    for (px, py) in edu_pts:
        r = rng.randint(3, 7)
        pd.ellipse([(px - r, py - r), (px + r, py + r)],
                   fill=(245, 240, 220, 190))
    base = comp(base, pl)

    # 8. Three accent arcs — Kandinsky's characteristic bold curves
    xa = layer()
    xd = ImageDraw.Draw(xa)
    xd.arc([(20, 20), (350, 350)], start=270, end=50,
           fill=(255, 215, 0, 180), width=6)
    xd.arc([(850, 380), (1180, 620)], start=180, end=310,
           fill=(30, 100, 220, 170), width=5)
    base = comp(base, xa)

    return base


def img_miro_20261116():
    """Joan Miró style — IPO market fever, AFT safety pact, Unified Enterprise launch.
    Deep-indigo sky background. Five large biomorphic blobs in primaries represent the
    converging forces: yellow = IPO oversubscription demand; red = educator safety compact;
    blue = unified enterprise rollout; green = strategic tech partners; coral = Anthropic.
    Sweeping arc lines connect the blobs (the pact, the session merge, the market flows).
    Scattered star dots evoke notifications and investor signals emerging from the dark.
    Bold black outlines on every blob — Miró's signature cartoon clarity.
    """
    base = Image.new("RGB", (W, H), (12, 8, 42))   # deep indigo

    # 1. Five biomorphic blobs — five converging forces
    bl = layer()
    bd = ImageDraw.Draw(bl)
    # Yellow blob — upper-left: IPO demand surge
    bd.ellipse([(30, 20), (350, 300)],
               fill=(240, 200, 18, 238), outline=(0, 0, 0, 255), width=6)
    bd.ellipse([(200, 220), (410, 360)],
               fill=(240, 200, 18, 150))   # organic tail
    # Red blob — upper-right: educator safety pact
    bd.ellipse([(820, 30), (1140, 310)],
               fill=(215, 38, 55, 232), outline=(0, 0, 0, 255), width=6)
    # Blue blob — lower-centre: unified enterprise session
    bd.ellipse([(380, 390), (720, 610)],
               fill=(28, 108, 210, 232), outline=(0, 0, 0, 255), width=5)
    # Green blob — upper-centre: strategic tech partners (Alphabet/Nvidia/MSFT)
    bd.ellipse([(490, 50), (730, 250)],
               fill=(42, 175, 85, 225), outline=(0, 0, 0, 255), width=4)
    # Coral blob — lower-right: Anthropic itself
    bd.ellipse([(880, 430), (1130, 610)],
               fill=(232, 115, 74, 222), outline=(0, 0, 0, 255), width=4)
    base = comp(base, bl)

    # 2. Sweeping arc lines — flows connecting forces
    al = layer()
    ad = ImageDraw.Draw(al)
    # Yellow demand arc to green partners
    ad.arc([(100, -30), (800, 320)], start=340, end=60,
           fill=(245, 242, 220, 195), width=3)
    # Red pact arc down to blue unified session
    ad.arc([(600, 100), (1100, 580)], start=100, end=200,
           fill=(245, 242, 220, 175), width=2)
    # Blue to coral return arc
    ad.arc([(300, 300), (1050, 630)], start=200, end=320,
           fill=(245, 242, 220, 145), width=2)
    base = comp(base, al)

    # 3. Thin connecting lines — signals between nodes
    ll = layer()
    ld = ImageDraw.Draw(ll)
    ld.line([(190, 160), (610, 150)],
            fill=(245, 242, 225, 190), width=3)   # demand → partners
    ld.line([(610, 150), (980, 170)],
            fill=(245, 242, 225, 165), width=2)   # partners → pact
    ld.line([(550, 500), (1010, 520)],
            fill=(245, 242, 225, 145), width=2)   # unified → coral
    ld.line([(980, 170), (1010, 520)],
            fill=(245, 242, 225, 110), width=1)   # pact → coral
    base = comp(base, ll)

    # 4. Star dots — investor signals, notifications
    sl = layer()
    sd = ImageDraw.Draw(sl)
    star_coords = [
        (25, 170), (450, 78), (640, 42), (880, 350), (1175, 290),
        (140, 520), (495, 240), (695, 505), (1090, 395), (360, 148),
        (775, 348), (1150, 530), (515, 578), (88, 338), (960, 198),
        (630, 572), (280, 32), (1025, 320), (162, 592), (750, 118),
        (520, 400), (1162, 95), (60, 462), (782, 598), (412, 318),
        (340, 390), (730, 460), (200, 390), (1060, 350), (580, 320),
    ]
    for (sx, sy) in star_coords:
        r = rng.randint(3, 7)
        sd.ellipse([(sx - r, sy - r), (sx + r, sy + r)],
                   fill=(245, 240, 220, 215))
    base = comp(base, sl)

    # 5. White Miró junction circles at node centres
    jl = layer()
    jd = ImageDraw.Draw(jl)
    for (jx, jy) in [(190, 160), (610, 150), (980, 170), (550, 500), (1010, 520)]:
        jd.ellipse([(jx - 14, jy - 14), (jx + 14, jy + 14)],
                   fill=(245, 240, 220, 232), outline=(0, 0, 0, 255), width=3)
    base = comp(base, jl)

    return base


def img_moholy_20261117():
    """László Moholy-Nagy Bauhaus style — Public Benefit Fund, Marketplace, Manufacturing.
    Off-white background. Large transparent overlapping circles in primary colours represent
    the three converging themes: public benefit (deep blue), marketplace growth (red), and
    manufacturing integration (yellow). Thin black grid lines subdivide the canvas in the
    Bauhaus constructivist manner. Semi-transparent rectangles in secondary hues bridge the
    circles. Small black dots mark structural intersections. The palette is restrained —
    clarity and transparency over decoration.
    """
    base = Image.new("RGB", (W, H), (242, 240, 232))   # warm off-white Bauhaus ground

    # 1. Large overlapping transparent circles — primary colour planes
    cl = layer()
    cd = ImageDraw.Draw(cl)
    # Deep blue circle — public benefit / trust
    cd.ellipse([(60, 40), (520, 500)], fill=(28, 72, 180, 70))
    # Red circle — marketplace growth
    cd.ellipse([(420, 80), (860, 530)], fill=(196, 32, 42, 65))
    # Yellow circle — manufacturing / industry
    cd.ellipse([(700, 110), (1150, 570)], fill=(220, 176, 10, 72))
    # Secondary overlap zones (teal intersection of blue+yellow)
    cd.ellipse([(580, 200), (780, 420)], fill=(18, 140, 130, 48))
    base = comp(base, cl)

    # 2. Thin black Bauhaus grid lines — horizontal and vertical
    gl = layer()
    gd = ImageDraw.Draw(gl)
    for x in [160, 390, 620, 860, 1050]:
        gd.line([(x, 0), (x, H)], fill=(10, 10, 10, 90), width=2)
    for y in [130, 290, 420, 540]:
        gd.line([(0, y), (W, y)], fill=(10, 10, 10, 80), width=2)
    # Two bold diagonal accent lines — Moholy-Nagy dynamic tension
    gd.line([(0, 0), (480, 630)], fill=(10, 10, 10, 60), width=3)
    gd.line([(1200, 0), (640, 630)], fill=(10, 10, 10, 50), width=2)
    base = comp(base, gl)

    # 3. Semi-transparent rectangles — bridging Bauhaus planes
    rl = layer()
    rd = ImageDraw.Draw(rl)
    # Narrow vertical bar (black) — left anchor
    rd.rectangle([(148, 0), (172, H)], fill=(10, 10, 10, 55))
    # Horizontal bar (coral) — mid-height accent
    rd.rectangle([(0, 278), (W, 302)], fill=(232, 115, 74, 60))
    # Small filled square — lower-right composition weight
    rd.rectangle([(970, 430), (1080, 540)], fill=(28, 72, 180, 85))
    # Small red square — upper-left counterbalance
    rd.rectangle([(220, 60), (310, 150)], fill=(196, 32, 42, 90))
    base = comp(base, rl)

    # 4. Black structural dots at grid intersections — Bauhaus node markers
    dl = layer()
    dd = ImageDraw.Draw(dl)
    intersections = [
        (160, 130), (160, 290), (160, 420), (160, 540),
        (390, 130), (390, 290), (390, 420), (390, 540),
        (620, 130), (620, 290), (620, 420), (620, 540),
        (860, 130), (860, 290), (860, 420), (860, 540),
        (1050, 130), (1050, 290), (1050, 420), (1050, 540),
    ]
    for (ix, iy) in intersections:
        r = rng.randint(4, 9)
        dd.ellipse([(ix - r, iy - r), (ix + r, iy + r)],
                   fill=(10, 10, 10, 200))
    # Three larger accent circles on the composition spine
    for (cx2, cy2, cr2, col) in [
        (290, 290, 28, (28, 72, 180, 220)),
        (600, 290, 22, (196, 32, 42, 220)),
        (920, 290, 26, (220, 176, 10, 220)),
    ]:
        dd.ellipse([(cx2 - cr2, cy2 - cr2), (cx2 + cr2, cy2 + cr2)],
                   fill=col, outline=(10, 10, 10, 255), width=3)
    base = comp(base, dl)

    return base


def img_seurat_20261119():
    """Georges Seurat pointillist style — Anthropic ANT first trading day on Nasdaq.
    Deep navy background. Thousands of tiny coloured dots build up a rising market
    chart curve across the lower half, with a dense radiant cluster at the peak
    representing the opening price spike. A broad spectral arc sweeps overhead.
    Scatter density gradients pull the eye from dark left-field to bright right-field.
    """
    base = Image.new("RGB", (W, H), (10, 14, 42))  # deep Nasdaq-night navy

    # 1. Background texture — faint pointillist grain across entire canvas
    bg_l = layer()
    bg_d = ImageDraw.Draw(bg_l)
    bg_cols = [
        (60, 80, 160), (40, 60, 130), (80, 100, 180),
        (20, 40, 110), (100, 120, 200),
    ]
    for _ in range(6000):
        px = rng.randint(0, W)
        py = rng.randint(0, H)
        col = rng.choice(bg_cols)
        alpha = rng.randint(8, 28)
        bg_d.ellipse([(px - 2, py - 2), (px + 2, py + 2)],
                     fill=(col[0], col[1], col[2], alpha))
    base = comp(base, bg_l)

    # 2. Rising market curve — dense dot trail from lower-left to upper-right peak
    curve_l = layer()
    curve_d = ImageDraw.Draw(curve_l)
    # Bezier-like curve: start (80, 520), control (600, 480), peak (900, 140), tail (1150, 220)
    # Approximate with 300 sample points
    curve_cols = [
        (255, 220, 40),   # gold — market value
        (255, 160, 30),   # amber
        (220, 240, 80),   # chartreuse
        (255, 255, 180),  # pale yellow
        (60,  220, 180),  # teal
    ]
    for t_i in range(300):
        t = t_i / 299.0
        # Cubic Bezier: P0=(80,520) P1=(400,490) P2=(850,100) P3=(1150,220)
        p0x, p0y = 80, 520
        p1x, p1y = 400, 490
        p2x, p2y = 850, 100
        p3x, p3y = 1150, 220
        bx = int((1-t)**3*p0x + 3*(1-t)**2*t*p1x + 3*(1-t)*t**2*p2x + t**3*p3x)
        by = int((1-t)**3*p0y + 3*(1-t)**2*t*p1y + 3*(1-t)*t**2*p2y + t**3*p3y)
        # Scatter dots in a halo around the curve centre
        density = int(30 + 80 * math.sin(math.pi * t))  # denser near peak
        for _ in range(density):
            ox = rng.randint(-18, 18)
            oy = rng.randint(-18, 18)
            r = rng.randint(2, 6)
            col = rng.choice(curve_cols)
            alpha = rng.randint(60, 200)
            curve_d.ellipse([(bx+ox-r, by+oy-r), (bx+ox+r, by+oy+r)],
                            fill=(col[0], col[1], col[2], alpha))
    base = comp(base, curve_l)

    # 3. Opening spike cluster — dense radiant burst at peak (850, 100)
    spike_l = layer()
    spike_d = ImageDraw.Draw(spike_l)
    spike_cx, spike_cy = 850, 130
    spike_cols = [
        (255, 240, 80),   # bright gold
        (255, 255, 200),  # near-white
        (255, 200, 60),   # warm amber
        (200, 255, 100),  # yellow-green
        (255, 180, 180),  # salmon
    ]
    for _ in range(3200):
        angle = rng.uniform(0, 2 * math.pi)
        dist = rng.betavariate(1.2, 4.0) * 180  # concentrated near centre
        px = int(spike_cx + math.cos(angle) * dist)
        py = int(spike_cy + math.sin(angle) * dist)
        r = rng.randint(2, 7)
        col = rng.choice(spike_cols)
        alpha = int(220 * (1 - dist / 220)) if dist < 220 else 10
        alpha = max(10, min(220, alpha + rng.randint(-30, 30)))
        spike_d.ellipse([(px - r, py - r), (px + r, py + r)],
                        fill=(col[0], col[1], col[2], alpha))
    base = comp(base, spike_l)

    # 4. Spectral overhead arc — Seurat's chromatic light source
    arc_l = layer()
    arc_d = ImageDraw.Draw(arc_l)
    arc_cx, arc_cy = W // 2, H + 160  # centre below the canvas for a wide arc
    spectral = [
        (220, 50,  50,  80),   # red
        (230, 130, 30,  80),   # orange
        (240, 220, 40,  80),   # yellow
        (60,  200, 80,  80),   # green
        (40,  160, 240, 80),   # blue
        (100, 60,  220, 80),   # indigo
        (200, 60,  200, 70),   # violet
    ]
    for i, col in enumerate(spectral):
        band_r = 440 + i * 55
        arc_d.arc(
            [(arc_cx - band_r, arc_cy - band_r), (arc_cx + band_r, arc_cy + band_r)],
            start=200, end=340,
            fill=col, width=28,
        )
    base = comp(base, arc_l)

    # 5. Volume histogram — tiny dot columns across bottom quarter
    vol_l = layer()
    vol_d = ImageDraw.Draw(vol_l)
    vol_cols = [(80, 160, 255), (60, 200, 160), (255, 180, 40), (200, 80, 80)]
    n_bars = 60
    bar_w = W // n_bars
    for b in range(n_bars):
        bar_x = b * bar_w + bar_w // 2
        bar_h = rng.randint(10, 90)
        col = rng.choice(vol_cols)
        density = int(bar_h * 1.4)
        for _ in range(density):
            px = bar_x + rng.randint(-bar_w // 2 + 2, bar_w // 2 - 2)
            py = H - 20 - rng.randint(0, bar_h)
            r = rng.randint(1, 3)
            alpha = rng.randint(80, 180)
            vol_d.ellipse([(px - r, py - r), (px + r, py + r)],
                          fill=(col[0], col[1], col[2], alpha))
    base = comp(base, vol_l)

    # 6. Fine scatter overlay — pointillist shimmer across full frame
    shimmer_l = layer()
    shimmer_d = ImageDraw.Draw(shimmer_l)
    shimmer_cols = [
        (255, 240, 100), (60, 200, 255), (200, 255, 120),
        (255, 120, 80),  (200, 160, 255), (255, 255, 220),
    ]
    for _ in range(5000):
        px = rng.randint(0, W)
        py = rng.randint(0, H)
        r = rng.randint(1, 3)
        col = rng.choice(shimmer_cols)
        alpha = rng.randint(10, 55)
        shimmer_d.ellipse([(px - r, py - r), (px + r, py + r)],
                          fill=(col[0], col[1], col[2], alpha))
    base = comp(base, shimmer_l)

    return base


def img_mondrian_20261120():
    """Piet Mondrian neoplastic style — ANT analyst initiations, structured financial grid.
    Off-white background. Bold black grid lines divide the canvas into asymmetric
    rectangles filled with the Mondrian primaries (red, yellow, blue) plus white and
    a small black rectangle. A faint secondary inner-line grid adds depth. The
    proportions reflect a 3×3 analyst-ratings matrix layout.
    """
    base = Image.new("RGB", (W, H), (248, 244, 236))  # warm off-white

    draw = ImageDraw.Draw(base)

    # 1. Primary grid lines — thick black verticals and horizontals
    line_w = 14
    # Verticals at x ≈ 320, 580, 860
    vlines = [320, 580, 860]
    # Horizontals at y ≈ 160, 340, 500
    hlines = [160, 340, 500]

    for x in vlines:
        draw.rectangle([(x - line_w // 2, 0), (x + line_w // 2, H)], fill=(8, 8, 8))
    for y in hlines:
        draw.rectangle([(0, y - line_w // 2), (W, y + line_w // 2)], fill=(8, 8, 8))
    # Outer border
    bw = 10
    draw.rectangle([(0, 0), (W - 1, bw)], fill=(8, 8, 8))
    draw.rectangle([(0, H - bw), (W - 1, H - 1)], fill=(8, 8, 8))
    draw.rectangle([(0, 0), (bw, H - 1)], fill=(8, 8, 8))
    draw.rectangle([(W - bw, 0), (W - 1, H - 1)], fill=(8, 8, 8))

    # 2. Colour fills — RGBA layers for semi-transparent Mondrian blocks
    # Define grid cells: (x0, y0, x1, y1, fill)
    hw = line_w // 2
    cells = [
        # Row 0 (y: 0..160)
        (bw,         bw,         vlines[0]-hw, hlines[0]-hw, (214, 38,  38,  255)),   # red — top-left
        (vlines[0]+hw, bw,       vlines[1]-hw, hlines[0]-hw, (248, 244, 236, 255)),   # white
        (vlines[1]+hw, bw,       vlines[2]-hw, hlines[0]-hw, (232, 195, 50, 255)),    # yellow
        (vlines[2]+hw, bw,       W-bw,         hlines[0]-hw, (248, 244, 236, 255)),   # white
        # Row 1 (y: 160..340)
        (bw,         hlines[0]+hw, vlines[0]-hw, hlines[1]-hw, (248, 244, 236, 255)),  # white
        (vlines[0]+hw, hlines[0]+hw, vlines[1]-hw, hlines[1]-hw, (38, 70, 170, 255)), # blue
        (vlines[1]+hw, hlines[0]+hw, vlines[2]-hw, hlines[1]-hw, (248, 244, 236, 255)), # white
        (vlines[2]+hw, hlines[0]+hw, W-bw,         hlines[1]-hw, (214, 38,  38,  200)), # red-lite
        # Row 2 (y: 340..500)
        (bw,         hlines[1]+hw, vlines[0]-hw, hlines[2]-hw, (232, 195, 50, 255)),   # yellow
        (vlines[0]+hw, hlines[1]+hw, vlines[1]-hw, hlines[2]-hw, (248, 244, 236, 255)), # white
        (vlines[1]+hw, hlines[1]+hw, vlines[2]-hw, hlines[2]-hw, (8,   8,  8,  255)),   # black rect
        (vlines[2]+hw, hlines[1]+hw, W-bw,         hlines[2]-hw, (248, 244, 236, 255)), # white
        # Row 3 (y: 500..H)
        (bw,         hlines[2]+hw, vlines[0]-hw, H-bw, (248, 244, 236, 255)),  # white
        (vlines[0]+hw, hlines[2]+hw, vlines[1]-hw, H-bw, (214, 38,  38,  255)), # red
        (vlines[1]+hw, hlines[2]+hw, vlines[2]-hw, H-bw, (248, 244, 236, 255)), # white
        (vlines[2]+hw, hlines[2]+hw, W-bw,         H-bw, (38, 70, 170, 255)),  # blue
    ]
    for x0, y0, x1, y1, fill in cells:
        if x1 > x0 and y1 > y0:
            cell_l = layer()
            cell_d = ImageDraw.Draw(cell_l)
            cell_d.rectangle([(x0, y0), (x1, y1)], fill=fill)
            base = comp(base, cell_l)

    # 3. Secondary inner grid — thin dark lines subdividing a few cells for texture
    draw2 = ImageDraw.Draw(base)
    thin = 3
    # Thin vertical inside col 0 at x=160
    draw2.rectangle([(160, hlines[0]), (160+thin, hlines[2])], fill=(40, 40, 40))
    # Thin horizontal inside row 3 at y=575
    draw2.rectangle([(bw, 575), (vlines[1], 575+thin)], fill=(40, 40, 40))

    # 4. Faint grid shimmer — subtle ivory wash over white cells to lift them off background
    shimmer_l = layer()
    shimmer_d = ImageDraw.Draw(shimmer_l)
    shimmer_d.rectangle([(bw, hlines[1]+hw), (vlines[0]-hw, hlines[2]-hw)],
                        fill=(255, 240, 180, 30))  # warm yellow tint over yellow cell
    base = comp(base, shimmer_l)

    return base


def img_rothko_20261121():
    """Mark Rothko colour-field style — earnings depth, voice mode, luminous bands.
    Deep charcoal background. Two large soft-edged horizontal colour bands: a warm
    amber-orange upper band and a deep teal-blue lower band, with a thin luminous
    cream separator between them. Soft radiant halos bleed out at each band's edges.
    The palette evokes both the depth of an earnings call and the warmth of voice.
    """
    base = Image.new("RGB", (W, H), (22, 20, 28))  # near-black charcoal

    # 1. Upper colour band — amber-orange Rothko wash (y: 60..290)
    upper_l = layer()
    upper_d = ImageDraw.Draw(upper_l)
    # Build as multiple overlapping semi-transparent rectangles with slightly
    # varying widths to simulate the soft-edge bleed Rothko achieves with paint.
    upper_col = (210, 110, 40)   # deep amber
    for step in range(60):
        margin = int(step * 1.5)
        alpha  = int(180 * (1 - step / 60))
        upper_d.rectangle(
            [(margin, 60 + step), (W - margin, 290 - step)],
            fill=(upper_col[0], upper_col[1], upper_col[2], alpha)
        )
    # Warm luminous core — brighter centre
    for step in range(30):
        margin = int(80 + step * 2)
        alpha  = int(100 * (1 - step / 30))
        upper_d.rectangle(
            [(margin, 110 + step), (W - margin, 240 - step)],
            fill=(245, 165, 70, alpha)
        )
    base = comp(base, upper_l)

    # 2. Lower colour band — deep teal-blue (y: 360..570)
    lower_l = layer()
    lower_d = ImageDraw.Draw(lower_l)
    lower_col = (28, 90, 140)   # deep teal-blue
    for step in range(60):
        margin = int(step * 1.8)
        alpha  = int(185 * (1 - step / 60))
        lower_d.rectangle(
            [(margin, 360 + step), (W - margin, 570 - step)],
            fill=(lower_col[0], lower_col[1], lower_col[2], alpha)
        )
    # Cool luminous core
    for step in range(30):
        margin = int(100 + step * 2)
        alpha  = int(90 * (1 - step / 30))
        lower_d.rectangle(
            [(margin, 395 + step), (W - margin, 535 - step)],
            fill=(60, 160, 210, alpha)
        )
    base = comp(base, lower_l)

    # 3. Thin luminous cream separator between the two bands (y: 310..350)
    sep_l = layer()
    sep_d = ImageDraw.Draw(sep_l)
    for step in range(20):
        margin = int(step * 4)
        alpha  = int(120 * (1 - step / 20))
        sep_d.rectangle(
            [(margin, 310 + step), (W - margin, 350 - step)],
            fill=(245, 235, 215, alpha)
        )
    base = comp(base, sep_l)

    # 4. Edge-glow halos — soft radiance at top and bottom of each band
    halo_l = layer()
    halo_d = ImageDraw.Draw(halo_l)
    # Top glow of upper band
    for i in range(25):
        alpha = int(60 * (1 - i / 25))
        halo_d.rectangle([(i*6, 55 + i), (W - i*6, 75 + i)],
                         fill=(230, 140, 50, alpha))
    # Bottom glow of lower band
    for i in range(25):
        alpha = int(60 * (1 - i / 25))
        halo_d.rectangle([(i*6, 560 - i), (W - i*6, 580 - i)],
                         fill=(40, 120, 180, alpha))
    base = comp(base, halo_l)

    # 5. Dark-field texture — subtle vertical noise across full canvas
    noise_l = layer()
    noise_d = ImageDraw.Draw(noise_l)
    for _ in range(3000):
        px = rng.randint(0, W)
        py = rng.randint(0, H)
        alpha = rng.randint(3, 18)
        col_v = rng.randint(20, 60)
        noise_d.ellipse([(px-1, py-1), (px+1, py+1)],
                        fill=(col_v, col_v, col_v+10, alpha))
    base = comp(base, noise_l)

    return base


def img_malevich_20261122():
    """Kazimir Malevich Suprematism — Riemann hypothesis proof, pure mathematical structure.
    Warm cream Suprematist ground. A dominant diagonal black bar sweeps across the canvas
    (the absolute theorem boundary / number-line axis). A bold red circle outline at centre
    (the complex unit circle where the non-trivial zeros lie). A navy rectangle anchors the
    lower left (the critical strip 0 < Re(s) < 1). Gold shard fragments scatter across the
    field (prime number distribution markers). Thin diagonal scrutiny lines traverse the
    whole canvas. Pure structure, hard limits — the language of formal proof."""
    import math as _math
    base = Image.new("RGB", (W, H), (238, 233, 215))  # warm cream Suprematist ground

    def rotated_rect(cx, cy, hw, hh, angle_deg):
        rad = _math.radians(angle_deg)
        corners = [(-hw, -hh), (hw, -hh), (hw, hh), (-hw, hh)]
        return [(cx + p[0]*_math.cos(rad) - p[1]*_math.sin(rad),
                 cy + p[0]*_math.sin(rad) + p[1]*_math.cos(rad)) for p in corners]

    # 1. Dominant black diagonal bar — the theorem boundary / number-line axis
    nb = layer(); nd = ImageDraw.Draw(nb)
    nd.polygon(rotated_rect(500, 160, 500, 55, -11), fill=(10, 8, 6, 255))
    base = comp(base, nb)

    # 2. Second black bar — a secondary axis fragment (lower right)
    fb = layer(); fd = ImageDraw.Draw(fb)
    fd.polygon(rotated_rect(1020, 420, 160, 32, -11), fill=(10, 8, 6, 230))
    base = comp(base, fb)

    # 3. Red circle outline — complex unit circle (where zeros cluster on Re(s)=1/2)
    rl = layer(); rd = ImageDraw.Draw(rl)
    R = 195
    cx_c, cy_c = 720, 320
    rd.ellipse([(cx_c - R, cy_c - R), (cx_c + R, cy_c + R)],
               fill=(0, 0, 0, 0), outline=(210, 22, 22, 255), width=28)
    base = comp(base, rl)
    # Semi-transparent fill — the critical strip interior
    ri = layer(); rid = ImageDraw.Draw(ri)
    rid.ellipse([(cx_c - R + 14, cy_c - R + 14), (cx_c + R - 14, cy_c + R - 14)],
                fill=(210, 22, 22, 22))
    base = comp(base, ri)
    # Horizontal axis through circle — Re(s) = 1/2 line
    hl = layer(); hd = ImageDraw.Draw(hl)
    hd.polygon(rotated_rect(720, 320, 185, 14, 0), fill=(210, 22, 22, 180))
    base = comp(base, hl)

    # 4. Navy rectangle — the critical strip 0 < Re(s) < 1
    sb = layer(); sbd = ImageDraw.Draw(sb)
    sbd.polygon(rotated_rect(185, 495, 175, 50, -4), fill=(16, 22, 130, 248))
    base = comp(base, sb)

    # 5. Smaller navy bar — the convergence boundary (bottom sweep)
    bb = layer(); bbd = ImageDraw.Draw(bb)
    bbd.polygon(rotated_rect(560, 545, 490, 22, -4), fill=(16, 22, 130, 228))
    base = comp(base, bb)

    # 6. Gold shard fragments — prime distribution markers scattered across field
    yl = layer(); yd = ImageDraw.Draw(yl)
    shards = [
        (610, 128, 50, 11, 18),
        (730, 76,  42, 10, -5),
        (550, 232, 46, 11, 30),
        (88,  360, 44, 10, -13),
        (1095, 450, 48, 11, 10),
        (1148, 185, 40, 10, -4),
        (425, 548, 44, 10, 22),
        (62,  175, 38, 9,  -10),
        (985, 550, 42, 10, 15),
        (345, 318, 40, 9,  24),
        (870, 60,  36, 9,  -8),
        (1050, 300, 38, 9,  12),
        (280, 420, 36, 9,  -18),
        (480, 85,  34, 8,  7),
    ]
    for cx, cy, hw, hh, ang in shards:
        yd.polygon(rotated_rect(cx, cy, hw, hh, ang), fill=(218, 180, 0, 235))
    base = comp(base, yl)

    # 7. Small red squares — the non-trivial zeros on the critical line
    zl = layer(); zd = ImageDraw.Draw(zl)
    zero_positions = [
        (660, 210), (720, 165), (780, 215),
        (640, 320), (800, 320),
        (660, 420), (720, 468), (780, 420),
    ]
    for zx, zy in zero_positions:
        zd.polygon(rotated_rect(zx, zy, 11, 11, 15), fill=(210, 22, 22, 210))
    base = comp(base, zl)

    # 8. Diagonal scrutiny lines across the whole field
    sl = layer(); sd = ImageDraw.Draw(sl)
    for i in range(0, W + H, 88):
        sd.line([(i, 0), (0, i)], fill=(88, 82, 68, 16), width=1)
        sd.line([(W - i, H), (W, H - i)], fill=(88, 82, 68, 12), width=1)
    base = comp(base, sl)

    return base


def img_klee_20261123():
    """Paul Klee colour-cell grid — MCP Registry 1.0 launch: four certification
    tiers visualised as distinct colour-zone columns (amber = Official,
    teal = Partner Certified, violet = Community Verified, rose = Provisional).
    Warm sand background. Rectangular cells with dark grid lines. White hub nodes
    at intersections represent individual MCP servers. A central bright nexus node
    marks the registry core. Radiating spoke-lines connect the hub outward."""
    import math as _math
    base = Image.new("RGB", (W, H), (34, 28, 44))  # deep indigo-plum ground

    # 1. Klee colour-cell grid — four tier zones across the canvas
    cell_w, cell_h = 72, 58
    cols_n = _math.ceil(W / cell_w) + 1
    rows_n = _math.ceil(H / cell_h) + 1

    # Tier palettes: amber(Official), teal(Partner), violet(Community), rose(Provisional)
    amber_p  = [(195, 118, 25), (218, 145, 48), (242, 168, 55),
                (205, 128, 35), (228, 155, 60), (182,  98, 20)]
    teal_p   = [(22,  118, 128), (38, 148, 162), (52, 168, 182),
                (28,  132, 142), (44, 155, 172), (18,  98, 110)]
    violet_p = [(108,  48, 168), (132,  65, 198), (152,  82, 218),
                (118,  56, 180), (138,  74, 208), (95,   40, 150)]
    rose_p   = [(188,  55,  88), (215,  75, 108), (232,  92, 128),
                (198,  62,  96), (220,  80, 115), (172,  44,  75)]

    for row in range(rows_n):
        y0 = row * cell_h
        for col in range(cols_n):
            x0 = col * cell_w
            x_frac = (x0 + cell_w / 2) / W
            if x_frac < 0.25:
                palette = amber_p
            elif x_frac < 0.50:
                palette = teal_p
            elif x_frac < 0.75:
                palette = violet_p
            else:
                palette = rose_p
            idx = (row * 5 + col * 11) % len(palette)
            bc = palette[idx]
            r = max(0, min(255, bc[0] + rng.randint(-15, 15)))
            g = max(0, min(255, bc[1] + rng.randint(-15, 15)))
            b = max(0, min(255, bc[2] + rng.randint(-15, 15)))
            draw_b = ImageDraw.Draw(base)
            draw_b.rectangle([(x0, y0), (x0 + cell_w - 2, y0 + cell_h - 2)],
                             fill=(r, g, b))

    # 2. Dark Klee grid lines
    gd = ImageDraw.Draw(base)
    for col in range(cols_n + 1):
        gd.line([(col * cell_w, 0), (col * cell_w, H)],
                fill=(10, 6, 18), width=2)
    for row in range(rows_n + 1):
        gd.line([(0, row * cell_h), (W, row * cell_h)],
                fill=(10, 6, 18), width=2)

    # 3. White hub nodes at grid intersections — individual certified MCP servers
    hub_positions = []
    for row in range(rows_n):
        for col in range(cols_n):
            nx = col * cell_w
            ny = row * cell_h
            hub_positions.append((nx, ny))
            r_n = rng.randint(6, 15)
            nl = layer()
            nd = ImageDraw.Draw(nl)
            nd.ellipse([(nx - r_n, ny - r_n), (nx + r_n, ny + r_n)],
                       fill=(255, 255, 255, 185), outline=(220, 220, 220, 120), width=1)
            base = comp(base, nl)

    # 4. Central registry nexus — bright gold hub at canvas centre
    cx_hub, cy_hub = W // 2, H // 2
    # Outer glow rings
    for ring in range(5, 0, -1):
        gl = layer()
        gld = ImageDraw.Draw(gl)
        rr = ring * 22
        alpha = int(45 * (ring / 5))
        gld.ellipse([(cx_hub - rr, cy_hub - rr), (cx_hub + rr, cy_hub + rr)],
                    fill=(255, 220, 60, alpha))
        base = comp(base, gl)
    # Solid core
    cl = layer()
    cld = ImageDraw.Draw(cl)
    cld.ellipse([(cx_hub - 24, cy_hub - 24), (cx_hub + 24, cy_hub + 24)],
                fill=(255, 228, 80, 240))
    cld.ellipse([(cx_hub - 12, cy_hub - 12), (cx_hub + 12, cy_hub + 12)],
                fill=(255, 255, 180, 255))
    base = comp(base, cl)

    # 5. Spoke-lines radiating from nexus to hub nodes (every 4th node)
    sl = layer()
    sld = ImageDraw.Draw(sl)
    for i, (hx, hy) in enumerate(hub_positions):
        if i % 4 == 0:
            dist = _math.hypot(hx - cx_hub, hy - cy_hub)
            if 80 < dist < 420:
                alpha = int(55 * max(0, 1 - dist / 420))
                sld.line([(cx_hub, cy_hub), (hx, hy)],
                         fill=(255, 220, 80, alpha), width=1)
    base = comp(base, sl)

    # 6. Tier-label bands — faint semi-transparent column overlays
    tier_labels = [
        (0,         W // 4,     (218, 145, 48, 18)),   # amber — Official
        (W // 4,    W // 2,     (38,  148, 162, 18)),  # teal  — Partner
        (W // 2,    3 * W // 4, (132,  65, 198, 18)),  # violet— Community
        (3 * W // 4, W,         (215,  75, 108, 18)),  # rose  — Provisional
    ]
    for x0, x1, col_a in tier_labels:
        tl = layer()
        tld = ImageDraw.Draw(tl)
        tld.rectangle([(x0, 0), (x1, H)], fill=col_a)
        base = comp(base, tl)

    return base


def img_lissitzky_20261124():
    """El Lissitzky Constructivism — Claude Ship three-agent PR pipeline.
    Cream background. Bold red left column (launch energy). Three black
    horizontal bars extending progressively right across the canvas represent
    the Review→Fix→Approve pipeline stages. A large diagonal red triangle
    pointing right signals the merge direction. Concentric node squares mark
    each pipeline junction. Thin vertical grid rules and scattered red accent
    squares complete the constructivist composition."""
    base = Image.new("RGB", (W, H), (245, 242, 232))  # classic Lissitzky cream

    # 1. Bold red left column — launch energy
    rl = layer()
    rd = ImageDraw.Draw(rl)
    rd.rectangle([(0, 0), (115, H)], fill=(210, 25, 25, 240))
    base = comp(base, rl)

    # 2. Three bold black horizontal pipeline bars — Review → Fix → Approve
    pl = layer()
    pd = ImageDraw.Draw(pl)
    for i, (y, x_end) in enumerate([(148, 680), (305, 820), (462, 960)]):
        pd.rectangle([(115, y), (x_end, y + 30)], fill=(15, 15, 15, 245))
    base = comp(base, pl)

    # 3. Large diagonal red triangle — merge / ship direction
    tl = layer()
    td = ImageDraw.Draw(tl)
    td.polygon([(820, 190), (1140, 315), (820, 440)], fill=(210, 25, 25, 215))
    base = comp(base, tl)

    # 4. Concentric node squares at pipeline junctions
    nl = layer()
    nd = ImageDraw.Draw(nl)
    for y_bar, x_node in [(148, 680), (305, 820), (462, 960)]:
        cx, cy = x_node, y_bar + 15
        nd.rectangle([(cx - 24, cy - 24), (cx + 24, cy + 24)], fill=(15, 15, 15, 255))
        nd.rectangle([(cx - 14, cy - 14), (cx + 14, cy + 14)], fill=(245, 242, 232, 255))
        nd.rectangle([(cx -  6, cy -  6), (cx +  6, cy +  6)], fill=(210, 25, 25, 255))
    base = comp(base, nl)

    # 5. Thin vertical grid rules — constructivist column dividers
    vl = layer()
    vd = ImageDraw.Draw(vl)
    for x in [420, 730]:
        vd.rectangle([(x, 0), (x + 3, H)], fill=(15, 15, 15, 70))
    base = comp(base, vl)

    # 6. Black bottom baseline bar
    bl = layer()
    bd = ImageDraw.Draw(bl)
    bd.rectangle([(115, H - 38), (W, H)], fill=(15, 15, 15, 255))
    base = comp(base, bl)

    # 7. Thin right-edge vertical rule
    v2l = layer()
    v2d = ImageDraw.Draw(v2l)
    v2d.rectangle([(W - 8, 0), (W, H - 38)], fill=(15, 15, 15, 150))
    base = comp(base, v2l)

    # 8. Small red accent squares — scattered commit/event markers
    sl = layer()
    sd = ImageDraw.Draw(sl)
    for x, y in [(195, 55), (280, 530), (560, 70), (640, 530), (165, 530), (350, 220)]:
        sd.rectangle([(x, y), (x + 20, y + 20)], fill=(210, 25, 25, 175))
    base = comp(base, sl)

    return base


def img_klimt_20261125():
    """Gustav Klimt — dark velvet bg, golden privacy vault rings, sealed data
    mosaic tiles in teal/gold, encrypted key shard spokes, ruby safety-arc
    overlay — Enterprise Frontier Safeguards theme."""
    import math as _math
    base = Image.new("RGB", (W, H), (10, 5, 20))  # near-black velvet bg

    # 1. Central glowing vault core — sealed safety data at rest
    glow_l = layer()
    gd = ImageDraw.Draw(glow_l)
    cx, cy = W // 2, H // 2 + 20
    for r, a in [(340, 10), (265, 16), (195, 24), (135, 36), (82, 46), (44, 50)]:
        gd.ellipse([(cx - r, cy - r), (cx + r, cy + r)], fill=(185, 142, 22, a))
    base = comp(base, glow_l)

    # 2. Five concentric gold encryption rings — ZDR layers
    ring_l = layer()
    rd = ImageDraw.Draw(ring_l)
    for band_r, alpha, w in [(300, 60, 3), (240, 75, 2), (182, 85, 3), (128, 90, 2), (78, 88, 4)]:
        rd.ellipse([(cx - band_r, cy - band_r), (cx + band_r, cy + band_r)],
                   outline=(208, 165, 42, alpha), width=w)
    base = comp(base, ring_l)

    # 3. 12 sealed-data mosaic nodes on the 240-radius ring — customer buckets
    teal_l = layer()
    td = ImageDraw.Draw(teal_l)
    node_r = 240
    n_nodes = 12
    nodes = [
        (int(cx + node_r * _math.cos(_math.radians(360 * i / n_nodes + 15))),
         int(cy + node_r * _math.sin(_math.radians(360 * i / n_nodes + 15))))
        for i in range(n_nodes)
    ]
    for nx, ny in nodes:
        # Teal glow halo
        for nr in range(5, 26, 7):
            td.ellipse([(nx - nr, ny - nr), (nx + nr, ny + nr)],
                       outline=(28, 148, 132, rng.randint(55, 125)), width=rng.randint(1, 3))
        # Gold inner square node
        s = 10
        td.rectangle([(nx - s, ny - s), (nx + s, ny + s)], fill=(205, 165, 44, 200))
    # Central vault seal — teal concentric circles
    for nr in range(8, 55, 13):
        td.ellipse([(cx - nr, cy - nr), (cx + nr, cy + nr)],
                   outline=(36, 162, 148, rng.randint(60, 130)), width=rng.randint(2, 4))
    base = comp(base, teal_l)

    # 4. Key-shard spokes — gold encryption paths from vault to each node
    web_l = layer()
    wd = ImageDraw.Draw(web_l)
    for nx, ny in nodes:
        alpha = rng.randint(32, 85)
        wd.line([(cx, cy), (nx, ny)], fill=(200, 158, 40, alpha), width=rng.randint(1, 2))
    # Cross-links between adjacent nodes — ring topology
    for i in range(n_nodes):
        nx1, ny1 = nodes[i]
        nx2, ny2 = nodes[(i + 1) % n_nodes]
        wd.line([(nx1, ny1), (nx2, ny2)], fill=(185, 148, 36, rng.randint(25, 65)), width=1)
    base = comp(base, web_l)

    # 5. Ruby safety-arc overlay — CBRN classifier sweeps
    ruby_l = layer()
    rbd = ImageDraw.Draw(ruby_l)
    arc_colours = [(175, 28, 44), (198, 44, 58), (160, 22, 40), (218, 52, 68)]
    for i in range(12):
        arc_cx = rng.randint(cx - 240, cx + 240)
        arc_cy = rng.randint(cy - 190, cy + 190)
        arc_r  = rng.randint(48, 165)
        start_a = rng.randint(0, 360)
        span    = rng.randint(22, 85)
        col = arc_colours[rng.randint(0, len(arc_colours) - 1)]
        rbd.arc([(arc_cx - arc_r, arc_cy - arc_r), (arc_cx + arc_r, arc_cy + arc_r)],
                start=start_a, end=start_a + span,
                fill=(col[0], col[1], col[2], rng.randint(45, 100)), width=rng.randint(2, 5))
    base = comp(base, ruby_l)

    # 6. Dense Klimt mosaic fragments — gold/teal/rust polygons for sealed tiles
    mosaic_l = layer()
    md = ImageDraw.Draw(mosaic_l)
    palette = [
        (215, 175, 52), (198, 155, 40), (232, 200, 85),
        (172, 134, 34), (155, 115, 26),
        (26, 142, 128), (40, 158, 142),
        (152, 38, 55),  (172, 52, 68),
    ]
    for _ in range(90):
        mx = rng.randint(0, W)
        my = rng.randint(0, H)
        # Skip fragments over the vault core
        if (mx - cx) ** 2 + (my - cy) ** 2 < 70 ** 2:
            continue
        mw = rng.randint(8, 28)
        mh = rng.randint(6, 22)
        col = palette[rng.randint(0, len(palette) - 1)]
        alpha = rng.randint(28, 90)
        md.rectangle([(mx, my), (mx + mw, my + mh)],
                     fill=(col[0], col[1], col[2], alpha))
    base = comp(base, mosaic_l)

    return base


def img_leger_20261126():
    """Fernand Léger mechanical/industrial style — Messages API Rust migration, global expansion."""
    base = Image.new("RGB", (W, H), (10, 10, 16))

    # 1. Blueprint grid — industrial precision / structured infrastructure
    gl = layer()
    gd = ImageDraw.Draw(gl)
    for x in range(0, W, 65):
        gd.line([(x, 0), (x, H)], fill=(30, 55, 85, 40), width=1)
    for y in range(0, H, 65):
        gd.line([(0, y), (W, y)], fill=(30, 55, 85, 40), width=1)
    base = comp(base, gl)

    # 2. Five bold vertical pipe columns — server infrastructure forms
    #    Python blue fading to Rust orange across the five columns
    columns = [
        (50,  20, 185, 590, (20,  90, 200, 220)),   # deep Python blue — left
        (260, 50, 395, 575, (60, 120, 220, 200)),    # blue-teal
        (470, 20, 605, 590, (200, 100, 20, 210)),    # Rust orange — centre
        (700, 45, 835, 580, (210, 65, 30, 195)),     # Rust red-orange
        (950, 20, 1085, 590, (190, 40, 20, 205)),    # deep Rust red — right
    ]
    for x0, y0, x1, y1, col in columns:
        cl = layer()
        cd = ImageDraw.Draw(cl)
        cd.rectangle([(x0, y0), (x1, y1)], fill=col, outline=(0, 0, 0, 255), width=5)
        # Metallic highlight strip
        cd.rectangle([(x0 + 6, y0 + 7), (x0 + 18, y1 - 7)], fill=(255, 255, 255, 55))
        base = comp(base, cl)

    # 3. Three horizontal pipes crossing all columns — data-flow bands
    pipes = [
        (0, 140, W, 174, (255, 255, 255, 120)),   # white — top band
        (0, 310, W, 345, (200, 100, 20, 160)),     # Rust orange — mid band
        (0, 468, W, 498, (20, 90, 200, 140)),      # Python blue — lower band
    ]
    for x0, y0, x1, y1, col in pipes:
        pl = layer()
        pd = ImageDraw.Draw(pl)
        pd.rectangle([(x0, y0), (x1, y1)], fill=col, outline=(0, 0, 0, 180), width=3)
        base = comp(base, pl)

    # 4. Large gear disc (upper right) — Léger signature industrial circle
    dl = layer()
    dd = ImageDraw.Draw(dl)
    cx, cy, R = 985, 185, 180
    dd.ellipse([(cx - R, cy - R), (cx + R, cy + R)],
               fill=(190, 40, 20, 65), outline=(190, 40, 20, 220), width=10)
    dd.ellipse([(cx - R + 32, cy - R + 32), (cx + R - 32, cy + R - 32)],
               fill=(0, 0, 0, 0), outline=(255, 200, 60, 160), width=5)
    for ang in range(0, 360, 36):
        rad = math.radians(ang)
        ex = cx + int((R - 10) * math.cos(rad))
        ey = cy + int((R - 10) * math.sin(rad))
        dd.line([(cx, cy), (ex, ey)], fill=(255, 255, 255, 75), width=3)
    base = comp(base, dl)

    # 5. Smaller gear (lower left) — accent mechanical form
    al = layer()
    ad = ImageDraw.Draw(al)
    ax, ay, AR = 130, 450, 108
    ad.ellipse([(ax - AR, ay - AR), (ax + AR, ay + AR)],
               fill=(20, 90, 200, 55), outline=(20, 90, 200, 190), width=7)
    ad.ellipse([(ax - AR + 24, ay - AR + 24), (ax + AR - 24, ay + AR - 24)],
               fill=(0, 0, 0, 0), outline=(255, 255, 255, 95), width=4)
    for ang in range(0, 360, 60):
        rad = math.radians(ang)
        ex = ax + int((AR - 8) * math.cos(rad))
        ey = ay + int((AR - 8) * math.sin(rad))
        ad.line([(ax, ay), (ex, ey)], fill=(255, 255, 255, 60), width=2)
    base = comp(base, al)

    # 6. Rivet dots at pipe-column intersections — Léger industrial texture
    bl = layer()
    bd = ImageDraw.Draw(bl)
    rivet_xs = [50, 185, 260, 395, 470, 605, 700, 835, 950, 1085]
    rivet_ys = [140, 310, 468]
    for rx in rivet_xs:
        for ry in rivet_ys:
            r = 9
            bd.ellipse([(rx - r, ry - r), (rx + r, ry + r)],
                       fill=(255, 255, 255, 170), outline=(0, 0, 0, 200), width=2)
    base = comp(base, bl)

    # 7. Arrow motifs mid-canvas — migration direction (Python→Rust, left→right)
    arrow_l = layer()
    arrow_d = ImageDraw.Draw(arrow_l)
    for ay_pos in [220, 390]:
        # Horizontal arrow shaft
        arrow_d.rectangle([(200, ay_pos - 6), (900, ay_pos + 6)],
                           fill=(255, 200, 60, 130))
        # Arrowhead
        arrow_d.polygon([(900, ay_pos - 20), (940, ay_pos), (900, ay_pos + 20)],
                        fill=(255, 200, 60, 180))
    base = comp(base, arrow_l)

    return base


def img_franzmarc_20261127():
    """Franz Marc jewel-tone style — agent sandbox safety and boundary research.
    Deep cobalt background, emerald guardian forms enclosing amber warning shapes,
    ruby sentinel outlines, golden protective rings, and jewel-dot scatter."""
    import math as _math
    base = Image.new("RGB", (W, H), (14, 26, 88))   # deep cobalt

    # 1. Textured cobalt wash — subtle depth patches
    tex_l = layer()
    td = ImageDraw.Draw(tex_l)
    for _ in range(60):
        tx = rng.randint(0, W)
        ty = rng.randint(0, H)
        tr = rng.randint(55, 230)
        alpha = rng.randint(8, 32)
        col = (rng.randint(10, 36), rng.randint(22, 58), rng.randint(95, 155))
        td.ellipse([(tx - tr, ty - tr), (tx + tr, ty + tr)],
                   fill=(col[0], col[1], col[2], alpha))
    base = comp(base, tex_l)

    # 2. Concentric guardian rings (emerald) — the sandbox boundary metaphor
    ring_l = layer()
    rd = ImageDraw.Draw(ring_l)
    cx, cy = 580, 300
    for radius, alpha, width in [
        (280, 110, 6), (240, 90, 5), (200, 70, 4),
        (160, 55, 3), (120, 40, 3),
    ]:
        rd.ellipse([(cx - radius, cy - radius), (cx + radius, cy + radius)],
                   outline=(30, 148, 88, alpha), width=width)
    base = comp(base, ring_l)

    # 3. Central amber form — the agent inside the sandbox
    core_l = layer()
    cd = ImageDraw.Draw(core_l)
    # Warm amber core body
    cd.ellipse([(cx - 72, cy - 72), (cx + 72, cy + 72)],
               fill=(205, 138, 38, 195))
    # Bright centre highlight
    cd.ellipse([(cx - 38, cy - 38), (cx + 38, cy + 38)],
               fill=(240, 185, 65, 215))
    # Four radiating amber spokes
    for angle in [0, 90, 180, 270]:
        a_rad = _math.radians(angle)
        ex = cx + int(105 * _math.cos(a_rad))
        ey = cy + int(105 * _math.sin(a_rad))
        cd.line([(cx, cy), (ex, ey)], fill=(215, 155, 48, 180), width=5)
    base = comp(base, core_l)

    # 4. Sentinel fox forms (top-left and bottom-right) — emerald guardians
    fox_l = layer()
    fd = ImageDraw.Draw(fox_l)
    for fx, fy, flip in [(175, 148, 1), (1020, 462, -1)]:
        # Body
        fd.ellipse([(fx - 68, fy - 38), (fx + 68, fy + 38)],
                   fill=(30, 140, 85, 175))
        # Head
        hx = fx + flip * 65
        fd.ellipse([(hx - 42, fy - 54), (hx + 42, fy + 18)],
                   fill=(36, 155, 92, 180))
        # Tail
        tx2 = fx - flip * 115
        fd.ellipse([(tx2 - 48, fy - 25), (tx2 + 48, fy + 35)],
                   fill=(185, 78, 20, 155))
        fd.ellipse([(tx2 - 40, fy - 18), (tx2 + 40, fy + 28)],
                   fill=(240, 230, 215, 70))
    base = comp(base, fox_l)

    # 5. Ruby sentinel outlines — boundary violation signals
    ruby_l = layer()
    ryd = ImageDraw.Draw(ruby_l)
    for i in range(10):
        angle = _math.radians(i * 36)
        px = cx + int(310 * _math.cos(angle))
        py = cy + int(310 * _math.sin(angle))
        ryd.ellipse([(px - 14, py - 14), (px + 14, py + 14)],
                    outline=(175, 32, 68, 180), width=3)
        ryd.ellipse([(px - 7, py - 7), (px + 7, py + 7)],
                    fill=(210, 48, 85, 155))
    base = comp(base, ruby_l)

    # 6. Forest-green nature arcs — Franz Marc's organic geometry
    arc_l = layer()
    ad = ImageDraw.Draw(arc_l)
    green_shades = [
        (25, 112, 68), (38, 142, 88), (20, 90, 55), (55, 168, 108),
    ]
    for i in range(12):
        acx = rng.randint(0, W)
        acy = rng.randint(0, H)
        ar  = rng.randint(70, 310)
        sa  = rng.randint(0, 360)
        ea  = sa + rng.randint(40, 150)
        col = green_shades[i % len(green_shades)]
        alpha = rng.randint(42, 100)
        w = rng.randint(2, 7)
        ad.arc([(acx - ar, acy - ar), (acx + ar, acy + ar)],
               start=sa, end=ea,
               fill=(col[0], col[1], col[2], alpha), width=w)
    base = comp(base, arc_l)

    # 7. Jewel-dot scatter — emerald, cobalt, amber, ruby
    dot_l = layer()
    dd = ImageDraw.Draw(dot_l)
    dot_palette = [
        (38, 162, 102), (48, 182, 118),   # emerald
        (22, 65, 178), (38, 88, 208),     # cobalt
        (215, 162, 42), (232, 182, 60),   # amber
        (152, 30, 68), (172, 46, 88),     # ruby
    ]
    for _ in range(85):
        dx = rng.randint(0, W)
        dy = rng.randint(0, H)
        dr = rng.randint(3, 10)
        col = dot_palette[rng.randint(0, len(dot_palette) - 1)]
        alpha = rng.randint(75, 180)
        dd.ellipse([(dx - dr, dy - dr), (dx + dr, dy + dr)],
                   fill=(col[0], col[1], col[2], alpha))
    base = comp(base, dot_l)

    return base


def img_calder_20261128():
    """Alexander Calder mobile style — AWS re:Invent 2026 and cloud agents theme.
    Off-white canvas, asymmetric four-tier mobile armature with primary-colour flat shapes
    representing cloud services, coding agents, hands-on labs, and enterprise sessions
    all balanced on thin black wires dropping from a central ceiling mount."""
    base = Image.new("RGB", (W, H), (248, 246, 242))  # warm off-white Calder canvas

    # 1. Canvas texture — subtle diagonal grain
    grain_l = layer(); grd = ImageDraw.Draw(grain_l)
    for i in range(0, W + H, 65):
        grd.line([(i, 0), (0, i)], fill=(160, 150, 138, 10), width=1)
        grd.line([(W - i, H), (W, H - i)], fill=(160, 150, 138, 7), width=1)
    base = comp(base, grain_l)

    # 2. Mobile armature — suspension wires and balance beams
    arm_l = layer(); ad = ImageDraw.Draw(arm_l)
    ink = (20, 18, 16, 252)
    # Ceiling wire
    ad.line([(600, 0), (600, 60)], fill=ink, width=7)
    # Tier-1 beam — wide horizontal
    ad.line([(180, 65), (1020, 65)], fill=ink, width=10)
    # Left main drop
    ad.line([(180, 65), (180, 175)], fill=ink, width=6)
    ad.line([(60, 175), (380, 175)], fill=ink, width=6)
    # Right main drop
    ad.line([(1020, 65), (1020, 190)], fill=ink, width=6)
    ad.line([(820, 190), (1150, 192)], fill=ink, width=6)
    # Centre drop (AWS / Bedrock)
    ad.line([(600, 65), (600, 155)], fill=ink, width=7)
    ad.line([(440, 155), (760, 155)], fill=ink, width=6)
    ad.line([(440, 155), (440, 300)], fill=ink, width=4)
    ad.line([(760, 155), (760, 285)], fill=ink, width=4)
    # Sub-tier left-left
    ad.line([(60, 175), (60, 345)], fill=ink, width=4)
    ad.line([(380, 175), (380, 320)], fill=ink, width=4)
    # Sub-tier right
    ad.line([(820, 190), (820, 400)], fill=ink, width=4)
    ad.line([(1150, 192), (1150, 370)], fill=ink, width=4)
    # Bottom pendulum centre-left
    ad.line([(440, 300), (440, 490)], fill=ink, width=3)
    ad.line([(760, 285), (760, 465)], fill=ink, width=3)
    base = comp(base, arm_l)

    # 3. Primary flat shapes — each named to a conference theme
    shape_defs = [
        # Large coral disc — Anthropic at re:Invent (top-centre, flagship)
        ("ellipse", [(460, 15),  (740, 155)],  (232, 115, 74, 250), (20, 18, 16, 255), 7),
        # Red rounded-rect — coding agents keynote (left branch)
        ("rect",    [(20,  178), (220, 310)],  (214, 32, 36, 245),  (20, 18, 16, 255), 6),
        # Golden yellow oval — Claude Code hands-on labs (left-right branch)
        ("ellipse", [(270, 182), (448, 310)],  (232, 190, 12, 240), (20, 18, 16, 255), 5),
        # Royal blue disc — Bedrock / AWS infrastructure (centre-left lower)
        ("ellipse", [(330, 310), (560, 490)],  (18, 72, 198, 240),  (20, 18, 16, 255), 6),
        # Bright red oval — enterprise breakout sessions (centre-right lower)
        ("ellipse", [(640, 295), (870, 465)],  (214, 32, 36, 230),  (20, 18, 16, 255), 5),
        # Black rounded-rect — partner integrations / migration track (right branch top)
        ("rect",    [(758, 198), (958, 358)],  (28, 26, 24, 230),   (20, 18, 16, 255), 5),
        # Yellow disc — Claude on AWS booth demos (far right)
        ("ellipse", [(1010, 200),(1190, 352)], (232, 190, 12, 235), (20, 18, 16, 255), 5),
        # Small blue oval — CI/CD labs accent (far right lower)
        ("ellipse", [(1030, 375),(1190, 530)], (18, 72, 198, 215),  (20, 18, 16, 255), 4),
        # Small red disc — MCP / agent tools accent (bottom left)
        ("ellipse", [(28,  360), (160, 490)],  (214, 32, 36, 210),  (20, 18, 16, 255), 3),
        # Small coral disc — multi-agent coordination accent
        ("ellipse", [(320, 490), (468, 610)],  (232, 115, 74, 200), (20, 18, 16, 255), 3),
    ]
    for kind, bbox, fill, outline, lw in shape_defs:
        sl = layer(); sd = ImageDraw.Draw(sl)
        x0, y0 = max(0, bbox[0][0]), max(0, bbox[0][1])
        x1, y1 = min(W, bbox[1][0]), min(H, bbox[1][1])
        if x1 <= x0 or y1 <= y0:
            continue
        if kind == "ellipse":
            sd.ellipse([(x0, y0), (x1, y1)], fill=fill, outline=outline, width=lw)
        else:
            sd.rounded_rectangle([(x0, y0), (x1, y1)], radius=14, fill=fill, outline=outline, width=lw)
        base = comp(base, sl)

    # 4. Black pivot dots at armature junctions
    dots_l = layer(); dd = ImageDraw.Draw(dots_l)
    pivots = [
        (600, 0), (600, 60), (180, 65), (1020, 65), (600, 65),
        (60, 175), (380, 175), (820, 190), (1150, 192),
        (440, 155), (760, 155), (440, 300), (760, 285),
        (60, 345), (380, 320), (820, 400), (1150, 370),
        (440, 490), (760, 465),
    ]
    for px, py in pivots:
        r = 9
        dd.ellipse([(px - r, py - r), (px + r, py + r)], fill=(20, 18, 16, 255))
    base = comp(base, dots_l)

    # 5. Fine shadow lines — subtle depth under each large shape
    shadow_l = layer(); shd = ImageDraw.Draw(shadow_l)
    shadow_coords = [
        (468, 22, 732, 148), (28, 185, 212, 302), (278, 189, 440, 302),
        (338, 318, 552, 482), (648, 303, 862, 457), (766, 206, 950, 350),
    ]
    for sx0, sy0, sx1, sy1 in shadow_coords:
        shd.ellipse([(sx0 + 8, sy0 + 8), (sx1 + 8, sy1 + 8)],
                    fill=(40, 36, 30, 28))
    base = comp(base, shadow_l)

    return base


def img_seurat_20261129():
    """Georges Seurat pointillist style — security and defence theme.
    Deep prussian-blue background. Thousands of tiny coloured dots build up
    concentric defensive shield rings (cool blues, greens, teals) around a bright
    warm-white protected core at centre-right, representing a secured Claude instance.
    Red and amber threat dots scatter at the perimeter, their density fading inward
    as they are absorbed by the layered defences. A broad spectral halo arcs overhead."""
    base = Image.new("RGB", (W, H), (8, 16, 52))  # deep prussian-blue

    # 1. Background texture — faint pointillist grain across full canvas
    bg_l = layer()
    bg_d = ImageDraw.Draw(bg_l)
    bg_cols = [
        (20, 40, 100), (30, 55, 130), (10, 30, 80),
        (40, 70, 150), (15, 45, 110),
    ]
    for _ in range(8000):
        px = rng.randint(0, W)
        py = rng.randint(0, H)
        col = rng.choice(bg_cols)
        alpha = rng.randint(6, 22)
        bg_d.ellipse([(px - 2, py - 2), (px + 2, py + 2)],
                     fill=(col[0], col[1], col[2], alpha))
    base = comp(base, bg_l)

    # 2. Concentric defensive rings — cool blues and greens
    cx, cy = 820, 310  # protected core position
    ring_data = [
        (320, [(30, 180, 220),  (20, 160, 200),  (60, 200, 240)],  90, 170),
        (230, [(40, 210, 160),  (20, 190, 140),  (70, 220, 180)],  100, 190),
        (145, [(80, 230, 120),  (50, 210, 100),  (100, 240, 140)], 110, 210),
        (75,  [(140, 240, 90),  (100, 220, 70),  (160, 250, 110)], 130, 240),
    ]
    for radius, cols, a_min, a_max in ring_data:
        ring_l = layer()
        ring_d = ImageDraw.Draw(ring_l)
        # Points along the ring with scatter
        n_points = int(radius * 14)
        for i in range(n_points):
            angle = (i / n_points) * 2 * math.pi
            r_jitter = radius + rng.randint(-18, 18)
            px = cx + int(r_jitter * math.cos(angle))
            py = cy + int(r_jitter * math.sin(angle))
            if px < 0 or px >= W or py < 0 or py >= H:
                continue
            dot_r = rng.randint(2, 5)
            col = rng.choice(cols)
            alpha = rng.randint(a_min, a_max)
            ring_d.ellipse([(px - dot_r, py - dot_r), (px + dot_r, py + dot_r)],
                           fill=(col[0], col[1], col[2], alpha))
        base = comp(base, ring_l)

    # 3. Bright warm-white core — the secured Claude instance
    core_l = layer()
    core_d = ImageDraw.Draw(core_l)
    core_cols = [
        (255, 255, 220), (255, 240, 180), (255, 250, 200),
        (240, 220, 160), (255, 255, 255),
    ]
    for _ in range(3500):
        angle = rng.uniform(0, 2 * math.pi)
        r = rng.uniform(0, 55)
        px = cx + int(r * math.cos(angle))
        py = cy + int(r * math.sin(angle))
        if px < 0 or px >= W or py < 0 or py >= H:
            continue
        dot_r = rng.randint(2, 6)
        col = rng.choice(core_cols)
        # Denser and brighter toward the centre
        alpha = int(240 - (r / 55) * 140)
        core_d.ellipse([(px - dot_r, py - dot_r), (px + dot_r, py + dot_r)],
                       fill=(col[0], col[1], col[2], alpha))
    base = comp(base, core_l)

    # 4. Threat scatter — red and amber dots at perimeter, fading inward
    threat_l = layer()
    threat_d = ImageDraw.Draw(threat_l)
    threat_cols = [
        (220, 40, 40), (240, 80, 20), (200, 20, 60),
        (255, 140, 20), (230, 60, 30),
    ]
    for _ in range(2800):
        # Concentrate threats in left two-thirds and outer perimeter
        px = rng.randint(0, int(W * 0.72))
        py = rng.randint(0, H)
        # Distance from core determines alpha (farther = more visible threat)
        dist = math.sqrt((px - cx) ** 2 + (py - cy) ** 2)
        if dist < 90:
            continue  # don't breach the core
        fade = min(1.0, (dist - 90) / 350)
        alpha = int(fade * rng.randint(60, 180))
        dot_r = rng.randint(1, 4)
        col = rng.choice(threat_cols)
        threat_d.ellipse([(px - dot_r, py - dot_r), (px + dot_r, py + dot_r)],
                         fill=(col[0], col[1], col[2], alpha))
    base = comp(base, threat_l)

    # 5. Spectral halo arc sweeping overhead
    arc_l = layer()
    arc_d = ImageDraw.Draw(arc_l)
    arc_spectrum = [
        (220, 40, 180),  # violet
        (60,  80, 220),  # blue
        (20, 190, 180),  # cyan
        (60, 210, 80),   # green
        (200, 220, 40),  # yellow-green
        (240, 160, 20),  # amber
        (230, 60,  30),  # red-orange
    ]
    for _ in range(5000):
        angle = rng.uniform(math.pi * 1.1, math.pi * 2.0)  # upper arc
        r = rng.uniform(360, 500)
        px = cx + int(r * math.cos(angle))
        py = cy + int(r * math.sin(angle))
        if px < 0 or px >= W or py < 0 or py >= H:
            continue
        col = arc_spectrum[int((angle - math.pi * 1.1) / (math.pi * 0.9) * len(arc_spectrum)) % len(arc_spectrum)]
        alpha = rng.randint(28, 90)
        dot_r = rng.randint(1, 4)
        arc_d.ellipse([(px - dot_r, py - dot_r), (px + dot_r, py + dot_r)],
                      fill=(col[0], col[1], col[2], alpha))
    base = comp(base, arc_l)

    return base


def img_miro_20261130():
    """Joan Miró biomorphic style — Plugin Store launch, model retirements, ANT stock recovery.
    Deep-indigo sky background. Three large primary-coloured biomorphic blobs represent the
    day's converging stories: yellow = Plugins marketplace launch; red = Sonnet 4.5 sunset;
    blue = ANT stock recovery arc. Bold black outlines on every blob — Miró's cartoon clarity.
    Thin white connecting lines evoke market flows and integration wires between the stories.
    Scattered six-pointed star dots suggest plugin icons and stock-ticker notifications emerging
    from the dark indigo sky.
    """
    base = Image.new("RGB", (W, H), (18, 14, 56))  # deep indigo

    # 1. Three primary biomorphic blobs
    bl = layer()
    bd = ImageDraw.Draw(bl)
    # Yellow blob — upper-left: Plugins marketplace launch
    bd.ellipse([(40, 30), (420, 350)],
               fill=(240, 196, 20, 235), outline=(0, 0, 0, 255), width=7)
    bd.ellipse([(270, 240), (460, 390)],
               fill=(240, 196, 20, 140))   # organic tail
    # Red blob — upper-right: Sonnet 4.5 sunset
    bd.ellipse([(810, 20), (1150, 310)],
               fill=(212, 36, 52, 232), outline=(0, 0, 0, 255), width=7)
    # Blue blob — lower-centre: ANT stock recovery
    bd.ellipse([(360, 400), (740, 620)],
               fill=(24, 100, 210, 232), outline=(0, 0, 0, 255), width=6)
    base = comp(base, bl)

    # 2. Two smaller accent blobs
    ab = layer()
    abd = ImageDraw.Draw(ab)
    # Green accent — lower-left: developer migration action
    abd.ellipse([(50, 450), (280, 610)],
                fill=(40, 172, 80, 215), outline=(0, 0, 0, 255), width=5)
    # Coral accent — lower-right: Anthropic brand
    abd.ellipse([(880, 440), (1120, 610)],
                fill=(232, 115, 74, 215), outline=(0, 0, 0, 255), width=5)
    base = comp(base, ab)

    # 3. Thin white connecting lines — market flows and integration wires
    ll = layer()
    ld = ImageDraw.Draw(ll)
    ld.line([(230, 190), (550, 500)],  fill=(255, 255, 255, 110), width=2)
    ld.line([(980, 165), (640, 490)],  fill=(255, 255, 255, 100), width=2)
    ld.line([(165, 530), (380, 500)],  fill=(255, 255, 255, 80),  width=2)
    ld.line([(980, 525), (730, 500)],  fill=(255, 255, 255, 80),  width=2)
    base = comp(base, ll)

    # 4. Sweeping arc — stock recovery curve (yellow→blue)
    al = layer()
    ad = ImageDraw.Draw(al)
    ad.arc([(150, 50), (950, 550)], start=20, end=140,
           fill=(240, 220, 50, 155), width=4)
    base = comp(base, al)

    # 5. Six-pointed star dots — plugin icons and ticker notifications
    stl = layer()
    std = ImageDraw.Draw(stl)
    star_positions = [
        (600, 80), (700, 180), (1050, 380), (200, 390),
        (480, 160), (880, 190), (340, 560), (1070, 130),
        (140, 240), (770, 350),
    ]
    for sx, sy in star_positions:
        for ang in range(0, 360, 60):
            rad = math.radians(ang)
            ex = int(sx + 24 * math.cos(rad))
            ey = int(sy + 24 * math.sin(rad))
            std.ellipse([(ex - 5, ey - 5), (ex + 5, ey + 5)],
                        fill=(255, 255, 255, 215))
        std.ellipse([(sx - 7, sy - 7), (sx + 7, sy + 7)],
                    fill=(255, 255, 255, 230))
    base = comp(base, stl)

    # 6. Small scattered plugin-icon dots across the dark sky
    pl = layer()
    pd = ImageDraw.Draw(pl)
    dot_colours = [
        (240, 196, 20), (212, 36, 52), (24, 100, 210),
        (40, 172, 80), (232, 115, 74), (200, 200, 255),
    ]
    for _ in range(80):
        dx = rng.randint(0, W)
        dy = rng.randint(0, H)
        dr = rng.randint(3, 8)
        col = rng.choice(dot_colours)
        pd.ellipse([(dx - dr, dy - dr), (dx + dr, dy + dr)],
                   fill=(*col, rng.randint(60, 160)))
    base = comp(base, pl)

    return base


def img_malevich_20261201():
    """Kazimir Malevich Suprematist style — post-quantum cryptography and AI safety governance.
    Warm cream background. Bold tilted geometric shapes in black, crimson, navy, and cadmium yellow
    represent the geometric lattice structures of post-quantum cryptography (black), the safety
    pause (crimson), the NIST standards holding firm (navy), and the new governance framework
    (yellow). A thin white diagonal band cuts through the composition representing the
    unified platform launch. Small black squares and circles punctuate the negative space."""
    base = Image.new("RGB", (W, H), (245, 243, 234))  # warm cream Suprematist ground

    # 1. Subtle canvas texture — faint pencil-grey grain
    grain_l = layer(); gd = ImageDraw.Draw(grain_l)
    for i in range(0, W + H, 80):
        gd.line([(i, 0), (0, i)], fill=(180, 174, 162, 8), width=1)
    base = comp(base, grain_l)

    # 2. Dominant large black tilted rectangle — quantum lattice structure
    r1_l = layer(); r1d = ImageDraw.Draw(r1_l)
    # Tilted ~18° clockwise, centred upper-left quadrant
    cx1, cy1 = 290, 215
    w1, h1 = 420, 115
    angle1 = math.radians(18)
    cos1, sin1 = math.cos(angle1), math.sin(angle1)
    corners1 = [
        (cx1 + (dx * cos1 - dy * sin1), cy1 + (dx * sin1 + dy * cos1))
        for dx, dy in [(-w1//2, -h1//2), (w1//2, -h1//2), (w1//2, h1//2), (-w1//2, h1//2)]
    ]
    r1d.polygon(corners1, fill=(22, 20, 18, 255))
    base = comp(base, r1_l)

    # 3. Bold crimson rectangle — safety pause / 6-week delay
    r2_l = layer(); r2d = ImageDraw.Draw(r2_l)
    cx2, cy2 = 820, 160
    w2, h2 = 290, 380
    angle2 = math.radians(-8)
    cos2, sin2 = math.cos(angle2), math.sin(angle2)
    corners2 = [
        (cx2 + (dx * cos2 - dy * sin2), cy2 + (dx * sin2 + dy * cos2))
        for dx, dy in [(-w2//2, -h2//2), (w2//2, -h2//2), (w2//2, h2//2), (-w2//2, h2//2)]
    ]
    r2d.polygon(corners2, fill=(192, 32, 42, 240))
    base = comp(base, r2_l)

    # 4. Navy rectangle — NIST standards holding firm
    r3_l = layer(); r3d = ImageDraw.Draw(r3_l)
    cx3, cy3 = 460, 440
    w3, h3 = 340, 130
    angle3 = math.radians(-14)
    cos3, sin3 = math.cos(angle3), math.sin(angle3)
    corners3 = [
        (cx3 + (dx * cos3 - dy * sin3), cy3 + (dx * sin3 + dy * cos3))
        for dx, dy in [(-w3//2, -h3//2), (w3//2, -h3//2), (w3//2, h3//2), (-w3//2, h3//2)]
    ]
    r3d.polygon(corners3, fill=(14, 46, 128, 240))
    base = comp(base, r3_l)

    # 5. Cadmium yellow rectangle — governance framework / legislation
    r4_l = layer(); r4d = ImageDraw.Draw(r4_l)
    cx4, cy4 = 165, 490
    w4, h4 = 200, 80
    angle4 = math.radians(22)
    cos4, sin4 = math.cos(angle4), math.sin(angle4)
    corners4 = [
        (cx4 + (dx * cos4 - dy * sin4), cy4 + (dx * sin4 + dy * cos4))
        for dx, dy in [(-w4//2, -h4//2), (w4//2, -h4//2), (w4//2, h4//2), (-w4//2, h4//2)]
    ]
    r4d.polygon(corners4, fill=(232, 192, 20, 245))
    base = comp(base, r4_l)

    # 6. White diagonal band — unified platform launch cutting across
    band_l = layer(); bd = ImageDraw.Draw(band_l)
    # A thin parallelogram running lower-left to upper-right
    band_pts = [(0, 420), (160, 240), (340, 240), (180, 420)]
    bd.polygon(band_pts, fill=(255, 255, 255, 180))
    base = comp(base, band_l)

    # 7. Secondary small black square — accent top-right
    sq_l = layer(); sqd = ImageDraw.Draw(sq_l)
    sq_cx, sq_cy = 1050, 70
    sq_w, sq_h = 90, 90
    angle_sq = math.radians(30)
    cos_sq, sin_sq = math.cos(angle_sq), math.sin(angle_sq)
    sq_corners = [
        (sq_cx + (dx * cos_sq - dy * sin_sq), sq_cy + (dx * sin_sq + dy * cos_sq))
        for dx, dy in [(-sq_w//2, -sq_h//2), (sq_w//2, -sq_h//2), (sq_w//2, sq_h//2), (-sq_w//2, sq_h//2)]
    ]
    sqd.polygon(sq_corners, fill=(22, 20, 18, 240))
    base = comp(base, sq_l)

    # 8. Small crimson square — lower-right accent
    sq2_l = layer(); sq2d = ImageDraw.Draw(sq2_l)
    sq2_cx, sq2_cy = 1090, 530
    sq2_w, sq2_h = 60, 60
    angle_sq2 = math.radians(-20)
    cos_sq2, sin_sq2 = math.cos(angle_sq2), math.sin(angle_sq2)
    sq2_corners = [
        (sq2_cx + (dx * cos_sq2 - dy * sin_sq2), sq2_cy + (dx * sin_sq2 + dy * cos_sq2))
        for dx, dy in [(-sq2_w//2, -sq2_h//2), (sq2_w//2, -sq2_h//2), (sq2_w//2, sq2_h//2), (-sq2_w//2, sq2_h//2)]
    ]
    sq2d.polygon(sq2_corners, fill=(192, 32, 42, 220))
    base = comp(base, sq2_l)

    # 9. Black circle accent — punctuation in upper-right open space
    circ_l = layer(); cd = ImageDraw.Draw(circ_l)
    cd.ellipse([(950, 390), (1030, 470)], fill=(22, 20, 18, 220))
    base = comp(base, circ_l)

    # 10. Tiny yellow square — floating accent near centre
    sq3_l = layer(); sq3d = ImageDraw.Draw(sq3_l)
    sq3_cx, sq3_cy = 630, 340
    sq3_w = 36
    angle_sq3 = math.radians(45)
    cos_sq3, sin_sq3 = math.cos(angle_sq3), math.sin(angle_sq3)
    sq3_corners = [
        (sq3_cx + (dx * cos_sq3 - dy * sin_sq3), sq3_cy + (dx * sin_sq3 + dy * cos_sq3))
        for dx, dy in [(-sq3_w//2, -sq3_w//2), (sq3_w//2, -sq3_w//2), (sq3_w//2, sq3_w//2), (-sq3_w//2, sq3_w//2)]
    ]
    sq3d.polygon(sq3_corners, fill=(232, 192, 20, 230))
    base = comp(base, sq3_l)

    return base


def img_klee_20261202():
    """Paul Klee colour-cell grid — Agent Mesh theme: Claude Managed Agents on
    Amazon Bedrock, parallel-thread Projects coordinator, and API migration.
    Deep teal background. Irregular colour cells in cool blues (Bedrock regions),
    warm ambers (agent coordinator hubs), and bright greens (active threads).
    White node circles at intersections represent individual agents. Thin connecting
    lines between active-thread nodes form a visible mesh. A central gold hub marks
    the coordinator. Sparse dark grid lines complete the Klee structure."""
    import math as _math
    base = Image.new("RGB", (W, H), (10, 28, 42))  # deep ocean teal ground

    # 1. Klee colour-cell grid — cool/warm/active palette zones
    cell_w, cell_h = 68, 54
    cols_n = _math.ceil(W / cell_w) + 1
    rows_n = _math.ceil(H / cell_h) + 1

    # Three palette zones: bedrock-blue (left), coordinator-amber (centre), thread-green (right)
    blue_p   = [(18,  72, 128), (28,  95, 158), (12,  58, 108),
                (22,  82, 140), (35, 110, 170), (10,  48,  92)]
    amber_p  = [(185, 112,  22), (210, 138,  45), (228, 158,  58),
                (195, 122,  30), (218, 148,  52), (172,  98,  18)]
    green_p  = [(22,  138,  72), (38,  165,  90), (52,  185, 108),
                (28,  150,  80), (44,  172,  98), (18,  122,  60)]

    for row in range(rows_n):
        y0 = row * cell_h
        for col in range(cols_n):
            x0 = col * cell_w
            x_frac = (x0 + cell_w / 2) / W
            if x_frac < 0.35:
                palette = blue_p
            elif x_frac < 0.65:
                palette = amber_p
            else:
                palette = green_p
            idx = (row * 7 + col * 13) % len(palette)
            bc = palette[idx]
            r = max(0, min(255, bc[0] + rng.randint(-18, 18)))
            g = max(0, min(255, bc[1] + rng.randint(-18, 18)))
            b = max(0, min(255, bc[2] + rng.randint(-18, 18)))
            draw_b = ImageDraw.Draw(base)
            draw_b.rectangle([(x0, y0), (x0 + cell_w - 2, y0 + cell_h - 2)],
                             fill=(r, g, b))

    # 2. Dark Klee grid lines
    gd = ImageDraw.Draw(base)
    for col in range(cols_n + 1):
        gd.line([(col * cell_w, 0), (col * cell_w, H)],
                fill=(5, 12, 20), width=2)
    for row in range(rows_n + 1):
        gd.line([(0, row * cell_h), (W, row * cell_h)],
                fill=(5, 12, 20), width=2)

    # 3. White agent-node circles at a subset of intersections
    active_nodes = []
    for row in range(0, rows_n, 2):
        for col in range(0, cols_n, 2):
            nx = col * cell_w
            ny = row * cell_h
            r_n = rng.randint(5, 13)
            alpha = rng.randint(140, 200)
            nl = layer()
            nd = ImageDraw.Draw(nl)
            nd.ellipse([(nx - r_n, ny - r_n), (nx + r_n, ny + r_n)],
                       fill=(255, 255, 255, alpha), outline=(200, 220, 240, 100), width=1)
            base = comp(base, nl)
            active_nodes.append((nx, ny))

    # 4. Mesh connecting lines between nearby active nodes (agent communication)
    mesh_l = layer()
    md = ImageDraw.Draw(mesh_l)
    for i, (ax, ay) in enumerate(active_nodes):
        for bx, by in active_nodes[i+1:i+4]:
            dist = _math.hypot(bx - ax, by - ay)
            if dist < 220:
                alpha_line = max(20, int(90 - dist * 0.3))
                md.line([(ax, ay), (bx, by)], fill=(180, 220, 255, alpha_line), width=1)
    base = comp(base, mesh_l)

    # 5. Central coordinator hub — bright gold multi-ring burst at canvas centre
    cx_hub, cy_hub = W // 2, H // 2 - 20
    glow_specs = [(120, 15), (90, 30), (65, 55), (42, 90), (22, 140), (10, 200)]
    for rr, aa in glow_specs:
        gl = layer()
        gld = ImageDraw.Draw(gl)
        gld.ellipse([(cx_hub - rr, cy_hub - rr), (cx_hub + rr, cy_hub + rr)],
                    fill=(255, 210, 50, aa))
        base = comp(base, gl)

    # 6. Four satellite coordinator nodes — represent Bedrock regional hubs
    satellites = [
        (cx_hub - 240, cy_hub - 150),
        (cx_hub + 240, cy_hub - 150),
        (cx_hub - 240, cy_hub + 150),
        (cx_hub + 240, cy_hub + 150),
    ]
    sat_colors = [
        (60, 160, 240),   # blue — Bedrock
        (60, 160, 240),
        (80, 200, 120),   # green — threads
        (80, 200, 120),
    ]
    for (sx, sy), sc in zip(satellites, sat_colors):
        # Spoke from centre to satellite
        spoke_l = layer()
        spd = ImageDraw.Draw(spoke_l)
        spd.line([(cx_hub, cy_hub), (sx, sy)], fill=(255, 210, 50, 60), width=2)
        base = comp(base, spoke_l)
        # Satellite node
        sat_l = layer()
        satd = ImageDraw.Draw(sat_l)
        for sr, sa in [(38, 25), (28, 55), (18, 100), (10, 170)]:
            satd.ellipse([(sx - sr, sy - sr), (sx + sr, sy + sr)],
                         fill=(sc[0], sc[1], sc[2], sa))
        base = comp(base, sat_l)

    return base


def img_lissitzky_20261203():
    """El Lissitzky Constructivism — On-Prem Launch, Wellbeing Research, Code Tools.
    Cream background. Diagonal red band from lower-left to upper-right signals the
    research breakthrough trajectory. Three horizontal black bars with decreasing
    length represent the ranked comparison (agentic review > fuzzing > symbolic).
    Node circles mark bar endpoints. Bold black frame rules, thin column divider,
    and scattered red accent squares complete the constructivist composition."""
    base = Image.new("RGB", (W, H), (245, 242, 232))  # classic Lissitzky cream

    # 1. Diagonal red breakthrough band (lower-left to upper-right)
    dl = layer()
    dd = ImageDraw.Draw(dl)
    dd.polygon([(0, H), (200, H), (W, 0), (W - 200, 0)], fill=(210, 25, 25, 195))
    base = comp(base, dl)

    # 2. Bold black top rule
    tl = layer()
    td = ImageDraw.Draw(tl)
    td.rectangle([(0, 0), (W, 46)], fill=(15, 15, 15, 255))
    base = comp(base, tl)

    # 3. Three horizontal comparison bars — decreasing length (ranked results)
    bl = layer()
    bd = ImageDraw.Draw(bl)
    for y, x_end in [(155, 850), (278, 560), (401, 310)]:
        bd.rectangle([(55, y), (x_end, y + 28)], fill=(15, 15, 15, 240))
    base = comp(base, bl)

    # 4. Node circles at bar right endpoints
    nl = layer()
    nd = ImageDraw.Draw(nl)
    for y_bar, x_node in [(155, 850), (278, 560), (401, 310)]:
        cx, cy = x_node, y_bar + 14
        nd.ellipse([(cx - 24, cy - 24), (cx + 24, cy + 24)], fill=(15, 15, 15, 255))
        nd.ellipse([(cx - 14, cy - 14), (cx + 14, cy + 14)], fill=(245, 242, 232, 255))
        nd.ellipse([(cx - 6, cy - 6), (cx + 6, cy + 6)], fill=(210, 25, 25, 255))
    base = comp(base, nl)

    # 5. Black right vertical bar (frame)
    rl = layer()
    rd = ImageDraw.Draw(rl)
    rd.rectangle([(W - 46, 46), (W, H)], fill=(15, 15, 15, 255))
    base = comp(base, rl)

    # 6. Black bottom rule (frame)
    bbl = layer()
    bbd = ImageDraw.Draw(bbl)
    bbd.rectangle([(0, H - 46), (W - 46, H)], fill=(15, 15, 15, 255))
    base = comp(base, bbl)

    # 7. Thin vertical column divider rule
    vl = layer()
    vd = ImageDraw.Draw(vl)
    vd.rectangle([(55, 46), (58, H - 46)], fill=(15, 15, 15, 160))
    base = comp(base, vl)

    # 8. Small red accent squares — scattered data/event markers
    sl = layer()
    sd = ImageDraw.Draw(sl)
    for x, y in [(115, 82), (230, 490), (370, 180), (610, 450), (730, 100),
                 (920, 340), (1060, 210), (170, 530), (480, 70)]:
        sd.rectangle([(x, y), (x + 18, y + 18)], fill=(210, 25, 25, 185))
    base = comp(base, sl)

    return base


def img_kandinsky_20261204():
    """Wassily Kandinsky style — Anthropic joins Nasdaq-100; Claude on Apple Watch; Economic Futures Fund.
    Prussian-blue background. A large golden disc upper-right represents the Nasdaq-100 index sun —
    Anthropic's arrival on the index. A compact teal circle lower-centre echoes the Apple Watch form
    factor. Radiating diagonal grid lines evoke market data. A bold red triangle points upward — the
    Economic Futures Fund lifting labour and society. Scattered white dots are research participants
    and passive-fund inflows. Coral tension slash, Kandinsky-black arcs, vivid primary scatter.
    """
    base = Image.new("RGB", (W, H), (18, 34, 72))   # prussian-blue

    # 1. Diagonal grid — market data, index weighting
    gl = layer()
    gd = ImageDraw.Draw(gl)
    step = 65
    lc = (255, 255, 255, 20)
    for offset in range(-H, W + H, step):
        gd.line([(offset, 0), (offset + H, H)], fill=lc, width=1)
    for offset in range(0, W + H + step, step):
        gd.line([(offset, 0), (offset - H, H)], fill=lc, width=1)
    base = comp(base, gl)

    # 2. Large golden disc — Nasdaq-100 index sun (upper-right)
    nl = layer()
    nd = ImageDraw.Draw(nl)
    nd.ellipse([(820, -120), (1280, 340)], fill=(255, 210, 10, 220),
               outline=(0, 0, 0, 255), width=7)
    # Inner bright core
    nd.ellipse([(930, -30), (1170, 210)], fill=(255, 240, 120, 180))
    base = comp(base, nl)

    # 3. Red upward triangle — Economic Futures Fund, labour market uplift
    tl = layer()
    td = ImageDraw.Draw(tl)
    td.polygon([(240, 580), (540, 580), (390, 150)],
               fill=(215, 35, 50, 215), outline=(0, 0, 0, 255))
    base = comp(base, tl)

    # 4. Compact teal disc — Apple Watch form factor (lower-centre)
    wl = layer()
    wd = ImageDraw.Draw(wl)
    wd.ellipse([(520, 380), (760, 580)], fill=(22, 185, 180, 210),
               outline=(0, 0, 0, 255), width=5)
    # Watch face inner ring
    wd.ellipse([(555, 410), (725, 550)], fill=(0, 0, 0, 0),
               outline=(255, 255, 255, 160), width=3)
    # Watch crown dot
    wd.ellipse([(760, 460), (790, 490)], fill=(22, 185, 180, 230),
               outline=(0, 0, 0, 255), width=3)
    base = comp(base, wl)

    # 5. Coral tension slash — Kandinsky diagonal energy
    sl = layer()
    sd = ImageDraw.Draw(sl)
    sd.line([(60, 560), (460, 30)], fill=(232, 115, 74, 230), width=8)
    sd.line([(780, 600), (1000, 300)], fill=(232, 115, 74, 150), width=4)
    base = comp(base, sl)

    # 6. Bold black arcs — Kandinsky's characteristic structure
    al = layer()
    ad = ImageDraw.Draw(al)
    ad.arc([(30, 30), (500, 500)], start=250, end=60,
           fill=(0, 0, 0, 230), width=9)
    ad.arc([(700, 300), (1180, 630)], start=180, end=320,
           fill=(30, 90, 220, 180), width=6)
    base = comp(base, al)

    # 7. Scatter dots — passive fund inflows + research participants
    pl = layer()
    pd = ImageDraw.Draw(pl)
    pts = [
        (60, 80), (120, 50), (180, 100), (250, 70), (310, 110),
        (40, 160), (100, 200), (160, 155), (220, 190), (280, 150),
        (600, 60), (660, 30), (720, 75), (780, 50),
        (840, 370), (900, 400), (960, 365), (1020, 400), (1080, 375),
        (100, 440), (160, 480), (220, 450), (280, 490),
        (870, 490), (930, 530), (990, 500), (1050, 545),
        (440, 240), (500, 210), (560, 250), (620, 220),
    ]
    colors_p = [
        (255, 215, 0, 220), (220, 30, 50, 220), (255, 255, 255, 200),
        (0, 240, 255, 200), (255, 120, 20, 220), (150, 50, 200, 200),
        (50, 220, 50, 220),
    ]
    for i, (px, py) in enumerate(pts):
        r = rng.randint(4, 9)
        col = colors_p[i % len(colors_p)]
        pd.ellipse([(px - r, py - r), (px + r, py + r)],
                   fill=col, outline=(0, 0, 0, 200), width=2)
    base = comp(base, pl)

    # 8. Purple small circle — fund endowment marker
    fc = layer()
    fd = ImageDraw.Draw(fc)
    fd.ellipse([(60, 320), (170, 430)], fill=(155, 55, 200, 200),
               outline=(0, 0, 0, 255), width=4)
    base = comp(base, fc)

    return base


def img_leger_20261205():
    """Fernand Léger style — Claude Science Workbench beta; Terraform provider v0.1.0; sidebar redesign.
    Dark charcoal background. Bold cylindrical tubes in primary red, blue, yellow represent scientific
    pipelines and infrastructure stacks. Flat mechanical rectangles evoke Terraform HCL blocks stacked
    as infrastructure. A large white circular dial sits upper-right as a scientific instrument face.
    Black outlines throughout; coral accent stripe for the new sidebar panel. Industrial energy.
    """
    base = Image.new("RGB", (W, H), (22, 22, 28))   # near-black charcoal

    # 1. Background texture — faint horizontal rules (industrial grid)
    gl = layer()
    gd = ImageDraw.Draw(gl)
    for y in range(0, H, 28):
        gd.line([(0, y), (W, y)], fill=(255, 255, 255, 12), width=1)
    base = comp(base, gl)

    # 2. Large white circular instrument dial — scientific workbench (upper-right)
    dl = layer()
    dd = ImageDraw.Draw(dl)
    dd.ellipse([(820, -80), (1260, 360)], fill=(240, 240, 230, 220),
               outline=(0, 0, 0, 255), width=10)
    # Inner ring
    dd.ellipse([(880, -20), (1200, 300)], fill=(0, 0, 0, 0),
               outline=(0, 0, 0, 255), width=5)
    # Tick marks around dial
    import math as _math
    cx, cy, r = 1040, 140, 190
    for i in range(12):
        angle = _math.radians(i * 30 - 90)
        x0 = cx + int((r - 20) * _math.cos(angle))
        y0 = cy + int((r - 20) * _math.sin(angle))
        x1 = cx + int(r * _math.cos(angle))
        y1 = cy + int(r * _math.sin(angle))
        dd.line([(x0, y0), (x1, y1)], fill=(0, 0, 0, 230), width=5)
    base = comp(base, dl)

    # 3. Bold red horizontal cylinder (tube) — left-centre, scientific pipeline
    rl = layer()
    rd = ImageDraw.Draw(rl)
    rd.rectangle([(0, 230), (680, 310)], fill=(210, 30, 30, 240))
    rd.ellipse([(640, 215), (710, 325)], fill=(180, 20, 20, 240))
    rd.ellipse([(-30, 215), (40, 325)], fill=(240, 60, 60, 220))
    rd.rectangle([(0, 231), (680, 251)], fill=(255, 90, 90, 100))
    base = comp(base, rl)

    # 4. Blue vertical cylinder — Terraform infrastructure stack
    bl = layer()
    bd = ImageDraw.Draw(bl)
    bd.rectangle([(140, 0), (220, 630)], fill=(30, 80, 200, 230))
    bd.ellipse([(120, -15), (240, 55)], fill=(50, 100, 220, 220))
    bd.ellipse([(120, 575), (240, 645)], fill=(20, 60, 180, 220))
    bd.rectangle([(141, 0), (161, 630)], fill=(100, 150, 255, 100))
    base = comp(base, bl)

    # 5. Yellow Terraform HCL blocks — stacked flat rectangles (lower-left)
    yl = layer()
    yd = ImageDraw.Draw(yl)
    for i, (x, y, w, h_rect) in enumerate([
        (260, 420, 320, 50),
        (260, 480, 260, 50),
        (260, 360, 200, 50),
    ]):
        shade = 220 - i * 15
        yd.rectangle([(x, y), (x + w, y + h_rect)],
                     fill=(shade, int(shade * 0.85), 0, 230),
                     outline=(0, 0, 0, 255), width=4)
    base = comp(base, yl)

    # 6. Coral accent vertical stripe — new sidebar panel
    sl = layer()
    sd = ImageDraw.Draw(sl)
    sd.rectangle([(600, 0), (650, 630)], fill=(232, 115, 74, 180))
    sd.rectangle([(600, 0), (610, 630)], fill=(255, 160, 100, 120))
    base = comp(base, sl)

    # 7. Black outlines on key shapes — Léger's signature bold contours
    ol = layer()
    od = ImageDraw.Draw(ol)
    od.rectangle([(0, 230), (680, 310)], fill=None, outline=(0, 0, 0, 255), width=5)
    od.rectangle([(140, 0), (220, 630)], fill=None, outline=(0, 0, 0, 255), width=5)
    od.rectangle([(600, 0), (650, 630)], fill=None, outline=(0, 0, 0, 255), width=3)
    base = comp(base, ol)

    # 8. White mechanical bolt/rivet dots — industrial texture
    ml = layer()
    md = ImageDraw.Draw(ml)
    rivets = [
        (142, 195), (218, 195), (142, 435), (218, 435),
        (598, 195), (652, 195), (598, 435), (652, 435),
        (680, 232), (680, 308), (0, 232), (0, 308),
        (380, 420), (380, 530), (520, 420), (520, 480),
    ]
    for rx, ry in rivets:
        md.ellipse([(rx - 6, ry - 6), (rx + 6, ry + 6)],
                   fill=(240, 240, 230, 230), outline=(0, 0, 0, 220), width=2)
    base = comp(base, ml)

    return base


def img_delaunay_20261206():
    """Robert Delaunay Orphism style — pretraining loss curves, multi-metric capability oversight.
    Deep near-black bg. Five large spectral-ring disc stacks arranged in a loose arc
    represent distinct capability metrics converging on the same frontier point.
    Radiating arc connectors between focal nodes echo the many-to-one measurement theme.
    A dense dot-grid gradient in the lower half evokes data-point density / loss-curve scatter.
    Satellite mini-discs in corners add depth."""
    base = Image.new("RGB", (W, H), (6, 8, 22))   # deep near-black bg

    # 1. Five large spectral disc stacks — five distinct capability metrics
    disc_defs = [
        (200,  200, 210,   0),   # A — warm red→yellow   (pretraining loss axis)
        (600,  120, 195,  85),   # B — yellow→green      (Epoch Capabilities Index)
        (1000, 220, 200, 185),   # C — teal→violet       (monitor-evasion eval)
        (780,  450, 180,  40),   # D — orange→cyan       (RL capability gain)
        (380,  440, 160, 270),   # E — violet→red        (AI-research acceleration)
    ]
    for cx, cy, max_r, h0 in disc_defs:
        dl = layer()
        dd = ImageDraw.Draw(dl)
        n_rings = 13
        for i in range(n_rings, 0, -1):
            r = int(max_r * i / n_rings)
            hue = (h0 + (n_rings - i) * 25) % 360
            h_i = hue / 60.0
            f   = h_i - int(h_i)
            v, s = 215, 0.88
            p = int(v * (1 - s))
            q = int(v * (1 - s * f))
            t = int(v * (1 - s * (1 - f)))
            hi = int(h_i) % 6
            rgb_map = [(v, t, p), (q, v, p), (p, v, t), (p, q, v), (t, p, v), (v, p, q)]
            r_, g_, b_ = rgb_map[hi]
            alpha = 42 + int(50 * (1 - i / n_rings))
            dd.ellipse([(cx - r, cy - r), (cx + r, cy + r)], fill=(r_, g_, b_, alpha))
        base = comp(base, dl)

    # 2. Luminous node circles at disc centres — metric focal points
    nl = layer()
    nd = ImageDraw.Draw(nl)
    for cx, cy, _, _ in disc_defs:
        nd.ellipse([(cx - 20, cy - 20), (cx + 20, cy + 20)], fill=(255, 255, 255, 215))
        nd.ellipse([(cx - 8,  cy - 8),  (cx + 8,  cy + 8)],  fill=(6, 8, 22, 255))
    base = comp(base, nl)

    # 3. Arc connectors — linking nodes to suggest convergent oversight
    acl = layer()
    acd = ImageDraw.Draw(acl)
    acd.arc([(100, 60),  (1050, 540)], start=195, end=345, fill=(255, 240, 140, 65), width=3)
    acd.arc([(250, 30),  (900, 500)],  start=310, end=  5,  fill=(150, 230, 255, 55), width=2)
    acd.arc([(50,  150), (750, 490)],  start=  5, end=150,  fill=(200, 255, 180, 50), width=2)
    acd.arc([(430, 100), (1150, 520)], start=160, end=270,  fill=(255, 185, 220, 48), width=2)
    base = comp(base, acl)

    # 4. Loss-curve dot-grid — data-point scatter across lower half of canvas
    dotl = layer()
    dotd = ImageDraw.Draw(dotl)
    dot_cols = [(255, 210, 55), (60, 220, 185), (225, 85, 170), (135, 205, 255), (245, 145, 30)]
    for _ in range(240):
        dx = rng.randint(0, W)
        # Weight towards the lower half (loss curve region)
        dy = rng.randint(H // 3, H)
        dr = rng.randint(2, 5)
        dc = dot_cols[rng.randint(0, len(dot_cols) - 1)]
        dotd.ellipse([(dx - dr, dy - dr), (dx + dr, dy + dr)], fill=(*dc, 90))
    base = comp(base, dotl)

    # 5. Satellite accent discs at canvas periphery — supporting metric signals
    sal = layer()
    sad = ImageDraw.Draw(sal)
    accents = [
        (95,  60, 55,  20),    # top-left — warm
        (1105, 80, 65, 310),   # top-right — violet-magenta
        (155, 560, 50,  50),   # bottom-left — orange
        (1055, 520, 60, 190),  # bottom-right — teal
        (575,  540, 44, 120),  # bottom-centre — yellow-green
        (1000, 345, 38, 265),  # mid-right — purple
    ]
    for ax, ay, ar, ah in accents:
        for i in range(5, 0, -1):
            r = int(ar * i / 5)
            hue = (ah + i * 30) % 360
            h_i = hue / 60.0
            f = h_i - int(h_i)
            v, s = 200, 0.80
            p = int(v * (1 - s))
            q = int(v * (1 - s * f))
            t = int(v * (1 - s * (1 - f)))
            hi = int(h_i) % 6
            rgb_map = [(v, t, p), (q, v, p), (p, v, t), (p, q, v), (t, p, v), (v, p, q)]
            r_, g_, b_ = rgb_map[hi]
            sad.ellipse([(ax - r, ay - r), (ax + r, ay + r)], fill=(r_, g_, b_, 40))
    base = comp(base, sal)

    return base


def img_rothko_20261207():
    """Mark Rothko colour field — IPO close, service outage, Dispatch retirement.
    Three luminous bands: deep midnight-blue (the gravity of a historic IPO), warm
    amber-gold (the financial milestone), cool slate-grey (endings and transitions).
    Background is near-black; a soft teal bloom at upper-right evokes the Nasdaq
    ticker going live and then briefly going dark."""
    base = Image.new("RGB", (W, H), (14, 12, 20))   # very dark near-black

    def soft_band(img, y0, y1, colour, feather=65, margin=70):
        """Rothko soft-edged colour band with feathered top and bottom."""
        bl = layer()
        bd = ImageDraw.Draw(bl)
        r, g, b = colour
        # Core solid rectangle
        bd.rectangle([(margin, y0 + feather), (W - margin, y1 - feather)],
                     fill=(r, g, b, 215))
        # Feather top edge
        for i in range(feather):
            alpha = int(190 * (i / feather))
            bd.rectangle([(margin + i, y0 + i), (W - margin - i, y0 + i + 1)],
                         fill=(r, g, b, alpha))
        # Feather bottom edge
        for i in range(feather):
            alpha = int(190 * ((feather - i) / feather))
            bd.rectangle([(margin + i, y1 - i - 1), (W - margin - i, y1 - i)],
                         fill=(r, g, b, alpha))
        return comp(img, bl)

    # Top band — deep midnight blue: the weight of a historic IPO closing
    base = soft_band(base, 25, 240, (22, 48, 108), feather=60, margin=65)

    # Middle band — warm amber-gold: $119.5B, the financial milestone (widest)
    base = soft_band(base, 215, 435, (192, 128, 28), feather=70, margin=55)

    # Bottom band — cool slate-grey with blue tint: outage, endings, Dispatch retiring
    base = soft_band(base, 408, 605, (52, 68, 88), feather=58, margin=65)

    # Inner luminous glow on the gold band — warmth of the IPO milestone
    gl = layer()
    gd = ImageDraw.Draw(gl)
    for i in range(50):
        alpha = int(55 * (1 - i / 50))
        gd.rectangle([(160 + i, 275 + i), (W - 160 - i, 375 - i)],
                     fill=(250, 210, 70, alpha))
    base = comp(base, gl)

    # Teal bloom upper-right — Nasdaq ticker going live / brief outage shadow
    tl = layer()
    td = ImageDraw.Draw(tl)
    for i in range(90):
        alpha = int(35 * (1 - i / 90))
        td.ellipse([(W - 300 - i * 2, 10 - i), (W - 10 + i, 190 + i * 2)],
                   fill=(30, 155, 170, alpha))
    base = comp(base, tl)

    return base


def img_moholy_20261208():
    """László Moholy-Nagy Bauhaus — transparency, trust, and open accountability.
    White-cream background, large overlapping semi-transparent primary circles,
    bold structural grid, and primary-coloured solid anchors. Evokes the themes
    of model lifecycle transparency (Sonnet 4.6 sunset), scientific openness
    (London AI summit), and legal accountability (Bloomsbury settlement)."""
    base = Image.new("RGB", (W, H), (248, 247, 242))   # warm near-white Bauhaus canvas

    # 1. Large overlapping translucent circles — Moholy photogram core motif
    circles = [
        (260, 190, 220, (220, 35, 35, 80)),      # red — legal accountability
        (520, 260, 195, (25, 80, 210, 72)),       # blue — scientific transparency
        (380, 150, 170, (215, 185, 0, 65)),       # yellow — openness / trust
        (700, 230, 160, (25, 80, 210, 60)),       # blue right — model data
        (230, 380, 140, (220, 35, 35, 52)),       # red lower-left
        (610, 390, 150, (215, 185, 0, 55)),       # yellow lower-right
        (800, 140, 115, (40, 160, 80, 55)),       # green accent — science / growth
        (950, 350, 130, (220, 35, 35, 45)),       # red far-right
    ]
    for cx, cy, r, col in circles:
        cl = layer()
        cd = ImageDraw.Draw(cl)
        cd.ellipse([(cx - r, cy - r), (cx + r, cy + r)],
                   fill=col, outline=(0, 0, 0, 100), width=3)
        base = comp(base, cl)

    # 2. Semi-transparent rectangular overlays — Bauhaus constructive geometry
    rects = [
        (650,  50, 1150, 370, (25, 80, 210, 44)),   # large blue right
        (810, 155, 1180, 510, (220, 35, 35, 38)),    # large red far-right
        (730, 310, 1080, 590, (215, 185, 0, 48)),    # yellow lower-right
        (870,  40, 1160, 215, (0, 0, 0, 20)),        # dark accent top-right
        (100, 420, 460, 580, (25, 80, 210, 30)),     # blue lower-left tint
    ]
    for x0, y0, x1, y1, col in rects:
        rl = layer()
        rd = ImageDraw.Draw(rl)
        rd.rectangle([(x0, y0), (x1, y1)], fill=col, outline=(0, 0, 0, 80), width=2)
        base = comp(base, rl)

    # 3. Thin black structural grid — Bauhaus engineering precision
    gl = layer()
    gd = ImageDraw.Draw(gl)
    for y in [158, 315, 472]:
        gd.line([(0, y), (W, y)], fill=(20, 20, 20, 160), width=2)
    for x in [395, 660, 940]:
        gd.line([(x, 0), (x, H)], fill=(20, 20, 20, 160), width=2)
    base = comp(base, gl)

    # 4. Solid primary anchors — bold shapes that ground the composition
    al = layer()
    ad = ImageDraw.Draw(al)
    # Black filled circle — upper-right anchor (clarity, finality)
    ad.ellipse([(1040, 24), (1148, 132)], fill=(12, 12, 12, 255))
    # Red square — lower-left anchor (legal settlement weight)
    ad.rectangle([(36, 492), (148, 604)], fill=(210, 18, 18, 255))
    # Yellow triangle — lower-centre (science pointing forward)
    ad.polygon([(545, 605), (625, 438), (705, 605)], fill=(210, 178, 0, 215))
    # Blue horizontal bar — left mid (transparency axis)
    ad.rectangle([(0, 312), (380, 320)], fill=(25, 80, 210, 210))
    # Green small circle — upper-centre (growth / science accent)
    ad.ellipse([(555, 38), (615, 98)], fill=(40, 160, 80, 220))
    base = comp(base, al)

    # 5. Photogram scatter — tiny primary dots suggesting data signals
    dl = layer()
    dd = ImageDraw.Draw(dl)
    dot_cols = [
        (210, 18, 18, 140), (25, 80, 210, 140),
        (210, 178, 0, 140), (12, 12, 12, 120), (40, 160, 80, 130),
    ]
    for _ in range(140):
        dx = rng.randint(0, W)
        dy = rng.randint(0, H)
        dr = rng.randint(2, 6)
        dc = dot_cols[rng.randint(0, len(dot_cols) - 1)]
        dd.ellipse([(dx - dr, dy - dr), (dx + dr, dy + dr)], fill=dc)
    base = comp(base, dl)

    return base


def img_balla_20261209():
    """Giacomo Balla Futurist style — simultaneous launch energy.
    Near-black background, radiating colour planes from multiple vanishing
    points, motion lines in primary colours, velocity arcs. Evokes the
    simultaneous product releases of Dec 9: Slack GA, Code v2.1.340, and
    the Cyber Safeguards policy update."""
    base = Image.new("RGB", (W, H), (10, 10, 18))   # near-black futurist night

    # 1. Radiating colour planes from two vanishing points — Balla force lines
    vps = [(200, 315), (1050, 290)]
    plane_cols = [
        (220, 55, 30, 70),   # vermilion
        (230, 160, 0, 65),   # golden yellow
        (20, 90, 220, 72),   # electric blue
        (190, 220, 20, 60),  # acid green
        (200, 40, 200, 55),  # violet
        (220, 100, 0, 60),   # orange
    ]
    for vx, vy in vps:
        for i, col in enumerate(plane_cols):
            angle = math.radians(i * 28 + (15 if vx < 600 else 8))
            spread = math.radians(14)
            pts = [(vx, vy)]
            for a in [angle - spread, angle, angle + spread]:
                pts.append((vx + int(math.cos(a) * 1400),
                             vy + int(math.sin(a) * 1400)))
            pl = layer()
            pd = ImageDraw.Draw(pl)
            pd.polygon(pts, fill=col)
            base = comp(base, pl)

    # 2. Bold motion arcs — velocity streaks across the canvas
    ml = layer()
    md = ImageDraw.Draw(ml)
    arc_data = [
        ( 80, 100, 420, 420, 200, 320, (220, 55, 30, 180), 5),
        (300, 60,  700, 380, 180, 340, (230, 160, 0, 170), 4),
        (500, 200, 950, 510, 220, 310, (20, 90, 220, 180), 5),
        (700, 50, 1150, 400, 190, 350, (190, 220, 20, 155), 4),
        (100, 340, 580, 580, 250, 310, (200, 40, 200, 160), 4),
        (650, 300, 1180, 580, 230, 330, (220, 100, 0, 165), 4),
    ]
    for x0, y0, x1, y1, sa, ea, col, w in arc_data:
        md.arc([(x0, y0), (x1, y1)], start=sa, end=ea, fill=col, width=w)
    base = comp(base, ml)

    # 3. Concentric speed rings from canvas centre — Balla rotational motif
    cx, cy = W // 2, H // 2
    rl = layer()
    rd = ImageDraw.Draw(rl)
    ring_cols = [
        (220, 55, 30, 90), (230, 160, 0, 80), (20, 90, 220, 85),
        (190, 220, 20, 75), (200, 40, 200, 70),
    ]
    for i, col in enumerate(ring_cols):
        r = 60 + i * 70
        rd.ellipse([(cx - r, cy - r), (cx + r, cy + r)],
                   outline=col, width=3)
    base = comp(base, rl)

    # 4. Bright solid primary anchors — Futurist force nodes
    al = layer()
    ad = ImageDraw.Draw(al)
    # Red triangle — upper-left (Slack launch)
    ad.polygon([(60, 60), (200, 60), (130, 190)], fill=(220, 30, 20, 240))
    # Yellow square — upper-right (Code release)
    ad.rectangle([(980, 48), (1130, 148)], fill=(225, 170, 0, 240))
    # Blue circle — lower-left (crypto policy)
    ad.ellipse([(60, 450), (190, 580)], fill=(20, 85, 220, 240))
    # Green diamond — lower-right
    ad.polygon([(1080, 480), (1150, 540), (1080, 600), (1010, 540)],
               fill=(160, 215, 15, 230))
    # White central flash — peak velocity moment
    ad.ellipse([(cx - 22, cy - 22), (cx + 22, cy + 22)],
               fill=(255, 255, 255, 220))
    base = comp(base, al)

    # 5. Velocity dot scatter — kinetic energy particles
    dl = layer()
    dd = ImageDraw.Draw(dl)
    dot_cols = [
        (220, 55, 30, 160), (230, 160, 0, 155), (20, 90, 220, 155),
        (190, 220, 20, 145), (255, 255, 255, 120), (200, 40, 200, 150),
    ]
    for _ in range(200):
        dx = rng.randint(0, W)
        dy = rng.randint(0, H)
        dr = rng.randint(1, 5)
        dc = dot_cols[rng.randint(0, len(dot_cols) - 1)]
        dd.ellipse([(dx - dr, dy - dr), (dx + dr, dy + dr)], fill=dc)
    base = comp(base, dl)

    return base


def img_mondrian_20261210():
    """Piet Mondrian Broadway Boogie-Woogie style — async coordination theme.
    Off-white background, yellow grid bands, red and blue filled cells at
    intersections, pulsing dot sequences along grid lines to evoke async
    message passing and structured API data flow."""
    base = Image.new("RGB", (W, H), (245, 240, 225))   # off-white Mondrian ground

    YELLOW = (255, 213, 0)
    RED    = (214, 36, 36)
    BLUE   = (28, 74, 194)
    BLACK  = (18, 18, 18)

    # 1. Vertical and horizontal yellow grid bands
    grid_x = [0, 110, 220, 340, 460, 580, 700, 820, 940, 1060, 1170, W]
    grid_y = [0, 90, 180, 280, 380, 470, 560, H]
    band_w = 18

    draw = ImageDraw.Draw(base)
    for gx in grid_x[1:-1]:
        draw.rectangle([(gx - band_w // 2, 0), (gx + band_w // 2, H)], fill=YELLOW)
    for gy in grid_y[1:-1]:
        draw.rectangle([(0, gy - band_w // 2), (W, gy + band_w // 2)], fill=YELLOW)

    # 2. Large filled grid cells — red, blue, yellow accent rectangles
    inset = band_w // 2 + 2
    colored_cells = [
        (0, 0, RED),    (3, 2, BLUE),  (7, 0, RED),
        (9, 1, BLUE),   (1, 3, BLUE),  (5, 2, RED),
        (6, 4, BLUE),   (2, 5, RED),   (8, 3, RED),
        (4, 1, BLUE),   (10, 4, RED),  (0, 5, BLUE),
        (3, 4, RED),    (7, 3, BLUE),  (1, 1, RED),
        (9, 5, BLUE),   (5, 5, RED),   (6, 2, BLUE),
    ]
    for ci, cj, col in colored_cells:
        if ci < len(grid_x) - 1 and cj < len(grid_y) - 1:
            x0 = grid_x[ci] + (band_w // 2) + inset
            y0 = grid_y[cj] + (band_w // 2) + inset
            x1 = grid_x[ci + 1] - (band_w // 2) - inset
            y1 = grid_y[cj + 1] - (band_w // 2) - inset
            if x1 > x0 and y1 > y0:
                draw.rectangle([(x0, y0), (x1, y1)], fill=col)

    # 3. Dot sequences along grid lines — evoke async message packets
    dot_layer = layer()
    dd = ImageDraw.Draw(dot_layer)
    dot_colors_v = [RED, BLUE, YELLOW, RED, BLUE]
    dot_colors_h = [BLUE, RED, YELLOW, BLUE, RED]
    dot_r = 5
    spacing = 28
    for gx in grid_x[1:-1]:
        for y in range(spacing, H, spacing):
            col = dot_colors_v[rng.randint(0, len(dot_colors_v) - 1)]
            alpha = rng.randint(160, 240)
            dd.ellipse([(gx - dot_r, y - dot_r), (gx + dot_r, y + dot_r)],
                       fill=(col[0], col[1], col[2], alpha))
    for gy in grid_y[1:-1]:
        for x in range(spacing, W, spacing):
            col = dot_colors_h[rng.randint(0, len(dot_colors_h) - 1)]
            alpha = rng.randint(160, 240)
            dd.ellipse([(x - dot_r, gy - dot_r), (x + dot_r, gy + dot_r)],
                       fill=(col[0], col[1], col[2], alpha))
    base = comp(base, dot_layer)

    # 4. Black border lines along grid — crisp Mondrian outline
    draw2 = ImageDraw.Draw(base)
    line_w = 3
    for gx in grid_x[1:-1]:
        draw2.line([(gx - band_w // 2, 0), (gx - band_w // 2, H)], fill=BLACK, width=line_w)
        draw2.line([(gx + band_w // 2, 0), (gx + band_w // 2, H)], fill=BLACK, width=line_w)
    for gy in grid_y[1:-1]:
        draw2.line([(0, gy - band_w // 2), (W, gy - band_w // 2)], fill=BLACK, width=line_w)
        draw2.line([(0, gy + band_w // 2), (W, gy + band_w // 2)], fill=BLACK, width=line_w)

    return base


def img_franzmarc_20261211():
    """Franz Marc jewel-toned style — AI safety alert, Model 7 risk assessment theme."""
    # Deep cobalt background — the unknowable depth of an emerging risk
    base = Image.new("RGB", (W, H), (14, 32, 90))

    # 1. Rolling landscape forms — Franz Marc's organic foundation
    # Three depth layers: dark emerald foreground, teal mid, cobalt far
    fl = layer()
    fd = ImageDraw.Draw(fl)
    # Far hill — teal, low horizon
    fd.polygon([(0, 480), (220, 370), (480, 410), (760, 350), (1050, 390), (1200, 370),
                (1200, 630), (0, 630)], fill=(18, 100, 115, 190))
    base = comp(base, fl)

    ml = layer()
    md = ImageDraw.Draw(ml)
    # Mid hill — emerald, slightly higher
    md.polygon([(0, 510), (150, 390), (380, 430), (620, 370), (860, 400), (1100, 360),
                (1200, 400), (1200, 630), (0, 630)], fill=(22, 130, 80, 200))
    base = comp(base, ml)

    nfl = layer()
    nfd = ImageDraw.Draw(nfl)
    # Near hill — rich dark emerald, enclosing form
    nfd.polygon([(0, 560), (100, 460), (300, 500), (520, 445), (740, 480), (960, 440),
                 (1200, 460), (1200, 630), (0, 630)], fill=(12, 90, 55, 220))
    base = comp(base, nfl)

    # 2. Amber warning sun — suspended high, hazy, urgent
    sol = layer()
    sd = ImageDraw.Draw(sol)
    # Outer glow rings
    for r, alpha in [(180, 30), (140, 55), (100, 85), (68, 130), (42, 180)]:
        sd.ellipse([(760 - r, 60 - r), (760 + r, 60 + r)],
                   fill=(220, 150, 20, alpha))
    # Solid core
    sd.ellipse([(720, 20), (800, 100)], fill=(240, 185, 30, 220))
    base = comp(base, sol)

    # 3. Franz Marc's signature stylised animal — a watchful sentinel form
    # Blue horse / deer outline: geometric colour mass, left-centre
    al = layer()
    ad = ImageDraw.Draw(al)
    # Body mass — deep ultramarine
    ad.ellipse([(80, 230), (380, 430)], fill=(40, 70, 190, 185))
    # Head — tilted upward, alert
    ad.polygon([(80, 280), (20, 180), (130, 160), (200, 230)],
               fill=(40, 70, 190, 175))
    # Neck connector
    ad.polygon([(80, 230), (130, 160), (200, 230), (150, 280)],
               fill=(40, 70, 190, 180))
    base = comp(base, al)

    # 4. Second animal form — right side, ruby-crimson, in motion
    rl = layer()
    rd = ImageDraw.Draw(rl)
    rd.ellipse([(820, 280), (1060, 450)], fill=(190, 40, 40, 175))
    rd.polygon([(820, 300), (760, 200), (870, 180), (950, 260)],
               fill=(190, 40, 40, 165))
    rd.polygon([(820, 300), (870, 180), (950, 260), (900, 320)],
               fill=(190, 40, 40, 170))
    base = comp(base, rl)

    # 5. Jewel-tone accent scatter — Marc's gem-like tesserae
    jl = layer()
    jd = ImageDraw.Draw(jl)
    jewels = [
        (500, 150, 36, (200, 165, 15, 190)),    # gold
        (280, 100, 28, (120, 20, 160, 180)),     # purple
        (680, 220, 32, (20, 150, 190, 180)),     # cyan
        (1080, 160, 30, (190, 60, 20, 185)),     # rust-orange
        (950, 100, 24, (220, 165, 15, 175)),     # gold small
        (420, 320, 20, (20, 160, 90, 170)),      # green
        (1130, 350, 26, (160, 20, 100, 170)),    # magenta
        (160, 480, 22, (200, 165, 15, 160)),     # gold lower
        (600, 410, 18, (40, 70, 190, 160)),      # blue lower
    ]
    for jx, jy, jr, jcol in jewels:
        jd.ellipse([(jx - jr, jy - jr), (jx + jr, jy + jr)], fill=jcol)
    base = comp(base, jl)

    # 6. Fine star field — night watch atmosphere
    stl = layer()
    std = ImageDraw.Draw(stl)
    for _ in range(80):
        sx = rng.randint(0, W)
        sy = rng.randint(0, int(H * 0.6))
        sr = rng.randint(1, 3)
        alpha = rng.randint(80, 200)
        std.ellipse([(sx - sr, sy - sr), (sx + sr, sy + sr)],
                    fill=(240, 230, 200, alpha))
    base = comp(base, stl)

    return base


def img_seurat_20261212():
    """Georges Seurat pointillist style — global voices, survey data, autonomous agents theme.
    Deep indigo-navy background, thousands of coloured dots building a globe-like hemisphere
    of voices, with radial orbit rings evoking Claude Duet's autonomous monitoring loops."""
    base = Image.new("RGB", (W, H), (10, 14, 42))   # deep indigo-navy bg

    draw = ImageDraw.Draw(base)

    # 1. Background micro-dot field — faint stars/data points across the canvas
    for _ in range(4000):
        x = rng.randint(0, W)
        y = rng.randint(0, H)
        r = rng.randint(1, 2)
        val = rng.randint(25, 70)
        sat = rng.randint(0, 40)
        draw.ellipse([(x-r, y-r), (x+r, y+r)], fill=(val + sat, val, val + sat + 20))

    # 2. Globe hemisphere — a mass of coloured dots building up a sphere (the world)
    # Centre of globe: right-centre area
    gx, gy, gr = 760, 290, 230
    spectral = [
        (255, 80,  40),  # red-orange
        (255, 160,  0),  # amber
        (255, 230,  0),  # yellow
        ( 80, 210,  80), # green
        ( 40, 160, 255), # sky blue
        (120,  60, 255), # violet
        (255, 100, 180), # pink
        (  0, 220, 200), # teal
    ]
    gl = layer()
    gd = ImageDraw.Draw(gl)
    for _ in range(14000):
        # polar coordinates inside sphere
        angle = rng.uniform(0, 2 * math.pi)
        dist  = rng.uniform(0, gr)
        px = int(gx + dist * math.cos(angle))
        py = int(gy + dist * math.sin(angle) * 0.65)   # oblate — globe squish
        dr = rng.randint(1, 4)
        col = rng.choice(spectral)
        # density increases toward edge (like a Seurat ball of light)
        edge_factor = dist / gr
        alpha = int(rng.uniform(60, 190) * (0.4 + 0.6 * edge_factor))
        gd.ellipse([(px-dr, py-dr), (px+dr, py+dr)],
                   fill=(col[0], col[1], col[2], alpha))
    base = comp(base, gl)

    # 3. Equator line and latitude rings — globe structure
    eq_layer = layer()
    eq_draw  = ImageDraw.Draw(eq_layer)
    for lat_frac, alpha in [(0, 100), (0.35, 70), (-0.35, 70), (0.65, 40), (-0.65, 40)]:
        lat_y = int(gy + lat_frac * gr * 0.65)
        lat_half_w = int(math.sqrt(max(0, 1 - (lat_frac * gr * 0.65 / (gr * 0.65))**2)) * gr)
        if lat_half_w < 5:
            continue
        # Draw latitude line as dot trail
        for t_i in range(80):
            t  = t_i / 79
            lx = int(gx - lat_half_w + 2 * lat_half_w * t)
            eq_draw.ellipse([(lx-2, lat_y-2), (lx+2, lat_y+2)],
                            fill=(200, 230, 255, alpha))
    base = comp(base, eq_layer)

    # 4. Duet orbit rings — concentric circles left of globe evoking autonomous loops
    ox, oy = 300, 310
    orbit_colours = [
        (232, 115, 74),   # coral
        ( 80, 190, 255),  # sky
        (160, 255, 120),  # lime
    ]
    for i, (orad, ocol) in enumerate(zip([180, 130, 80], orbit_colours)):
        ol = layer()
        od = ImageDraw.Draw(ol)
        for t_i in range(220):
            t     = t_i / 219
            angle = 2 * math.pi * t
            px = int(ox + orad * math.cos(angle))
            py = int(oy + orad * math.sin(angle) * 0.55)
            dr = rng.randint(2, 4)
            alpha = int(160 + 60 * math.sin(math.pi * t))
            od.ellipse([(px-dr, py-dr), (px+dr, py+dr)],
                       fill=(ocol[0], ocol[1], ocol[2], alpha))
        base = comp(base, ol)

    # 5. Agent dot on innermost orbit — coral bright node
    agl = layer()
    agd = ImageDraw.Draw(agl)
    aangle = math.pi * 0.4
    arad = 80
    ax = int(ox + arad * math.cos(aangle))
    ay = int(oy + arad * math.sin(aangle) * 0.55)
    for r, a in [(22, 60), (15, 120), (9, 200), (5, 255)]:
        agd.ellipse([(ax-r, ay-r), (ax+r, ay+r)], fill=(232, 115, 74, a))
    base = comp(base, agl)

    # 6. Foreground fine scatter — bright spectral dust over entire canvas
    fl = layer()
    fd = ImageDraw.Draw(fl)
    for _ in range(2000):
        x = rng.randint(0, W)
        y = rng.randint(0, H)
        r = rng.randint(1, 3)
        col = rng.choice(spectral)
        fd.ellipse([(x-r, y-r), (x+r, y+r)],
                   fill=(col[0], col[1], col[2], rng.randint(30, 100)))
    base = comp(base, fl)

    return base


def img_lissitzky_20261213():
    """El Lissitzky Constructivist style — Enterprise CMEK, QuickBooks integration, Claude Code security hardening.
    Off-white/cream background. Bold red and black geometric bars at angles evoke infrastructure rails.
    A large black circle with a red keyhole represents Customer-Managed Encryption Keys (CMEK vault).
    A red horizontal ledger bar across the lower half evokes the accounting grid of QuickBooks.
    Black diagonal struts represent the read-only binary lock and sandbox hardening in Claude Code v2.1.346.
    Cream void, bold geometry, Lissitzky tension between structural rigidity and dynamic angle."""
    base = Image.new("RGB", (W, H), (242, 236, 218))   # warm cream/off-white bg

    # 1. Cream background texture — faint diagonal hatching
    tl = layer()
    td = ImageDraw.Draw(tl)
    for i in range(-H, W + H, 38):
        td.line([(i, 0), (i + H, H)], fill=(180, 170, 148, 25), width=1)
    base = comp(base, tl)

    # 2. Bold red horizontal bar — accounting ledger / QuickBooks integration
    rl = layer()
    rd = ImageDraw.Draw(rl)
    rd.rectangle([(0, 370), (W, 430)], fill=(196, 30, 30, 240))
    # Narrow black border lines on the red bar
    rd.rectangle([(0, 370), (W, 378)], fill=(10, 10, 10, 220))
    rd.rectangle([(0, 422), (W, 430)], fill=(10, 10, 10, 220))
    base = comp(base, rl)

    # 3. Bold black vertical bar — left-of-centre structural rail
    vl = layer()
    vd = ImageDraw.Draw(vl)
    vd.rectangle([(180, 0), (228, H)], fill=(10, 10, 10, 230))
    base = comp(base, vl)

    # 4. Thinner red vertical bar — right side, offset
    rv = layer()
    rvd = ImageDraw.Draw(rv)
    rvd.rectangle([(820, 0), (852, H)], fill=(196, 30, 30, 200))
    base = comp(base, rv)

    # 5. Large black circle — CMEK vault / encrypted container
    cl = layer()
    cd = ImageDraw.Draw(cl)
    cx, cy, cr = 560, 230, 180
    cd.ellipse([(cx - cr, cy - cr), (cx + cr, cy + cr)],
               fill=(10, 10, 10, 230), outline=(10, 10, 10, 255), width=0)
    # Inner cream ring — cavity of the vault
    inner_r = 110
    cd.ellipse([(cx - inner_r, cy - inner_r), (cx + inner_r, cy + inner_r)],
               fill=(242, 236, 218, 250))
    # Keyhole slot — lower centre of inner ring
    slot_w, slot_h = 28, 60
    cd.rectangle([(cx - slot_w // 2, cy - 10),
                  (cx + slot_w // 2, cy - 10 + slot_h)],
                 fill=(10, 10, 10, 250))
    # Keyhole circle top
    slot_cr = 26
    cd.ellipse([(cx - slot_cr, cy - slot_cr - 10),
                (cx + slot_cr, cy + slot_cr - 10)],
               fill=(10, 10, 10, 250))
    base = comp(base, cl)

    # 6. Bold diagonal strut (top-right to bottom-left) — sandbox hardening / read-only lock
    dl = layer()
    dd = ImageDraw.Draw(dl)
    # Fat diagonal bar: top-right corner down to lower-left area
    bar_pts = [
        (W - 60, 0),
        (W,      0),
        (W - 400 + 55, H),
        (W - 400,      H),
    ]
    dd.polygon(bar_pts, fill=(10, 10, 10, 210))
    base = comp(base, dl)

    # 7. Thin red diagonal accent — constructivist tension
    al = layer()
    ad = ImageDraw.Draw(al)
    # Short bold red bar at angle, upper-left area
    for offset, alpha in [(-12, 180), (0, 240), (12, 180)]:
        ad.line([(60 + offset, 80), (340 + offset, 320)],
                fill=(196, 30, 30, alpha), width=5)
    base = comp(base, al)

    # 8. Small white/cream squares — constructivist detail nodes at bar intersections
    sq_l = layer()
    sq_d = ImageDraw.Draw(sq_l)
    nodes = [
        (228, 370), (180, 430), (820, 370), (852, 430),
        (228, 230), (820, 230),
    ]
    for nx, ny in nodes:
        s = 18
        sq_d.rectangle([(nx - s, ny - s), (nx + s, ny + s)],
                        fill=(242, 236, 218, 240), outline=(10, 10, 10, 200), width=3)
    base = comp(base, sq_l)

    return base


def img_kandinsky_20261214():
    """Wassily Kandinsky style — Amodei on 60 Minutes; ANT enters FTSE Russell; Claude reads VS Code terminal.
    Prussian-blue background. A large white arc sweeping upper-left evokes the CBS broadcast antenna/60 Minutes
    stopwatch. Bold upward index bars in yellow and red represent FTSE Russell inclusion and analyst initiations.
    A dark grid of terminal lines lower-right evokes the VS Code terminal panel. A coral diagonal slash — Kandinsky
    energy — bisects the composition. Scattered white research dots echo Amodei's genomic data theme. Black arcs,
    primary scatter, bold geometry on deep prussian blue."""
    base = Image.new("RGB", (W, H), (18, 34, 72))   # prussian-blue

    # 1. Diagonal grid background — Kandinsky signature lattice
    gl = layer()
    gd = ImageDraw.Draw(gl)
    step = 70
    lc = (255, 255, 255, 18)
    for offset in range(-H, W + H, step):
        gd.line([(offset, 0), (offset + H, H)], fill=lc, width=1)
    for offset in range(0, W + H + step, step):
        gd.line([(offset, 0), (offset - H, H)], fill=lc, width=1)
    base = comp(base, gl)

    # 2. Large white broadcast arc — 60 Minutes stopwatch / CBS antenna signal
    arc_l = layer()
    arc_d = ImageDraw.Draw(arc_l)
    ax, ay, ar = 180, 320, 300
    # Outer thick arc (white)
    arc_d.arc([(ax - ar, ay - ar), (ax + ar, ay + ar)],
              start=-60, end=60, fill=(245, 245, 245, 200), width=22)
    # Concentric inner arc (lighter)
    ar2 = 220
    arc_d.arc([(ax - ar2, ay - ar2), (ax + ar2, ay + ar2)],
              start=-55, end=55, fill=(210, 220, 240, 100), width=10)
    # Pivot dot at arc centre
    arc_d.ellipse([(ax - 20, ay - 20), (ax + 20, ay + 20)],
                  fill=(245, 245, 245, 230), outline=(0, 0, 0, 200), width=4)
    arc_d.ellipse([(ax - 8, ay - 8), (ax + 8, ay + 8)],
                  fill=(10, 10, 10, 255))
    base = comp(base, arc_l)

    # 3. FTSE Russell index bars — upward yellow/red columns (right side)
    bar_data = [
        (680, 480, 540, (255, 210, 10, 220)),   # tallest bar
        (760, 440, 540, (215, 35, 50, 215)),
        (840, 400, 540, (255, 210, 10, 180)),
        (920, 460, 540, (215, 35, 50, 185)),
        (1000, 350, 540, (255, 210, 10, 230)),
        (1080, 420, 540, (215, 35, 50, 170)),
    ]
    for bx, top_y, bot_y, col in bar_data:
        bl = layer()
        bd = ImageDraw.Draw(bl)
        bd.rectangle([(bx, top_y), (bx + 52, bot_y)],
                     fill=col, outline=(0, 0, 0, 180), width=2)
        base = comp(base, bl)

    # 4. VS Code terminal grid — dark panel lower-right
    tg_l = layer()
    tg_d = ImageDraw.Draw(tg_l)
    # Dark background panel
    tg_d.rectangle([(660, 420), (1180, 610)], fill=(8, 14, 32, 210))
    # Terminal prompt lines
    line_y_starts = [440, 464, 488, 512, 536, 560, 584]
    line_lengths = [280, 180, 320, 150, 240, 190, 100]
    for ly, ll in zip(line_y_starts, line_lengths):
        tg_d.rectangle([(680, ly), (680 + ll, ly + 10)],
                       fill=(80, 200, 120, 150))
    # Cursor blink dot
    tg_d.rectangle([(682, 584), (698, 596)], fill=(232, 115, 74, 230))
    base = comp(base, tg_l)

    # 5. Coral tension diagonal slash — Kandinsky energy
    sl = layer()
    sd = ImageDraw.Draw(sl)
    for offset, alpha in [(-10, 150), (0, 220), (10, 150)]:
        sd.line([(350 + offset, 50), (900 + offset, 580)],
                fill=(232, 115, 74, alpha), width=12)
    base = comp(base, sl)

    # 6. Bold red triangle — safety threshold / "stop building" signal
    tl = layer()
    td = ImageDraw.Draw(tl)
    td.polygon([(500, 560), (640, 560), (570, 390)],
               fill=(215, 35, 50, 190), outline=(0, 0, 0, 200), width=3)
    base = comp(base, tl)

    # 7. Research scatter dots — genomic data points (Amodei medical AI theme)
    sc_l = layer()
    sc_d = ImageDraw.Draw(sc_l)
    for _ in range(320):
        x = rng.randint(0, W)
        y = rng.randint(0, H)
        r = rng.randint(1, 4)
        col_choice = rng.choice([
            (255, 255, 255), (255, 210, 10), (232, 115, 74), (80, 200, 220)
        ])
        sc_d.ellipse([(x - r, y - r), (x + r, y + r)],
                     fill=(col_choice[0], col_choice[1], col_choice[2],
                           rng.randint(40, 130)))
    base = comp(base, sc_l)

    # 8. Bold yellow circle — FTSE Russell inclusion sun / ANT index milestone
    yc_l = layer()
    yc_d = ImageDraw.Draw(yc_l)
    yc_d.ellipse([(820, -60), (1120, 240)],
                 fill=(255, 210, 10, 170),
                 outline=(0, 0, 0, 200), width=6)
    # Inner core
    yc_d.ellipse([(880, 0), (1060, 180)],
                 fill=(255, 240, 120, 120))
    base = comp(base, yc_l)

    return base


DAYS = [
    ("2025-11-24", img_kandinsky_20251124, "Opus 4.5",         "Wassily Kandinsky"),
    ("2025-11-25", img_lissitzky_20251125, "Claude Code Desktop","El Lissitzky"),
    ("2025-11-26", img_malevich_20251126,  "Hill Scrutiny",    "Kazimir Malevich"),
    ("2025-11-27", img_franz_marc_20251127,"Africa Education", "Franz Marc"),
    ("2025-11-28", img_balla_20251128,     "Token Economics",  "Giacomo Balla"),
    ("2025-11-29", img_moholy_20251129,    "Benchmark Depth",  "László Moholy-Nagy"),
    ("2025-11-30", img_leger_20251130,     "Anthropic Valuation","Fernand Léger"),
    ("2025-12-01", img_miro_20251201,      "Agent Skills",     "Joan Miró"),
    ("2025-12-02", img_klee_20251202,      "AI at Work",       "Paul Klee"),
    ("2025-12-03", img_rothko_20251203,    "Financial AI",     "Mark Rothko"),
    ("2025-12-04", img_seurat_20251204,    "Enterprise Data",  "Georges Seurat"),
    ("2025-12-05", img_calder_20251205,    "Life Sciences",    "Alexander Calder"),
    ("2025-12-06", img_mondrian_20251206,  "Bedrock Setup",    "Piet Mondrian"),
    ("2025-12-07", img_klimt_20251207,     "Compliance",       "Gustav Klimt"),
    ("2025-12-08", img_delaunay_20251208,  "Dev Tools",        "Robert Delaunay"),
    ("2025-12-09", img_franz_marc_20251209,"Resilience",       "Franz Marc"),
    ("2025-12-10", img_malevich_20251210,  "API Operators",    "Kazimir Malevich"),
    ("2025-12-11", img_leger_20251211,      "MCP Standard",    "Fernand Léger"),
    ("2025-12-12", img_lissitzky_20251212,  "MCP Dev Guide",   "El Lissitzky"),
    ("2025-12-13", img_klee_20251213,       "Claude in Slack", "Paul Klee"),
    ("2025-12-14", img_kandinsky_20251214,  "Deep Reasoning",  "Wassily Kandinsky"),
    ("2025-12-15", img_balla_20251215,      "Partnerships",    "Giacomo Balla"),
    ("2025-12-16", img_rothko_20251216,     "AI Investment",   "Mark Rothko"),
    ("2025-12-17", img_moholy_20251217,     "Struct Outputs",  "László Moholy-Nagy"),
    ("2025-12-18", img_miro_20251218,       "Agent Skills",    "Joan Miró"),
    ("2025-12-19", img_delaunay_20251219,   "Chrome Tips",     "Robert Delaunay"),
    ("2025-12-20", img_calder_20251220,     "CLAUDE.md",       "Alexander Calder"),
    ("2025-12-21", img_mondrian_20251221,   "Doc Analysis",    "Piet Mondrian"),
    ("2025-12-22", img_seurat_20251222,     "Eval Pipelines",  "Georges Seurat"),
    ("2025-12-23", img_klimt_20251223,      "Copyright",       "Gustav Klimt"),
    ("2025-12-24", img_malevich_20251224,   "Prompt Library",  "Kazimir Malevich"),
    ("2025-12-25", img_franz_marc_20251225, "Science & Safety", "Franz Marc"),
    ("2025-12-26", img_klee_20251226,       "Model Migration",  "Paul Klee"),
    ("2025-12-27", img_moholy_20251227,     "Year-End Tips",    "László Moholy-Nagy"),
    ("2025-12-28", img_lissitzky_20251228,  "API Patterns",     "El Lissitzky"),
    ("2025-12-29", img_leger_20251229,      "2025 Review",      "Fernand Léger"),
    ("2025-12-30", img_balla_20251230,      "Speed & Batch",    "Giacomo Balla"),
    ("2025-12-31", img_kandinsky_20251231,  "Year in Review",   "Wassily Kandinsky"),
    ("2026-01-01", img_rothko_20260101,     "Year Review",     "Mark Rothko"),
    ("2026-01-02", img_mondrian_20260102,   "SDK Update",      "Piet Mondrian"),
    ("2026-01-03", img_klimt_20260103,      "Haiku 4.5",       "Gustav Klimt"),
    ("2026-01-04", img_miro_20260104,       "Team Projects",   "Joan Miró"),
    ("2026-01-05", img_delaunay_20260105,   "Voice Webhooks",  "Robert Delaunay"),
    ("2026-01-06", img_malevich_20260106,   "Responsible Use", "Kazimir Malevich"),
    ("2026-01-07", img_seurat_20260107,     "500B Tokens",     "Georges Seurat"),
    ("2026-01-08", img_calder_20260108,     "Azure GA",        "Alexander Calder"),
    ("2026-01-09", img_lissitzky_20260109,  "Claude Code v2",  "El Lissitzky"),
    ("2026-01-10", img_franz_marc_20260110, "Model Welfare",   "Franz Marc"),
    ("2026-01-11", img_balla_20260111,      "Cowork macOS",    "Giacomo Balla"),
    ("2026-01-12", img_moholy_20260112,     "Open Evals",      "László Moholy-Nagy"),
    ("2026-01-13", img_kandinsky_20260113,  "Thinking GA",     "Wassily Kandinsky"),
    ("2026-01-14", img_leger_20260114,      "Bedrock Infra",   "Fernand Léger"),
    ("2026-01-15", img_rothko_20260115,     "Long Context",    "Mark Rothko"),
    ("2026-01-16", img_klimt_20260116,      "Sonnet Update",   "Gustav Klimt"),
    ("2026-01-17", img_mondrian_20260117,   "Struct Outputs",  "Piet Mondrian"),
    ("2026-01-18", img_miro_20260118,       "Automations",     "Joan Miró"),
    ("2026-01-19", img_seurat_20260119,     "1M Developers",   "Georges Seurat"),
    ("2026-01-20", img_malevich_20260120,   "Injection Eval",  "Kazimir Malevich"),
    ("2026-01-21", img_delaunay_20260121,   "MCP 500",         "Robert Delaunay"),
    ("2026-01-22", img_balla_20260122,      "TTFT Speed",      "Giacomo Balla"),
    ("2026-01-23", img_klee_20260123,       "Agent Preview",   "Paul Klee"),
    ("2026-01-24", img_leger_20260124,      "Vertex GA",       "Fernand Léger"),
    ("2026-01-25", img_moholy_20260125,     "Trust Center",    "László Moholy-Nagy"),
    ("2026-01-26", img_lissitzky_20260126,  "CLAUDE.md v2",    "El Lissitzky"),
    ("2026-01-27", img_klimt_20260127,      "Character",       "Gustav Klimt"),
    ("2026-01-28", img_kandinsky_20260128,  "Budget Tokens",   "Wassily Kandinsky"),
    ("2026-01-29", img_calder_20260129,     "JetBrains Beta",  "Alexander Calder"),
    ("2026-01-30", img_seurat_20260130,     "Perf Report",     "Georges Seurat"),
    ("2026-01-31", img_franz_marc_20260131, "Safety Summary",  "Franz Marc"),
    ("2026-02-01", img_klee_20260201,        "Cowork Launch",   "Paul Klee"),
    ("2026-02-02", img_leger_20260202,       "Data Residency",  "Fernand Léger"),
    ("2026-02-03", img_mondrian_20260203,    "Haiku Sunset",    "Piet Mondrian"),
    ("2026-02-04", img_lissitzky_20260204,   "EU Expansion",    "El Lissitzky"),
    ("2026-02-05", img_klimt_20260205,       "Opus 4.6",        "Gustav Klimt"),
    ("2026-02-06", img_kandinsky_20260206,   "Agent Teams",     "Wassily Kandinsky"),
    ("2026-02-07", img_calder_20260207,      "Science AI",      "Alexander Calder"),
    ("2026-02-08", img_seurat_20260208,      "Flag Rollout",    "Georges Seurat"),
    ("2026-02-09", img_franz_marc_20260209,  "Interpretability","Franz Marc"),
    ("2026-02-10", img_balla_20260210,       "Windows Launch",  "Giacomo Balla"),
    ("2026-02-11", img_delaunay_20260211,    "Web Fetch",       "Robert Delaunay"),
    ("2026-02-12", img_mondrian_20260212,    "10K Servers",     "Piet Mondrian"),
    ("2026-02-13", img_moholy_20260213,      "Analytics API",   "László Moholy-Nagy"),
    ("2026-02-14", img_malevich_20260214,    "Safety Research", "Kazimir Malevich"),
    ("2026-02-15", img_klee_20260215,        "Risk Report",     "Paul Klee"),
    ("2026-02-16", img_kandinsky_20260216,   "Economic Model",  "Wassily Kandinsky"),
    ("2026-02-17", img_klimt_20260217,       "Sonnet 4.6",      "Gustav Klimt"),
    ("2026-02-18", img_calder_20260218,      "Opus Webinar",    "Alexander Calder"),
    ("2026-02-19", img_lissitzky_20260219,   "Model Sunset",    "El Lissitzky"),
    ("2026-02-20", img_franz_marc_20260220,  "Transparency",    "Franz Marc"),
    ("2026-02-21", img_rothko_20260221,      "Disclosure",      "Mark Rothko"),
    ("2026-02-22", img_seurat_20260222,      "Code Security",   "Georges Seurat"),
    ("2026-02-23", img_malevich_20260223,    "IP Defence",      "Kazimir Malevich"),
    ("2026-02-24", img_delaunay_20260224,    "RSP v3",          "Robert Delaunay"),
    ("2026-02-25", img_balla_20260225,       "Series G",        "Giacomo Balla"),
    ("2026-02-26", img_moholy_20260226,      "Open Letter",     "László Moholy-Nagy"),
    ("2026-02-27", img_kandinsky_20260227,   "Federal Access",  "Wassily Kandinsky"),
    ("2026-02-28", img_miro_20260228,        "Market Share",    "Joan Miró"),
    ("2026-03-01", img_klimt_20260301,       "App Store No.1",  "Gustav Klimt"),
    ("2026-03-02", img_mondrian_20260302,   "Outage & Memory", "Piet Mondrian"),
    ("2026-03-03", img_rothko_20260303,     "Governance",      "Mark Rothko"),
    ("2026-03-04", img_malevich_20260304,   "Supply Chain",    "Kazimir Malevich"),
    ("2026-03-05", img_lissitzky_20260305,  "Public Statement","El Lissitzky"),
    ("2026-03-06", img_balla_20260306,      "1M Sign-Ups",     "Giacomo Balla"),
    ("2026-03-07", img_klee_20260307,       "Whoa Moment",     "Paul Klee"),
    ("2026-03-08", img_delaunay_20260308,   "Prompt Caching",  "Robert Delaunay"),
    ("2026-03-09", img_miro_20260309,       "Lawsuit Filed",   "Joan Miró"),
    ("2026-03-10", img_franz_marc_20260310,  "APAC Expansion",  "Franz Marc"),
    ("2026-03-11", img_calder_20260311,      "Balance",         "Alexander Calder"),
    ("2026-03-12", img_rothko_20260312,      "Certification",   "Mark Rothko"),
    ("2026-03-13", img_kandinsky,  "Getting Started",  "Wassily Kandinsky"),
    ("2026-03-14", img_mondrian,   "1M Context",       "Piet Mondrian"),
    ("2026-03-15", img_futurism,   "Fast Mode",        "Giacomo Balla"),
    ("2026-03-16", img_klimt,      "Sonnet 4.6",       "Gustav Klimt"),
    ("2026-03-17", img_klee,       "Agent Teams",      "Paul Klee"),
    ("2026-03-18", img_delaunay,   "Dispatch",         "Robert Delaunay"),
    ("2026-03-19", img_miro,       "/ loop",           "Joan Miro"),
    ("2026-03-20", img_malevich,          "Security",    "Kazimir Malevich"),
    ("2026-03-21", img_seurat_20260321,   "Channels",    "Georges Seurat"),
    ("2026-03-22", img_leger_20260322,       "Policy",        "Fernand Léger"),
    ("2026-03-23", img_lissitzky_20260323,  "Computer Use",  "El Lissitzky"),
    ("2026-03-24", img_moholy_20260324,     "IPO & Court",   "László Moholy-Nagy"),
    ("2026-03-25", img_franz_marc_20260325, "Voices",        "Franz Marc"),
    ("2026-03-26", img_klee_20260326,       "Global Network", "Paul Klee"),
    ("2026-03-27", img_rothko_20260327,     "Mythos",         "Mark Rothko"),
    ("2026-03-28", img_kandinsky_20260328, "Growth Network",  "Wassily Kandinsky"),
    ("2026-03-29", img_mondrian_20260329,  "Learning Curves", "Piet Mondrian"),
    ("2026-03-30", img_calder_20260330,   "API Resilience",  "Alexander Calder"),
    ("2026-03-31", img_malevich_20260331, "Source Leak",     "Kazimir Malevich"),
    ("2026-04-01", img_delaunay_20260401, "Proactive Mode",  "Robert Delaunay"),
    ("2026-04-02", img_seurat_20260402,   "Data Signals",    "Georges Seurat"),
    ("2026-04-03", img_leger_20260403,    "Economic Data",   "Fernand Léger"),
    ("2026-04-04", img_lissitzky_20260404, "Developer Toolkit", "El Lissitzky"),
    ("2026-04-05", img_klimt_20260405,    "Biotech & Billing",  "Gustav Klimt"),
    ("2026-04-06", img_franz_marc_20260406, "Emotion Concepts", "Franz Marc"),
    ("2026-04-07", img_klee_20260407,       "Compute Scale",    "Paul Klee"),
    ("2026-04-08", img_moholy_20260408,     "Trust & Memory",   "László Moholy-Nagy"),
    ("2026-04-09", img_calder_20260409,     "Managed Agents",   "Alexander Calder"),
    ("2026-04-10", img_malevich_20260410,   "Advisor Tool",     "Kazimir Malevich"),
    ("2026-04-11", img_mondrian_20260411,   "Word & Compute",  "Piet Mondrian"),
    ("2026-04-12", img_kandinsky_20260412, "Safety Debate",   "Wassily Kandinsky"),
    ("2026-04-13", img_balla_20260413,    "Enterprise Surge", "Giacomo Balla"),
    ("2026-04-14", img_leger_20260414,    "Office & Silicon",  "Fernand Léger"),
    ("2026-04-15", img_rothko_20260415,  "Valuation & Code",  "Mark Rothko"),
    ("2026-04-16", img_lissitzky_20260416, "Identity & Safety", "El Lissitzky"),
    ("2026-04-17", img_klee_20260417,      "Opus 4.7",          "Paul Klee"),
    ("2026-04-18", img_delaunay_20260418, "Claude Design",     "Robert Delaunay"),
    ("2026-04-19", img_malevich_20260419, "Breaking Changes",  "Kazimir Malevich"),
    ("2026-04-20", img_seurat_20260420,  "Scale & Power",     "Georges Seurat"),
    ("2026-04-21", img_klimt_20260421,  "AWS Compute",       "Gustav Klimt"),
    ("2026-04-22", img_miro_20260422,   "Multi-Cloud",       "Joan Miró"),
    ("2026-04-23", img_leger_20260423,    "Code Release",      "Fernand Léger"),
    ("2026-04-24", img_mondrian_20260424, "Japan AI Team",     "Piet Mondrian"),
    ("2026-04-25", img_balla_20260425,       "Google Invest",   "Giacomo Balla"),
    ("2026-04-26", img_lissitzky_20260426,  "Exploit & Safety", "El Lissitzky"),
    ("2026-04-27", img_kandinsky_20260427,  "Dev Checklist",    "Wassily Kandinsky"),
    ("2026-04-28", img_calder_20260428,     "Global Reach",     "Alexander Calder"),
    ("2026-04-29", img_rothko_20260429,     "HK & Revenue",     "Mark Rothko"),
    ("2026-04-30", img_klimt_20260430,      "Creative Tools",   "Gustav Klimt"),
    ("2026-05-01", img_seurat_20260501,     "DoD Rivalry",      "Georges Seurat"),
    ("2026-05-02", img_miro_20260502,       "Code Releases",    "Joan Miró"),
    ("2026-05-03", img_franz_marc_20260503, "Team Practices",   "Franz Marc"),
    ("2026-05-04", img_klee_20260504,       "Enterprise Grid",  "Paul Klee"),
    ("2026-05-05", img_moholy_20260505,     "Finance Agents",   "László Moholy-Nagy"),
    ("2026-05-06", img_delaunay_20260506,   "Space & Code",     "Robert Delaunay"),
    ("2026-05-07", img_malevich_20260507,   "Agent Structure",  "Kazimir Malevich"),
    ("2026-05-08", img_leger_20260508,      "Cloud Surge",      "Fernand Léger"),
    ("2026-05-09", img_mondrian_20260509,   "Cache & Plugins",  "Piet Mondrian"),
    ("2026-05-10", img_balla_20260510,      "Fiction Training", "Giacomo Balla"),
    ("2026-05-11", img_lissitzky_20260511,  "Market Structure", "El Lissitzky"),
    ("2026-05-12", img_kandinsky_20260512,  "Valuation Rise",   "Wassily Kandinsky"),
    ("2026-05-13", img_klee_20260513,       "Enterprise Grid",  "Paul Klee"),
    ("2026-05-14", img_calder_20260514,    "Small Business",   "Alexander Calder"),
    ("2026-05-15", img_klimt_20260515,     "Global Impact",    "Gustav Klimt"),
    ("2026-05-16", img_rothko_20260516,   "Platform Layers",  "Mark Rothko"),
    ("2026-05-17", img_leger_20260517,    "Plugin & Code",    "Fernand Léger"),
    ("2026-05-18", img_moholy_20260518,   "Legal & Mythos",   "László Moholy-Nagy"),
    ("2026-05-19", img_delaunay_20260519, "London & Security", "Robert Delaunay"),
    ("2026-05-20", img_lissitzky_20260520, "SDK Acquisition",  "El Lissitzky"),
    ("2026-05-21", img_seurat_20260521,   "First Profit",     "Georges Seurat"),
    ("2026-05-22", img_miro_20260522,    "Agent Security",   "Joan Miró"),
    ("2026-05-23", img_marc_20260523,        "Global Reach",    "Franz Marc"),
    ("2026-05-24", img_kandinsky_20260524,  "Policy & Trust",  "Wassily Kandinsky"),
    ("2026-05-25", img_malevich_20260525,   "Bug Discovery",   "Kazimir Malevich"),
    ("2026-05-26", img_klimt_20260526,      "Moral Voices",    "Gustav Klimt"),
    ("2026-05-27", img_leger_20260527,      "Security & Code", "Fernand Léger"),
    ("2026-05-28", img_klee_20260528,       "Agent Mesh",      "Paul Klee"),
    ("2026-05-29", img_mondrian_20260529,  "Opus 4.8 Launch", "Piet Mondrian"),
    ("2026-05-30", img_rothko_20260530,   "$965B Series H",  "Mark Rothko"),
    ("2026-05-31", img_seurat_20260531,   "Enterprise Scale", "Georges Seurat"),
    ("2026-06-01", img_delaunay_20260601, "Agent Credits",    "Robert Delaunay"),
    ("2026-06-02", img_lissitzky_20260602, "IPO & SpaceX",   "El Lissitzky"),
    ("2026-06-03", img_malevich_20260603,  "Glasswing Security", "Kazimir Malevich"),
    ("2026-06-04", img_klimt_20260604,     "Partner Tiers",      "Gustav Klimt"),
    ("2026-06-05", img_marc_20260605,      "Safe Alignment",     "Franz Marc"),
    ("2026-06-06", img_kandinsky_20260606, "AI Builds Itself",   "Wassily Kandinsky"),
    ("2026-06-07", img_klee_20260607,      "Delegation Gap",     "Paul Klee"),
    ("2026-06-08", img_mondrian_20260608,  "Model Values",       "Piet Mondrian"),
    ("2026-06-09", img_balla_20260609,    "WWDC Launch",        "Giacomo Balla"),
    ("2026-06-10", img_rothko_20260610,   "Fable Launch",       "Mark Rothko"),
    ("2026-06-11", img_lissitzky_20260611, "Builder Day 2",     "El Lissitzky"),
    ("2026-06-12", img_calder_20260612,   "Corps & Balance",   "Alexander Calder"),
    ("2026-06-13", img_seurat_20260613,  "Public Data",       "Georges Seurat"),
    ("2026-06-14", img_leger_20260614,   "Enterprise Wave",   "Fernand Léger"),
    ("2026-06-15", img_moholy_20260615,  "Credits & Policy",  "László Moholy-Nagy"),
    ("2026-06-16", img_miro_20260616,    "Design & Tools",    "Joan Miró"),
    ("2026-06-17", img_mondrian_20260617, "G7 AI Summit",     "Piet Mondrian"),
    ("2026-06-18", img_kandinsky_20260618, "Founder House",   "Wassily Kandinsky"),
    ("2026-06-19", img_delaunay_20260619, "Seoul Global Hub", "Robert Delaunay"),
    ("2026-06-20", img_klee_20260620,      "Background Review", "Paul Klee"),
    ("2026-06-21", img_malevich_20260621,  "Auto-Mode Safety",  "Kazimir Malevich"),
    ("2026-06-22", img_klimt_20260622,     "Micron Deal",       "Gustav Klimt"),
    ("2026-06-23", img_balla_20260623,     "Governed AI",       "Giacomo Balla"),
    ("2026-06-24", img_moholy_20260624,    "Account Security",  "László Moholy-Nagy"),
    ("2026-06-25", img_rothko_20260625,    "Auto-Mode Depth",   "Mark Rothko"),
    ("2026-06-26", img_lissitzky_20260626, "Scaling CLAUDE.md", "El Lissitzky"),
    ("2026-06-27", img_calder_20260627,    "Verify as You Go",  "Alexander Calder"),
    ("2026-06-28", img_miro_20260628,      "Sub-Agent Shape",   "Joan Miró"),
    ("2026-06-29", img_mondrian_20260629,  "California Deal",  "Piet Mondrian"),
    ("2026-06-30", img_kandinsky_20260630, "Sonnet 5 Launch",  "Wassily Kandinsky"),
    ("2026-07-01", img_delaunay_20260701,  "Fable 5 Returns",  "Robert Delaunay"),
    ("2026-07-02", img_leger_20260702,     "Chrome & Linux",   "Fernand Léger"),
    ("2026-07-03", img_seurat_20260703,    "Claude FM",        "Georges Seurat"),
    ("2026-07-04", img_franzmarc_20260704, "Rare Disease AI",  "Franz Marc"),
    ("2026-07-05", img_klimt_20260705,     "Model Craft",      "Gustav Klimt"),
    ("2026-07-06", img_lissitzky_20260706, "MCP Tooling",      "El Lissitzky"),
    ("2026-07-07", img_moholy_20260707,    "Cowork Cloud",     "László Moholy-Nagy"),
    ("2026-07-08", img_klee_20260708,      "Cowork vs Code",   "Paul Klee"),
    ("2026-07-09", img_rothko_20260709,    "Reflect Recap",    "Mark Rothko"),
    ("2026-07-10", img_balla_20260710,     "Browser Speed",    "Giacomo Balla"),
    ("2026-07-11", img_mondrian_20260711,  "Cloud Auto Mode",  "Piet Mondrian"),
    ("2026-07-12", img_calder_20260712,    "Platform Choice",  "Alexander Calder"),
    ("2026-07-13", img_delaunay_20260713,  "India Pricing",    "Robert Delaunay"),
    ("2026-07-14", img_kandinsky_20260714, "Teachers Launch",  "Wassily Kandinsky"),
    ("2026-07-15", img_leger_20260715,     "Admin API",        "Fernand Léger"),
    ("2026-07-16", img_lissitzky_20260716, "System Messages",  "El Lissitzky"),
    ("2026-07-17", img_seurat_20260717,    "Weekly Patterns",  "Georges Seurat"),
    ("2026-07-18", img_malevich_20260718,  "Fable Confirmed",  "Kazimir Malevich"),
    ("2026-07-19", img_rothko_20260719,    "Promo Skepticism", "Mark Rothko"),
    ("2026-07-20", img_klimt_20260720,     "Tier Pricing",     "Gustav Klimt"),
    ("2026-07-21", img_moholy_20260721,    "Data Transparency","László Moholy-Nagy"),
    ("2026-07-22", img_klee_20260722,      "Fork & Caps",      "Paul Klee"),
    ("2026-07-23", img_balla_20260723,     "Voice Mode",       "Giacomo Balla"),
    ("2026-07-24", img_kandinsky_20260724, "Opus 5 Launch",    "Wassily Kandinsky"),
    ("2026-07-25", img_mondrian_20260725,  "Default Opus 5",   "Piet Mondrian"),
    ("2026-07-26", img_calder_20260726,    "Effort Balance",   "Alexander Calder"),
    ("2026-07-27", img_franzmarc_20260727, "Privacy Trust",    "Franz Marc"),
    ("2026-07-28", img_lissitzky_20260728, "MCP Spec",         "El Lissitzky"),
    ("2026-07-29", img_seurat_20260729,    "Network Failure",  "Georges Seurat"),
    ("2026-07-30", img_malevich_20260730,  "Security Disclose","Kazimir Malevich"),
    ("2026-07-31", img_leger_20260731,     "Isolation Check",  "Fernand Léger"),
    ("2026-08-01", img_miro_20260801,      "Screen Reader",    "Joan Miró"),
    ("2026-08-02", img_klee_20260802,      "Team Agents",      "Paul Klee"),
    ("2026-08-03", img_kandinsky_20260803, "Cost Planning",    "Wassily Kandinsky"),
    ("2026-08-04", img_delaunay_20260804,  "Safety Signals",   "Robert Delaunay"),
    ("2026-08-05", img_klimt_20260805,     "Policy & Compute", "Gustav Klimt"),
    ("2026-08-06", img_lissitzky_20260806, "Code Review Ultra", "El Lissitzky"),
    ("2026-08-07", img_franzmarc_20260807, "Biology Safety",   "Franz Marc"),
    ("2026-08-08", img_leger_20260808,     "Budget Agents",    "Fernand Léger"),
    ("2026-08-09", img_malevich_20260809,  "Safety & DLP",     "Kazimir Malevich"),
    ("2026-08-10", img_balla_20260810,     "Auto Mode",        "Giacomo Balla"),
    ("2026-08-11", img_mondrian_20260811,  "Gov & Fixes",      "Piet Mondrian"),
    ("2026-08-12", img_seurat_20260812,   "Compliance & Chips","Georges Seurat"),
    ("2026-08-13", img_rothko_20260813,   "Stay Connected",   "Mark Rothko"),
    ("2026-08-14", img_klee_20260814,     "Agent Fork",       "Paul Klee"),
    ("2026-08-15", img_moholy_20260815,  "Risk & Release",   "László Moholy-Nagy"),
    ("2026-08-16", img_kandinsky_20260816, "Agent Collisions", "Wassily Kandinsky"),
    ("2026-08-17", img_calder_20260817,   "Deals & Audits",   "Alexander Calder"),
    ("2026-08-18", img_delaunay_20260818, "Revenue Surge",    "Robert Delaunay"),
    ("2026-08-19", img_balla_20260819,   "Dev Velocity",     "Giacomo Balla"),
    ("2026-08-20", img_leger_20260820,   "Silicon & IPO",    "Fernand Léger"),
    ("2026-08-21", img_mondrian_20260821, "AI Academy",      "Piet Mondrian"),
    ("2026-08-22", img_lissitzky_20260822, "Agent Stack GA",  "El Lissitzky"),
    ("2026-08-23", img_malevich_20260823, "Cyber Defense",   "Kazimir Malevich"),
    ("2026-08-24", img_klimt_20260824,   "Ethics & Science", "Gustav Klimt"),
    ("2026-08-25", img_moholy_20260825,  "Dev Tooling",      "László Moholy-Nagy"),
    ("2026-08-26", img_marc_20260826,    "Memory & Care",    "Franz Marc"),
    ("2026-08-27", img_seurat_20260827,  "Cost & Feedback",  "Georges Seurat"),
    ("2026-08-28", img_kandinsky_20260828, "Physical AI",    "Wassily Kandinsky"),
    ("2026-08-29", img_klee_20260829,     "Safety Net",     "Paul Klee"),
    ("2026-08-30", img_mondrian_20260830, "CRM Launch",     "Piet Mondrian"),
    ("2026-08-31", img_lissitzky_20260831, "Dev Platform",  "El Lissitzky"),
    ("2026-09-01", img_rothko_20260901,   "Rights & Reach", "Mark Rothko"),
    ("2026-09-02", img_leger_20260902,    "Fable 5.1",      "Fernand Léger"),
    ("2026-09-03", img_delaunay_20260903, "CRM & Policy",   "Robert Delaunay"),
    ("2026-09-04", img_calder_20260904,  "Outage & Recovery", "Alexander Calder"),
    ("2026-09-05", img_klimt_20260905,   "Enterprise Privacy", "Gustav Klimt"),
    ("2026-09-06", img_kandinsky_20260906, "IPO & Browser",   "Wassily Kandinsky"),
    ("2026-09-07", img_klee_20260907,     "AI Education",    "Paul Klee"),
    ("2026-09-08", img_franzmarc_20260908, "Physical Agents", "Franz Marc"),
    ("2026-09-09", img_lissitzky_20260909, "Dev Tooling",     "El Lissitzky"),
    ("2026-09-10", img_moholy_20260910,   "Effort Caps",     "László Moholy-Nagy"),
    ("2026-09-11", img_malevich_20260911, "Threat Intel",    "Kazimir Malevich"),
    ("2026-09-12", img_seurat_20260912,  "Plugin Scores",   "Georges Seurat"),
    ("2026-09-13", img_rothko_20260913,  "Safety Reckoning", "Mark Rothko"),
    ("2026-09-14", img_mondrian_20260914, "Limits Reset",    "Piet Mondrian"),
    ("2026-09-15", img_leger_20260915,   "Code Sandbox",    "Fernand Léger"),
    ("2026-09-16", img_miro_20260916,    "Math & Gateways", "Joan Miró"),
    ("2026-09-17", img_delaunay_20260917, "Unified Claude", "Robert Delaunay"),
    ("2026-09-18", img_kandinsky_20260918, "AI Self-Direction", "Wassily Kandinsky"),
    ("2026-09-19", img_klee_20260919,     "Parallel Agents",   "Paul Klee"),
    ("2026-09-20", img_lissitzky_20260920, "IPO & Compaction", "El Lissitzky"),
    ("2026-09-21", img_malevich_20260921,  "Safety Oversight", "Kazimir Malevich"),
    ("2026-09-22", img_klimt_20260922,     "Threat & Business", "Gustav Klimt"),
    ("2026-09-23", img_calder_20260923,    "Opus 5.5 Launch",  "Alexander Calder"),
    ("2026-09-24", img_franzmarc_20260924, "Science & Market", "Franz Marc"),
    ("2026-09-25", img_moholy_20260925,   "API Clarity",      "László Moholy-Nagy"),
    ("2026-09-26", img_seurat_20260926,   "Nine-Loop Amplitude", "Georges Seurat"),
    ("2026-09-27", img_mondrian_20260927, "Riemann Zeta",       "Piet Mondrian"),
    ("2026-09-28", img_leger_20260928,   "Akamai Deal",        "Fernand Léger"),
    ("2026-09-29", img_kandinsky_20260929, "Sonnet 5.5",       "Wassily Kandinsky"),
    ("2026-09-30", img_rothko_20260930,   "Safety Milestone", "Mark Rothko"),
    ("2026-10-01", img_delaunay_20261001, "Enterprise Signals", "Robert Delaunay"),
    ("2026-10-02", img_klimt_20261002,   "AI Accord",          "Gustav Klimt"),
    ("2026-10-03", img_lissitzky_20261003, "Code Mods",        "El Lissitzky"),
    ("2026-10-04", img_klee_20261004,      "Engineer Academy", "Paul Klee"),
    ("2026-10-05", img_miro_20261005,      "Community Mods",   "Joan Miró"),
    ("2026-10-06", img_moholy_20261006,   "Claude Corps",     "László Moholy-Nagy"),
    ("2026-10-07", img_malevich_20261007, "Cyber Tiers",      "Kazimir Malevich"),
    ("2026-10-08", img_balla_20261008,   "Haiku Launch",     "Giacomo Balla"),
    ("2026-10-09", img_seurat_20261009, "UV Sky Map",       "Georges Seurat"),
    ("2026-10-10", img_mondrian_20261010, "Live Dashboards", "Piet Mondrian"),
    ("2026-10-11", img_leger_20261011,   "SDK & Pricing",   "Fernand Léger"),
    ("2026-10-12", img_lissitzky_20261012, "API Credits",  "El Lissitzky"),
    ("2026-10-13", img_klee_20261013,      "IoT & Shields", "Paul Klee"),
    ("2026-10-14", img_kandinsky_20261014, "IPO Day",       "Wassily Kandinsky"),
    ("2026-10-15", img_delaunay_20261015, "Asia Pacific",  "Robert Delaunay"),
    ("2026-10-16", img_franzmarc_20261016, "Safety Evaluators", "Franz Marc"),
    ("2026-10-17", img_rothko_20261017,   "Expectations Gap",  "Mark Rothko"),
    ("2026-10-18", img_calder_20261018,   "Revenue Balance",   "Alexander Calder"),
    ("2026-10-19", img_moholy_20261019,   "Public Benefit",    "László Moholy-Nagy"),
    ("2026-10-20", img_balla_20261020,    "Policy & Speed",   "Giacomo Balla"),
    ("2026-10-21", img_lissitzky_20261021, "S-1 Filed",       "El Lissitzky"),
    ("2026-10-22", img_miro_20261022,      "Claude Duet",     "Joan Miró"),
    ("2026-10-23", img_mondrian_20261023,  "Open Standards",  "Piet Mondrian"),
    ("2026-10-24", img_kandinsky_20261024, "IPO Roadshow",   "Wassily Kandinsky"),
    ("2026-10-25", img_leger_20261025,    "API & Cowork",   "Fernand Léger"),
    ("2026-10-26", img_seurat_20261026,   "Voter Data",     "Georges Seurat"),
    ("2026-10-27", img_malevich_20261027, "Eval Safety",    "Kazimir Malevich"),
    ("2026-10-28", img_franzmarc_20261028, "Drug Lab",      "Franz Marc"),
    ("2026-10-29", img_delaunay_20261029, "ROI Reports",   "Robert Delaunay"),
    ("2026-10-30", img_lissitzky_20261030, "Analytics API", "El Lissitzky"),
    ("2026-10-31", img_klimt_20261031,    "Safety & Trust", "Gustav Klimt"),
    ("2026-11-01", img_mondrian_20261101, "Migration Grid", "Piet Mondrian"),
    ("2026-11-02", img_kandinsky_20261102, "IPO Pricing",   "Wassily Kandinsky"),
    ("2026-11-03", img_moholy_20261103,   "AI Watermarks", "László Moholy-Nagy"),
    ("2026-11-04", img_calder_20261104,   "Team & Change", "Alexander Calder"),
    ("2026-11-05", img_malevich_20261105, "Election Rules", "Kazimir Malevich"),
    ("2026-11-06", img_seurat_20261106,   "Finance & Trust", "Georges Seurat"),
    ("2026-11-07", img_leger_20261107,    "Tools & Scale",   "Fernand Léger"),
    ("2026-11-08", img_rothko_20261108,   "IPO & Dreaming",  "Mark Rothko"),
    ("2026-11-09", img_balla_20261109,    "Power & IPO",     "Giacomo Balla"),
    ("2026-11-10", img_klimt_20261110,   "New Frontiers",   "Gustav Klimt"),
    ("2026-11-11", img_klee_20261111,    "Cowork Suite",    "Paul Klee"),
    ("2026-11-12", img_franz_marc_20261112, "AI Policy",   "Franz Marc"),
    ("2026-11-13", img_delaunay_20261113,  "Meetings Live", "Robert Delaunay"),
    ("2026-11-14", img_lissitzky_20261114, "Cowork GA",     "El Lissitzky"),
    ("2026-11-15", img_kandinsky_20261115, "Code Builder",  "Wassily Kandinsky"),
    ("2026-11-16", img_miro_20261116,      "Market Fever",  "Joan Miró"),
    ("2026-11-17", img_moholy_20261117,    "Public Benefit", "László Moholy-Nagy"),
    ("2026-11-18", img_balla_20261118,     "IPO Priced",     "Giacomo Balla"),
    ("2026-11-19", img_seurat_20261119,    "First Trade",    "Georges Seurat"),
    ("2026-11-20", img_mondrian_20261120,  "Analyst Grid",   "Piet Mondrian"),
    ("2026-11-21", img_rothko_20261121,    "Voice & Depth",  "Mark Rothko"),
    ("2026-11-22", img_malevich_20261122,  "Prime Proof",    "Kazimir Malevich"),
    ("2026-11-23", img_klee_20261123,      "MCP Registry",   "Paul Klee"),
    ("2026-11-24", img_lissitzky_20261124, "Claude Ship",    "El Lissitzky"),
    ("2026-11-25", img_klimt_20261125,    "EFS & Reflect",  "Gustav Klimt"),
    ("2026-11-26", img_leger_20261126,    "API Rebuilt",    "Fernand Léger"),
    ("2026-11-27", img_franzmarc_20261127, "Sandbox Safety", "Franz Marc"),
    ("2026-11-28", img_calder_20261128,   "Cloud Agents",   "Alexander Calder"),
    ("2026-11-29", img_seurat_20261129,   "Secure Claude",  "Georges Seurat"),
    ("2026-11-30", img_miro_20261130,     "Plugin Store",   "Joan Miró"),
    ("2026-12-01", img_malevich_20261201, "Post-Quantum",   "Kazimir Malevich"),
    ("2026-12-02", img_klee_20261202,     "Agent Mesh",     "Paul Klee"),
    ("2026-12-03", img_lissitzky_20261203, "Code Research", "El Lissitzky"),
    ("2026-12-04", img_kandinsky_20261204, "Index & Watch", "Wassily Kandinsky"),
    ("2026-12-05", img_leger_20261205,    "Science & Tools", "Fernand Léger"),
    ("2026-12-06", img_delaunay_20261206, "Loss Curves",    "Robert Delaunay"),
    ("2026-12-07", img_rothko_20261207,  "IPO Closes",     "Mark Rothko"),
    ("2026-12-08", img_moholy_20261208, "Trust & Light",  "László Moholy-Nagy"),
    ("2026-12-09", img_balla_20261209,  "Launch Surge",   "Giacomo Balla"),
    ("2026-12-10", img_mondrian_20261210, "Async Tools",  "Piet Mondrian"),
    ("2026-12-11", img_franzmarc_20261211, "Safety Alert", "Franz Marc"),
    ("2026-12-12", img_seurat_20261212,   "Global Voices", "Georges Seurat"),
    ("2026-12-13", img_lissitzky_20261213, "Secure Keys",  "El Lissitzky"),
    ("2026-12-14", img_kandinsky_20261214, "Safety Lines", "Wassily Kandinsky"),
]

for date, fn, kw, artist in DAYS:
    yyyy, mm, _ = date.split("-")
    out_dir = os.path.join(BASE, "articles", yyyy, mm)
    os.makedirs(out_dir, exist_ok=True)
    print(f"  Generating {date} ({artist})...")
    img = fn()
    img = add_badge(img, date, kw, artist)

    main_path  = os.path.join(out_dir, f"{date}.png")
    thumb_path = os.path.join(out_dir, f"{date}-thumb.png")

    img.save(main_path,  optimize=True)
    make_thumb(img).save(thumb_path, optimize=True)

    print(f"  OK  {date}  ->  {main_path}")
    print(f"      {date}-thumb  ->  {thumb_path}")

print(f"\nDone! All {len(DAYS) * 2} files generated.")
