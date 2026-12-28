"""Neon icon kit + scene templates for the reference style."""
from neo import *

CX, CY = W / 2, 1180
PAL = {"gold": "#FFC24A", "blue": "#5B8CFF", "cyan": "#38E1FF", "pink": "#FF4FA3", "green": "#4CFF9A",
       "red": "#FF4D6D", "purple": "#A86BFF", "orange": "#FF8A3D", "white": "#F2F4FF"}

def halo(c, x, y, r, col, a=0.5):
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    g.add_color_stop_rgba(0, *hx(col, a)); g.add_color_stop_rgba(1, *hx(col, 0))
    c.set_source(g); c.paint()

def scene_bg(c, t, col, seed=1):
    night(c, "#0A0E26", "#04050D")
    halo(c, CX, CY, 760, col, 0.32)
    dust(c, t, seed, 45, col, 0.35)

def label(c, s, y=1650, size=66, col="#FFFFFF", a=1.0):
    text(c, s, W / 2, y, size, col, a, face="Inter Black")

def sub(c, s, y=1735, size=36, a=1.0):
    text(c, s, W / 2, y, size, "#C9CCE0", a, face="Inter")

# ---------------- icons: f(c, x, y, s, t, col) ----------------
def cube(c, x, y, s, t, col):
    d = 90 * s
    front = [(x - d, y - d * 0.4), (x + d * 0.6, y - d * 0.4), (x + d * 0.6, y + d * 1.2), (x - d, y + d * 1.2)]
    top = [(x - d, y - d * 0.4), (x - d * 0.4, y - d), (x + d * 1.2, y - d), (x + d * 0.6, y - d * 0.4)]
    side = [(x + d * 0.6, y - d * 0.4), (x + d * 1.2, y - d), (x + d * 1.2, y + d * 0.6), (x + d * 0.6, y + d * 1.2)]
    poly(c, front, fill="#6B4423", stroke=col, lw=5); poly(c, top, fill="#8A5A30", stroke=col, lw=5); poly(c, side, fill="#4E321A", stroke=col, lw=5)

def wombat(c, x, y, s, t, col):
    ellipse(c, x, y, 220 * s, 140 * s, fill="#6E5A48", stroke=col, lw=6)
    circle(c, x + 190 * s, y - 60 * s, 95 * s, fill="#7D6754", stroke=col, lw=6)
    for dx in (150, 230): circle(c, x + dx * s, y - 145 * s, 28 * s, fill="#5C4A3A", stroke=col, lw=4)
    ellipse(c, x + 265 * s, y - 40 * s, 32 * s, 24 * s, fill="#2B211A")
    circle(c, x + 215 * s, y - 80 * s, 10 * s, fill="#FFFFFF")
    for dx in (-140, -60, 60, 140): rrect(c, x + dx * s - 22 * s, y + 100 * s, 44 * s, 70 * s, 14 * s, fill="#5C4A3A")

def intestine(c, x, y, s, t, col, squeeze=0.0):
    pts = [(x - 380 * s + k * 19 * s, y + math.sin(k * 0.35 + t) * 60 * s) for k in range(41)]
    curve(c, pts, col, 70 * s, 0.35); curve(c, pts, col, 14 * s, 1)
    for k in range(4):
        u = ((t * 0.25 + k * 0.25) % 1)
        i = int(u * 40); px, py = pts[i]
        rr = 34 * s * (1 - 0.3 * squeeze * u)
        rrect(c, px - rr, py - rr, 2 * rr, 2 * rr, rr * (1 - u * 0.9), fill="#8A5A30", stroke="#FFC24A", lw=3)

def note(c, x, y, s, t, col, crossed=False):
    circle(c, x - 40 * s, y + 80 * s, 46 * s, fill=col)
    line(c, x + 2 * s, y + 80 * s, x + 2 * s, y - 120 * s, col, 14 * s)
    poly(c, [(x, y - 120 * s), (x + 90 * s, y - 80 * s), (x + 90 * s, y - 40 * s), (x, y - 80 * s)], fill=col)
    if crossed:
        line(c, x - 160 * s, y - 160 * s, x + 160 * s, y + 160 * s, "#FF4D6D", 18 * s)

