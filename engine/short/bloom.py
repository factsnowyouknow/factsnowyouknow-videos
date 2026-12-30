"""The secretary's secret (Sylvia Bloom): full-frame illustrated sets, a shot every 1.5-3 s, reveal at the end."""
from storykit import *
EXTRA = [0.15, 0.15, 0.15, 0.6, 0.9, 0.45, 0.8]
YOUNG, OLD, BOSS = "1f469", "1f475", "1f468-200d-1f4bc"
DRESS, SKIRT = "#7A4FA8", "#3A2A5C"

def rich_shadow(c, x, y, s, p, t):
    c.save(); c.translate(x, y); c.scale(s, s * p)
    for col, o in ((GR, 9), ("#071410", 0)):
        circle(c, 0, -480, 88 + o, fill=col); rrect(c, -86 - o, -400 - o, 172 + 2 * o, 260 + 2 * o, 56, fill=col)
        poly(c, [(-86 - o, -200), (86 + o, -200), (130 + o, 0), (-130 - o, 0)], fill=col)
        curve(c, [(-70, -350), (-170, -290), (-190, -190)], col, 46 + 2 * o); curve(c, [(70, -350), (165, -280), (205, -160)], col, 46 + 2 * o)
        ellipse(c, 218, -95, 92 + o, 84 + o, fill=col); circle(c, -40, -580, 60 + o, fill=col)
    text(c, "$", 218, -92, 110, GR); c.restore()

def typewriter(c, x, y, s, t, typing=True):
    c.save(); c.translate(x, y); c.scale(s, s)
    k = (t * 10) % 1 if typing else 0
    rrect(c, -120, -250 - 20 * (t % 1), 240, 190, 6, fill="#FFF8E6")
    for j in range(4): line(c, -90, -220 + j * 30 - 20 * (t % 1), 90 - 50 * (j == 3), -220 + j * 30 - 20 * (t % 1), "#B9A98A", 6)
    rrect(c, -200, -80, 400, 60, 20, fill="#2B2B33"); rrect(c, -230, -30, 460, 150, 30, fill="#3A3A46")
    for r in range(3):
        for q in range(8): circle(c, -165 + q * 47 + r * 12, 10 + r * 34 - (6 if (q + r * 3) == int(t * 12) % 24 else 0), 15, fill="#E6E6EE")
    c.restore()

