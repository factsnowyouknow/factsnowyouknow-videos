"""Monochrome spotlight-story style (reference Dec 24): black stage, volumetric spotlights,
glowing white flat figures, hanging signs, top label + big counter. Vertical 1080x1920."""
import sys, math
sys.path.insert(0, "/home/claude/facts")
import fx
from neo import *

fx.LEAD, fx.TAIL = 0.10, 0.45
FY = 1330          # floor line
WH = "#FFFFFF"; G1 = "#D9D9D9"; G2 = "#8C8C8C"; DK = "#141414"

# ---------------- stage ----------------
def stage(c, t, floor=True):
    bg(c, "#0B0B0B", "#000000")
    if floor:
        g = cairo.LinearGradient(0, FY, 0, H)
        g.add_color_stop_rgba(0, 1, 1, 1, 0.05); g.add_color_stop_rgba(1, 1, 1, 1, 0.0)
        c.rectangle(-400, FY, W + 800, H - FY + 400); c.set_source(g); c.fill()
        line(c, -400, FY, W + 400, FY, WH, 2, 0.28, dash=[10, 12])

def spot(c, x, a=1.0, w0=70, w1=330, y1=FY):
    if a <= 0: return
    g = cairo.LinearGradient(0, 0, 0, y1)
    g.add_color_stop_rgba(0, 1, 1, 1, 0.20 * a); g.add_color_stop_rgba(1, 1, 1, 1, 0.045 * a)
    c.move_to(x - w0, 0); c.line_to(x + w0, 0); c.line_to(x + w1, y1); c.line_to(x - w1, y1); c.close_path()
    c.set_source(g); c.fill()
    r = cairo.RadialGradient(x, y1, 0, x, y1, w1 * 1.1)
    r.add_color_stop_rgba(0, 1, 1, 1, 0.22 * a); r.add_color_stop_rgba(1, 1, 1, 1, 0)
    c.save(); c.translate(x, y1); c.scale(1, 0.16); c.translate(-x, -y1)
    c.arc(x, y1, w1 * 1.1, 0, 2 * math.pi); c.set_source(r); c.fill(); c.restore()

def shadow(c, x, w, a=0.6):
    c.save(); c.translate(x, FY + 4); c.scale(1, 0.12); c.arc(0, 0, w, 0, 2 * math.pi); c.restore()
    src(c, "#000000", a); c.fill()

# ---------------- figures ----------------
def prof(c, x, s=1.0, a=1.0, arms=0.0, dashed=False, y=FY, col=WH, hat=True):
    """Suited man, feet at y. arms: 0 down, 1 raised."""
    if a <= 0: return
    hr = 40 * s; hy = y - 300 * s
    if dashed:
        c.set_dash([14, 10]); c.set_line_width(4)
        c.new_path(); c.arc(x, hy, hr, 0, 2 * math.pi); src(c, col, a); c.stroke()
        c.new_path(); rr(c, x - 78 * s, y - 245 * s, 156 * s, 245 * s, 60 * s); src(c, col, a); c.stroke()
        c.set_dash([]); return
    shadow(c, x, 90 * s, 0.5 * a)
    # legs
    for k in (-1, 1): rrect(c, x + k * 30 * s - 22 * s, y - 120 * s, 44 * s, 120 * s, 16 * s, fill=col, a=a)
    # body
    rrect(c, x - 75 * s, y - 250 * s, 150 * s, 150 * s, 55 * s, fill=col, a=a)
    # collar + tie
    poly(c, [(x - 30 * s, y - 248 * s), (x, y - 205 * s), (x + 30 * s, y - 248 * s)], fill=G1, a=a)
    poly(c, [(x - 9 * s, y - 225 * s), (x + 9 * s, y - 225 * s), (x + 13 * s, y - 150 * s), (x, y - 135 * s), (x - 13 * s, y - 150 * s)], fill=DK, a=a)
    # arms
    for k in (-1, 1):
        if arms > 0:
            ang = math.radians(-60 - 30 * arms) if k > 0 else math.radians(-120 + 30 * arms)
            x0, y0 = x + k * 62 * s, y - 225 * s
            line(c, x0, y0, x0 + 110 * s * math.cos(ang) * (1 if k > 0 else 1), y0 + 110 * s * math.sin(ang), col, 34 * s, a)
        else:
            rrect(c, x + k * 82 * s - 18 * s, y - 238 * s, 36 * s, 125 * s, 18 * s, fill=G1, a=a)
    circle(c, x, hy, hr, fill=col, a=a)
    if hat:
        rrect(c, x - 58 * s, hy - 30 * s, 116 * s, 14 * s, 7 * s, fill=G1, a=a)
        rrect(c, x - 36 * s, hy - 70 * s, 72 * s, 44 * s, 10 * s, fill=G1, a=a)