def face(c, x, y, s, t, col, pinch=False, flow=0.0, blocked=False):
    pts = [(x - 120 * s, y - 260 * s), (x + 40 * s, y - 250 * s), (x + 90 * s, y - 160 * s), (x + 100 * s, y - 60 * s),
           (x + 170 * s, y + 20 * s), (x + 110 * s, y + 50 * s), (x + 115 * s, y + 110 * s), (x + 90 * s, y + 130 * s),
           (x + 105 * s, y + 175 * s), (x + 60 * s, y + 260 * s), (x - 60 * s, y + 280 * s), (x - 140 * s, y + 200 * s)]
    curve(c, pts, col, 10 * s)
    line(c, x + 60 * s, y + 150 * s, x + 100 * s, y + 150 * s, col, 8 * s)
    if pinch:
        ellipse(c, x + 175 * s, y + 10 * s, 40 * s, 26 * s, fill="#F2C9A5", stroke=col, lw=4)
    if flow > 0:
        n = 5
        for k in range(n):
            u = (t * 1.2 + k / n) % 1
            if blocked and u > 0.45: continue
            px = x - 40 * s + u * 300 * s; py = y + 60 * s - math.sin(u * 3) * 40 * s
            circle(c, px, py, 12 * s, fill="#38E1FF", a=flow * (1 - u))
    if blocked:
        circle(c, x + 175 * s, y + 10 * s, 70 * s, stroke="#FF4D6D", lw=10 * s)

def spoon(c, x, y, s, t, col):
    ellipse(c, x, y - 120 * s, 90 * s, 130 * s, fill="#D8DEEA", stroke=col, lw=6)
    ellipse(c, x, y - 110 * s, 60 * s, 95 * s, fill="#7FD6FF", a=0.9)
    rrect(c, x - 18 * s, y, 36 * s, 300 * s, 18 * s, fill="#D8DEEA", stroke=col, lw=5)

def nstar(c, x, y, s, t, col):
    for k in range(3): circle(c, x, y, (120 + k * 60) * s, stroke=col, lw=4, a=0.5 - k * 0.15)
    circle(c, x, y, 90 * s, fill="#E8F6FF")
    for k in (-1, 1):
        ang = t * 4
        line(c, x, y, x + k * 520 * s * math.cos(ang), y + k * 520 * s * math.sin(ang) * 0.4, col, 18 * s, 0.7)

def city(c, x, y, s, t, col):
    rng = np.random.default_rng(3)
    xx = x - 300 * s
    while xx < x + 300 * s:
        w_ = (40 + rng.random() * 50) * s; h_ = (100 + rng.random() * 260) * s
        rrect(c, xx, y - h_, w_, h_, 4, fill="#1C2550", stroke=col, lw=3)
        for yy in np.arange(y - h_ + 18 * s, y - 15 * s, 30 * s):
            for x2 in np.arange(xx + 8 * s, xx + w_ - 12 * s, 18 * s):
                if rng.random() > 0.4: rrect(c, x2, yy, 9 * s, 14 * s, 2, fill="#FFD36B", a=0.9)
        xx += w_ + 6 * s

def mountain(c, x, y, s, t, col, snow=True):
    poly(c, [(x - 340 * s, y), (x - 60 * s, y - 420 * s), (x + 60 * s, y - 300 * s), (x + 150 * s, y - 360 * s), (x + 360 * s, y)], fill="#2A3366", stroke=col, lw=6)
    if snow: poly(c, [(x - 130 * s, y - 320 * s), (x - 60 * s, y - 420 * s), (x + 10 * s, y - 330 * s), (x - 40 * s, y - 350 * s)], fill="#F2F4FF")

