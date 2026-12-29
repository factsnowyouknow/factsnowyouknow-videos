"""The janitor's secret: full-frame illustrated sets, a shot every 1.5-3 s, reveal at the end."""
import sys
sys.path.insert(0, "/home/claude/facts/short"); sys.path.insert(0, "/home/claude/facts/m25"); sys.path.insert(0, "/home/claude/facts")
from mt import *
from emo import emoji
from emojiwrap import fetch
fx.LEAD, fx.TAIL = 0.04, 0.10
EXTRA = [0.15, 0.25, 0.2, 0.15, 0.25, 0.75, 1.0, 0.55, 0.9]
YOUNG, MID, OLD = "1f468", "1f468-200d-1f9b3", "1f474"
for cp in (YOUNG, MID, OLD, "1f92b", "1faa3", "1f339", "26fd", "1f9f7", "1f4f0", "2615", "1f631", "1f92f", "1f633", "1f62e", "1f62d", "2764-fe0f", "1f4da", "1f3e5", "1f389", "1f440", "1f4b0", "1f56f-fe0f", "1f9e3"): fetch(cp)
SKIN = "#FFCB3D"; X0, X1, Y0, Y1 = -500, W + 500, -500, 2500
rng0 = np.random.default_rng(4); R = rng0.random((400, 4))
sin, cos, pi = math.sin, math.cos, math.pi

def rect(c, x, y, w, h, col, a=1.0): c.rectangle(x, y, w, h); src(c, col, a); c.fill()
def grad(c, y0, y1, a, b):
    g = cairo.LinearGradient(0, y0, 0, y1); g.add_color_stop_rgba(0, *hx(a)); g.add_color_stop_rgba(1, *hx(b))
    c.rectangle(X0 * 3, y0, 7000, y1 - y0); c.set_source(g); c.fill()
def glow(c, x, y, r, col, a=0.6, sy=1.0):
    c.save(); c.translate(x, y); c.scale(1, sy)
    g = cairo.RadialGradient(0, 0, 0, 0, 0, r); k = hx(col)
    g.add_color_stop_rgba(0, k[0], k[1], k[2], a); g.add_color_stop_rgba(0.5, k[0], k[1], k[2], a * 0.35); g.add_color_stop_rgba(1, k[0], k[1], k[2], 0)
    c.set_source(g); c.arc(0, 0, r, 0, 2 * pi); c.fill(); c.restore()
def big(c, t, t0, txt, y, size, col=WH):
    slam(c, t, t0, txt, y, size, col)

