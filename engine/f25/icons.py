"""Extra neon icons for the f25 fun-facts batch. Signature f(c, x, y, s, t, col)."""
import sys
sys.path.insert(0, "/home/claude/facts")
from kit import *

def tree(c, x, y, s, t, col):
    rrect(c, x - 30 * s, y, 60 * s, 220 * s, 14 * s, fill="#7A4A2A")
    for (dx, dy, r) in ((0, -60, 170), (-120, 20, 120), (120, 20, 120), (0, 60, 140)):
        circle(c, x + dx * s, y + dy * s, r * s, fill="#1FA35A", stroke=col, lw=4)

def star(c, x, y, s, t, col, a=1.0):
    pts = []
    for k in range(10):
        r = (60 if k % 2 == 0 else 26) * s; ang = -math.pi / 2 + k * math.pi / 5
        pts.append((x + r * math.cos(ang), y + r * math.sin(ang)))
    poly(c, pts, fill="#FFE9A8", a=a)

def galaxy(c, x, y, s, t, col):
    halo(c, x, y, 380 * s, col, 0.5)
    for arm in range(2):
        pts = []
        for k in range(120):
            th = k * 0.07 + arm * math.pi + t * 0.3; r = 8 * s + k * 2.8 * s
            pts.append((x + r * math.cos(th), y + r * math.sin(th) * 0.55))
        curve(c, pts, "#E8E0FF", 10 * s, 0.85)
    circle(c, x, y, 40 * s, fill="#FFF6E0")

def planet(c, x, y, s, t, col, base="#E8B060", bands=None, ring=False):
    circle(c, x, y, 200 * s, fill=base, stroke=col, lw=4)
    if bands:
        c.save(); c.new_path(); c.arc(x, y, 200 * s, 0, 2 * math.pi); c.clip()
        for k, bc in enumerate(bands): c.rectangle(x - 220 * s, y - 200 * s + k * 400 * s / len(bands), 440 * s, 200 * s / len(bands)); src(c, bc, 0.7); c.fill()
        c.restore()
    g = cairo.RadialGradient(x + 80 * s, y - 60 * s, 20 * s, x, y, 260 * s)
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, 0.55)
    c.new_path(); c.arc(x, y, 200 * s, 0, 2 * math.pi); c.set_source(g); c.fill()

def frog(c, x, y, s, t, col, frozen=0.0):
    f = "#3CC46A" if frozen < 0.5 else "#9FD9FF"
    ellipse(c, x, y, 220 * s, 140 * s, fill=f, stroke=col, lw=5)
    for k in (-1, 1):
        circle(c, x + k * 110 * s, y - 120 * s, 60 * s, fill=f, stroke=col, lw=5)
        circle(c, x + k * 110 * s, y - 120 * s, 28 * s, fill="#FFFFFF"); circle(c, x + k * 110 * s, y - 120 * s, 14 * s, fill="#111111")
        ellipse(c, x + k * 200 * s, y + 110 * s, 90 * s, 40 * s, fill=f)
    curve(c, [(x - 90 * s, y + 10 * s), (x, y + 50 * s), (x + 90 * s, y + 10 * s)], "#1A4A2A", 8 * s)
    if frozen > 0: rrect(c, x - 300 * s, y - 230 * s, 600 * s, 420 * s, 40 * s, fill="#BFEFFF", stroke="#FFFFFF", lw=5, a=0.45 * frozen)

def snowflake(c, x, y, s, t, col):
    for k in range(6):
        a_ = k * math.pi / 3 + t * 0.3
        line(c, x, y, x + 150 * s * math.cos(a_), y + 150 * s * math.sin(a_), "#DFF6FF", 12 * s)
        for d in (0.55, 0.8):
            bx, by = x + 150 * s * d * math.cos(a_), y + 150 * s * d * math.sin(a_)
            for sg in (-1, 1): line(c, bx, by, bx + 40 * s * math.cos(a_ + sg * 0.8), by + 40 * s * math.sin(a_ + sg * 0.8), "#DFF6FF", 8 * s)