def scale_pair(c, x, y, s, t, col, left, right, tilt=0.0):
    line(c, x, y, x, y + 380 * s, col, 10)
    rrect(c, x - 120 * s, y + 380 * s, 240 * s, 30 * s, 10, fill=col)
    ang = tilt
    lx, ly = x - 300 * s * math.cos(ang), y - 300 * s * math.sin(ang)
    rx, ry = x + 300 * s * math.cos(ang), y + 300 * s * math.sin(ang)
    line(c, lx, ly, rx, ry, col, 10)
    for (px, py, fn) in ((lx, ly, left), (rx, ry, right)):
        line(c, px, py, px, py + 120 * s, col, 4)
        rrect(c, px - 110 * s, py + 120 * s, 220 * s, 18 * s, 8, fill=col)
        fn(c, px, py + 110 * s, s * 0.45, t, col)

def shrimp(c, x, y, s, t, col):
    pts = [(x - 260 * s + k * 26 * s, y + math.sin(k * 0.25) * 60 * s - k * 4 * s) for k in range(16)]
    for k, (px, py) in enumerate(pts):
        circle(c, px, py, (60 - abs(k - 7) * 4) * s, fill="#FF7A59", stroke=col, lw=3)
    rrect(c, x + 120 * s, y - 180 * s, 200 * s, 110 * s, 50 * s, fill="#FF9A6E", stroke=col, lw=5)
    poly(c, [(x + 300 * s, y - 150 * s), (x + 360 * s, y - 120 * s), (x + 300 * s, y - 95 * s)], fill="#FF9A6E", stroke=col, lw=4)
    circle(c, x - 230 * s, y - 40 * s, 12 * s, fill="#111111")
    for k in range(3): curve(c, [(x - 260 * s, y - 60 * s), (x - 380 * s, y - 160 * s - k * 30 * s), (x - 460 * s, y - 130 * s - k * 40 * s)], col, 3, 0.8)

def bubble(c, x, y, s, t, col, flash=0.0):
    circle(c, x, y, 110 * s, fill="#BFEFFF", stroke=col, lw=5, a=0.6)
    circle(c, x - 35 * s, y - 35 * s, 22 * s, fill="#FFFFFF", a=0.8)
    if flash > 0:
        halo(c, x, y, 500 * s * flash, "#FFF2B0", 0.9 * flash)
        for k in range(14):
            ang = k * math.pi / 7
            line(c, x + 60 * s * math.cos(ang), y + 60 * s * math.sin(ang), x + 260 * s * flash * math.cos(ang), y + 260 * s * flash * math.sin(ang), "#FFFFFF", 6, flash)

def knight(c, x, y, s, t, col):
    pts = [(x - 120 * s, y + 200 * s), (x + 120 * s, y + 200 * s), (x + 90 * s, y + 60 * s), (x + 110 * s, y - 60 * s),
           (x + 60 * s, y - 180 * s), (x - 20 * s, y - 220 * s), (x - 40 * s, y - 180 * s), (x - 140 * s, y - 100 * s),
           (x - 130 * s, y - 50 * s), (x - 40 * s, y - 70 * s), (x - 90 * s, y + 60 * s)]
    poly(c, pts, fill="#1C2550", stroke=col, lw=8)
    circle(c, x + 20 * s, y - 130 * s, 12 * s, fill=col)
    rrect(c, x - 160 * s, y + 200 * s, 320 * s, 50 * s, 14, fill="#1C2550", stroke=col, lw=6)

def atom(c, x, y, s, t, col):
    for k in range(3): ellipse(c, x, y, 220 * s, 80 * s, stroke=col, lw=6, rot=k * math.pi / 3)
    circle(c, x, y, 40 * s, fill=col)
    for k in range(3):
        ang = t * 3 + k * 2.1; rot = k * math.pi / 3
        ex, ey = 220 * s * math.cos(ang), 80 * s * math.sin(ang)
        circle(c, x + ex * math.cos(rot) - ey * math.sin(rot), y + ex * math.sin(rot) + ey * math.cos(rot), 16 * s, fill="#FFFFFF")