def office(c, t, lamp=1.0):
    grad(c, Y0, 1330, "#1B1630", "#3A3060"); grad(c, 1330, Y1, "#3A2A22", "#140D0A")
    rrect(c, 560, 380, 440, 520, 14, fill="#0A1024", stroke="#6E6290", lw=18)           # window, city at night
    c.save(); c.rectangle(569, 389, 422, 502); c.clip()
    for k in range(10):
        h = 120 + 260 * R[k + 20, 0]; rect(c, 560 + k * 46, 900 - h, 42, h, "#232A55")
        for j in range(int(h // 40)): rect(c, 568 + k * 46 + 14 * (j % 2), 910 - h + j * 38, 10, 14, "#FFD98A", 0.75)
    c.restore(); line(c, 780, 380, 780, 900, "#6E6290", 10)
    for k in range(3): rrect(c, 60, 560 + k * 250, 300, 230, 8, fill="#5B5578"); rrect(c, 160, 660 + k * 250, 100, 22, 10, fill="#C9C2E0")
    glow(c, 330, 1160, 700, "#FFD58A", 0.55 * lamp)

def desk(c, y=1330):
    rrect(c, -300, y, 1700, 70, 10, fill="#8A5A36"); rect(c, -300, y + 70, 1700, 900, "#5B3A22")

def s0(c, t, D):
    office(c, t)
    rich_shadow(c, 790, 1330, 1.05, ease(clamp((t + 0.25) / 0.6)), t)
    for k in range(8):
        u = (t * 0.55 + R[k, 0]) % 1; bill(c, 600 + R[k, 1] * 420, 420 + u * 800, 0.55, u * 7 + k, 0.8 * sin(pi * u))
    m = sin(t * 18)
    person(c, 300, 1560, 1.1, YOUNG, DRESS, SKIRT, lh=(70, -240 + 8 * m), rh=(170, -240 - 8 * m), skirt=True)
    desk(c, 1360); typewriter(c, 470, 1350, 0.8, t)
    emoji(c, "2615", 900, 1300, 130)
    big(c, t, -0.15, "SHE HAD A SECRET", 330, 90); emoji(c, "1f92b", W / 2, 490, 160 * pop(t, 0.1, 0.3) + 1, 1, 0.08 * sin(t * 6))

def s1(c, t, D):
    T = D * 0.5
    if t < T:                                                   # the law firm, the years fly by
        u = clamp(t / T)
        grad(c, Y0, 1300, "#6D8FC9", "#CFE0F5");
        rect(c, 120, 420, 840, 900, "#B9A98A"); rect(c, 120, 420, 840, 110, "#8A7A55"); text(c, "LAW FIRM", W / 2, 478, 70, "#FFF8E6")
        for r in range(4):
            for q in range(5): rect(c, 160 + q * 160, 570 + r * 160, 110, 120, "#3A4870" if (r + q) % 3 else "#FFD98A")
        rect(c, 450, 1150, 180, 170, "#4A3020"); grad(c, 1300, Y1, "#9AA3B5", "#4A5266")
        yr = int(lerp(1947, 2016, u))
        rrect(c, 690, 1000, 260, 240, 14, fill="#F4F6FB"); rect(c, 690, 1000, 260, 60, "#E5484D"); text(c, str(yr), 820, 1150, 84, "#1B2440")
        q = (t * 14) % 1; c.save(); c.translate(820, 1060); c.rotate(-q); c.translate(160 * q, -60 * q); rrect(c, -130, 0, 260, 180, 10, fill="#E8ECF6", a=1 - q); c.restore()
        person(c, 330, 1560, 1.0, YOUNG if u < 0.55 else OLD, DRESS, SKIRT, rh=(140, -300), skirt=True, walk=t * 6)
        big(c, t, -0.1, "ALMOST 70 YEARS", 300, 104)
    else:                                                       # subway entrance in a snowstorm
        t2 = t - T
        grad(c, Y0, 1300, "#2A3350", "#7C88A8");
        for k in range(10): rect(c, -100 + k * 130, 520 + 120 * R[k, 0], 120, 900, "#3B4566")
        grad(c, 1300, Y1, "#DDE6F2", "#9EAAC0")
        rect(c, 540, 1000, 480, 340, "#2B3550"); poly(c, [(540, 1000), (1020, 1000), (1020, 1080), (540, 1080)], fill="#1B2440")
        for j in range(5): rect(c, 560 + j * 20, 1120 + j * 44, 440 - j * 40, 30, "#55607E")
        rrect(c, 600, 840, 360, 110, 16, fill="#1B9E4B"); text(c, "SUBWAY", 780, 895, 66, WH); emoji(c, "1f687", 660, 760, 130)
        for k in range(120):
            u = (t2 * (0.4 + 0.3 * R[k, 2]) + R[k, 1]) % 1; circle(c, R[k, 0] * 1400 - 150 + 40 * sin(t2 * 2 + k), u * 2100 - 100, 4 + 6 * R[k, 3], fill=WH, a=0.85)
        px = lerp(260, 470, ease(clamp(t2 / 1.8)))
        person(c, px, 1560, 1.0, OLD, "#5A4A7A", SKIRT, lh=(-100, -330), rh=(120, -200), skirt=True, walk=t2 * 9 * (t2 < 1.8), lean=0.08)
        line(c, px - 100, 1560 - 330, px - 100, 1560 - 560, "#333333", 8)
        poly(c, [(px - 290, 1560 - 540), (px - 100, 1560 - 680), (px + 90, 1560 - 540)], fill="#E5484D")
        emoji(c, "2744-fe0f", 180, 1000, 110, 1, t2)
        big(c, t, T, "EVEN IN SNOW", 300, 112)

def chart(c, x, y, w, h, t, col, lw=14):
    n = 30; q = max(2, int(n * ease(clamp(t / 1.6))))
    pts = [(x + w * k / n, y - h * (k / n) ** 1.5 - 30 * sin(k * 1.7) * (k / n)) for k in range(n + 1)][:q]
    for (px, py) in pts: rect(c, px - 5, py + 10, 10, y - py, GRD, 0.45)
    curve(c, pts, col, lw); circle(c, *pts[-1], 16, fill=WH)

def s2(c, t, D):
    grad(c, Y0, 1330, "#141B31", "#2E3D6B"); grad(c, 1330, Y1, "#3A2A22", "#140D0A")
    line(c, W / 2, 560, W / 2, 1600, GOLD if 0 else "#8793B8", 8, 0.6)
    for side, (x, head, sc, coat) in enumerate(((290, BOSS, 1.05, "#2A2F45"), (790, OLD, 0.9, DRESS))):
        rrect(c, x - 230, 620, 460, 360, 16, fill="#0A1024", stroke="#8793B8", lw=12)    # screen
        c.save(); c.rectangle(x - 222, 628, 444, 344); c.clip(); chart(c, x - 210, 940, 420, 260, t - 0.2 * side, GR); c.restore()
        person(c, x, 1560, sc, head, coat, SKIRT if side else "#1B1F33", lh=(-120, -260), rh=(130, -280), skirt=bool(side))
        n = 18 if side == 0 else 5
        tower(c, 40 if side == 0 else 945, 1450, 3, 6, 30, 22, n=n * ease(clamp((t - 0.4 * side) / 1.2)))
    text(c, "BOSS", 290, 1050, 52, WH, 1, outline=(8, "#000000")); text(c, "SYLVIA", 790, 1050, 52, GR, 1, outline=(8, "#000000"))
    big(c, t, -0.1, "SAME STOCKS", 300, 120, WH); big(c, t, D * 0.62, "JUST SMALLER", 430, 76, GR)
    emoji(c, "1f4c8", W / 2, 1180, 120 * pop(t, 0.4, 0.3) + 1)

def letter(c, x, y, open_, t):
    c.save(); c.translate(x, y); w, h = 760, 480
    if open_ > 0:
        rrect(c, -330, -240 - 430 * open_, 660, 560, 12, fill="#FFF8E6")
        text(c, "ACCOUNTS", 0, -165 - 430 * open_, 76, "#2A2118")
        for k in range(4): line(c, -250, -80 - 430 * open_ + k * 48, 250 - 60 * (k == 3), -80 - 430 * open_ + k * 48, "#B9A98A", 10)
        glow(c, 0, -200, 640, GR, 0.8 * open_)
    rrect(c, -w / 2, -h / 2, w, h, 18, fill="#E8E2D0"); poly(c, [(-w / 2, h / 2), (0, 10), (w / 2, h / 2)], fill="#D6CDB4")
    f = 1 - 2 * open_
    poly(c, [(-w / 2 + 6, -h / 2 + 6), (0, -h / 2 + 270 * f), (w / 2 - 6, -h / 2 + 6)], fill="#F2ECDA" if f > 0 else "#BFB494")
    if open_ < 0.05: text(c, "BANK", 0, 120, 60, "#7A6E50")
    c.restore()

def s3(c, t, D):
    grad(c, Y0, 1420, "#22182A", "#4A3550"); grad(c, 1420, Y1, "#5A3E2E", "#1E130C")
    for k in range(14): line(c, -250 + k * 130, Y0, -250 + k * 130, 1420, "#1A1220", 10, 0.6)
    glow(c, W / 2, 1050, 900, "#FFD9A0", 0.55)
    rrect(c, 120, 520, 220, 280, 16, fill="#C9B98A"); rrect(c, 140, 540, 180, 240, 10, fill="#6E6290"); emoji(c, OLD, 230, 650, 150, 0.9)   # framed photo
    emoji(c, "1f56f-fe0f", 860, 640, 150); glow(c, 860, 590, 200 + 15 * sin(t * 17), "#FFC46B", 0.7)
    o = eio((t - D * 0.55) / 0.45); sh = 7 * clamp(t / (D * 0.55)) * (o < 0.02)
    ellipse(c, W / 2, 1480, 440, 40, fill="#000000", a=0.4)
    letter(c, W / 2 + sh * sin(t * 60), 1200, o, t)
    for k, x in enumerate((190, 890)): emoji(c, "1f440", x, 1600 + 10 * sin(t * 6 + k), 200)
    if t < D * 0.55: big(c, t, 0.0, "96 YEARS OLD", 320, 110); big(c, t, 0.5, "THEN...", 450, 90, GR)

def s4(c, t, D):
    grad(c, Y0, Y1, "#06301B", "#02110A")
    c.save(); c.translate(W / 2, 760); c.rotate(t * 0.35)
    for k in range(16):
        a0 = k * pi / 8; poly(c, [(0, 0), (1900 * cos(a0), 1900 * sin(a0)), (1900 * cos(a0 + 0.2), 1900 * sin(a0 + 0.2))], fill=GR, a=0.16)
    c.restore(); glow(c, W / 2, 760, 900, GR, 0.55)
    for k in range(60):
        u = (t * 0.75 + R[k, 0]) % 1 if t > 0.5 else clamp(t * 1.6) * R[k, 0]
        an = R[k, 1] * 2 * pi; r = 120 + 1250 * u; bill(c, W / 2 + r * cos(an), 760 + r * sin(an), 0.5 + 1.5 * u, an + t * 3, 0.95)
    v = 9e6 * ease(clamp(t / 0.75)); done = t >= 0.75
    c.save(); z = 1 + 0.05 * sin(t * 12) * done; c.translate(W / 2, 700); c.scale(z, z)
    text(c, money(v) + ("+" if done else ""), 0, 0, 124, GR if done else WH, 1, outline=(30, "#02110A")); c.restore()
    flash(c, t, 0.0, 0.8); flash(c, t, 0.75, 0.5)
    fs = ("1f631", "1f92f", "1f633", "1f62e", "1f92f", "1f631", "1f62e", "1f633", "1f631")
    for k in range(9):
        row = k // 5; x = 130 + (k - 5 * row) * 205 + 100 * row; p = pop(t, 0.12 + 0.07 * k, 0.3)
        if p > 0: emoji(c, fs[k], x, 1290 - 215 * row + 16 * abs(sin(t * 9 + k)), 215 * p, 1, 0.12 * sin(t * 8 + k * 2))

def s5(c, t, D):
    grad(c, Y0, 1330, "#3E7FD6", "#CDE8FF"); circle(c, 890, 470, 80, fill="#FFE27A"); glow(c, 890, 470, 420, "#FFF2B8", 0.7)
    grad(c, 1330, Y1, "#7F8CA6", "#3B4660"); rect(c, X0, 1320, 2600, 22, "#DDE4F2")
    c.save(); c.translate(W / 2, 1325); c.scale(1, 0.2 + 0.8 * min(1.0, prog(t, 0.0, 0.3)))         # school
    rect(c, -420, -420, 840, 420, "#C9604A"); poly(c, [(-460, -420), (0, -600), (460, -420)], fill="#8E3B2E")
    for q in range(6): rect(c, -380 + q * 130, -360, 90, 110, "#FFD98A"); rect(c, -380 + q * 130, -200, 90, 110, "#FFD98A")
    rect(c, -70, -150, 140, 150, "#4A3020"); emoji(c, "1f4da", 0, -500, 90); c.restore()
    for k in range(30):
        u = (t * 0.9 + R[k, 0]) % 1
        if t > 0.3: bill(c, 100 + R[k, 1] * 880, 300 + u * 800, 0.7, u * 8 + k, sin(pi * u))
    studs = ("1f469-200d-1f393", "1f468-200d-1f393", "1f9d1-200d-1f393", "1f469-200d-1f393", "1f468-200d-1f393")
    for k, cp in enumerate(studs):
        x = 140 + k * 200; jump = 60 * abs(sin(t * 6 + k)) * (t > 0.5)
        person(c, x, 1600 - jump, 0.6, cp, ("#2456C9", "#1B9E4B", "#E5484D", "#7A4FA8", "#F28C28")[k], "#1B1F33")
        if t > 0.6: emoji(c, "1f393", x + 40 * sin(t * 3 + k), 1100 - 200 * ((t * 0.8 + k * 0.2) % 1), 80, 1, t * 4 + k)
    p = pop(t, 0.35, 0.35)
    big(c, t, -0.1, "$8.2M GIVEN AWAY", 300, 88, GR)
    if p > 0: text(c, "FOR STUDENTS IN NEED", W / 2, 420, 58 * p, WH, 1, outline=(12, "#06301B"))

def s6(c, t, D):
    office(c, t); rich_shadow(c, 790, 1330, 0.85, 1.0, t)
    m = sin(t * 18)
    person(c, 300, 1560, 1.1, OLD, DRESS, SKIRT, lh=(70, -240 + 8 * m), rh=(170, -240 - 8 * m), skirt=True)
    desk(c, 1360); typewriter(c, 470, 1350, 0.8, t)
    big(c, t, -0.1, "WHO'S THE QUIETEST", 300, 82); big(c, t, 0.15, "SAVER YOU KNOW?", 410, 90, GR)
    q = pop(t, 0.9, 0.3)
    if q > 0: rrect(c, W / 2 - 230 * q, 560 - 62 * q, 460 * q, 124 * q, 62 * q, fill=GR); text(c, "FOLLOW", W / 2, 562, 68 * q, "#04140B")

SC = [(s0, cam(1.0, 1.08)), (s1, cam(1.04, 1.0)), (s2, cam(1.0, 1.04)), (s3, cam(1.0, 1.12, cy=1100)), (s4, cam(1.0, 1.04)), (s5, cam(1.05, 1.0)), (s6, cam(1.0, 1.05))]
keys = ["secret", "seventy", "smaller", "accounts", "million", "students", "quietest"]
V = Story("short/bloom", SC, keys, EXTRA, capsize={1: 50},
          hits=lambda d: {0: [0.03], 1: [d[1] * 0.5], 2: [0.03], 3: [0.1], 4: [0.02, 0.75], 5: [0.35]},
          events=lambda d: [(0, k * 0.09, "tick", 0.15) for k in range(int(d[0] / 0.09))] + [(2, k * 0.16, "coin", 0.3) for k in range(int(d[2] / 0.16))]
          + [(3, 0.2, f"riser{d[3] - 0.2:.2f}", 1.2), (4, 0.75, "ding", 1.0), (5, 0.35, "ding", 0.6)] + [(4, 0.1 + k * 0.07, "coin", 0.4) for k in range(20)])
V.drop = 3
if __name__ == "__main__":
    print([round(d, 2) for d in V.dur], round(sum(V.dur), 2)); main(V, "The secretarys secret")