def ship(c, x, y, s, t, col):
    poly(c, [(x - 300 * s, y), (x + 300 * s, y), (x + 230 * s, y + 110 * s), (x - 230 * s, y + 110 * s)], fill="#3A2A44", stroke=col, lw=5)
    rrect(c, x - 120 * s, y - 120 * s, 240 * s, 120 * s, 10 * s, fill="#5A4A64", stroke=col, lw=4)
    for k in (-1, 1): rrect(c, x + k * 60 * s - 18 * s, y - 260 * s, 36 * s, 140 * s, 8 * s, fill="#2A2A3A", stroke=col, lw=3)
    for k in range(3):
        u = (t * 0.6 + k / 3) % 1; circle(c, x + 60 * s + u * 80 * s, y - 280 * s - u * 200 * s, (30 + 40 * u) * s, fill="#888888", a=0.6 * (1 - u))

def bicorne(c, x, y, s, t, col):
    c.new_path(); c.save(); c.translate(x, y); c.scale(1, 0.55); c.arc(0, 0, 200 * s, math.pi, 2 * math.pi); c.restore()
    src(c, "#14182E"); c.fill_preserve(); src(c, col); c.set_line_width(5); c.stroke()
    circle(c, x + 60 * s, y - 50 * s, 22 * s, fill="#E0245E"); circle(c, x + 60 * s, y - 50 * s, 12 * s, fill="#FFFFFF")

def ruler(c, x, y, s, t, col, frac=1.0):
    rrect(c, x - 40 * s, y - 400 * s * frac, 80 * s, 400 * s * frac, 8 * s, fill="#FFD36B", stroke=col, lw=4)
    for k in range(int(20 * frac) + 1): line(c, x - 40 * s, y - k * 20 * s, x - (10 if k % 5 else -5) * s, y - k * 20 * s, "#5A3A08", 4)

def helmet(c, x, y, s, t, col, horns=True):
    c.new_path(); c.arc(x, y, 160 * s, math.pi, 2 * math.pi); src(c, "#9AA3B5"); c.fill()
    rrect(c, x - 170 * s, y - 10 * s, 340 * s, 40 * s, 10 * s, fill="#7C86A8")
    rrect(c, x - 15 * s, y - 10 * s, 30 * s, 120 * s, 8 * s, fill="#7C86A8")
    if horns:
        for k in (-1, 1): curve(c, [(x + k * 140 * s, y - 60 * s), (x + k * 230 * s, y - 110 * s), (x + k * 240 * s, y - 230 * s)], "#F2E6C9", 34 * s)

def cross(c, x, y, s, col="#FF4D6D", a=1.0):
    line(c, x - 220 * s, y - 220 * s, x + 220 * s, y + 220 * s, col, 26 * s, a); line(c, x + 220 * s, y - 220 * s, x - 220 * s, y + 220 * s, col, 26 * s, a)

def fish(c, x, y, s, t, col):
    w = math.sin(t * 6) * 0.25
    poly(c, [(x - 150 * s, y), (x - 280 * s, y - 100 * s + w * 60 * s), (x - 260 * s, y), (x - 280 * s, y + 100 * s + w * 60 * s)], fill="#FF8A3D")
    ellipse(c, x, y, 190 * s, 120 * s, fill="#FF9A3D", stroke=col, lw=5)
    circle(c, x + 110 * s, y - 25 * s, 22 * s, fill="#FFFFFF"); circle(c, x + 115 * s, y - 25 * s, 11 * s, fill="#111111")
    poly(c, [(x - 30 * s, y - 110 * s), (x + 40 * s, y - 180 * s), (x + 60 * s, y - 110 * s)], fill="#FF8A3D")

def bananaf(c, x, y, s, t, col):
    pts = [(x - 220 * s + k * 22 * s, y + 140 * s * math.sin(k / 20 * math.pi) - 60 * s) for k in range(21)]
    curve(c, pts, "#FFE135", 90 * s); curve(c, [(p[0], p[1] - 20 * s) for p in pts], "#FFF07A", 30 * s, 0.6)
    circle(c, pts[0][0] - 10 * s, pts[0][1], 18 * s, fill="#5A3A08"); circle(c, pts[-1][0] + 10 * s, pts[-1][1], 14 * s, fill="#5A3A08")

