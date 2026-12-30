"""Your heart: 100,000 beats today. Illustrated sets, a shot every ~2 s, you-framing hook in the first frame."""
from storykit import *
EXTRA = [0.15, 0.1, 0.35, 0.3, 0.45, 0.8]
RED, DRED, PINK = "#FF3B5C", "#7A0E22", "#FF9FB2"
BEAT = 1.25                                                    # beats per second (75 bpm)
def pulse(t, ph=0.0):
    u = (t * BEAT + ph) % 1; return 1 + 0.16 * math.exp(-u * 9) + 0.07 * math.exp(-max(0, u - 0.22) * 12) * (u > 0.22)

def cells(c, t, n=40, a=0.8, sp=0.25):
    for k in range(n):
        u = (t * sp * (0.6 + 0.6 * R[k, 2]) + R[k, 1]) % 1; x = R[k, 0] * 1400 - 160 + 40 * sin(t + k); y = 2300 - u * 2700; r = 22 + 26 * R[k, 3]
        ellipse(c, x, y, r, r * 0.8, fill=RED, a=a * 0.7, rot=k); ellipse(c, x, y, r * 0.45, r * 0.32, fill=DRED, a=a * 0.6, rot=k)
def ekg(c, t, y, x0=-200, x1=1300, col=GR, amp=120, lw=10, sp=520):
    pts = []
    for x in range(x0, x1, 8):
        u = ((x + t * sp) / 300.0) % 1
        v = 0
        if 0.40 < u < 0.45: v = -0.25 * sin((u - 0.40) / 0.05 * pi)
        elif 0.47 < u < 0.50: v = 0.3 * (u - 0.47) / 0.03
        elif 0.50 < u < 0.53: v = 0.3 - 1.3 * (u - 0.50) / 0.03
        elif 0.53 < u < 0.56: v = -1.0 + 1.0 * (u - 0.53) / 0.03
        elif 0.62 < u < 0.72: v = -0.3 * sin((u - 0.62) / 0.10 * pi)
        pts.append((x, y + v * amp))
    curve(c, pts, col, lw + 14, 0.18); curve(c, pts, col, lw)

def torso(c, x, y, s, head="1f9d1", coat="#23305A", t=0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -300, -40, 600, 1200, 220, fill=coat); rrect(c, -300, -40, 200, 900, 160, fill="#FFFFFF", a=0.06)
    rrect(c, -70, -150, 140, 140, 40, fill=SKIN); emoji(c, head, 0, -280, 330)
    c.restore()

def s0(c, t, D):
    grad(c, Y0, Y1, "#3A0714", "#0B0206"); glow(c, W / 2, 1150, 900, RED, 0.35)
    for k in range(-6, 16): line(c, k * 90, Y0, k * 90, Y1, "#5A1222", 2, 0.5)
    for k in range(-6, 30): line(c, X0, k * 90, X1, k * 90, "#5A1222", 2, 0.5)
    cells(c, t, 30, 0.6)
    torso(c, W / 2, 1010, 1.0, "1f9d1", t=t)
    p = pulse(t); glow(c, W / 2 + 40, 1230, 420 * p, RED, 0.7)
    emoji(c, "1fac0", W / 2 + 40, 1230, 360 * p, 1, 0.05 * sin(t * 3))
    ekg(c, t, 1400, amp=100)
    text(c, "100,000", W / 2, 300, 190, WH, 1, outline=(26, "#2A0010"))
    big(c, t, -0.1, "BEATS TODAY", 445, 92, PINK)