def rr(c, x, y, w, h, r):
    r = min(r, w / 2, h / 2)
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); c.close_path()

def dog(c, x, s=1.0, a=1.0, t=0.0, face=1, sit=True, wag=0.0, col=WH, lie=False, y=FY, dashed=False, metal=False):
    """Akita, feet at y, facing +1 right / -1 left."""
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(face * s, s)
    f = col; f2 = G1 if not metal else "#6E6E6E"
    if metal: f = "#9A9A9A"
    if dashed:
        c.set_dash([12, 9]); c.set_line_width(4 / s)
        c.new_path(); c.save(); c.translate(-10, -110); c.scale(1, 0.75); c.arc(0, 0, 95, 0, 2 * math.pi); c.restore(); src(c, col, a); c.stroke()
        c.new_path(); c.arc(70, -215, 55, 0, 2 * math.pi); src(c, col, a); c.stroke()
        c.set_dash([]); c.restore(); return
    if not metal:
        c.save(); c.scale(1, 0.12); c.arc(0, 30, 130, 0, 2 * math.pi); c.restore(); src(c, "#000000", 0.5 * a); c.fill()
    if lie:
        ellipse(c, -10, -55, 140, 55, fill=f, a=a)
        rrect(c, 70, -40, 110, 34, 17, fill=f2, a=a)
        hx_, hy_ = 115, -95
    elif sit:
        # haunch + chest
        ellipse(c, -45, -70, 85, 70, fill=f, a=a)
        poly(c, [(-20, -130), (60, -195), (95, -150), (75, 0), (35, 0), (10, -60)], fill=f, a=a)
        rrect(c, 40, -110, 30, 110, 14, fill=f2, a=a); rrect(c, 70, -110, 30, 110, 14, fill=f, a=a)
        rrect(c, -110, -22, 110, 28, 14, fill=f2, a=a)
        hx_, hy_ = 80, -215
    else:  # standing / walking
        ph = math.sin(t * 9)
        ellipse(c, -10, -120, 120, 55, fill=f, a=a)
        for k, (lx, sg) in enumerate(((-90, 1), (-60, -1), (55, -1), (85, 1))):
            c.save(); c.translate(lx, -95); c.rotate(0.35 * ph * sg)
            rrect(c, -14, 0, 28, 100, 13, fill=f if k % 2 else f2, a=a); c.restore()
        hx_, hy_ = 105, -175
    # tail (curled, Akita)
    tx, ty = (-115, -110) if not sit or lie else (-105, -95)
    if lie: tx, ty = -140, -70
    c.save(); c.translate(tx, ty); c.rotate(0.25 * math.sin(t * 12) * wag)
    c.new_path(); c.arc(-10, -30, 28, 0.2, 5.6); src(c, f, a); c.set_line_width(24); c.stroke(); c.restore()
    # head
    ellipse(c, hx_, hy_, 55, 50, fill=f, a=a)
    poly(c, [(hx_ - 40, hy_ - 25), (hx_ - 30, hy_ - 85), (hx_ - 5, hy_ - 40)], fill=f, a=a)
    poly(c, [(hx_ + 5, hy_ - 40), (hx_ + 25, hy_ - 90), (hx_ + 42, hy_ - 30)], fill=f, a=a)
    rrect(c, hx_ + 20, hy_ - 5, 62, 40, 18, fill=f2, a=a)
    circle(c, hx_ + 80, hy_ + 6, 9, fill="#111111", a=a)
    circle(c, hx_ + 18, hy_ - 12, 7, fill="#111111", a=a)
    c.restore()

