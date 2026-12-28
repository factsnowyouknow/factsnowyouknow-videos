import sys
sys.path.insert(0, "/home/claude/facts/money")
from mkit import *

def m2(v): return "${:,.2f}".format(v)
def m0(v): return "${:,.0f}".format(v)
def slamt(D, ex): return D - ex - 0.12

def bills_rain(c, t, n=18, a=0.7, seed=3):
    rng = np.random.default_rng(seed)
    for k in range(n):
        x = rng.random() * W; sp_ = 300 + rng.random() * 300; ph = rng.random()
        y = -100 + ((t * sp_ / 1000 + ph) % 1) * (FY + 100)
        bill(c, x, y, 0.55, t * 2 + k, a)

def fly_bills(c, t, rate, x0, y0, x1, y1, a=1.0):
    for k in range(int(t * rate) + 1):
        p = clamp((t - k / rate) / 0.5)
        if 0 < p < 1: bill(c, lerp(x0, x1, p), lerp(y0, y1, ease(p)) - math.sin(p * math.pi) * 180, 0.6, p * 5, a)

def bank(c, x, s=1.0, a=1.0, label_="BANK"):
    c.save(); c.translate(x, FY); c.scale(s, s)
    poly(c, [(-210, -330), (0, -440), (210, -330)], fill=WH, a=a)
    rrect(c, -200, -330, 400, 40, 4, fill=G1, a=a)
    for k in range(4): rrect(c, -165 + k * 100, -285, 40, 250, 6, fill=WH, a=a)
    rrect(c, -220, -35, 440, 35, 4, fill=G1, a=a)
    text(c, label_, 0, -385, 34, "#111111", a, face="Inter Black")
    c.restore()

# =============== 1. PENNY ===============
EX1 = [0.25, 0.15, 0.25, 0.25, 0.55, 0.6]
def p0(c, t, D):
    stage(c, t); spot(c, 290); spot(c, 790)
    tower(c, 160, FY, 10, 12, 22, 14, n=120 * prog(t, 0.0, 0.8))
    text(c, "$1,000,000", 290, FY + 60, 44, GR, prog(t, 0.4), face="Inter Black")
    penny(c, 790, FY - 60, 55 * pop(t, 1.2, 0.4) + 0.01)
    text(c, "1¢ × 2 DAILY", 790, FY + 60, 44, "#E8A86B", prog(t, 1.4), face="Inter Black")
    text(c, "OR", W / 2, FY - 150, 70, WH, prog(t, 0.9), face="Inter Black")
def p1(c, t, D):
    stage(c, t); spot(c, 290, 1.0); spot(c, 790, 0.35)
    tower(c, 160, FY, 10, 12, 22, 14)
    penny(c, 790, FY - 60, 55)
    for k in range(6):
        x = lerp(560 + k * 40, 120 + k * 60, ease(clamp((t - k * 0.12) / 0.9)))
        prof(c, x, 0.5, 0.7, hat=False, col="#BDBDBD")
    bignum(c, "MOST PEOPLE PICK", "$1,000,000", GR, prog(t, 0.2))
def pday(d0, d1, start):
    def f(c, t, D):
        stage(c, t); spot(c, 330); spot(c, 780)
        u = clamp(t / (D - 0.5)); d = lerp(d0, d1, u)
        v = 0.01 * 2 ** (d - 1)
        calendar(c, 330, 980, 0.9, "DAY", str(int(round(d))))
        n = min(120, int(math.log2(max(v, 0.01) / 0.01) * 4))
        tower(c, 660, FY, 6, 20, 24, 14, n=n)
        bignum(c, "YOUR PENNY", m2(v) if v < 1e5 else m0(v), WH)
    return f
def p4(c, t, D):
    stage(c, t); spot(c, 290, 0.5); spot(c, 760)
    T = slamt(D, EX1[4]); u = clamp(t / T)
    d = lerp(25, 30, u); v = 0.01 * 2 ** (d - 1)
    tower(c, 160, FY, 10, 12, 22, 14, a=0.35)
    text(c, "$1M", 290, FY + 60, 40, "#888888", 1, face="Inter Black")
    tower(c, 560, FY, 20, 50, 18, 11, n=1000 * (v / 5368709) ** 0.9)
    calendar(c, 290, 780, 0.5, "DAY", str(int(round(d))))
    bignum(c, "DAY 30", m0(v), GR if u >= 1 else WH)
    if u >= 1: slam(c, t, T, "$5.3 MILLION", 1540, 110, GR); flash(c, t, T)