def suit_shape(c, x, y, r, k):
    if k % 2:  # red diamond / heart
        poly(c, [(x, y - r), (x + r * 0.75, y), (x, y + r), (x - r * 0.75, y)], fill="#E0245E")
    else:
        circle(c, x - r * 0.4, y + r * 0.1, r * 0.45, fill="#14182E"); circle(c, x + r * 0.4, y + r * 0.1, r * 0.45, fill="#14182E")
        poly(c, [(x - r * 0.8, y), (x, y - r), (x + r * 0.8, y)], fill="#14182E")
        poly(c, [(x, y + r * 0.2), (x - r * 0.3, y + r), (x + r * 0.3, y + r)], fill="#14182E")

def card(c, x, y, s, t, col, rot=0.0, k=0):
    c.save(); c.translate(x, y); c.rotate(rot)
    rrect(c, -120 * s, -170 * s, 240 * s, 340 * s, 20 * s, fill="#F7F7FB", stroke=col, lw=5)
    suit_shape(c, 0, 0, 70 * s, k)
    text(c, "A", -80 * s, -120 * s, 50 * s, "#E0245E" if k % 2 else "#14182E", 1, face="Inter Black")
    c.restore()

def cards_fan(c, x, y, s, t, col):
    for k in range(5):
        ang = (k - 2) * 0.22 + math.sin(t * 2) * 0.05
        card(c, x + (k - 2) * 70 * s, y + abs(k - 2) * 20 * s, s, t, col, ang, k)

def tardigrade(c, x, y, s, t, col):
    pts = [(x - 260 * s + k * 26 * s, y) for k in range(21)]
    for k, (px, py) in enumerate(pts):
        circle(c, px, py - math.sin(k / 20 * math.pi) * 40 * s, (60 + 50 * math.sin(k / 20 * math.pi)) * s, fill="#C9B79C", a=0.95)
    for k in range(4):
        lx = x - 200 * s + k * 130 * s
        for j in range(2): rrect(c, lx - 22 * s + j * 30 * s, y + 70 * s, 26 * s, 70 * s, 12 * s, fill="#B8A68A")
    circle(c, x - 270 * s, y - 20 * s, 70 * s, fill="#D4C3A8")
    circle(c, x - 300 * s, y - 40 * s, 10 * s, fill="#222222"); circle(c, x - 315 * s, y + 5 * s, 16 * s, fill="#8E7B62")
    for k in range(8): circle(c, x - 200 * s + k * 55 * s, y - 60 * s, 8 * s, fill="#A8977C", a=0.6)

def bolt(c, x, y, s, t, col):
    poly(c, [(x + 40 * s, y - 320 * s), (x - 120 * s, y + 20 * s), (x - 10 * s, y + 20 * s), (x - 60 * s, y + 320 * s), (x + 130 * s, y - 60 * s), (x + 20 * s, y - 60 * s)], fill="#FFF7C2", stroke=col, lw=8)

def thermo(c, x, y, s, t, col, frac=1.0):
    rrect(c, x - 40 * s, y - 330 * s, 80 * s, 360 * s, 40 * s, fill="#141A3A", stroke=col, lw=6)
    circle(c, x, y + 60 * s, 80 * s, fill="#FF4D6D", stroke=col, lw=6)
    rrect(c, x - 20 * s, y + 20 * s - 340 * s * frac, 40 * s, 340 * s * frac, 20 * s, fill="#FF4D6D")

def cloud(c, x, y, s, t, col, dark=False):
    f = "#3A4470" if dark else "#E8EEFF"
    for (dx, dy, r) in ((-150, 30, 110), (-40, -40, 150), (110, -10, 130), (210, 50, 90), (0, 60, 130)):
        circle(c, x + dx * s, y + dy * s, r * s, fill=f)
    rrect(c, x - 260 * s, y + 40 * s, 540 * s, 120 * s, 60 * s, fill=f)

