"""Cleopatra lived closer to the Moon landing than to the Great Pyramid. Comparison hook, illustrated sets."""
from storykit import *
EXTRA = [0.1, 0.1, 0.15, 0.25, 0.35, 0.75]
GOLD, SAND, SAND2, LAPIS = "#FFC93C", "#E8B66A", "#C98E45", "#2456C9"
CLEO = "1f478"

def pyramid(c, x, yb, w, h, built=1.0, old=0.0, t=0):
    hb = h * clamp(built); top = yb - hb; wt = w * (1 - hb / h) / 2
    poly(c, [(x - w / 2, yb), (x - wt, top), (x + 0.0 * wt + wt * 0.2, top), (x + w * 0.1, yb)], fill=lerp_col("#F2C877", "#D9AE6A", old))
    poly(c, [(x + w * 0.1, yb), (x + wt * 0.2, top), (x + wt, top), (x + w / 2, yb)], fill=lerp_col("#B07A3A", "#8F6534", old))
    rows = int(14 * clamp(built)) + 1
    for k in range(1, rows):
        y = yb - h * k / 14
        if y < top: break
        hw = w / 2 * (1 - k / 14); line(c, x - hw, y, x + hw, y, "#7A5226", 3, 0.45)
    if built >= 1 and old < 0.5: poly(c, [(x - w / 2 * 0.06, yb - h * 0.94), (x, yb - h), (x + w / 2 * 0.06, yb - h * 0.94)], fill="#FFF1C2")
    if old > 0:
        for k in range(7):
            sx = x - w * 0.3 + R[k + 90, 0] * w * 0.55; sy = yb - h * (0.1 + 0.6 * R[k + 90, 1])
            curve(c, [(sx, sy), (sx + 18, sy + 30), (sx + 4, sy + 62), (sx + 22, sy + 96)], "#5A3A1A", 5, 0.8 * old)
        for k in range(5): rrect(c, x - w * 0.45 + R[k, 2] * w * 0.9, yb - 26, 40 + 30 * R[k, 3], 28, 6, fill="#B88A4E")