PENNY = dict(scenes=[(p0, static()), (p1, static()), (pday(1, 20, 0), static()), (pday(20, 25, 0), pushin(1.1)), (p4, pullout(1.3, W / 2, 1150, 2.5)), follow_scene],
             extra=EX1, hits=lambda d: {4: [slamt(d[4], EX1[4])]},
             events=lambda d: [(2, k * 0.12, "tick", 0.25) for k in range(int(d[2] / 0.12))] + [(3, k * 0.12, "tick", 0.3) for k in range(int(d[3] / 0.12))] + [(4, slamt(d[4], EX1[4]), "ding", 0.8)])

# =============== 2. STACK ===============
EX2 = [0.25, 0.3, 0.9, 0.4, 0.45, 0.6]
PXM = 200  # px per meter in s0/s1
def st0(c, t, D):
    stage(c, t); spot(c, 380); spot(c, 720)
    prof(c, 380, 0.98, 1, hat=False)
    u = clamp(t / (D - 0.4)); h = 1.092 * PXM * u
    for k in range(int(h / 9)): rrect(c, 640, FY - 9 * (k + 1), 160, 8, 2, fill="#CFF7DC" if k % 2 else "#BDEFCB")
    for k in range(3):
        p = clamp((t * 6 - k) % 1)
        bill(c, 720, lerp(500, FY - h - 20, p), 0.9, 0, (1 - p) * (u < 1))
    bignum(c, "IN $100 BILLS", m0(1e6 * u), GR if u >= 1 else WH)
def st1(c, t, D):
    stage(c, t); spot(c, 380); spot(c, 720)
    prof(c, 380, 0.98, 1, hat=False)
    h = 1.092 * PXM
    rrect(c, 640, FY - h, 160, h, 3, fill="#CFF7DC")
    p = prog(t, 0.2, 0.5)
    line(c, 860, FY, 860, FY - h * p, WH, 5)
    for k in range(12):
        yy = FY - k * h / 11
        if FY - yy <= h * p + 1: line(c, 860, yy, 880 if k % 5 else 900, yy, WH, 4)
    text(c, "1.09 m", 960, FY - h / 2, 50, WH, prog(t, 0.6), face="Inter Black")
    bignum(c, "$1,000,000", "≈ 1 METER", GR, prog(t, 0.3))
def st2(c, t, D):
    B.s3(c, t, D)
def st3(c, t, D):
    stage(c, t); spot(c, W / 2 + 120, 1.0, w1=200)
    u = clamp(t / (D - 0.5)); hm = 1092 * ease(u); top = FY - 780 * (hm / 1092)
    rrect(c, W / 2 + 90, top, 60, FY - top, 3, fill="#CFF7DC")
    prof(c, W / 2 - 40, 0.06, 1, hat=False)
    text(c, "YOU", W / 2 - 40, FY + 40, 30, "#BDBDBD", 1, face="Inter Black")
    bignum(c, "$1,000,000,000", f"{hm:,.0f} m", GR if u >= 1 else WH)
def st4(c, t, D):
    stage(c, t); spot(c, 380); spot(c, 740)
    top = FY - 780
    rrect(c, 710, top, 60, 780, 3, fill="#CFF7DC")
    hb = 828 / 1092 * 780 * prog(t, 0.1, 1.0)
    building(c, 380, hb * 0.86, w=150, spire=hb * 0.14 + 1)
    text(c, "BURJ KHALIFA", 380, FY + 45, 34, "#CFCFCF", prog(t, 0.6), face="Inter Black")
    text(c, "828 m", 380, FY + 95, 44, WH, prog(t, 0.6), face="Inter Black")
    text(c, "$1 BILLION", 740, FY + 45, 34, "#CFCFCF", 1, face="Inter Black")
    text(c, "1,092 m", 740, FY + 95, 44, GR, 1, face="Inter Black")
    line(c, 200, top, 900, top, GR, 3, prog(t, 1.2), dash=[12, 10])
    T = slamt(D, EX2[4])
    if t >= T: slam(c, t, T, "TALLER", 230, 130, GR); flash(c, t, T, 0.3)
STACK = dict(scenes=[(st0, static()), (st1, pushin(1.12, 1150)), (st2, B.cam3), (st3, static()), (st4, static(0.95)), follow_scene],
             extra=EX2, drop=2, hits=lambda d: {2: [0.15], 4: [slamt(d[4], EX2[4])]},
             events=lambda d: [(0, k * 0.17, "coin", 0.35) for k in range(int(d[0] / 0.17))] + [(1, 0.6, "ding", 0.6), (2, 0.2, f"riser{d[2] - 0.2:.2f}", 1.0), (3, d[3] - 0.5, "ding", 0.7)])