def saturn(c, x, y, s, t, col):
    c.save(); c.translate(x, y); c.rotate(-0.35)
    c.new_path(); c.save(); c.scale(1, 0.28); c.arc(0, 0, 330 * s, math.pi, 2 * math.pi); c.restore()
    src(c, "#E8D3A3"); c.set_line_width(26 * s); c.stroke()
    circle(c, 0, 0, 180 * s, fill="#E6C27A")
    for k in range(-3, 4): c.rectangle(-180 * s, k * 40 * s - 8 * s, 360 * s, 16 * s)
    c.save(); c.new_path(); c.arc(0, 0, 180 * s, 0, 2 * math.pi); c.clip()
    for k in range(-3, 4): c.rectangle(-200 * s, k * 46 * s - 9 * s, 400 * s, 18 * s); src(c, "#C99A55", 0.6); c.fill()
    c.restore()
    c.new_path(); c.save(); c.scale(1, 0.28); c.arc(0, 0, 330 * s, 0, math.pi); c.restore()
    src(c, "#F2E2BC"); c.set_line_width(26 * s); c.stroke()
    c.restore()

def water(c, y, t, col="#2B6BFF", a=0.75):
    pts = [(x, y + math.sin(x * 0.012 + t * 2) * 16) for x in range(-20, W + 40, 20)]
    c.move_to(-20, H)
    for p in pts: c.line_to(*p)
    c.line_to(W + 40, H); c.close_path(); src(c, col, a); c.fill()

def butterfly(c, x, y, s, t, col):
    fl = 0.75 + 0.25 * math.sin(t * 8)
    for k in (-1, 1):
        ellipse(c, x + k * 130 * s * fl, y - 70 * s, 140 * s * fl, 110 * s, fill="#FF4FA3", stroke=col, lw=5, rot=k * 0.4)
        ellipse(c, x + k * 100 * s * fl, y + 80 * s, 90 * s * fl, 80 * s, fill="#A86BFF", stroke=col, lw=5, rot=-k * 0.4)
    ellipse(c, x, y, 22 * s, 140 * s, fill="#1B1430")
    for k in (-1, 1): curve(c, [(x, y - 130 * s), (x + k * 40 * s, y - 220 * s), (x + k * 70 * s, y - 240 * s)], "#1B1430", 5)
    for k in (-1, 1):
        line(c, x, y + 60 * s, x + k * 70 * s, y + 170 * s, "#1B1430", 5)
        circle(c, x + k * 70 * s, y + 170 * s, 12 * s, fill="#4CFF9A")

def leaf(c, x, y, s, t, col):
    ellipse(c, x, y, 300 * s, 120 * s, fill="#1E8F4E", stroke=col, lw=6, rot=-0.15)
    line(c, x - 280 * s, y + 40 * s, x + 280 * s, y - 40 * s, "#4CFF9A", 5)

def koala(c, x, y, s, t, col):
    for k in (-1, 1): circle(c, x + k * 190 * s, y - 120 * s, 110 * s, fill="#9AA3B5", stroke=col, lw=5); circle(c, x + k * 190 * s, y - 120 * s, 60 * s, fill="#E6E9F2")
    circle(c, x, y, 230 * s, fill="#AEB6C8", stroke=col, lw=6)
    ellipse(c, x, y + 40 * s, 60 * s, 85 * s, fill="#2A2E3D")
    for k in (-1, 1): circle(c, x + k * 95 * s, y - 40 * s, 18 * s, fill="#1A1C26")

def fingerprint(c, x, y, s, t, col):
    for k in range(9):
        r = (30 + k * 28) * s
        c.new_path(); c.save(); c.translate(x, y); c.scale(0.8, 1); c.arc(0, 0, r, math.pi * (0.05 + 0.04 * (k % 3)), math.pi * (1.95 - 0.03 * (k % 2))); c.restore()
        src(c, col); c.set_line_width(7 * s); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()