def queen(c, x, y, s=1.0, look=0.0, lh=(-120, -190), rh=(120, -190), walk=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    for k in (-1, 1): ellipse(c, k * 34 + 30 * sin(walk) * k, -8, 44, 18, fill="#0B0F1C")
    poly(c, [(-70, -360), (70, -360), (120, -20), (-120, -20)], fill="#F6F1E4")             # white linen dress
    poly(c, [(-18, -300), (18, -300), (10, -30), (-10, -30)], fill=GOLD, a=0.8)
    for k in (-1, 1):
        hnd = lh if k < 0 else rh
        curve(c, [(k * 64, -350), ((k * 70 + hnd[0]) / 2 + k * 24, (-350 + hnd[1]) / 2 + 20), hnd], "#C68A4A", 36); circle(c, *hnd, 22, fill="#C68A4A")
        circle(c, (k * 70 + hnd[0]) / 2 + k * 18, (-350 + hnd[1]) / 2 + 12, 12, fill=GOLD)
    ellipse(c, 0, -360, 120, 50, fill=LAPIS); ellipse(c, 0, -364, 104, 38, fill=GOLD); ellipse(c, 0, -368, 84, 26, fill=LAPIS)  # collar
    rrect(c, -100, -560, 200, 260, 60, fill="#14110E")                                        # black hair
    emoji(c, CLEO, 0, -470, 190, 1.0, look)
    c.restore()

def desert_bg(c, t, top="#F28C4B", bot="#FFD39A", sun=(820, 640)):
    grad(c, Y0, 1150, top, bot); circle(c, *sun, 110, fill="#FFF0B8"); glow(c, *sun, 520, "#FFE08A", 0.7)
    for k in range(3):
        x = (R[k + 7, 0] * 1500 + t * 30) % 1700 - 300; y = 420 + 110 * k
        for j in range(3): ellipse(c, x + j * 70, y - 18 * (j == 1), 80, 36, fill=WH, a=0.5)
def dunes(c, t, y=1150, c1=SAND, c2=SAND2):
    poly(c, [(X0, Y1)] + [(x, y + 50 * sin(x * 0.005 + 1)) for x in range(X0, X1, 40)] + [(X1, Y1)], fill=c1)
    poly(c, [(X0, Y1)] + [(x, y + 170 + 40 * sin(x * 0.007 + 3)) for x in range(X0, X1, 40)] + [(X1, Y1)], fill=c2)
    for k in range(30):
        u = (t * 0.6 + R[k, 0]) % 1; circle(c, -100 + u * 1300, y + 60 + R[k, 1] * 400, 3 + 3 * R[k, 2], fill="#FFF1C2", a=0.5 * sin(pi * u))
def space_bg(c, t):
    grad(c, Y0, Y1, "#050816", "#141B3D"); stars_(c, 90, 0.9, t)
def rocket(c, x, y, s=1.0, rot=0.0, flame=1.0, t=0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    if flame > 0:
        f = 1 + 0.2 * sin(t * 40); poly(c, [(-34, 150), (0, 150 + 190 * f * flame), (34, 150)], fill="#FF8A2B"); poly(c, [(-18, 150), (0, 150 + 110 * f * flame), (18, 150)], fill="#FFE27A")
    poly(c, [(-60, 150), (-110, 200), (-60, 60)], fill="#E5484D"); poly(c, [(60, 150), (110, 200), (60, 60)], fill="#E5484D")
    rrect(c, -60, -120, 120, 280, 50, fill="#F2F5FB"); poly(c, [(-60, -90), (0, -230), (60, -90)], fill="#E5484D")
    circle(c, 0, -20, 30, fill="#7FB2FF", stroke="#33406B", lw=8); c.restore()

def s0(c, t, D):
    # split world: desert (left, past) | space (right, future), Cleopatra in between, closer to the Moon side
    space_bg(c, t); circle(c, 860, 760, 130, fill="#EDEDED"); glow(c, 860, 760, 360, "#BFD0FF", 0.5)
    for (a, b, r) in ((830, 720, 22), (900, 800, 16), (880, 700, 12)): circle(c, a, b, r, fill="#C8C8C8")
    rocket(c, 700 + 40 * sin(t * 2), 1000 - 30 * t, 0.55, 0.5, 1, t)
    c.save(); c.move_to(X0, Y0); c.line_to(440, Y0); c.line_to(340, Y1); c.line_to(X0, Y1); c.close_path(); c.clip()
    desert_bg(c, t, sun=(120, 650)); dunes(c, t, 1180); pyramid(c, 150, 1220, 520, 380); c.restore()
    poly(c, [(440, Y0), (452, Y0), (352, Y1), (340, Y1)], fill=GOLD, a=0.9)
    poly(c, [(352, Y1), (370, 1230)] + [(x, 1220 + 30 * sin(x * 0.01)) for x in range(380, 1400, 30)] + [(1400, Y1)], fill="#8E8E9C")
    for k in range(6): ellipse(c, 480 + R[k, 0] * 560, 1300 + R[k, 1] * 300, 50 + 30 * R[k, 2], 14 + 6 * R[k, 2], fill="#6A6A78")
    queen(c, 610, 1400, 1.05, -0.08 + 0.04 * sin(t * 3), lh=(-110, -260), rh=(150, -330 - 20 * sin(t * 4)))
    text(c, "CLEOPATRA", W / 2, 300, 132, GOLD, 1, outline=(22, "#1A0F00"))
    big(c, t, -0.12, "CLOSER TO THE MOON", 430, 76, WH)
    big(c, t, 1.2, "THAN THE PYRAMIDS", 520, 60, "#FFD39A")

def s1(c, t, D):
    u = clamp(t / (D * 0.85))
    desert_bg(c, t, "#F07B3F", "#FFD08A", (860, 600)); dunes(c, t, 1180)
    pyramid(c, 540, 1260, 860, 620, 0.35 + 0.65 * ease(u))
    for k in range(3):                                         # workers hauling a block on a sledge
        x = 140 + k * 92 + (t * 40) % 30
        person(c, x, 1420, 0.32, "1f613" if 0 else "1f9d1", "#E9D8B4", "#8A6A3A", lh=(-150, -300), rh=(150, -300), walk=t * 8 + k, lean=-0.25)
    rrect(c, 440, 1330, 170, 90, 6, fill="#E0B36A"); line(c, 420, 1420, 640, 1420, "#6B4B2B", 10); line(c, 400, 1330, 450, 1360, "#6B4B2B", 4)
    emoji(c, "1f42a", 880, 1380 + 6 * sin(t * 4), 220)
    text(c, "2560 BC", W / 2, 320, 170, WH, 1, outline=(24, "#4A1E00")); big(c, t, -0.1, "THE GREAT PYRAMID", 460, 70, "#FFF1C2")

def s2(c, t, D):
    u = ease(clamp(t / (D * 0.8)))
    grad(c, Y0, 1150, "#2F7FD8", "#BFE3FF"); circle(c, 880, 520, 80, fill="#FFF3B0"); glow(c, 880, 520, 360, "#FFF3B0", 0.6)
    poly(c, [(X0, 1150)] + [(x, 1100 + 20 * sin(x * 0.01 + t)) for x in range(X0, X1, 30)] + [(X1, 1150)], fill="#2A7BC4")     # sea at Alexandria
    pyramid(c, 120, 1150, 200, 140, old=1.0)                    # tiny old pyramid far away
    grad(c, 1150, Y1, "#E8CF9A", "#9C7A45")
    for k in range(6):                                          # palace columns
        x = 150 + k * 156; rect(c, x - 34, 820, 68, 520, "#F6EEDB"); rect(c, x - 48, 790, 96, 40, "#E2D2AE"); rect(c, x - 48, 1330, 96, 30, "#E2D2AE")
        for j in range(4): line(c, x - 20 + j * 13, 840, x - 20 + j * 13, 1320, "#D9C9A6", 4)
    rect(c, 80, 740, 920, 60, "#E2D2AE"); poly(c, [(80, 740), (540, 640), (1000, 740)], fill="#F0E4C6")
    queen(c, lerp(1200, 560, ease(clamp(t / 0.9))), 1560, 1.15, 0.04 * sin(t * 3), walk=t * 8 * (t < 0.9))
    yr = int(lerp(2560, 69, u))
    text(c, f"{yr} BC", W / 2, 330, 150, WH, 1, outline=(22, "#0B2A55"))
    big(c, t, -0.1, "+2,500 YEARS", 470, 84, GOLD)

def s3(c, t, D):
    space_bg(c, t)
    earth(c, 820, 560, 120); glow(c, 820, 560, 300, "#7FB2FF", 0.4)
    poly(c, [(X0, Y1)] + [(x, 1220 + 40 * sin(x * 0.006)) for x in range(X0, X1, 40)] + [(X1, Y1)], fill="#9A9AA6")
    for k in range(9): ellipse(c, R[k, 0] * 1200 - 60, 1330 + R[k, 1] * 500, 70 + 50 * R[k, 2], 18 + 10 * R[k, 2], fill="#6E6E7A")
    rocket(c, 200, 1080, 0.85, 0.0, 0.0, t); rect(c, 120, 1240, 160, 20, "#55555F")
    # astronaut planting the flag
    p = ease(clamp((t - 0.3) / 0.5))
    person(c, 600, 1460, 0.95, "1f9d1-200d-1f680", "#EEF1F7", "#D8DCE6", lh=(-120, -260), rh=(150, -300))
    line(c, 760, 1460, 760, 1460 - 520 * p, "#D8DCE6", 10)
    if p > 0.3:
        c.save(); c.translate(760, 1460 - 520 * p)
        for k in range(7): rect(c, 0, k * 24, 230, 24, "#E5484D" if k % 2 == 0 else WH)
        rect(c, 0, 0, 100, 96, "#2456C9"); c.restore()
    for k in range(5): ellipse(c, 560 + k * 60, 1475, 18, 8, fill="#55555F")
    text(c, "1969", W / 2, 320, 180, WH, 1, outline=(24, "#000000")); big(c, t, -0.1, "+2,000 YEARS", 460, 84, GR)

def s4(c, t, D):
    desert_bg(c, t, "#C9603A", "#FFC27A", (900, 760)); dunes(c, t, 1220, "#D9A55A", "#B07A3A")
    pyramid(c, 560, 1300, 1000, 720, old=1.0)
    for k in range(40):
        u = (t * 1.2 + R[k, 0]) % 1; line(c, -100 + u * 1400, 900 + R[k, 1] * 500, -60 + u * 1400, 900 + R[k, 1] * 500, "#FFF1C2", 3, 0.4 * sin(pi * u))
    queen(c, 360, 1560, 1.0, -0.25, lh=(-110, -230), rh=(140, -420))
    emoji(c, "1f92f", 560, 1060, 120 * pop(t, 0.5, 0.3) + 1)
    # timeline: pyramid ---- Cleopatra -- Moon
    y = 760; x0, x1 = 150, 930; xc = x0 + (x1 - x0) * 2491 / 4529
    rrect(c, x0 - 50, y - 130, x1 - x0 + 100, 250, 30, fill="#000000", a=0.6)
    q = ease(clamp(t / 0.8)); line(c, x0, y, lerp(x0, x1, q), y, WH, 12)
    for xx, cp, lb in ((x0, None, "2560 BC"), (xc, CLEO, "69 BC"), (x1, "1f680", "1969")):
        if lerp(x0, x1, q) >= xx - 1:
            circle(c, xx, y, 18, fill=GOLD)
            if cp: emoji(c, cp, xx, y - 66, 96)
            else: poly(c, [(xx - 40, y - 26), (xx, y - 100), (xx + 40, y - 26)], fill="#F2C877")
            text(c, lb, xx, y + 64, 44, WH, 1, outline=(8, "#000000"))
    big(c, t, -0.1, "ANCIENT TO HER", 330, 110, WH)

def s5(c, t, D):
    grad(c, Y0, 1200, "#0A0F2C", "#3A2A5C"); stars_(c, 80, 0.9, t)
    circle(c, 800, 760, 110, fill="#EDEDED"); glow(c, 800, 760, 360, "#BFD0FF", 0.45)
    rocket(c, 300 + 260 * t / D, 1000 - 300 * t / D, 0.4, 0.9, 1, t)
    pyramid(c, 250, 1260, 520, 380, old=0.6); pyramid(c, 700, 1260, 380, 280, old=0.6)
    dunes(c, t, 1240, "#6B5A7A", "#4A3D5A")
    queen(c, 540, 1600, 1.0, 0.1 + 0.05 * sin(t * 3), lh=(-110, -260), rh=(130, -380))
    emoji(c, "1f914", 760, 1240, 140 * pop(t, 0.3, 0.3) + 1)
    big(c, t, -0.1, "WHAT ELSE IS", 300, 104, WH); big(c, t, 0.15, "OLDER THAN YOU THINK?", 410, 66, GOLD)
    q = pop(t, 0.9, 0.3)
    if q > 0: rrect(c, W / 2 - 230 * q, 540 - 62 * q, 460 * q, 124 * q, 62 * q, fill=GR); text(c, "FOLLOW", W / 2, 542, 68 * q, "#04140B")

SC = [(s0, cam(1.0, 1.05)), (s1, cam(1.0, 1.06, cy1=1060)), (s2, cam(1.04, 1.0)), (s3, cam(1.0, 1.06)), (s4, cam(1.0, 1.05)), (s5, cam(1.05, 1.0))]
keys = ["moon", "2560", "2,500", "2,000", "ancient", "older"]
V = Story("short/cleo", SC, keys, EXTRA,
          hits=lambda d: {0: [0.03], 1: [0.03], 2: [0.05], 3: [0.05], 4: [0.05]},
          events=lambda d: [(2, k * 0.12, "tick", 0.3) for k in range(int(d[2] * 0.8 / 0.12))] + [(3, 0.8, "ding", 0.8), (4, 0.5, "ding", 0.6)])
if __name__ == "__main__":
    print([round(d, 2) for d in V.dur], round(sum(V.dur), 2)); main(V, "Cleopatra and the Moon")