def train(c, x, y=FY, a=1.0, cars=3):
    for k in range(cars):
        cx = x + k * 430
        rrect(c, cx, y - 260, 410, 230, 30, fill="#0E0E0E", stroke=WH, lw=5, a=a)
        for j in range(4): rrect(c, cx + 28 + j * 95, y - 225, 70, 80, 10, fill=G1, a=a * 0.95)
        rrect(c, cx + 165, y - 130, 80, 95, 6, stroke=WH, lw=4, a=a)
        for wx in (70, 340): circle(c, cx + wx, y - 22, 22, fill="#0E0E0E", stroke=WH, lw=4, a=a)
    line(c, -50, y - 2, W + 50, y - 2, WH, 4, 0.5 * a)

def sign(c, x, y, txt, a=1.0, size=56, sway=0.0, dim=False):
    """Hanging sign with two wires from the top."""
    if a <= 0: return
    c.save(); c.translate(x, 0); c.rotate(sway)
    font(c, size, "Inter Black"); w = c.text_extents(txt)[4] + size * 1.3; h = size * 1.9
    for k in (-1, 1): line(c, k * w * 0.32, 0, k * w * 0.32, y - h / 2, WH, 3, 0.55 * a)
    rrect(c, -w / 2, y - h / 2, w, h, 14, fill="#050505", stroke=WH if not dim else G2, lw=5, a=a)
    text(c, txt, 0, y, size, WH if not dim else G2, a, face="Inter Black")
    c.restore()

def topnum(c, label_, val, a=1.0, y=430):
    if a <= 0: return
    text(c, label_, W / 2, y - 95, 30, "#BDBDBD", a, face="Inter Black")
    text(c, val, W / 2, y, 120, WH, a, face="Inter Black")

def spaced_caps(s): return " ".join(s)

def platform(c, a=1.0):
    rrect(c, -20, FY, W + 40, 26, 0, fill="#1A1A1A", a=a)
    line(c, -20, FY + 26, W + 20, FY + 26, WH, 2, 0.35 * a)

def crowd(c, xs, s=0.6, a=0.45):
    for x in xs: prof(c, x, s, a, col="#9E9E9E", hat=False)

def sun_moon(c, t, speed=1.0, a=1.0):
    ph = (t * speed) % 1
    ang = math.pi + ph * math.pi
    x, y = W / 2 + 380 * math.cos(ang), 760 + 220 * math.sin(ang)
    if (int(t * speed) % 2) == 0: sun(c, x, y, 42, a, t, WH)
    else: circle(c, x, y, 38, fill=G1, a=a); circle(c, x + 16, y - 10, 34, fill="#0B0B0B", a=a)

# ---------------- captions ----------------
def captions(c, t, words, y=1600, size=46):
    if t < words[0][0]: return
    wins, cur = [], []
    for wt in words:
        cur.append(wt)
        if len(cur) >= 4 or wt[2][-1] in ".,:?!": wins.append(cur); cur = []
    if cur: wins.append(cur)
    win = wins[-1]
    for wn in wins:
        if t < wn[-1][1] + 0.05: win = wn; break
    sp_ = size * 0.32
    ws = [tw(c, w[2].upper(), size, "Inter Black") for w in win]
    x = W / 2 - (sum(ws) + sp_ * (len(ws) - 1)) / 2
    for (s, e, word), ww in zip(win, ws):
        on = t >= s
        text(c, word.upper(), x + ww / 2, y, size, WH, 1.0 if s <= t < e + 0.02 else (0.55 if on else 0.18), face="Inter Black")
        x += ww + sp_

# ---------------- scenes ----------------
DAYS = 3578
def fmt(v): return f"{int(round(v)):,}"

def s0(c, t, D):  # hook
    stage(c, t); spot(c, 380, 1.0); spot(c, 760, 0.35 + 0.1 * math.sin(t * 3))
    dog(c, 380, 0.95, 1, t, face=1)
    prof(c, 760, 1.0, 0.5 * prog(t, 1.2, 1.2) * (0.7 + 0.3 * math.sin(t * 4)), dashed=True)
    topnum(c, "DAYS WAITED", fmt(counter(t, 0.0, 2.6, 0, DAYS)))