def ron(c, x, y, s=1.0, head=YOUNG, coat="#4B6A9B", pants="#2A3553", lh=(-120, -190), rh=(120, -190), walk=0.0, lean=0.0, tilt=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    for k in (-1, 1):
        fxx = k * 34 + 46 * sin(walk) * k
        line(c, k * 30, -180, fxx, -14, pants, 54); ellipse(c, fxx + 12, -6, 42, 18, fill="#0B0F1C")
    c.rotate(lean)
    sh = -345
    def arm(k, hnd, col):
        ex, ey = (k * 78 + hnd[0]) / 2 + k * 26, (sh + hnd[1]) / 2 + 24
        curve(c, [(k * 66, sh), (ex, ey), hnd], col, 44); circle(c, *hnd, 25, fill=SKIN)
    arm(-1, lh, lerp_col(coat, "#000000", 0.25))
    rrect(c, -84, -392, 168, 232, 52, fill=coat); rrect(c, -84, -392, 60, 232, 40, fill="#FFFFFF", a=0.10)
    line(c, 0, -370, 0, -175, "#0B0F1C", 4, 0.5); rrect(c, 22, -330, 44, 26, 5, fill="#F2F2F2")
    arm(1, rh, coat)
    emoji(c, head, 0, -470, 190, 1.0, tilt); c.restore()

def mop(c, hx_, hy, bx, by):
    line(c, hx_ - (bx - hx_) * 0.35, hy - (by - hy) * 0.35, bx, by, "#C99A5B", 16)
    for k in range(9): curve(c, [(bx, by - 6), (bx + (k - 4) * 12, by + 18), (bx + (k - 4) * 19, by + 34)], "#E9EEF8", 13)

def hall(c, t, lit=1.0, scroll=0):
    grad(c, Y0, 1330, "#141B31", "#3A4870"); grad(c, 1330, Y1, "#26304F", "#0A0E1B")
    for k in range(-4, 9):                                  # lockers + windows
        x = k * 250 - scroll % 250
        rrect(c, x + 8, 760, 234, 560, 8, fill="#2F3C63"); rrect(c, x + 22, 776, 206, 528, 6, fill="#374672")
        for j in range(4): line(c, x + 80, 830 + j * 20, x + 170, 830 + j * 20, "#222C4A", 6)
        circle(c, x + 200, 1040, 10, fill="#93A3CC")
    rect(c, X0, 1312, 2600, 26, "#131A2F")
    for k in range(-14, 15):                               # perspective tiles
        poly(c, [(W / 2 + k * 110, 1338), (W / 2 + (k + 1) * 110, 1338), (W / 2 + (k + 1) * 445, 2500), (W / 2 + k * 445, 2500)], fill="#46578A" if k % 2 else "#1B2440", a=0.55)
    for y in (1420, 1540, 1720, 1960, 2260): line(c, X0, y, X1, y, "#0E1425", 5, 0.7)
    glow(c, W / 2, 1050, 900, "#FFE3A3", 0.55 * lit)

def rich_shadow(c, x, y, s, p, t):
    c.save(); c.translate(x, y); c.scale(s, s * p)
    for col, o in ((GR, 9), ("#071410", 0)):
        circle(c, 0, -480, 88 + o, fill=col); rrect(c, -86 - o, -400 - o, 172 + 2 * o, 260 + 2 * o, 56, fill=col)
        rrect(c, -120 - o, -572 - o, 240 + 2 * o, 26 + 2 * o, 10, fill=col); rrect(c, -78 - o, -720 - o, 156 + 2 * o, 160 + 2 * o, 12, fill=col)
        for k in (-1, 1): line(c, k * 40, -170, k * 48, 0, col, 58 + 2 * o)
        curve(c, [(-70, -350), (-170, -290), (-190, -190)], col, 46 + 2 * o); curve(c, [(70, -350), (165, -280), (205, -160)], col, 46 + 2 * o)
        ellipse(c, 218, -95, 92 + o, 84 + o, fill=col)
    text(c, "$", 218, -92, 110, GR); rrect(c, -78, -590, 156, 22, 0, fill=GR); c.restore()

# ---- shots
def s0(c, t, D):
    hall(c, t); m = sin(t * 7)
    rich_shadow(c, 700, 1330, 1.12, ease(clamp((t + 0.25) / 0.6)), t)
    for k in range(9):
        u = (t * 0.55 + R[k, 0]) % 1; bill(c, 380 + R[k, 1] * 640, 480 + u * 840, 0.55, u * 7 + k, 0.8 * sin(pi * u))
    glow(c, 330, 1600, 420, "#000000", 0.6, 0.2)
    hd = (110 + 26 * m, -230); ron(c, 330, 1580, 1.12, MID, lh=(60 + 22 * m, -290), rh=hd, lean=0.03 * m)
    mop(c, 330 + 1.12 * hd[0], 1580 + 1.12 * hd[1], 560 + 90 * m, 1580)
    ellipse(c, 560, 1624, 190, 20, fill="#CFE0FF", a=0.25)
    emoji(c, "1faa3", 115, 1530, 190)
    big(c, t, -0.2, "HE HAD A SECRET", 330, 104); emoji(c, "1f92b", W / 2, 480, 170 * pop(t, 0.12, 0.3) + 1, 1, 0.08 * sin(t * 6))

def s1(c, t, D):
    grad(c, Y0, 1300, "#0B1022", "#33426F"); circle(c, 800, 560, 120, fill="#F4EFD9"); glow(c, 800, 560, 520, "#BFD0FF", 0.5)
    for k in range(60): circle(c, R[k, 0] * 1300 - 100, R[k, 1] * 900, 2 + 3 * R[k, 2], fill=WH, a=0.7)
    for j, (yy, col) in enumerate(((1130, "#1D2747"), (1230, "#141C36"))):
        poly(c, [(X0, Y1)] + [(x, yy + 60 * sin(x * 0.006 + j * 2)) for x in range(X0, X1, 40)] + [(X1, Y1)], fill=col)
    for k, x in enumerate((60, 200, 980)):                  # trees
        for j in range(3): poly(c, [(x - 130 + j * 26, 1240 - j * 120), (x, 1010 - j * 120), (x + 130 - j * 26, 1240 - j * 120)], fill="#0C1327")
    grad(c, 1290, Y1, "#24365A", "#0A1020")
    rrect(c, 290, 700, 500, 640, 230, fill="#5E6B8C"); rrect(c, 312, 722, 456, 640, 210, fill="#8C99BA"); rect(c, 240, 1310, 600, 60, "#4A5675")
    text(c, "RONALD READ", W / 2, 960, 54, "#1B2440"); text(c, "1921 – 2014", W / 2, 1040, 44, "#1B2440"); text(c, "JANITOR", W / 2, 1130, 40, "#33426F")
    emoji(c, "1f339", 350, 1370, 170, 1, -0.4); emoji(c, "1f56f-fe0f", 740, 1330, 160); glow(c, 740, 1270, 260 + 20 * sin(t * 17), "#FFC46B", 0.7)
    for k in range(70):
        u = (t * (0.35 + 0.3 * R[k, 2]) + R[k, 1]) % 1; circle(c, R[k, 0] * 1400 - 150 + 30 * sin(t * 2 + k), u * 2100, 4 + 5 * R[k, 3], fill=WH, a=0.8)
    big(c, t, 0.35, "NOBODY KNEW", 400, 124)

G = 1010                                                   # street level; the vault is below it
def s2(c, t, D):
    u = clamp(t / D); T = D * 0.50; cam = 1250 * eio((t - T + 0.25) / 0.6)
    grad(c, Y0, G, "#6A4C93" if 0 else "#18244A", "#E08E5A"); glow(c, 540, G, 900, "#FFC27A", 0.6, 0.5)
    c.save(); c.translate(-cam * 0.35, 0)
    for k in range(26):
        h = 120 + 260 * R[k, 0]; rect(c, -300 + k * 90, G - h, 84, h, "#2A2F55")
        for j in range(int(h // 50)): rect(c, -300 + k * 90 + 18 + 30 * ((j + k) % 2), G - h + 16 + j * 48, 16, 20, "#FFD98A", 0.8)
    c.restore()
    c.save(); c.translate(-cam, 0)
    # gas station
    rect(c, -60, 560, 980, 74, "#E9EEF8"); rect(c, -60, 612, 980, 22, "#E5484D"); text(c, "GAS", 690, 588, 60, "#E5484D")
    for x in (60, 800): rect(c, x, 634, 34, G - 634, "#AEB9D6")
    emoji(c, "26fd", 585, G - 130, 260); car_x = 150
    c.save(); c.translate(0, G - FY); car(c, 250, 0.85, col="#D8DFF0"); c.restore()
    ron(c, 440, G, 0.78, YOUNG, "#3F7DD1", rh=(125 + 8 * sin(t * 9), -230), lh=(-130, -200 + 8 * sin(t * 9)))
    # store
    rect(c, 1290, 440, 1200, G - 440, "#3E4B78"); rect(c, 1290, 440, 1200, 100, "#E9EEF8"); text(c, "DEPARTMENT STORE", 1790, 490, 62, "#1B2440")
    for k in range(3): rrect(c, 1340 + k * 330, 580, 290, 380, 10, fill="#FFE2A6"); emoji(c, ("1f9e3", "1f4b0", "1f4da")[k] if k != 1 else "1f9e3", 1485 + k * 330, 760, 150, 0.45)
    m = sin(t * 8); ron(c, 1690, G, 0.86, MID, "#4B6A9B", lh=(50 + 20 * m, -280), rh=(110 + 24 * m, -220), lean=0.03 * m)
    mop(c, 1690 + 0.86 * (110 + 24 * m), G - 190, 1890 + 70 * m, G - 24); emoji(c, "1faa3", 2080, G - 70, 150)
    c.restore()
    # underground vault, growing the whole time
    grad(c, G, G + 34, "#59412F", "#3A2A1F"); grad(c, G + 34, Y1, "#241A16", "#0B0807")
    rrect(c, 20, G + 90, W - 40, 900, 40, fill="#06140D", stroke="#2F6B49", lw=8)
    glow(c, W / 2, G + 480, 700, GR, 0.35 * (0.4 + u))
    n = 10 + 370 * u ** 1.3
    c.save(); c.rectangle(24, G + 94, W - 48, 892); c.clip()
    tower(c, 40, G + 984, 20, 19, 48, 28, n=n)
    for k in range(4): bill(c, 150 + k * 260, G + 90 + ((t * 1.3 + k * 0.27) % 1) * 420, 0.9, t * 4 + k, 0.95)
    c.restore()
    yr = "25 YEARS" if t < T else "17 YEARS"
    big(c, t, 0.0 if t < T else T, yr, 330, 136)
    
def s3(c, t, D):
    grad(c, Y0, Y1, "#20305A", "#0C1226"); glow(c, 540, 700, 900, "#9DB7FF", 0.45)
    for k in range(60):
        u = (t * (0.5 + 0.4 * R[k, 2]) + R[k, 1]) % 1; circle(c, R[k, 0] * 1400 - 150, u * 2100, 5 + 7 * R[k, 3], fill=WH, a=0.55)
    c.save(); b = 1 + 0.008 * sin(t * 5); c.translate(W / 2, 1200); c.scale(b, b); c.translate(-W / 2, -1200)
    rrect(c, W / 2 - 105, 700, 210, 260, 40, fill="#D99A1E"); poly(c, [(W / 2 - 240, 875), (W / 2 - 150, 800), (W / 2 + 150, 800), (W / 2 + 240, 875), (W / 2, 990)], fill="#5C5038"); poly(c, [(W / 2 - 100, 800), (W / 2 + 100, 800), (W / 2, 930)], fill="#D99A1E"); emoji(c, OLD, W / 2, 610, 500)
    poly(c, [(300, 860), (780, 860), (1010, 980), (1120, 2300), (-40, 2300), (70, 980)], fill="#8A7A55")
    poly(c, [(300, 860), (70, 980), (-40, 2300), (180, 2300), (250, 1000)], fill="#6F6143")
    gap = 58 * (1 - ease(clamp((t - 0.75) / 0.18))) + 14
    poly(c, [(W / 2 - gap, 860), (W / 2 + gap, 860), (W / 2 + gap * 0.7, 2300), (W / 2 - gap * 0.7, 2300)], fill="#C44848")
    for k in (-1, 1):
        poly(c, [(W / 2 + k * gap, 870), (W / 2 + k * 235, 850), (W / 2 + k * 190, 1130)], fill="#A39366")
        for j in range(22):                                # frayed edge
            y = 900 + j * 62; line(c, W / 2 + k * gap, y, W / 2 + k * (gap - 22 - 14 * R[j, 0]), y + 22 * (R[j, 1] - 0.3), "#C9B98A", 5)
    for (x, y, r) in ((250, 1330, 0.1), (850, 1240, -0.12)):
        c.save(); c.translate(x, y); c.rotate(r); rrect(c, -80, -70, 160, 140, 8, fill="#5F6F8F"); rrect(c, -80, -70, 160, 140, 8, stroke="#E8DDB8", lw=5); c.restore()
    p = pop(t, 0.6, 0.3)                                    # vector safety pin
    if p > 0:
        c.save(); c.translate(W / 2, 1185); c.rotate(-0.12); c.scale(p, p)
        for col, o in (("#1A1A1A", 12), ("#F4F7FF", 0)):
            line(c, -210, 34, 190, 34, col, 17 + o); line(c, -210, -40, 180, -40, col, 17 + o); circle(c, -222, -3, 38, stroke=col, lw=17 + o)
            rrect(c, 160 - o / 2, -66 - o / 2, 96 + o, 126 + o, 40, fill=col)
        rrect(c, 172, -52, 28, 90, 14, fill="#AEB9D6"); c.restore()
        if t < 1.0: glow(c, 740, 1130, 260, WH, 0.9 * (1 - (t - 0.6) / 0.4))
    c.restore()

def s4(c, t, D):
    u = clamp(t / D); grad(c, Y0, 1330, "#1A2446", "#33406B"); grad(c, 1330, Y1, "#4A3324", "#1A110C")
    rrect(c, 60, 400, W - 120, 700, 16, fill="#0A1024", stroke="#8793B8", lw=22)      # window: the market climbs like a skyline
    c.save(); c.rectangle(72, 412, W - 144, 676); c.clip()
    for k in range(50): circle(c, 60 + R[k, 0] * 960, 420 + R[k, 1] * 420, 2 + 3 * R[k, 2], fill=WH, a=0.6)
    pts = [(80 + k * 23, 1050 - 520 * (k / 40) ** 1.7 - 46 * sin(k * 1.3) * (0.4 + k / 60)) for k in range(41)]
    n = max(2, int(41 * ease(clamp(t / (D * 0.8))))); q = pts[:n]
    for k, (x, y) in enumerate(q): rect(c, x - 9, y + 8, 18, 1100 - y, GRD, 0.75)
    curve(c, q, GR, 16); circle(c, *q[-1], 24, fill=WH); glow(c, *q[-1], 260, GR, 0.8); c.restore()
    line(c, W / 2, 400, W / 2, 1100, "#8793B8", 12, 0.35)
    glow(c, 850, 1180, 620, "#FFD58A", 0.75)
    head = YOUNG if u < 0.3 else MID if u < 0.62 else OLD
    ron(c, 480, 1720, 1.35, head, "#8A7A55", lh=(-150, -260), rh=(150, -260), tilt=0.05 * sin(t * 3))
    for f in (0.3, 0.62):
        if 0 <= u - f < 0.05: glow(c, 480, 1080, 300, WH, 0.9)
    emoji(c, "1f4f0", 480, 1360, 330, 1, 0.03 * sin(t * 4))
    rrect(c, -300, 1500, 1700, 70, 10, fill="#8A5A36"); rect(c, -300, 1570, 1700, 800, "#5B3A22")
    emoji(c, "2615", 170, 1440, 170)
    line(c, 940, 1500, 940, 1240, "#D8DFF0", 16); poly(c, [(820, 1250), (1060, 1250), (1000, 1110), (880, 1110)], fill="#FFD58A")
    big(c, t, 0.35, "BUYING. HOLDING.", 320, 100, GR)

def will(c, x, y, open_, t):
    c.save(); c.translate(x, y); w, h = 760, 480
    if open_ > 0:
        rrect(c, -330, -240 - 430 * open_, 660, 560, 12, fill="#FFF8E6")
        text(c, "LAST WILL", 0, -165 - 430 * open_, 82, "#2A2118"); 
        for k in range(4): line(c, -250, -80 - 430 * open_ + k * 48, 250 - 60 * (k == 3), -80 - 430 * open_ + k * 48, "#B9A98A", 10)
        glow(c, 0, -200, 640, GR, 0.8 * open_)
    rrect(c, -w / 2, -h / 2, w, h, 18, fill="#D8BE8C"); poly(c, [(-w / 2, h / 2), (0, 10), (w / 2, h / 2)], fill="#C9AC74")
    f = 1 - 2 * open_
    poly(c, [(-w / 2 + 6, -h / 2 + 6), (0, -h / 2 + 270 * f), (w / 2 - 6, -h / 2 + 6)], fill="#E7D0A2" if f > 0 else "#B7985F")
    if open_ < 0.05: circle(c, 0, 24, 66, fill="#B3282D"); text(c, "R", 0, 24, 70, "#F3B0B0")
    c.restore()
def s5(c, t, D):
    grad(c, Y0, 1420, "#2B1D16", "#5A3A26"); grad(c, 1420, Y1, "#6B452B", "#22140C")
    for k in range(14): line(c, -250 + k * 130, Y0, -250 + k * 130, 1420, "#22150E", 10, 0.6)
    glow(c, W / 2, 1050, 900, "#FFD9A0", 0.6)
    o = eio((t - D * 0.60) / 0.45); sh = 7 * clamp(t / (D * 0.6)) * (o < 0.02)
    ellipse(c, W / 2, 1480, 440, 40, fill="#000000", a=0.4)
    will(c, W / 2 + sh * sin(t * 60), 1200, o, t)
    for k, x in enumerate((95, 985)):                      # onlookers leaning in
        emoji(c, "1f440", x if 0 else (190, 890)[k], 1580 + 10 * sin(t * 6 + k), 210)
    if t < D * 0.60: big(c, t, 0.1, "THEN...", 480, 150)

def s6(c, t, D):
    grad(c, Y0, Y1, "#06301B", "#02110A"); 
    c.save(); c.translate(W / 2, 760); c.rotate(t * 0.35)
    for k in range(16): 
        a0 = k * pi / 8; poly(c, [(0, 0), (1900 * cos(a0), 1900 * sin(a0)), (1900 * cos(a0 + 0.2), 1900 * sin(a0 + 0.2))], fill=GR, a=0.16)
    c.restore(); glow(c, W / 2, 760, 900, GR, 0.55)
    for k in range(60):
        u = (t * 0.75 + R[k, 0]) % 1 if t > 0.5 else clamp(t * 1.6) * R[k, 0]
        an = R[k, 1] * 2 * pi; r = 120 + 1250 * u; bill(c, W / 2 + r * cos(an), 760 + r * sin(an), 0.5 + 1.5 * u, an + t * 3, 0.95)
    v = 8e6 * ease(clamp(t / 0.75)); done = t >= 0.75
    c.save(); z = 1 + 0.05 * sin(t * 12) * done; c.translate(W / 2, 700); c.scale(z, z)
    text(c, money(v), 0, 0, 158, GR if done else WH, 1, outline=(30, "#02110A")); c.restore()
    flash(c, t, 0.0, 0.8); flash(c, t, 0.75, 0.5)
    fs = ("1f631", "1f92f", "1f633", "1f62e", "1f92f", "1f631", "1f62e", "1f633", "1f631")
    for k in range(9):
        row = k // 5; x = 130 + (k - 5 * row) * 205 + 100 * row; p = pop(t, 0.12 + 0.07 * k, 0.3)
        if p > 0: emoji(c, fs[k], x, 1290 - 215 * row + 16 * abs(sin(t * 9 + k)), 215 * p, 1, 0.12 * sin(t * 8 + k * 2))

def s7(c, t, D):
    grad(c, Y0, 1330, "#3E7FD6", "#CDE8FF"); circle(c, 890, 470, 80, fill="#FFE27A"); glow(c, 890, 470, 420, "#FFF2B8", 0.7)
    for k in range(4): 
        x = (R[k, 0] * 1500 + t * 50) % 1600 - 250; y = 520 + 90 * k
        for j in range(3): circle(c, x + j * 60, y - 20 * (j == 1), 52, fill=WH, a=0.75)
    poly(c, [(X0, Y1)] + [(x, 1180 + 50 * sin(x * 0.007)) for x in range(X0, X1, 40)] + [(X1, Y1)], fill="#5FA463")
    grad(c, 1330, Y1, "#7F8CA6", "#3B4660"); rect(c, X0, 1320, 2600, 22, "#DDE4F2")
    p1, p2 = pop(t, 0.35, 0.35), pop(t, 1.0, 0.35)
    # hospital
    c.save(); c.translate(290, 1325); c.scale(1, 0.2 + 0.8 * min(1.05, prog(t, 0.0, 0.3)))
    rect(c, -235, -560, 470, 560, "#F6F8FD"); rect(c, -235, -560, 470, 36, "#D3DBEB"); rect(c, -70, -545, 140, 140, "#E5484D"); rect(c, -14, -525, 28, 100, WH); rect(c, -50, -489, 100, 28, WH)
    for r in range(3):
        for q in range(4): rect(c, -200 + q * 108, -375 + r * 92, 76, 58, "#FFD98A" if p1 > 0 else "#8FA3C8")
    rect(c, -55, -105, 110, 105, "#4B6A9B"); c.restore()
    # library
    c.save(); c.translate(800, 1325); c.scale(1, 0.2 + 0.8 * min(1.05, prog(t, 0.1, 0.3)))
    rect(c, -225, -330, 450, 330, "#E9D8B4"); poly(c, [(-255, -330), (0, -500), (255, -330)], fill="#CDB47F"); emoji(c, "1f4da", 0, -392, 96)
    for q in range(5): rect(c, -205 + q * 92, -300, 38, 265, "#FFF8E6")
    rect(c, -245, -40, 490, 40, "#CDB47F"); rect(c, -48, -200, 96, 165, "#FFD98A" if p2 > 0 else "#6B4B2B"); c.restore()
    for k in range(26):
        u = (t * 0.9 + R[k, 0]) % 1; side = k % 5 < 3
        if t > (0.3 if side else 0.95): bill(c, (290 if side else 800) + (R[k, 1] - 0.5) * 420, 330 + u * 620, 0.75, u * 8 + k, sin(pi * u))
    if p1 > 0: text(c, "$4.8M", 290, 640, 104 * p1, GR, 1, outline=(26, "#06301B"))
    if p2 > 0: text(c, "$1.2M", 800, 740, 104 * p2, GR, 1, outline=(26, "#06301B"))
    for k in range(6): emoji(c, ("1f62d", "1f389", "2764-fe0f")[k % 3], 95 + k * 178, 1430 - 26 * abs(sin(t * 7 + k * 1.1)) - 20, 130)
    big(c, t, 0.0, "HE GAVE IT AWAY", 360, 104)

def s8(c, t, D):
    s0b(c, t); 
    big(c, t, 0.3, "WHO'S MOPPING", 330, 108); big(c, t, 0.45, "YOUR FLOOR?", 450, 118, GR)
    p = pop(t, 0.9, 0.3)
    if p > 0: rrect(c, W / 2 - 230 * p, 640 - 62 * p, 460 * p, 124 * p, 62 * p, fill=GR); text(c, "FOLLOW", W / 2, 642, 68 * p, "#04140B")
def s0b(c, t):
    hall(c, t); m = sin(t * 7); p = 1.0; rich_shadow(c, 700, 1330, 0.80, p, t)
    hd = (110 + 26 * m, -230); ron(c, 330, 1580, 1.12, OLD, lh=(60 + 22 * m, -290), rh=hd, lean=0.03 * m); mop(c, 330 + 1.12 * hd[0], 1580 + 1.12 * hd[1], 560 + 90 * m, 1580)
    emoji(c, "1faa3", 115, 1530, 190)

def cam(z0, z1, cx=W / 2, cy=1000, cy1=None): return lambda t, D: (lerp(z0, z1, eio(t / D)), lerp(W / 2, cx, eio(t / D)), lerp(cy, cy1 or cy, eio(t / D)))
SC = [(s0, cam(1.0, 1.08)), (s1, cam(1.12, 1.0)), (s2, cam(1.0, 1.03)), (s3, cam(1.0, 1.14, cy1=1080)), (s4, cam(1.08, 1.0)),
      (s5, cam(1.0, 1.14, cy=1100)), (s6, cam(1.0, 1.04)), (s7, cam(1.06, 1.0)), (s8, cam(1.0, 1.05))]

class SV(MV):
    def __init__(self):
        self.sc = SC; self.drop = 5; self.bpm = 104
        self._hits = lambda d: {0: [0.03], 1: [0.35], 2: [0.02, d[2] * 0.5], 3: [0.7], 5: [0.1], 6: [0.02, 0.75], 7: [0.35, 1.0], 8: [0.45]}
        self._ev = lambda d: ([(2, k * 0.16, "coin", 0.35) for k in range(int(d[2] / 0.16))] + [(4, k * 0.13, "tick", 0.3) for k in range(int(d[4] / 0.13))]
                              + [(5, 0.2, f"riser{d[5] - 0.2:.2f}", 1.2), (6, 0.75, "ding", 1.0), (7, 0.35, "ding", 0.6), (7, 1.0, "ding", 0.6)] + [(6, 0.1 + k * 0.07, "coin", 0.4) for k in range(20)])
        Video.__init__(self, "short/secret", [s for s, _ in SC], "dark")
        self.dur = [round((d + e) * FPS) / FPS for d, e in zip(self.dur, EXTRA)]
        L = open(f"{self.base}/lines.txt").read().strip().split("\n")
        self.keys = ["secret", "nobody", "floors", "pin", "stocks", "will", "million", "million", "your"]
        self.words = [word_times(l, fx.LEAD, v) for l, v in zip(L, self.vo)]
    def frame(self, i, t):
        D = self.dur[i]; s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); c.set_source_rgb(0, 0, 0); c.paint()
        z, cx, cy = self.sc[i][1](t, D); punch = 1 + 0.07 * (1 - ease(clamp(t / 0.25))); sh = 0
        for tt in self.hits.get(i, []):
            if tt <= t < tt + 0.3: sh = 14 * (1 - (t - tt) / 0.3)
        c.save(); fx.safe(c, "money", (0, 0, 0)); c.translate(W / 2 + sh * sin(t * 90), 1000 + sh * cos(t * 77)); c.scale(z * punch, z * punch); c.translate(-cx, -cy)
        self.scenes[i](c, t, D); c.restore(); s.flush(); bloom(s, 0.35, 200); s.mark_dirty()
        c = cairo.Context(s); kcaptions(c, t, self.words[i], self.keys[i], y=1455, size=48 if i == 2 else 56); watermark(c); s.flush(); return s
V = SV()
if __name__ == "__main__":
    print([round(d, 2) for d in V.dur], round(sum(V.dur), 2)); main(V, "The janitors secret")