def bone(c, x, y, s, t, col, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot)
    rrect(c, -150 * s, -26 * s, 300 * s, 52 * s, 20 * s, fill="#F2EEE2")
    for k in (-1, 1):
        for j in (-1, 1): circle(c, k * 155 * s, j * 30 * s, 42 * s, fill="#F2EEE2")
    c.restore()

def crow(c, x, y, s, t, col):
    ellipse(c, x, y, 190 * s, 110 * s, fill="#1E2030", stroke=col, lw=5)
    circle(c, x + 170 * s, y - 70 * s, 80 * s, fill="#1E2030", stroke=col, lw=5)
    poly(c, [(x + 240 * s, y - 85 * s), (x + 330 * s, y - 60 * s), (x + 240 * s, y - 40 * s)], fill="#3A3D52")
    circle(c, x + 195 * s, y - 85 * s, 14 * s, fill="#FFFFFF"); circle(c, x + 198 * s, y - 85 * s, 7 * s, fill="#111111")
    poly(c, [(x - 160 * s, y - 20 * s), (x - 330 * s, y - 60 * s), (x - 300 * s, y + 40 * s)], fill="#1E2030")
    for k in (-1, 1): line(c, x + k * 40 * s, y + 100 * s, x + k * 40 * s, y + 200 * s, "#3A3D52", 10 * s)

def mask(c, x, y, s, t, col):
    ellipse(c, x, y, 170 * s, 220 * s, fill="#E8E0D0", stroke=col, lw=5)
    for k in (-1, 1): ellipse(c, x + k * 65 * s, y - 40 * s, 40 * s, 28 * s, fill="#111111")
    curve(c, [(x - 60 * s, y + 90 * s), (x, y + 70 * s), (x + 60 * s, y + 90 * s)], "#111111", 8 * s)

def rat(c, x, y, s, t, col):
    curve(c, [(x - 200 * s, y + 30 * s), (x - 330 * s, y + 60 * s + math.sin(t * 4) * 30 * s), (x - 420 * s, y - 20 * s)], "#E8A7B8", 14 * s)
    ellipse(c, x, y, 210 * s, 120 * s, fill="#B8BDCC", stroke=col, lw=5)
    poly(c, [(x + 150 * s, y - 70 * s), (x + 330 * s, y + 10 * s), (x + 150 * s, y + 70 * s)], fill="#B8BDCC")
    circle(c, x + 330 * s, y + 10 * s, 16 * s, fill="#E8A7B8")
    circle(c, x + 140 * s, y - 110 * s, 55 * s, fill="#C9CEDB", stroke=col, lw=4); circle(c, x + 140 * s, y - 110 * s, 30 * s, fill="#E8A7B8")
    circle(c, x + 230 * s, y - 25 * s, 12 * s, fill="#111111")

def pineapple(c, x, y, s, t, col):
    for k in range(5): poly(c, [(x, y - 180 * s), (x + (k - 2) * 60 * s, y - 380 * s + abs(k - 2) * 40 * s), (x + (k - 2) * 20 * s + 25 * s, y - 180 * s)], fill="#1FA35A", stroke=col, lw=3)
    ellipse(c, x, y, 150 * s, 210 * s, fill="#F2B233", stroke=col, lw=5)
    c.save(); c.new_path(); c.save(); c.translate(x, y); c.scale(150 * s, 210 * s); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.clip()
    for k in range(-8, 9):
        line(c, x + k * 50 * s - 300 * s, y - 300 * s, x + k * 50 * s + 300 * s, y + 300 * s, "#B5741C", 4)
        line(c, x + k * 50 * s + 300 * s, y - 300 * s, x + k * 50 * s - 300 * s, y + 300 * s, "#B5741C", 4)
    c.restore()

def penguin(c, x, y, s, t, col):
    ellipse(c, x, y, 130 * s, 210 * s, fill="#1E2030", stroke=col, lw=5)
    ellipse(c, x, y + 30 * s, 90 * s, 160 * s, fill="#F2F4FF")
    circle(c, x, y - 190 * s, 90 * s, fill="#1E2030")
    for k in (-1, 1): circle(c, x + k * 32 * s, y - 200 * s, 14 * s, fill="#FFFFFF"); circle(c, x + k * 32 * s, y - 200 * s, 7 * s, fill="#111111")
    poly(c, [(x - 22 * s, y - 165 * s), (x + 22 * s, y - 165 * s), (x, y - 130 * s)], fill="#FF9A3D")
    for k in (-1, 1): ellipse(c, x + k * 50 * s, y + 215 * s, 45 * s, 18 * s, fill="#FF9A3D")