def s1(c, t, D):  # 1924 adoption
    stage(c, t); spot(c, W / 2)
    sign(c, W / 2, 470, "1924", prog(t, 0.0, 0.5), sway=0.04 * math.sin(t * 2) * (1 - prog(t, 0, 2)))
    x = lerp(-150, 420, ease(clamp(t / 1.6)))
    prof(c, x, 1.0)
    dog(c, x + 230, 0.55, prog(t, 1.4, 0.6), t, face=-1, wag=1)
    if t > 2.2: text(c, "HACHIKO", x + 230, FY - 200, 34, WH, prog(t, 2.4), face="Inter Black")

def s2(c, t, D):  # walk to Shibuya
    stage(c, t); platform(c); spot(c, W / 2)
    sign(c, W / 2, 470, "SHIBUYA", prog(t, 0.0, 0.5))
    u = ease(clamp(t / 2.2)); x = lerp(-180, W / 2, u)
    walking = u < 0.98
    dog(c, x, 0.9, 1, t, face=1, sit=not walking, wag=0 if walking else 1)
    sun_moon(c, 0.7 + t * 0.02, a=0.5)

def s3(c, t, D):  # train, professor steps off
    stage(c, t); platform(c); spot(c, 760, 0.25 + 0.75 * prog(t, 1.5, 0.6)); spot(c, 300, 0.8)
    sign(c, W / 2, 470, "SHIBUYA", 1.0, dim=True)
    tx = lerp(W + 50, -900, ease(clamp(t / 1.5)))
    if t < 1.5: train(c, tx)
    else: train(c, lerp(-900, -1900, ease(clamp((t - 1.5) / 1.2))))
    prof(c, 760, 1.0, prog(t, 1.4, 0.4), arms=0.35 * prog(t, 1.9, 0.5))
    dog(c, 300 + 60 * prog(t, 1.9, 0.6), 0.9, 1, t, face=1, sit=t < 1.9, wag=1)

def s4(c, t, D):  # May 21 1925
    stage(c, t); platform(c); spot(c, W / 2, 0.8)
    sw = 0.12 * math.exp(-t * 1.6) * math.sin(t * 7)
    sign(c, W / 2, 500, "MAY 21, 1925", prog(t, 0, 0.3), size=60, sway=sw)
    dog(c, W / 2 - 140, 0.9, 1, t, face=1, wag=0.5)

def s5(c, t, D):  # professor never came home
    stage(c, t); flick = 1 if t < 1.2 else (0.15 if (t * 10) % 3 < 1 else 0.6)
    spot(c, W / 2, flick * (1 - 0.6 * prog(t, 2.6, 1.5)))
    # lectern
    rrect(c, W / 2 + 120, FY - 240, 170, 240, 10, fill="#0E0E0E", stroke=WH, lw=4)
    poly(c, [(W / 2 + 100, FY - 240), (W / 2 + 310, FY - 240), (W / 2 + 290, FY - 280), (W / 2 + 120, FY - 280)], fill=G1)
    if t < 1.6: prof(c, W / 2 - 80, 1.0, 1 - prog(t, 1.0, 0.6))
    prof(c, W / 2 - 80, 1.0, 0.7 * prog(t, 1.1, 0.6), dashed=True)
    sign(c, W / 2, 470, "NEVER CAME HOME", prog(t, 2.5, 0.5), size=48)

def s6(c, t, D):  # next day
    stage(c, t); platform(c); spot(c, 360)
    tx = lerp(W + 50, -1500, clamp((t - 2.0) / 2.2))
    if 2.0 < t < 4.4: train(c, tx, a=0.8)
    dog(c, 360, 0.9, 1, t, face=1, wag=0.3)
    prof(c, 760, 1.0, 0.35 * prog(t, 0.6), dashed=True)
    topnum(c, "DAYS WAITED", fmt(counter(t, 0.3, D * 0.9, 0, 1)), prog(t, 0.0, 0.4))