def flamingo(c, x, y, s, t, col, pink=1.0):
    pk = "#{:02X}{:02X}{:02X}".format(int(lerp(220, 255, pink)), int(lerp(220, 105, pink)), int(lerp(225, 160, pink)))
    ellipse(c, x, y, 170 * s, 110 * s, fill=pk, stroke=col, lw=5)
    curve(c, [(x + 130 * s, y - 40 * s), (x + 210 * s, y - 220 * s), (x + 120 * s, y - 360 * s), (x + 190 * s, y - 420 * s)], pk, 26 * s)
    circle(c, x + 200 * s, y - 430 * s, 42 * s, fill=pk)
    poly(c, [(x + 230 * s, y - 440 * s), (x + 300 * s, y - 400 * s), (x + 260 * s, y - 360 * s), (x + 230 * s, y - 410 * s)], fill="#222222")
    line(c, x, y + 90 * s, x, y + 420 * s, pk, 10 * s); line(c, x, y + 250 * s, x + 80 * s, y + 200 * s, pk, 10 * s)

def globe(c, x, y, s, t, col, line180=False):
    circle(c, x, y, 300 * s, fill="#0F2A5C", stroke=col, lw=6)
    for k in range(-2, 3): ellipse(c, x, y, 300 * s, abs(k) * 60 * s + 1, stroke=col, lw=2, a=0.4) if k else line(c, x - 300 * s, y, x + 300 * s, y, col, 2, 0.4)
    for k in range(1, 4): ellipse(c, x, y, k * 90 * s, 300 * s, stroke=col, lw=2, a=0.4)
    if line180: line(c, x, y - 300 * s, x, y + 300 * s, "#FF4D6D", 8)

def clock(c, x, y, s, t, col, speed=1.0):
    circle(c, x, y, 150 * s, fill="#141A3A", stroke=col, lw=8)
    for k in range(12):
        a_ = k * math.pi / 6; line(c, x + 120 * s * math.cos(a_), y + 120 * s * math.sin(a_), x + 135 * s * math.cos(a_), y + 135 * s * math.sin(a_), col, 5)
    a_ = t * speed
    line(c, x, y, x + 90 * s * math.sin(a_), y - 90 * s * math.cos(a_), "#FFFFFF", 8)
    line(c, x, y, x + 60 * s * math.sin(a_ / 12), y - 60 * s * math.cos(a_ / 12), "#FFFFFF", 10)

def train(c, x, y, s, t, col):
    for k in range(4):
        rrect(c, x - 400 * s + k * 210 * s, y - 110 * s, 190 * s, 110 * s, 18 * s, fill="#1C2550", stroke=col, lw=5)
        for j in range(3): rrect(c, x - 385 * s + k * 210 * s + j * 58 * s, y - 90 * s, 42 * s, 34 * s, 5, fill="#FFD36B")
        for j in (40, 150): circle(c, x - 400 * s + k * 210 * s + j * s, y + 10 * s, 22 * s, fill="#0A0E26", stroke=col, lw=4)
    line(c, -20, y + 34 * s, W + 20, y + 34 * s, col, 5, 0.6)

def earthmoon(c, x, y, s, t, col, d=1.0):
    earth(c, x - 300 * s, y, 130 * s)
    moon(c, x - 300 * s + 480 * s * d, y, 55 * s)

def person_cells(c, x, y, s, t, col):
    circle(c, x, y - 330 * s, 80 * s, stroke=col, lw=8)
    rrect(c, x - 130 * s, y - 230 * s, 260 * s, 380 * s, 110 * s, stroke=col, lw=8)
    line(c, x - 60 * s, y + 150 * s, x - 70 * s, y + 380 * s, col, 14 * s); line(c, x + 60 * s, y + 150 * s, x + 70 * s, y + 380 * s, col, 14 * s)