# =============== 3. LOTTERY ===============
EX3 = [0.3, 0.3, 0.15, 0.45, 0.55, 0.6]
def l0(c, t, D):
    stage(c, t); spot(c, W / 2)
    ticket(c, W / 2, 1000, 2.2 * pop(t, 0.0, 0.4) + 0.01, math.sin(t * 2) * 0.08)
    bignum(c, "ODDS OF WINNING", "1 IN " + f"{counter(t, 0.3, 2.0, 1, 292201338):,.0f}", WH, 1, size=88)
def l1(c, t, D):
    stage(c, t); spot(c, W / 2)
    for k in range(40):
        a_ = k * 2.4; r = 120 + k * 12 * prog(t, 0, 1.0)
        ticket(c, W / 2 + r * math.cos(a_ + t), 1000 + r * 0.8 * math.sin(a_ + t), 0.6, a_, 0.85)
    slam(c, t, 0.3, "LET'S MAKE IT REAL", 470, 80, WH)
def l2(c, t, D):
    stage(c, t); spot(c, W / 2)
    rate = 4; sec = int(t * rate)
    clock(c, W / 2, 880, 210, sec, 0)
    for k in range(sec):
        p = clamp((t - k / rate) / 0.5); tx = W / 2 - 330 + (k % 7) * 110; ty = FY - 40 - (k // 7) * 18
        ticket(c, lerp(W / 2, tx, p), lerp(880, ty, ease(p)) - math.sin(p * math.pi) * 200, 0.5, p * 4 * (p < 1))
    bignum(c, "1 TICKET EVERY SECOND", f"{sec:,}")
def l3(c, t, D):
    stage(c, t); spot(c, 300); spot(c, 780)
    T = slamt(D, EX3[3]); u = clamp(t / T); yrs = 9.26 * u ** 1.2
    calendar(c, 300, 960, 0.85, "YEAR", str(min(int(yrs) + 1, 10)), flip=max(0, (yrs % 1) - 0.7) / 0.3 if u < 1 else 0)
    clock(c, 780, 930, 150, 0, spin=yrs * 300)
    bignum(c, "TICKETS", f"{292201338 * u ** 1.2:,.0f}", WH, size=100)
    if u >= 1: slam(c, t, T, "9.3 YEARS", 1530, 120, GR); flash(c, t, T)
def l4(c, t, D):
    stage(c, t, floor=False)
    cols, rows, cw = 36, 52, 24; x0 = W / 2 - cols * cw / 2; y0 = 500
    win = 36 * 30 + 21
    for k in range(cols * rows):
        r, q = divmod(k, cols)
        rrect(c, x0 + q * cw, y0 + r * cw, cw - 4, cw - 6, 3, fill="#2A2A2A")
    r, q = divmod(win, cols); wx, wy = x0 + q * cw + 10, y0 + r * cw + 9
    if t > 0.6:
        halo(c, wx, wy, 220, "#3DFF8A", 0.5 * (0.7 + 0.3 * math.sin(t * 8)))
        rrect(c, wx - 10, wy - 9, cw - 4, cw - 6, 3, fill=GR)
    slam(c, t, 1.0, "ONLY 1 WINS", 380, 100, GR)
LOTTERY = dict(scenes=[(l0, static()), (l1, pushin(1.15)), (l2, static()), (l3, static()), (l4, lambda t, D: (lerp(1.0, 2.2, ease(clamp((t - 0.3) / 1.5))), lerp(W / 2, W / 2 + 6 * 24 - 16, ease(clamp((t - 0.3) / 1.5))), lerp(1000, 500 + 30 * 24 + 9, ease(clamp((t - 0.3) / 1.5))))), follow_scene],
               extra=EX3, hits=lambda d: {1: [0.3], 3: [slamt(d[3], EX3[3])], 4: [1.0]},
               events=lambda d: [(2, k / 4, "tick", 0.5) for k in range(int(d[2] * 4))] + [(3, slamt(d[3], EX3[3]), "ding", 0.8), (4, 0.6, "ding", 0.6)])

# =============== 4. MORTGAGE ===============
EX4 = [0.3, 0.2, 0.2, 0.15, 0.55, 0.6]
def mg0(c, t, D):
    stage(c, t); spot(c, W / 2)
    house(c, W / 2, 1.0)
    T = 1.3; v = 300000 if t < T else lerp(300000, 718527, ease(clamp((t - T) / 1.2)))
    bignum(c, "REAL PRICE" if t > T else "HOUSE PRICE", m0(v), RED if t > T else WH)
def mg1(c, t, D):
    stage(c, t); spot(c, 340); spot(c, 760)
    house(c, 760, 0.7); prof(c, 300, 0.95, 1, hat=False)
    sign(c, W / 2, 520, "30 YEARS · 7%", prog(t, 0.1, 0.4), size=60)
def mg2(c, t, D):
    stage(c, t); spot(c, 260); spot(c, 800)
    prof(c, 260, 0.9, 1, hat=False); bank(c, 800, 0.8)
    fly_bills(c, t, 3, 300, FY - 200, 780, FY - 260)
    bignum(c, "EVERY MONTH", m0(1996), WH, prog(t, 0.1))
def mg3(c, t, D):
    stage(c, t); spot(c, 330); spot(c, 780)
    u = clamp(t / (D - 0.2)); mth = 360 * u ** 1.3
    calendar(c, 330, 980, 0.9, "MONTH", str(int(mth)))
    tower(c, 640, FY, 10, 36, 24, 12, n=360 * u ** 1.3)
    bignum(c, "TOTAL PAID", m0(1995.91 * mth))
def mg4(c, t, D):
    stage(c, t); spot(c, 330); spot(c, 760)
    p = prog(t, 0.1, 0.8); q = prog(t, 0.6, 1.0)
    bar(c, 330, 260, 300 / 718.5 * 900 * p, WH, prog(t, 0.1), "HOUSE", m0(300000))
    bar(c, 760, 260, 418.5 / 718.5 * 900 * q, RED, prog(t, 0.6), "INTEREST", m0(418527 * q))
    bignum(c, "TOTAL", m0(718527), WH, prog(t, 0.0))
    T = slamt(D, EX4[4])
    if t >= T: flash(c, t, T, 0.3)
MORTGAGE = dict(scenes=[(mg0, static()), (mg1, static()), (mg2, static()), (mg3, static()), (mg4, static(0.97)), follow_scene],
                extra=EX4, hits=lambda d: {0: [1.3], 4: [slamt(d[4], EX4[4])]},
                events=lambda d: [(2, k / 3 + 0.4, "coin", 0.4) for k in range(int(d[2] * 3))] + [(3, k * 0.1, "tick", 0.25) for k in range(int(d[3] * 10))])

# =============== 5. TEN A DAY ===============
EX5 = [0.25, 0.2, 0.2, 0.5, 0.45, 0.6]
def td0(c, t, D):
    stage(c, t); spot(c, W / 2)
    bill(c, W / 2, 1000, 3.0 * pop(t, 0.0, 0.4) + 0.01, math.sin(t * 2) * 0.06)
    text(c, "$10", W / 2, 1180, 90, GR, prog(t, 0.3), face="Inter Black")
    bignum(c, "EVERY DAY", "→ MILLIONAIRE?", WH, prog(t, 0.8), size=90)
def td1(c, t, D):
    stage(c, t); spot(c, 330); spot(c, 780)
    u = clamp(t / (D - 0.3)); d = 365 * u
    calendar(c, 330, 980, 0.9, "DAY", str(int(d)))
    tower(c, 640, FY, 6, 12, 26, 14, n=72 * u)
    bignum(c, "PER YEAR", m0(10 * d), GR if u >= 1 else WH)
def td2(c, t, D):
    stage(c, t); spot(c, W / 2)
    sign(c, W / 2, 520, "+8% A YEAR", prog(t, 0.1, 0.4), size=64)
    tower(c, W / 2 - 80, FY, 6, 12, 26, 14, n=72)
    for k in range(6):
        u = (t * 0.8 + k / 6) % 1
        poly(c, [(300 + k * 100, lerp(FY - 50, 700, u)), (330 + k * 100, lerp(FY - 50, 700, u) - 40), (360 + k * 100, lerp(FY - 50, 700, u))], fill=GR, a=1 - u)
def td3(c, t, D):
    stage(c, t); spot(c, 300); spot(c, 760)
    T = slamt(D, EX5[3]); u = clamp(t / T); y = 40 * u
    v = 3650 * ((1.08 ** y - 1) / 0.08)
    figure_age(c, 300, u)
    tower(c, 560, FY, 20, 50, 18, 12, n=1000 * v / 945556)
    calendar(c, 300, 760, 0.55, "YEAR", str(int(y)))
    bignum(c, "AFTER 40 YEARS" if u >= 1 else "INVESTED", m0(v), GR if u >= 1 else WH)
    if u >= 1: slam(c, t, T, "$945,556", 1530, 110, GR); flash(c, t, T)
def td4(c, t, D):
    stage(c, t); spot(c, 330); spot(c, 760)
    p = prog(t, 0.1, 0.6); q = prog(t, 0.6, 1.0)
    bar(c, 330, 260, 146 / 945.6 * 760 * p + 4, WH, prog(t, 0.1), "YOU PUT IN", m0(146000))
    bar(c, 760, 260, 760 * q, GR, prog(t, 0.6), "YOU HAVE", m0(945556 * q))
    T = slamt(D, EX5[4])
    if t >= T: slam(c, t, T, "6.5×", 300, 130, GR); flash(c, t, T, 0.3)
TENDAY = dict(scenes=[(td0, static()), (td1, static()), (td2, pushin(1.1)), (td3, B.cam4), (td4, static(0.97)), follow_scene],
              extra=EX5, hits=lambda d: {3: [slamt(d[3], EX5[3])], 4: [slamt(d[4], EX5[4])]},
              events=lambda d: [(1, k * 0.12, "coin", 0.3) for k in range(int(d[1] / 0.12))] + [(3, slamt(d[3], EX5[3]), "ding", 0.8)])

# =============== 6. START EARLY ===============
EX6 = [0.25, 0.2, 0.2, 0.3, 0.55, 0.6]
def fv(y): r = 0.07 / 12; n = y * 12; return 300 * ((1 + r) ** n - 1) / r
def er0(c, t, D):
    stage(c, t); spot(c, 330); spot(c, 760)
    prof(c, 330, 0.9, 1, hat=False); prof(c, 760, 0.9, 1, hat=False, col="#BDBDBD")
    text(c, "ANNA", 330, FY + 50, 40, WH, 1, face="Inter Black"); text(c, "BEN", 760, FY + 50, 40, "#BDBDBD", 1, face="Inter Black")
    bignum(c, "COST OF WAITING 10 YEARS", m0(counter(t, 0.2, 1.8, 0, fv(40) - fv(30))), RED)
def er1(c, t, D):
    stage(c, t); spot(c, 330, 1.0); spot(c, 760, 0.2)
    prof(c, 330, 0.9, 1, hat=False); prof(c, 760, 0.9, 0.4, hat=False, col="#BDBDBD")
    sign(c, 330, 650, "AGE 25", prog(t, 0, 0.4)); fly_bills(c, t, 2.5, 330, 600, 330, FY - 160)
    bignum(c, "ANNA · EVERY MONTH", "$300", GR)
def er2(c, t, D):
    stage(c, t); spot(c, 330, 0.5); spot(c, 760, 1.0)
    prof(c, 330, 0.9, 0.6, hat=False); prof(c, 760, 0.9, 1, hat=False, col="#BDBDBD")
    sign(c, 760, 650, "AGE 35", prog(t, 0, 0.4)); fly_bills(c, t, 2.5, 760, 600, 760, FY - 160)
    bignum(c, "BEN · EVERY MONTH", "$300", WH)
def er3(c, t, D):
    stage(c, t); spot(c, 330); spot(c, 760)
    u = clamp(t / (D - 0.3)); age = 25 + 40 * u
    a_ = fv(age - 25); b_ = fv(max(0, age - 35))
    sc = 760 / fv(40)
    bar(c, 330, 240, a_ * sc + 4, GR, 1, "ANNA", m0(a_)); bar(c, 760, 240, b_ * sc + 4, WH, 1, "BEN", m0(b_))
    bignum(c, "AGE", str(int(age)))
def er4(c, t, D):
    stage(c, t); spot(c, 330); spot(c, 760)
    sc = 760 / fv(40)
    bar(c, 330, 240, fv(40) * sc, GR, 1, "ANNA", m0(fv(40))); bar(c, 760, 240, fv(30) * sc, WH, 1, "BEN", m0(fv(30)))
    T = 1.4
    if t >= T: slam(c, t, T, "2× MORE", 330, 130, GR); flash(c, t, T, 0.3)
EARLY = dict(scenes=[(er0, static()), (er1, static()), (er2, static()), (er3, static(0.97)), (er4, static(0.97)), follow_scene],
             extra=EX6, hits=lambda d: {4: [1.4]},
             events=lambda d: [(1, k / 2.5 + 0.4, "coin", 0.4) for k in range(int(d[1] * 2.5))] + [(2, k / 2.5 + 0.4, "coin", 0.4) for k in range(int(d[2] * 2.5))] + [(3, d[3] - 0.4, "ding", 0.7)])

# =============== 7. CAR ===============
EX7 = [0.3, 0.2, 0.2, 0.2, 0.55, 0.6]
def c0(c, t, D):
    stage(c, t); spot(c, W / 2)
    car(c, lerp(-300, W / 2, ease(clamp(t / 0.8))), 1.2)
    T = 1.4; v = 40000 if t < T else lerp(40000, 51914, ease(clamp((t - T) / 1.0)))
    bignum(c, "REAL PRICE" if t > T else "STICKER PRICE", m0(v), RED if t > T else WH)
def c1(c, t, D):
    stage(c, t); spot(c, 330); spot(c, 760)
    car(c, 700, 0.9); prof(c, 260, 0.95, 1, hat=False)
    sign(c, W / 2, 520, "6 YEARS · 9%", prog(t, 0.1, 0.4), size=60)
def c2(c, t, D):
    stage(c, t); spot(c, 260); spot(c, 800)
    prof(c, 260, 0.9, 1, hat=False); bank(c, 800, 0.8, label_="LOAN")
    fly_bills(c, t, 3, 300, FY - 200, 780, FY - 260)
    bignum(c, "EVERY MONTH", m0(721), WH, prog(t, 0.1))
def c3(c, t, D):
    stage(c, t, floor=True); spot(c, W / 2)
    u = clamp(t / (D - 0.3)); n = int(72 * u)
    for k in range(72):
        r, q = divmod(k, 9)
        rrect(c, W / 2 - 4.5 * 90 + q * 90, 620 + r * 80, 76, 64, 10, fill=WH if k < n else "#222222")
        if k < n: text(c, "✓" if False else "$", W / 2 - 4.5 * 90 + q * 90 + 38, 652 + r * 80, 34, "#111111", 1, face="Inter Black")
    bignum(c, f"{n} / 72 PAYMENTS", m0(721.02 * n))
def c4(c, t, D):
    stage(c, t); spot(c, 330); spot(c, 760)
    p = prog(t, 0.1, 0.6); q = prog(t, 0.6, 1.0)
    bar(c, 330, 260, 40 / 51.9 * 900 * p, WH, prog(t, 0.1), "THE CAR", m0(40000))
    bar(c, 760, 260, 11.9 / 51.9 * 900 * q + 4, RED, prog(t, 0.6), "INTEREST", m0(11914 * q))
    T = slamt(D, EX7[4])
    if t >= T: slam(c, t, T, "+$11,914", 330, 120, RED); flash(c, t, T, 0.3)
CAR = dict(scenes=[(c0, static()), (c1, static()), (c2, static()), (c3, static()), (c4, static(0.97)), follow_scene],
           extra=EX7, hits=lambda d: {0: [1.4], 4: [slamt(d[4], EX7[4])]},
           events=lambda d: [(2, k / 3 + 0.4, "coin", 0.4) for k in range(int(d[2] * 3))] + [(3, k * (d[3] - 0.3) / 72, "tick", 0.3) for k in range(72)])

# =============== 8. CASINO ===============
EX8 = [0.3, 0.3, 0.3, 0.2, 0.55, 0.6]
def k0(c, t, D):
    stage(c, t); spot(c, W / 2)
    wheel(c, W / 2, 1000, 300, t * 3)
    slam(c, t, D - EX8[0] - 0.5, "IT'S MATH", 450, 110, GR)
def k1(c, t, D):
    stage(c, t); spot(c, W / 2)
    wheel(c, W / 2, 1050, 300, t * 0.6)
    text(c, "38 POCKETS", W / 2, 520, 70, WH, prog(t, 0.2), face="Inter Black")
    text(c, "PAYS LIKE 36", W / 2, 1480, 70, RED, prog(t, 1.8), face="Inter Black")
def k2(c, t, D):
    stage(c, t); spot(c, W / 2)
    wheel(c, W / 2, 1100, 260, 0.2)
    for k, ang in enumerate((0.2 + math.pi / 38, 0.2 + math.pi + math.pi / 38)):
        halo(c, W / 2 + 200 * math.cos(ang), 1100 + 200 * math.sin(ang), 120, "#3DFF8A", 0.6 * prog(t, 0.2))
    bignum(c, "HOUSE EDGE", f"{counter(t, 0.6, 1.2, 0, 5.26):.2f}%", GR)
def k3(c, t, D):
    stage(c, t); spot(c, W / 2)
    wheel(c, W / 2, 1000, 260, t * 9)
    bignum(c, "$100 PER SPIN", f"{int(counter(t, 0.1, D - 0.3, 0, 1000)):,} SPINS")
def k4(c, t, D):
    stage(c, t); spot(c, W / 2)
    T = slamt(D, EX8[4]); u = clamp(t / T)
    for k in range(int(30 * (1 - 0.6 * u))):
        r, q = divmod(k, 6)
        ellipse(c, W / 2 - 250 + q * 100, FY - 30 - r * 34, 46, 16, fill=GR if k % 3 == 0 else WH)
    bignum(c, "EXPECTED RESULT", "-" + m0(5263 * u), RED)
    if u >= 1: slam(c, t, T, "-$5,263", 1530, 110, RED); flash(c, t, T)
CASINO = dict(scenes=[(k0, static()), (k1, static()), (k2, static()), (k3, pushin(1.1)), (k4, static()), follow_scene],
              extra=EX8, hits=lambda d: {0: [d[0] - EX8[0] - 0.5], 4: [slamt(d[4], EX8[4])]},
              events=lambda d: [(0, k * 0.09, "tick", 0.2) for k in range(int(d[0] / 0.09))] + [(3, k * 0.06, "tick", 0.2) for k in range(int(d[3] / 0.06))] + [(4, slamt(d[4], EX8[4]), "buzz", 0.6)])

# =============== 9. SPEND ===============
EX9 = [0.3, 0.35, 0.45, 0.3, 0.5, 0.6]
def sp0(c, t, D):
    stage(c, t); spot(c, W / 2)
    tower(c, 360, FY, 20, 50, 18, 11)
    for k in range(4):
        p = clamp((t * 2 - k) % 1)
        bill(c, lerp(560, 1000, p), lerp(560, 300, p), 0.7, p * 3, (1 - p))
    bignum(c, "SPEND EVERY DAY", "$1,000", GR)
def sp1(c, t, D):
    stage(c, t); spot(c, W / 2)
    tower(c, 360, FY, 20, 50, 18, 11, a=0.35)
    for k, (tt, s) in enumerate(((0.05, "1 YEAR?"), (0.75, "10 YEARS?"), (1.45, "100 YEARS?"))):
        if t >= tt:
            nxt = (0.75, 1.45, 9)[k]
            if t < nxt: slam(c, t, tt, s, 600, 120, WH)
def sp2(c, t, D):
    stage(c, t); spot(c, W / 2)
    T = 0.4; u = clamp(t / 1.2)
    clock(c, W / 2, 1050, 230, t * 60, spin=t * 40 * (1 - 0.8 * u))
    slam(c, t, T, "2,738 YEARS", 470, 120, GR); flash(c, t, T)
def sp3(c, t, D):
    stage(c, t); spot(c, W / 2, 0.8)
    u = clamp(t / (D - 0.2))
    line(c, 120, 1150, 960, 1150, WH, 6)
    for x, lab in ((120, "700 BC"), (540, "1 AD"), (960, "2026")):
        line(c, x, 1130, x, 1170, WH, 6); text(c, lab, x, 1220, 36, "#CFCFCF", 1, face="Inter Black")
    mx = lerp(120, 960, ease(u))
    circle(c, mx, 1150, 22, fill=GR); halo(c, mx, 1150, 120, "#3DFF8A", 0.4)
    bignum(c, "SPENDING $1,000 A DAY SINCE", "700 BC", WH)
def sp4(c, t, D):
    stage(c, t); spot(c, W / 2)
    rrect(c, 360, FY - 14, 18, 14, 2, fill="#CFF7DC")
    for k in range(5):
        r = 40 + ((t * 120 + k * 40) % 200); circle(c, 369, FY - 7, r, stroke=GR, lw=3, a=1 - r / 240)
    bignum(c, "STILL LEFT TODAY", "≈ $4,700,000", GR, prog(t, 0.2))
SPEND = dict(scenes=[(sp0, static()), (sp1, pushin(1.08)), (sp2, static()), (sp3, static()), (sp4, pullout(2.4, 369, FY - 40, 1.4)), follow_scene],
             extra=EX9, hits=lambda d: {1: [0.05, 0.75, 1.45], 2: [0.4]},
             events=lambda d: [(1, 0.05, "buzz", 0.35), (1, 0.75, "buzz", 0.35), (1, 1.45, "buzz", 0.35), (2, 0.4, "ding", 0.8)] + [(2, k * 0.05, "tick", 0.2) for k in range(8)])

# =============== 10. INTEREST ===============
EX10 = [0.25, 0.2, 0.3, 0.35, 0.5, 0.6]
def bed(c, x, sleep_t):
    rrect(c, x - 260, FY - 120, 520, 70, 12, fill=G1); rrect(c, x - 270, FY - 210, 30, 210, 8, fill=WH); rrect(c, x + 240, FY - 160, 30, 160, 8, fill=WH)
    circle(c, x - 180, FY - 160, 42, fill=WH)
    rrect(c, x - 140, FY - 185, 360, 70, 30, fill="#E8E8E8")
    for k in range(3):
        u = (sleep_t * 0.7 + k / 3) % 1
        text(c, "z", x - 130 + u * 80, FY - 230 - u * 160, 40 + 30 * u, WH, 1 - u, face="Inter Black")
def i0(c, t, D):
    stage(c, t); spot(c, W / 2)
    tower(c, W / 2 - 120, FY, 10, 12, 22, 14, n=120 * prog(t, 0, 0.8))
    bignum(c, "YOU HAVE", "$1,000,000", GR, prog(t, 0.1))
def i1(c, t, D):
    stage(c, t); spot(c, W / 2)
    bank(c, W / 2, 1.1)
    sign(c, W / 2, 520, "5% A YEAR", prog(t, 0.1, 0.4), size=64)
def i2(c, t, D):
    stage(c, t); spot(c, W / 2)
    bills_rain(c, t, 22)
    bignum(c, "EVERY YEAR", m0(counter(t, 0.1, 1.4, 0, 50000)), GR)
def i3(c, t, D):
    stage(c, t); spot(c, 300); spot(c, 780)
    for k, (x, v, lab, t0) in enumerate(((300, 4167, "PER MONTH", 0.1), (780, 137, "PER DAY", 1.3))):
        p = pop(t, t0, 0.35)
        if p > 0:
            rrect(c, x - 200 * p, 1000 - 150 * p, 400 * p, 300 * p, 28, fill="#050505", stroke=GR, lw=6)
            text(c, m0(v), x, 980, 90 * p, GR, 1, face="Inter Black"); text(c, lab, x, 1080, 34 * p, "#CFCFCF", 1, face="Inter Black")
def i4(c, t, D):
    stage(c, t); spot(c, W / 2)
    bed(c, W / 2, t)
    circle(c, 860, 620, 50, fill=G1); circle(c, 880, 605, 44, fill="#0B0B0B")
    fly_bills(c, t, 2, 860, 640, W / 2 + 120, FY - 230, 0.8)
    T = slamt(D, EX10[4])
    bignum(c, "WHILE YOU SLEEP", "$5.70 / HOUR", GR, prog(t, 0.1))
    if t >= T: flash(c, t, T, 0.25)
INTEREST = dict(scenes=[(i0, static()), (i1, static()), (i2, static()), (i3, static()), (i4, pushin(1.1, 1100)), follow_scene],
                extra=EX10, hits=lambda d: {3: [0.1, 1.3]},
                events=lambda d: [(0, k * 0.1, "coin", 0.25) for k in range(8)] + [(2, k * 0.1, "coin", 0.3) for k in range(14)] + [(4, k / 2 + 0.4, "coin", 0.3) for k in range(int(d[4] * 2))])

VIDS = {"penny": (PENNY, "The penny that beats a million"), "stack": (STACK, "A billion dollars stacked"),
        "lottery": (LOTTERY, "Your real lottery odds"), "mortgage": (MORTGAGE, "Your house costs double"),
        "tenday": (TENDAY, "Ten dollars a day"), "early": (EARLY, "The cost of waiting 10 years"),
        "car": (CAR, "Your car costs more than you think"), "casino": (CASINO, "Why the casino always wins"),
        "spend": (SPEND, "Spending a billion dollars"), "interest": (INTEREST, "What 1 million earns you")}

def get(name):
    cfg, title = VIDS[name]
    return MV(name, cfg["scenes"], cfg["extra"], cfg.get("hits"), cfg.get("events"), cfg.get("drop")), title

if __name__ == "__main__":
    name = sys.argv.pop(1); v, title = get(name); main(v, title)