def s7(c, t, D):  # time-lapse
    stage(c, t); platform(c); spot(c, W / 2, 0.7 + 0.3 * math.sin(t * 6))
    sun_moon(c, t, speed=1.6, a=0.8)
    for k in range(3):
        tx = W + 50 - ((t * 2200 + k * 1900) % 4200)
        train(c, tx, a=0.35, cars=2)
    dog(c, W / 2, 0.9, 1, t, face=1)
    topnum(c, "DAYS WAITED", fmt(lerp(1, 400, clamp(t / D) ** 1.6)))

def s8(c, t, D):  # chased away
    stage(c, t); platform(c); spot(c, 330)
    x1 = lerp(W + 100, 640, ease(clamp(t / 1.2)))
    prof(c, x1, 0.95, 0.75, arms=0.5 + 0.5 * abs(math.sin(t * 6)), hat=False, col="#BDBDBD")
    prof(c, x1 + 230, 0.85, 0.55, arms=0.5 + 0.5 * abs(math.sin(t * 6 + 1)), hat=False, col="#9E9E9E")
    dog(c, 330 - 80 * prog(t, 1.0, 0.8), 0.9, 1, t, face=1, sit=True)
    topnum(c, "DAYS WAITED", fmt(lerp(400, 900, clamp(t / D))))

def newspaper(c, x, y, s, a, rot):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    rrect(c, -230, -170, 460, 340, 8, fill="#EDEDED", a=a)
    text(c, "TOKYO NEWS", 0, -125, 34, "#111111", a, face="Inter Black")
    line(c, -200, -95, 200, -95, "#111111", 3, a)
    text(c, "LOYAL DOG", 0, -50, 54, "#111111", a, face="Inter Black")
    rrect(c, -200, -10, 160, 150, 4, fill="#9A9A9A", a=a)
    for k in range(6): rrect(c, -20, -5 + k * 24, 220 - (k % 3) * 20, 10, 4, fill="#9A9A9A", a=a)
    c.restore()

def s9(c, t, D):  # newspapers + crowd
    stage(c, t); platform(c); spot(c, W / 2, 0.9)
    p = pop(t, 0.1, 0.5)
    if t < 2.2 and p > 0.01: newspaper(c, W / 2, 900, 1.1 * p, 1 - prog(t, 1.9, 0.3), -0.08 + 0.05 * (1 - p))
    if t > 1.9:
        xs = [130, 260, 820, 950, 200, 880]
        for k, x in enumerate(xs):
            prof(c, x, 0.62 if k < 4 else 0.5, 0.5 * prog(t, 2.0 + k * 0.25, 0.5), col="#A8A8A8", hat=False)
        dog(c, W / 2, 0.9, 1, t, face=1, wag=0.4)
    topnum(c, "DAYS WAITED", fmt(lerp(900, 2900, clamp(t / D))), a=1)

def statue(c, x, s=1.0, a=1.0, plaque=True):
    rrect(c, x - 170 * s, FY - 260 * s, 340 * s, 260 * s, 8, fill="#1C1C1C", stroke=G2, lw=4, a=a)
    if plaque:
        rrect(c, x - 100 * s, FY - 170 * s, 200 * s, 60 * s, 6, fill="#5E5E5E", a=a)
        text(c, "HACHIKO", x, FY - 140 * s, 30 * s, "#E0E0E0", a, face="Inter Black")
    dog(c, x - 20 * s, 0.85 * s, a, 0, face=1, y=FY - 260 * s, metal=True)

def s10(c, t, D):  # statue 1934
    stage(c, t); platform(c); spot(c, 380, 1.0); spot(c, 800, 0.7)
    sign(c, W / 2, 440, "1934", prog(t, 0, 0.4))
    statue(c, 380, 1.0, prog(t, 0.2, 0.8))
    dog(c, 800, 0.85, 1, t, face=-1, wag=0.3)
    crowd(c, [120, 640, 980], 0.5, 0.35 * prog(t, 1.5))
    for k in range(int(prog(t, 3.0, 2.0) * 6)):  # camera flashes
        if (t * 7 + k) % 3 < 0.25: halo(c, 150 + k * 160, 980, 120, "#FFFFFF", 0.7)

def halo(c, x, y, r, col, a):
    g = cairo.RadialGradient(x, y, 0, x, y, r); g.add_color_stop_rgba(0, *hx(col, a)); g.add_color_stop_rgba(1, *hx(col, 0))
    c.set_source(g); c.paint()