def cow(c, x, y, s, t, col, spots="#1A1C26"):
    rrect(c, x - 220 * s, y - 110 * s, 380 * s, 200 * s, 90 * s, fill="#F2F4FF", stroke=col, lw=5)
    for (dx, dy, r) in ((-120, -40, 50), (30, 20, 60), (100, -60, 35)): circle(c, x + dx * s, y + dy * s, r * s, fill=spots)
    rrect(c, x + 120 * s, y - 200 * s, 150 * s, 170 * s, 60 * s, fill="#F2F4FF", stroke=col, lw=5)
    ellipse(c, x + 200 * s, y - 60 * s, 70 * s, 45 * s, fill="#FFB3C7")
    for k in (-1, 1): poly(c, [(x + 195 * s + k * 50 * s, y - 195 * s), (x + 195 * s + k * 90 * s, y - 250 * s), (x + 195 * s + k * 70 * s, y - 185 * s)], fill="#E6D3A0")
    for dx in (-170, -90, 40, 110): rrect(c, x + dx * s, y + 60 * s, 36 * s, 120 * s, 12 * s, fill="#F2F4FF", stroke=col, lw=4)

def heart(c, x, y, s, t, col):
    b = 1 + 0.08 * math.sin(t * 8)
    s = s * b
    c.new_path(); c.move_to(x, y + 120 * s)
    c.curve_to(x - 220 * s, y - 20 * s, x - 120 * s, y - 200 * s, x, y - 90 * s)
    c.curve_to(x + 120 * s, y - 200 * s, x + 220 * s, y - 20 * s, x, y + 120 * s)
    src(c, col); c.fill()

def pulse(c, x0, x1, y, t, col, calm=True):
    pts = []
    for k in range(120):
        u = k / 119; xx = lerp(x0, x1, u)
        ph = (u * (3 if calm else 7) - t * 0.8) % 1
        yy = y - (math.exp(-((ph - 0.5) / 0.03) ** 2) * (90 if calm else 140))
        pts.append((xx, yy))
    curve(c, pts, col, 6)

def elephant(c, x, y, s, t, col):
    ellipse(c, x, y, 160 * s, 110 * s, fill="#7C86A8", stroke=col, lw=4)
    circle(c, x + 150 * s, y - 50 * s, 80 * s, fill="#7C86A8", stroke=col, lw=4)
    ellipse(c, x + 110 * s, y - 40 * s, 50 * s, 70 * s, fill="#6A7496")
    curve(c, [(x + 210 * s, y - 20 * s), (x + 240 * s, y + 60 * s), (x + 220 * s, y + 130 * s)], "#7C86A8", 26 * s)
    for dx in (-110, -40, 50, 110): rrect(c, x + dx * s - 20 * s, y + 70 * s, 40 * s, 90 * s, 12 * s, fill="#7C86A8")

def mic(c, x, y, s, t, col):
    rrect(c, x - 70 * s, y - 260 * s, 140 * s, 240 * s, 70 * s, fill="#1C2550", stroke=col, lw=7)
    for k in range(4): line(c, x - 50 * s, y - 210 * s + k * 45 * s, x + 50 * s, y - 210 * s + k * 45 * s, col, 3, 0.6)
    c.new_path(); c.arc(x, y - 110 * s, 120 * s, 0, math.pi); src(c, col); c.set_line_width(8); c.stroke()
    line(c, x, y + 10 * s, x, y + 120 * s, col, 8); line(c, x - 80 * s, y + 120 * s, x + 80 * s, y + 120 * s, col, 8)

def waves(c, x, y, s, t, col, n=3, dirn=1):
    for k in range(n):
        u = (t * 0.8 + k / n) % 1
        c.new_path(); c.arc(x, y, (60 + 240 * u) * s, -0.6 if dirn > 0 else math.pi - 0.6, 0.6 if dirn > 0 else math.pi + 0.6)
        src(c, col, 1 - u); c.set_line_width(8); c.stroke()