def jug(c, x, y, fill, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    circle(c, 120, -250, 70, stroke="#DDE6F5", lw=22, a=0.9)
    c.save(); rrect(c, -130, -380, 260, 380, 40); c.clip()
    h = 380 * clamp(fill); rect(c, -140, -h, 280, h + 10, RED); rect(c, -140, -h, 280, 22, PINK, 0.8)
    for k in range(5): circle(c, -80 + k * 40, -h + 40 + 50 * ((k * 37) % 5), 8, fill=PINK, a=0.5)
    c.restore()
    rrect(c, -130, -380, 260, 380, 40, stroke="#EAF1FF", lw=10, a=0.95); rrect(c, -50, -440, 100, 70, 14, fill="#EAF1FF")
    rrect(c, -110, -360, 40, 300, 20, fill=WH, a=0.18); c.restore()

def s1(c, t, D):
    u = clamp(t / (D * 0.92))
    grad(c, Y0, 1330, "#141B31", "#2B3A66"); grad(c, 1330, Y1, "#3A2A44", "#120C18")
    for k in range(-3, 9):
        x = k * 190; rect(c, x, 400, 6, 930, "#222C4A")
    for k in range(-6, 12): line(c, k * 160, 1330, W / 2 + (k - 3.5) * 520, 2500, "#1A1426", 6)
    glow(c, W / 2, 1000, 800, "#FFD7E0", 0.25)
    # wall clock: one minute sweep
    cx_, cy_ = 820, 650
    circle(c, cx_, cy_, 150, fill="#F4F6FB", stroke="#8793B8", lw=14)
    for k in range(12): a = k * pi / 6; line(c, cx_ + 120 * cos(a), cy_ + 120 * sin(a), cx_ + 138 * cos(a), cy_ + 138 * sin(a), "#33406B", 8)
    c.save(); c.arc(cx_, cy_, 115, -pi / 2, -pi / 2 + 2 * pi * u); c.line_to(cx_, cy_); c.close_path(); src(c, RED, 0.35); c.fill(); c.restore()
    a = -pi / 2 + 2 * pi * u; line(c, cx_, cy_, cx_ + 110 * cos(a), cy_ + 110 * sin(a), RED, 10); circle(c, cx_, cy_, 14, fill="#1B2440")
    text(c, "1 MIN", cx_, cy_ + 205, 54, WH, 1, outline=(10, "#000000"))
    # heart pump + pipe to two jugs
    p = pulse(t); glow(c, 250, 760, 330 * p, RED, 0.7); emoji(c, "1fac0", 250, 760, 300 * p)
    curve(c, [(330, 820), (420, 980), (420, 1060), (300, 1060)], "#C9D3EA", 34); curve(c, [(330, 820), (420, 980), (420, 1060), (300, 1060)], RED, 18)
    curve(c, [(420, 1000), (620, 1000), (700, 1060)], "#C9D3EA", 34); curve(c, [(420, 1000), (620, 1000), (700, 1060)], RED, 18)
    for k in range(6):
        q = (t * 2.2 + k / 6) % 1; circle(c, lerp(420, 640, q), 1000, 10, fill=PINK)
    f = 1.5 * u
    jug(c, 300, 1400, min(1, f), 1.0); jug(c, 720, 1400, max(0, f - 1) * 2 if f > 1 else 0, 1.0)
    rect(c, X0, 1400, 2600, 30, "#0D0A14")
    big(c, t, 0.0, "1.5 GALLONS", 300, 120, WH); big(c, t, 0.12, "EVERY MINUTE", 420, 64, PINK)

def s2(c, t, D):
    u = ease(clamp(t / (D * 0.8)))
    grad(c, Y0, 1100, "#0B1230", "#3B2A5C"); stars_(c, 50, 0.6, t)
    for k in range(18):
        h = 160 + 280 * R[k + 40, 0]; rect(c, -200 + k * 90, 1100 - h, 84, h, "#1E2347")
        for j in range(int(h // 60)): rect(c, -200 + k * 90 + 20 + 30 * ((j + k) % 2), 1100 - h + 20 + j * 56, 16, 22, "#FFD98A", 0.7)
    grad(c, 1100, Y1, "#26304F", "#0A0E1B")
    # huge tank
    x0, x1, yb, yt = 110, 970, 1420, 720
    rrect(c, x0 - 18, yt - 18, x1 - x0 + 36, yb - yt + 36, 30, fill="#C9D3EA")
    c.save(); rrect(c, x0, yt, x1 - x0, yb - yt, 20); c.clip(); rect(c, x0, yt, x1 - x0, yb - yt, "#0E1530")
    lv = yb - (yb - yt) * (0.06 + 0.88 * u)
    poly(c, [(x0, yb)] + [(x, lv + 14 * sin(x * 0.02 + t * 6)) for x in range(x0, x1 + 10, 10)] + [(x1, yb)], fill=RED)
    poly(c, [(x0, yb)] + [(x, lv + 30 + 10 * sin(x * 0.03 - t * 5)) for x in range(x0, x1 + 10, 10)] + [(x1, yb)], fill=DRED, a=0.6)
    for k in range(14):
        q = (t * 0.8 + R[k, 0]) % 1; circle(c, x0 + 40 + R[k, 1] * (x1 - x0 - 80), yb - q * (yb - lv), 8 + 6 * R[k, 2], fill=PINK, a=0.5)
    c.restore()
    for k in range(1, 5): line(c, x0, yb - k * 140, x0 + 50, yb - k * 140, "#33406B", 8)
    # pipe from the heart, top-left
    p = pulse(t); emoji(c, "1fac0", 190, 600, 210 * p); curve(c, [(250, 650), (420, 650), (480, 720)], RED, 30)
    person(c, 860, 1460, 0.55, "1f62e", "#3F7DD1")
    v = 2000 * ease(clamp(t / (D * 0.7)))
    text(c, f"{int(v):,}" + ("+" if t > D * 0.7 else ""), W / 2, 300, 180, WH, 1, outline=(24, "#000000")); big(c, t, 0.0, "GALLONS A DAY", 440, 80, PINK)

def s3(c, t, D):
    grad(c, Y0, 1300, "#0D1530", "#1E2A55"); grad(c, 1300, Y1, "#2A1E36", "#0D0912")
    rrect(c, 90, 360, 380, 460, 20, fill="#08102A", stroke="#5C6A99", lw=18)     # window with moon
    circle(c, 330, 500, 70, fill="#F4EFD9"); glow(c, 330, 500, 260, "#BFD0FF", 0.5)
    for k in range(12): circle(c, 120 + R[k, 0] * 330, 400 + R[k, 1] * 380, 3, fill=WH, a=0.7)
    line(c, 280, 360, 280, 820, "#5C6A99", 10); line(c, 90, 590, 470, 590, "#5C6A99", 10)
    # calendar flipping on the wall
    rrect(c, 600, 380, 360, 400, 16, fill="#F4F6FB"); rect(c, 600, 380, 360, 90, RED)
    day = 1 + int(t * 9)
    text(c, "DAY", 780, 425, 50, WH); text(c, f"{day}", 780, 630, 190, "#1B2440")
    q = (t * 9) % 1
    c.save(); c.translate(780, 470); c.rotate(-q * 1.4); c.translate(260 * q, -60 * q)
    rrect(c, -180, 0, 360, 310, 10, fill="#E8ECF6", a=1 - q); c.restore()
    # bed + sleeper
    rrect(c, 40, 1150, 1000, 90, 20, fill="#6B4B2B"); rrect(c, 60, 1060, 960, 110, 30, fill="#F2F2F2")
    rrect(c, 60, 940, 200, 200, 70, fill="#E8E8F2"); emoji(c, "1f634", 170, 980, 220, 1, -0.25 + 0.02 * sin(t * 2))
    rrect(c, 230, 1010, 780, 140, 60, fill="#3F7DD1"); rrect(c, 230, 1010, 780, 40, 20, fill="#6E9BE0")
    p = pulse(t); glow(c, 430, 1040, 240 * p, RED, 0.75); emoji(c, "1fac0", 430, 1040, 150 * p)
    rect(c, 80, 1240, 40, 160, "#4A3020"); rect(c, 960, 1240, 40, 160, "#4A3020")
    for k in range(3):
        z = (t * 0.7 + k / 3) % 1; text(c, "z", 230 + 60 * z, 880 - 200 * z, 40 + 40 * z, "#BFD0FF", 1 - z)
    ekg(c, t, 1320, 60, 1020, GR, 60, 8, 700)
    big(c, t, 0.0, "NO DAYS OFF", 280, 120, WH)

def s4(c, t, D):
    u = clamp(t / (D * 0.85))
    sky = lerp_col("#FFB27A", "#3A2A6B", u)
    grad(c, Y0, 1250, "#2B6FD6" if u < 0.01 else lerp_col("#4D8BE8", "#1A1440", u), sky)
    sx, sy = lerp(150, 950, u), 900 - 380 * sin(pi * (0.15 + 0.7 * u)); circle(c, sx, sy, 80, fill="#FFE27A"); glow(c, sx, sy, 360, "#FFE7A8", 0.6)
    poly(c, [(X0, Y1)] + [(x, 1150 + 60 * sin(x * 0.006)) for x in range(X0, X1, 40)] + [(X1, Y1)], fill=lerp_col("#5FA463", "#24304F", u))
    grad(c, 1260, 1420, "#5A5F6E", "#3A3E4A");
    for k in range(-4, 12): rect(c, k * 160 - (t * 300) % 160, 1335, 80, 14, "#E8E8E8")
    grad(c, 1420, Y1, "#2A3E2A", "#0B140B")
    faces = ("1f476", "1f467", "1f9d1", "1f474"); k = min(3, int(u * 4))
    sz = (0.55, 0.75, 0.95, 0.9)[k]
    person(c, 540, 1300, sz, faces[k], ("#FFB3C7", "#5EC27A", "#3F7DD1", "#8A7A55")[k], walk=t * 9, lean=0.05 * (k == 3))
    for f in (0.25, 0.5, 0.75):
        if 0 <= u - f < 0.05: glow(c, 540, 1000, 340, WH, 0.9)
    p = pulse(t); emoji(c, "2764-fe0f", 540, 1300 - 300 * sz, 90 * p)
    v = 2.5e9 * ease(clamp(t / (D * 0.8))); done = t > D * 0.8
    text(c, "2.5 BILLION+" if done else f"{int(v):,}", W / 2, 330, 128 if done else 96, GR if done else WH, 1, outline=(22, "#000000"))
    big(c, t, 0.0, "BEATS IN A LIFETIME", 460, 64, WH)
    if done: flash(c, t, D * 0.8, 0.5)

def s5(c, t, D):
    grad(c, Y0, Y1, "#3A0714", "#0B0206"); glow(c, W / 2, 1100, 1000, RED, 0.3)
    p = pulse(t)
    for k in range(4):
        q = ((t * BEAT) + k / 4) % 1; circle(c, W / 2, 1250, 200 + 700 * q, stroke=PINK, lw=10, a=0.5 * (1 - q))
    cells(c, t, 24, 0.4)
    torso(c, W / 2, 1010, 1.0, "1f914")
    glow(c, W / 2 + 40, 1250, 380 * p, RED, 0.8); emoji(c, "1fac0", W / 2 + 40, 1250, 240 * p)
    emoji(c, "270b", W / 2 + 90, 1290 + 10 * sin(t * 3), 300, 0.92, -0.3)
    big(c, t, -0.1, "FEEL IT?", 310, 150, WH)
    q = pop(t, 0.9, 0.3)
    if q > 0: rrect(c, W / 2 - 230 * q, 470 - 62 * q, 460 * q, 124 * q, 62 * q, fill=GR); text(c, "FOLLOW", W / 2, 472, 68 * q, "#04140B")

SC = [(s0, cam(1.0, 1.06)), (s1, cam(1.05, 1.0)), (s2, cam(1.0, 1.05)), (s3, cam(1.06, 1.0)), (s4, cam(1.0, 1.04)), (s5, cam(1.0, 1.06))]
keys = ["hundred", "gallon", "thousand", "off", "billion", "feel"]
V = Story("short/heart", SC, keys, EXTRA,
          hits=lambda d: {0: [0.03], 2: [0.02], 4: [d[4] * 0.8], 5: [0.05]},
          events=lambda d: [(i, k / BEAT, "impact", 0.25) for i in range(6) for k in range(int(d[i] * BEAT) + 1)] + [(4, d[4] * 0.8, "ding", 1.0), (2, 0.1, "riser1.2", 0.6)])
if __name__ == "__main__":
    print([round(d, 2) for d in V.dur], round(sum(V.dur), 2)); main(V, "Your heart today")