def s11(c, t, D):  # 9y 9m 15d
    stage(c, t); platform(c); spot(c, W / 2, 0.9)
    dog(c, W / 2 - 30, 0.9, 1, t, face=1, lie=True)
    v = lerp(2900, DAYS, ease(clamp(t / (D * 0.85))))
    topnum(c, "DAYS WAITED", fmt(v))
    for k, (n, lab) in enumerate((("9", "YEARS"), ("9", "MONTHS"), ("15", "DAYS"))):
        x = 220 + k * 320; p = pop(t, 1.6 + k * 0.7, 0.35)
        if p > 0:
            rrect(c, x - 130, 700 - 105 * p, 260, 210 * p, 20, fill="#050505", stroke=WH, lw=5)
            text(c, n, x, 670, 90 * p, WH, 1, face="Inter Black"); text(c, lab, x, 755, 30 * p, "#BDBDBD", 1, face="Inter Black")

def s12(c, t, D):  # reunited
    stage(c, t); spot(c, W / 2, 0.8 * prog(t, 0, 1.2))
    sign(c, W / 2, 440, "1935", prog(t, 0, 0.4))
    a = prog(t, 0.6, 1.4)
    prof(c, W / 2 + 110, 1.0, 0.85 * a)
    dog(c, W / 2 - 130, 0.85, 0.85 * a, t, face=1, wag=0.6)
    halo(c, W / 2, 1100, 520, "#FFFFFF", 0.12 * a)

def skyline(c, a):
    xs = [(0, 120, 420), (130, 110, 560), (250, 150, 380), (410, 90, 640), (690, 120, 500), (820, 140, 700), (970, 120, 450)]
    for x, w, h in xs:
        rrect(c, x, FY - h, w, h, 4, stroke=G2, lw=3, a=a)
        for yy in range(FY - h + 30, FY - 40, 60):
            for xx in range(x + 18, x + w - 20, 34): rrect(c, xx, yy, 14, 22, 2, fill="#5A5A5A", a=a)

def s13(c, t, D):  # today
    stage(c, t); skyline(c, 0.5 * prog(t, 0, 1.0)); platform(c)
    for k in range(2):
        tx = W + 50 - ((t * 900 + k * 2100) % 4200); train(c, tx, a=0.25, cars=2)
    spot(c, W / 2, 1.0)
    statue(c, W / 2, 1.05, 1)
    topnum(c, "STILL WAITING", "SINCE 1925", prog(t, 2.0, 0.6))

def s14(c, t, D):  # follow
    stage(c, t, floor=False); spot(c, W / 2, 0.6, y1=H)
    p = pop(t, 0.05, 0.4)
    rrect(c, W / 2 - 390 * p, 1080 - 60 * p, 780 * p, 120 * p, 60 * p, fill="#0B0B0B", stroke=WH, lw=4, a=1 if p > 0 else 0)
    if p > 0.5:
        circle(c, W / 2 - 320, 1078, 20, stroke=WH, lw=5); line(c, W / 2 - 305, 1093, W / 2 - 290, 1108, WH, 5)
        text(c, "@factsnowyouknow", W / 2 + 10, 1080, 46, WH, 1, face="Inter Black")
    q = pop(t, 0.6, 0.4)
    if q > 0:
        rrect(c, W / 2 - 200 * q, 1250 - 55 * q, 400 * q, 110 * q, 55 * q, fill=WH)
        text(c, "FOLLOW", W / 2, 1250, 52 * q, "#000000", 1, face="Inter Black")

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14]