def skull(c, x, y, s, t, col):
    c.new_path(); c.arc(x, y - 40 * s, 200 * s, math.pi, 2 * math.pi); src(c, col); c.set_line_width(9); c.stroke()
    curve(c, [(x - 200 * s, y - 40 * s), (x - 190 * s, y + 80 * s), (x - 90 * s, y + 140 * s), (x - 80 * s, y + 220 * s), (x + 80 * s, y + 220 * s), (x + 90 * s, y + 140 * s), (x + 190 * s, y + 80 * s), (x + 200 * s, y - 40 * s)], col, 9)
    for k in (-1, 1): ellipse(c, x + k * 80 * s, y + 20 * s, 55 * s, 45 * s, stroke=col, lw=7)

def egg(c, x, y, s, t, col):
    ellipse(c, x, y, 70 * s, 95 * s, fill="#F7F2E6", stroke=col, lw=5)

def micro(c, x, y, s, t, col):
    rr = 60 * s
    for k in range(8):
        a_ = k * math.pi / 4 + math.sin(t * 5 + k) * 0.2
        line(c, x + rr * math.cos(a_), y + rr * math.sin(a_), x + (rr + 22 * s) * math.cos(a_), y + (rr + 22 * s) * math.sin(a_), col, 4)
    ellipse(c, x, y, rr * 1.3, rr * 0.8, fill=col, a=0.85, rot=math.sin(t + x) * 0.5)

def island_chain(c, x, y, s, t, col):
    for k in range(9):
        ellipse(c, x - 400 * s + k * 100 * s, y + math.sin(k) * 30 * s, (30 + 15 * (k % 3)) * s, 18 * s, fill="#3CB371", stroke=col, lw=3)

# ---------------- templates ----------------
def T_icon(icon, col, big=None, small=None, scale=1.0, y=CY, start=0.0, **kw):
    def f(c, t, D):
        scene_bg(c, t, col)
        p = pop(t, start, 0.45)
        if p > 0: icon(c, CX, y, scale * p, t, col, **kw) if kw else icon(c, CX, y, scale * p, t, col)
        if big: label(c, big, a=prog(t, start + 0.6))
        if small: sub(c, small, a=prog(t, start + 0.9))
    return f

def T_count(v0, v1, fmt, big_label, col, icon=None, iscale=0.7, small=None):
    def f(c, t, D):
        scene_bg(c, t, col)
        if icon: icon(c, CX, 1000, iscale * max(pop(t, 0.0, 0.4), 0.01), t, col)
        v = counter(t, 0.2, max(0.8, D * 0.6), v0, v1)
        text(c, fmt(v), W / 2, 1420 if icon else 1150, 150, "#FFFFFF", prog(t, 0.1), face="Inter Black", outline=(10, "#0A0E26"))
        label(c, big_label, 1580 if icon else 1320, 54, col, prog(t, 0.4))
        if small: sub(c, small, 1660 if icon else 1400, a=prog(t, 0.7))
    return f

def T_vs(left, right, ltxt, rtxt, col, lcol=None, rcol=None, mid="VS", ls=0.6, rs=0.6):
    def f(c, t, D):
        scene_bg(c, t, col)
        p1, p2 = pop(t, 0.0, 0.4), pop(t, 0.5, 0.4)
        if p1 > 0: left(c, 290, 1150, ls * p1, t, lcol or col)
        if p2 > 0: right(c, 790, 1150, rs * p2, t, rcol or col)
        text(c, mid, W / 2, 1150, 70, "#FFFFFF", prog(t, 0.3), face="Inter Black")
        text(c, ltxt, 290, 1520, 50, lcol or col, prog(t, 0.6), face="Inter Black")
        text(c, rtxt, 790, 1520, 50, rcol or col, prog(t, 1.0), face="Inter Black")
    return f

def T_follow(col):
    def f(c, t, D):
        scene_bg(c, t, col)
        p = pop(t, 0.05, 0.4)
        rrect(c, W / 2 - 300 * p, 1150 - 80 * p, 600 * p, 160 * p, 80 * p, fill=col, a=1 if p > 0 else 0)
        if p > 0.3: text(c, "FOLLOW", W / 2, 1150, 80 * min(1, p), "#0A0E26")
        sub(c, "for more facts like this", 1300, a=prog(t, 0.4))
    return f