def dunes(c, x, y, s, t, col, icy=False):
    f1, f2 = ("#DFF6FF", "#9FD9FF") if icy else ("#E8B060", "#C98A3A")
    poly(c, [(x - 500 * s, y + 200 * s), (x - 260 * s, y - 60 * s), (x, y + 80 * s), (x + 280 * s, y - 120 * s), (x + 500 * s, y + 200 * s)], fill=f1, stroke=col, lw=4)
    poly(c, [(x - 500 * s, y + 200 * s), (x - 120 * s, y + 40 * s), (x + 200 * s, y + 120 * s), (x + 500 * s, y + 200 * s)], fill=f2)

def stomach(c, x, y, s, t, col):
    pts = [(x - 120 * s, y - 260 * s), (x - 60 * s, y - 120 * s), (x - 160 * s, y + 20 * s), (x - 100 * s, y + 200 * s), (x + 80 * s, y + 230 * s), (x + 220 * s, y + 140 * s), (x + 200 * s, y - 20 * s), (x + 60 * s, y - 60 * s), (x - 20 * s, y - 160 * s), (x - 40 * s, y - 260 * s)]
    c.new_path(); c.move_to(*pts[0])
    for k in range(1, len(pts)): c.line_to(*pts[k])
    c.close_path(); src(c, "#FF7A9A"); c.fill_preserve(); src(c, col); c.set_line_width(6); c.stroke()
    for k in range(6):
        u = (t * 0.5 + k / 6) % 1; circle(c, x + (k - 2.5) * 40 * s, y + 160 * s - u * 120 * s, 14 * s, fill="#C6FF5A", a=1 - u)

def sharkf(c, x, y, s, t, col):
    w = math.sin(t * 4) * 20 * s
    poly(c, [(x + 320 * s, y), (x - 250 * s, y - 90 * s), (x - 330 * s, y - 10 * s), (x - 250 * s, y + 80 * s)], fill="#7C86A8", stroke=col, lw=5)
    poly(c, [(x - 300 * s, y), (x - 430 * s, y - 130 * s + w), (x - 390 * s, y), (x - 430 * s, y + 110 * s + w)], fill="#7C86A8")
    poly(c, [(x - 20 * s, y - 70 * s), (x + 40 * s, y - 220 * s), (x + 110 * s, y - 50 * s)], fill="#6A7496")
    poly(c, [(x + 320 * s, y), (x - 100 * s, y + 70 * s), (x + 120 * s, y + 40 * s)], fill="#E8ECF5")
    circle(c, x + 200 * s, y - 25 * s, 12 * s, fill="#111111")
    for k in range(3): line(c, x + 120 * s - k * 22 * s, y - 40 * s, x + 110 * s - k * 22 * s, y + 20 * s, "#4A5276", 4)

def hummingbird(c, x, y, s, t, col):
    fl = math.sin(t * 40)
    for k in (-1, 1): ellipse(c, x - 20 * s, y - 80 * s - 40 * s * fl, 60 * s, 170 * s, fill="#A8FFE0", a=0.45, rot=k * 0.5 + fl * 0.3)
    ellipse(c, x, y, 150 * s, 70 * s, fill="#1FA35A", stroke=col, lw=4, rot=-0.3)
    circle(c, x + 140 * s, y - 60 * s, 55 * s, fill="#1FA35A")
    line(c, x + 190 * s, y - 70 * s, x + 380 * s, y - 100 * s, "#222222", 8 * s)
    circle(c, x + 160 * s, y - 70 * s, 10 * s, fill="#111111")
    ellipse(c, x + 90 * s, y - 5 * s, 50 * s, 40 * s, fill="#E0245E")
    poly(c, [(x - 140 * s, y + 30 * s), (x - 260 * s, y + 90 * s), (x - 200 * s, y + 10 * s)], fill="#0E6B3A")