class Story(Video):
    def __init__(self):
        super().__init__("hachi", SCENES, "dark")
        lines = open(f"{self.base}/lines.txt").read().strip().split("\n")
        self.words = [word_times(l, fx.LEAD, v) for l, v in zip(lines, self.vo)]

    def frame(self, i, t):
        D = self.dur[i]
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
        z = 1.13 + 0.03 * clamp(t / D)
        c.save(); c.translate(W / 2, 1020); c.scale(z, z); c.translate(-W / 2, -1020)
        self.scenes[i](c, t, D)
        c.restore()
        s.flush(); bloom(s, 0.55, 150); vignette(s); s.mark_dirty()
        c = cairo.Context(s)
        if i < len(self.scenes) - 1: captions(c, t, self.words[i])
        fade = min(clamp(t / 0.15), clamp((D - t) / 0.12))
        if fade < 1: c.set_source_rgba(0, 0, 0, 1 - fade); c.paint()
        watermark(c)
        s.flush(); return s

    def audio(self):
        """Soft felt-piano score in A minor, ducked under the narrator."""
        SR = 44100; total = sum(self.dur); N = int(total * SR) + SR
        vo = np.zeros(N); t0 = 0
        for i, d in enumerate(self.dur):
            a, sr = sf.read(f"{self.base}/vo/{i}.wav")
            if a.ndim > 1: a = a.mean(1)
            x = np.interp(np.arange(0, len(a), sr / SR), np.arange(len(a)), a)
            st = int((t0 + fx.LEAD) * SR); vo[st:st + len(x)] += x[:N - st]; t0 += d
        vo = vo / np.abs(vo).max() * 0.9
        hz = lambda m: 440 * 2 ** ((m - 69) / 12)
        def note(m, dur, vel):
            n = int(dur * SR); tt = np.arange(n) / SR
            f = hz(m); y = np.zeros(n)
            for h, amp in ((1, 1), (2, 0.45), (3, 0.18), (4, 0.08), (5, 0.04)):
                y += amp * np.sin(2 * np.pi * f * h * tt * (1 + 0.0004 * h)) * np.exp(-tt * (1.6 + h * 0.9))
            att = np.minimum(1, tt / 0.006)
            return vel * y * att * np.exp(-tt * 0.35)
        mus = np.zeros(N + 6 * SR)
        bpm = getattr(self, 'bpm', 68); beat = 60 / bpm; bar = beat * 4
        prog_ = [([45, 57, 60, 64], [69, 72, 76]), ([41, 53, 57, 60], [69, 72, 77]), ([48, 55, 60, 64], [67, 72, 76]), ([43, 55, 59, 62], [67, 71, 74])]
        rng = np.random.default_rng(3)
        for b in range(int(total / bar) + 1):
            bass, top = prog_[b % 4]; s0_ = int(b * bar * SR)
            mus[s0_:s0_ + int(4 * SR)] += note(bass[0] - 12 + 12, 4, 0.30)[:len(mus) - s0_]
            arp = [bass[1], bass[2], bass[3], bass[2], bass[1], bass[2], bass[3], top[0]]
            for k, m in enumerate(arp):
                st = s0_ + int((k * beat / 2 + rng.uniform(-0.012, 0.012)) * SR)
                if st < 0 or st >= N: continue
                mus[st:st + int(2.5 * SR)] += note(m, 2.5, 0.16 + 0.04 * (k == 0))[:len(mus) - st]
            if b >= 4 and b % 2 == 0:  # sparse melody later
                for k, m in enumerate(top[:2]):
                    st = s0_ + int((k * 2 * beat) * SR)
                    if st < N: mus[st:st + int(3 * SR)] += note(m + 12, 3, 0.10)[:len(mus) - st]
        mus = mus[:N]
        # soft room reverb (comb sum)
        rev = np.zeros(N)
        for dly, g in ((0.037, 0.35), (0.053, 0.3), (0.071, 0.25), (0.113, 0.2), (0.161, 0.15)):
            d_ = int(dly * SR); rev[d_:] += g * mus[:-d_]
        mus = mus + 0.6 * rev
        mus /= np.abs(mus).max()
        t = np.arange(N) / SR
        envv = np.convolve(np.abs(vo), np.ones(4410) / 4410, mode="same")
        duck = 1 - 0.35 * np.clip(envv / 0.05, 0, 1)
        fade = np.minimum(1, t / 1.0) * np.clip((total - t) / 1.5, 0, 1)
        mix = (vo + 0.26 * mus * duck * fade)[:int(total * SR)]
        mix = mix / np.abs(mix).max() * 0.95
        sf.write(f"{self.base}/mix.wav", np.stack([mix, mix], 1), SR)

V = Story()
if __name__ == "__main__": main(V, "The dog who waited 10 years")