def camera(c, x, y, s, t, col):
    rrect(c, x - 220 * s, y - 130 * s, 440 * s, 260 * s, 30 * s, fill="#1C2550", stroke=col, lw=6)
    circle(c, x, y, 95 * s, fill="#0A0E26", stroke=col, lw=8); circle(c, x, y, 50 * s, fill="#38E1FF", a=0.6)
    rrect(c, x - 160 * s, y - 175 * s, 110 * s, 50 * s, 10 * s, fill="#1C2550", stroke=col, lw=5)

def glowperson(c, x, y, s, t, col):
    halo(c, x, y - 100 * s, 420 * s, col, 0.25 + 0.1 * math.sin(t * 3))
    person_cells(c, x, y, s, t, col)

def eye(c, x, y, s, t, col):
    c.new_path(); c.move_to(x - 260 * s, y); c.curve_to(x - 100 * s, y - 180 * s, x + 100 * s, y - 180 * s, x + 260 * s, y)
    c.curve_to(x + 100 * s, y + 180 * s, x - 100 * s, y + 180 * s, x - 260 * s, y); src(c, "#F2F4FF"); c.fill()
    circle(c, x, y, 100 * s, fill="#3A6BFF"); circle(c, x, y, 48 * s, fill="#0A0E26"); circle(c, x - 25 * s, y - 25 * s, 16 * s, fill="#FFFFFF")

def lake(c, x, y, s, t, col):
    mountain(c, x - 200 * s, y - 60 * s, 0.7 * s, t, col); mountain(c, x + 220 * s, y - 60 * s, 0.6 * s, t, col)
    ellipse(c, x, y + 40 * s, 420 * s, 110 * s, fill="#2B6BFF", stroke="#9FD9FF", lw=5)
    for k in range(3): ellipse(c, x + (k - 1) * 150 * s, y + 40 * s + math.sin(t * 2 + k) * 8, 70 * s, 8 * s, fill="#BFEFFF", a=0.5)

def mapc(code, pr):
    wrap = lambda lo, la: pr(lo + 360 if lo < 0 else lo, la)
    def f(c, x, y, s, t, col):
        try: country(c, code, wrap, "#2A3366", col, 3)
        except Exception: pass
    return f

def cake(c, x, y, s, t, col):
    rrect(c, x - 200 * s, y - 60 * s, 400 * s, 200 * s, 20 * s, fill="#FF8AC2", stroke=col, lw=5)
    rrect(c, x - 200 * s, y - 60 * s, 400 * s, 50 * s, 20 * s, fill="#FFF2F8")
    for k in range(3):
        rrect(c, x + (k - 1) * 110 * s - 12 * s, y - 170 * s, 24 * s, 110 * s, 8 * s, fill="#FFD36B")
        ellipse(c, x + (k - 1) * 110 * s, y - 195 * s, 14 * s, 26 * s + 4 * math.sin(t * 9 + k) * s, fill="#FF8A3D")

def hand(c, x, y, s, t, col):
    rrect(c, x - 110 * s, y - 60 * s, 220 * s, 200 * s, 70 * s, fill="#F2C9A5", stroke=col, lw=4)
    for k in range(4): rrect(c, x - 100 * s + k * 52 * s, y - 210 * s + abs(k - 1.5) * 20 * s + math.sin(t * 10 + k) * 12 * s, 44 * s, 170 * s, 22 * s, fill="#F2C9A5", stroke=col, lw=3)
    rrect(c, x - 190 * s, y - 20 * s, 110 * s, 44 * s, 22 * s, fill="#F2C9A5", stroke=col, lw=3, rot=None) if False else rrect(c, x - 190 * s, y - 20 * s, 110 * s, 44 * s, 22 * s, fill="#F2C9A5", stroke=col, lw=3)

def lungs(c, x, y, s, t, col):
    b = 1 + 0.06 * math.sin(t * 3)
    for k in (-1, 1): ellipse(c, x + k * 110 * s, y + 30 * s, 100 * s * b, 200 * s * b, fill="#FF8AA8", stroke=col, lw=5)
    line(c, x, y - 260 * s, x, y - 60 * s, "#FF8AA8", 34 * s)
    for k in (-1, 1): line(c, x, y - 70 * s, x + k * 80 * s, y - 20 * s, "#FF8AA8", 24 * s)
