"""Million vs billion — monochrome spotlight style + green money accent, camera moves,
kinetic text slams and full sound design."""
import sys, math, re
sys.path.insert(0, "/home/claude/facts/hachi")
import hachi as h
from hachi import *

fx.LEAD, fx.TAIL = 0.05, 0.14
GR = "#3DFF8A"; GRD = "#1F8F4E"
KEYS = ["insane", "second", "millionaire", "billion", "thirty-one", "thousand", "follow"]
EXTRA = [0.15, 0.0, 0.35, 0.95, 0.45, 0.55, 0.6]       # extra hold after each line

def money(v): return "${:,.0f}".format(v)

# ---------------- elements ----------------
def bill(c, x, y, s=1.0, rot=0.0, a=1.0):
    if a <= 0 or s <= 0.01: return
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    rrect(c, -80, -38, 160, 76, 8, fill="#DFFFE9", a=a)
    rrect(c, -72, -30, 144, 60, 6, stroke=GRD, lw=3, a=a)
    circle(c, 0, 0, 22, stroke=GRD, lw=3, a=a)
    text(c, "$", 0, 1, 30, GRD, a, face="Inter Black")
    c.restore()

def block(c, x, y, w, h, a=1.0, lit=1.0):
    """Banded bundle of bills, bottom-left at (x, y)."""
    rrect(c, x, y - h, w, h, 3, fill="#CFF7DC" if lit > 0.5 else "#2A2A2A", a=a)
    if w > 14: rrect(c, x + w * 0.42, y - h, w * 0.16, h, 0, fill=GRD if lit > 0.5 else "#444", a=a)

def tower(c, x, y, cols, rows, bw, bh, a=1.0, n=None, gap=2):
    n = cols * rows if n is None else int(n)
    for k in range(n):
        r, q = divmod(k, cols)
        block(c, x + q * (bw + gap), y - r * (bh + gap), bw, bh, a)

def clock(c, x, y, r, sec, spin=0.0, a=1.0):
    circle(c, x, y, r + 14, fill="#050505", stroke=WH, lw=10, a=a)
    for k in range(60):
        ang = k * math.pi / 30; L = 34 if k % 5 == 0 else 14
        line(c, x + (r - L) * math.cos(ang), y + (r - L) * math.sin(ang), x + r * math.cos(ang), y + r * math.sin(ang), WH, 6 if k % 5 == 0 else 3, a * (1 if k % 5 == 0 else 0.6))
    ah = spin / 12 - math.pi / 2; line(c, x, y, x + r * 0.5 * math.cos(ah), y + r * 0.5 * math.sin(ah), WH, 16, a)
    am = spin - math.pi / 2; line(c, x, y, x + r * 0.75 * math.cos(am), y + r * 0.75 * math.sin(am), WH, 10, a)
    asx = sec * math.pi / 30 - math.pi / 2; line(c, x, y, x + r * 0.88 * math.cos(asx), y + r * 0.88 * math.sin(asx), GR, 6, a)
    circle(c, x, y, 16, fill=GR, a=a)

def calendar(c, x, y, s, top, big, flip=0.0, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -170, -190, 340, 380, 24, fill="#F2F2F2", a=a)
    rrect(c, -170, -190, 340, 95, 24, fill="#202020", a=a); rrect(c, -170, -120, 340, 25, 0, fill="#202020", a=a)
    for k in (-1, 1): rrect(c, k * 90 - 12, -215, 24, 60, 12, fill="#BDBDBD", a=a)
    text(c, top, 0, -142, 42, WH, a, face="Inter Black")
    text(c, big, 0, 50, 150, "#111111", a, face="Inter Black")
    if flip > 0:  # page tearing upward
        c.save(); c.translate(0, -95); c.scale(1, 1 - flip)
        rrect(c, -170, 0, 340, 285, 0, fill="#E2E2E2", a=a * (1 - flip))
        c.restore()
    c.restore()

def slam(c, t, t0, txt, y, size, col=WH, sub_=None):
    if t < t0: return
    u = clamp((t - t0) / 0.22); s = lerp(2.2, 1.0, ease(u))
    font(c, size, "Inter Black")
    c.save(); c.translate(W / 2, y); c.scale(s, s)
    text(c, txt, 0, 0, size, col, u, face="Inter Black", outline=(14, "#000000"))
    c.restore()
    if sub_: text(c, sub_, W / 2, y + size * 0.75, 38, "#CFCFCF", prog(t, t0 + 0.2, 0.3), face="Inter Black")

def flash(c, t, t0, a=0.55):
    if t0 <= t < t0 + 0.18:
        c.set_source_rgba(1, 1, 1, a * (1 - (t - t0) / 0.18)); c.paint()

def figure_age(c, x, age, a=1.0):
    """person who bends with age (0 young .. 1 old), with cane when old."""
    c.save(); c.translate(x, FY); c.rotate(0.22 * age); c.translate(-x, -FY)
    prof(c, x, 0.9, a, hat=False, col=lerp_col(WH, "#BDBDBD", age))
    c.restore()
    if age > 0.6: line(c, x + 120, FY - 210, x + 140, FY, G1, 10, a * prog(age, 0.6, 0.2))

def lerp_col(c1, c2, u):
    a1 = [int(c1[i:i + 2], 16) for i in (1, 3, 5)]; a2 = [int(c2[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{int(lerp(p, q, u)):02X}" for p, q in zip(a1, a2))

# ---------------- scenes (camera: (zoom, cx, cy)) ----------------
def cam0(t, D):
    u = ease(clamp((t - 0.35) / 1.5))
    return lerp(3.2, 1.0, u), lerp(250, W / 2, u), lerp(FY - 20, 1020, u)

def s0(c, t, D):
    stage(c, t); spot(c, 250, 0.9, w1=200); spot(c, 760, 0.8)
    block(c, 236, FY, 28, 12)
    text(c, "$1M", 250, FY + 45, 26, GR, 1, face="Inter Black")
    # billion tower: 1000 bundles, 20 x 50
    tower(c, 560, FY, 20, 50, 18, 16, n=1000 * prog(t, 0.2, 1.6))
    text(c, "$1B", 760, FY + 60, 60, GR, prog(t, 1.4, 0.3), face="Inter Black")

def cam1(t, D): return 1.0 + 0.05 * clamp(t / D), W / 2, 1000

def s1(c, t, D):
    stage(c, t); spot(c, W / 2)
    rate = 3.0; sec = int(t * rate)
    tick = (t * rate) % 1
    clock(c, W / 2, 900, 230, sec + ease(min(1, tick * 5)) - 1, spin=0)
    for k in range(sec):  # bills fly into pile
        p = clamp((t - k / rate) / 0.45)
        tx = W / 2 - 300 + (k % 6) * 120; ty = FY - 40 - (k // 6) * 14
        if p < 1:
            bill(c, lerp(W / 2, tx, p), lerp(900, ty, ease(p)) - math.sin(p * math.pi) * 220, 0.8, p * 6, 1)
        else:
            bill(c, tx, ty, 0.8, 0.08 * ((k * 37) % 5 - 2))
    topnum(c, "$1 EVERY SECOND", money(sec))

def cam2(t, D): return 1.0, W / 2, 1000

def s2(c, t, D):
    stage(c, t); spot(c, 330); spot(c, 790, 0.7)
    T = D - EXTRA[2] - 0.15; u = clamp(t / T)
    days = 11.5 * u ** 1.2
    d = int(days) + 1
    calendar(c, 330, 950, 0.95, "DAY", str(min(d, 12)), flip=max(0, (days % 1) - 0.7) / 0.3 if u < 1 else 0)
    clock(c, 790, 900, 150, 0, spin=days * 2 * math.pi * 24 / 12)
    v = 1e6 * u ** 1.2
    nb = int(30 * u ** 1.2)
    tower(c, 640, FY, 10, 3, 28, 14, n=nb)
    col = GR if u >= 1 else WH
    text(c, "MILLIONAIRE AFTER" if u >= 1 else "TIME-LAPSE", W / 2, 335, 30, "#BDBDBD", 1, face="Inter Black")
    text(c, money(v), W / 2, 430, 120, col, 1, face="Inter Black")
    if u >= 1:
        slam(c, t, T, "11.5 DAYS", 1530, 120, GR)
        flash(c, t, T)
    sun_moon(c, days * 1.0, speed=1.0, a=0.5)

def cam3(t, D): return 1.0 + 0.18 * ease(clamp(t / D)), W / 2, 960

def s3(c, t, D):
    stage(c, t)
    on = t > 0.12
    if on: spot(c, W / 2, 1.0 if t > 0.2 else 0.4)
    slam(c, t, 0.15, "BILLION?", 820, 170, WH)
    flash(c, t, 0.15, 0.35)
    # floating question bills
    for k in range(12):
        ang = k * 0.52 + t * 0.6; r = 330 + 40 * math.sin(t * 2 + k)
        bill(c, W / 2 + r * math.cos(ang), 1100 + r * 0.45 * math.sin(ang), 0.55, ang, 0.6 * prog(t, 0.3, 0.5))

def cam4(t, D):
    u = clamp(t / (D - 0.6))
    return lerp(1.25, 0.95, ease(u)), W / 2, lerp(1150, 900, ease(u))

def s4(c, t, D):
    stage(c, t); spot(c, 300); spot(c, 760, 0.9)
    T = D - EXTRA[4] - 0.25; u = clamp(t / T)
    yrs = 31.7 * u ** 1.15
    figure_age(c, 300, clamp(yrs / 31.7))
    tower(c, 560, FY, 20, 50, 18, 12, n=1000 * u ** 1.15)
    calendar(c, 300, 760, 0.55, "YEAR", str(min(int(yrs) + 1, 32)), flip=max(0, (yrs % 1) - 0.7) / 0.3 if u < 1 else 0)
    sun_moon(c, yrs * 6, speed=1.0, a=0.35)
    text(c, "BILLIONAIRE AFTER" if u >= 1 else "$1 EVERY SECOND", W / 2, 335, 30, "#BDBDBD", 1, face="Inter Black")
    text(c, money(1e9 * u ** 1.15), W / 2, 430, 110, GR if u >= 1 else WH, 1, face="Inter Black")
    if u >= 1:
        slam(c, t, T, "31.7 YEARS", 1540, 120, GR)
        flash(c, t, T)

def cam5(t, D): return 1.0 + 0.04 * clamp(t / D), W / 2, 1000

def s5(c, t, D):
    stage(c, t, floor=False); spot(c, W / 2, 0.7, y1=1500)
    cols, rows = 25, 40; cw = 24; x0 = W / 2 - cols * cw / 2 + 2; y0 = 560
    T1 = 0.9
    n_lit = 1 if t < T1 else 1 + int(999 * ease(clamp((t - T1) / 1.6)))
    for k in range(1000):
        r, q = divmod(k, cols)
        lit = k < n_lit
        rrect(c, x0 + q * cw, y0 + r * cw, cw - 4, cw - 4, 3, fill=(GR if k == 0 else "#CFF7DC") if lit else "#1E1E1E")
    p = prog(t, 0.1, 0.3)
    if p > 0:
        line(c, x0 + 12, y0 + 12, x0 - 30, y0 - 80, GR, 4, p)
        text(c, "1 MILLION", x0 + 60, y0 - 110, 40, GR, p, face="Inter Black")
    if n_lit >= 1000:
        slam(c, t, T1 + 1.6, "1,000×", 1040, 170, GR)
        flash(c, t, T1 + 1.6, 0.3)
    text(c, "= 1 BILLION", W / 2, y0 + rows * cw + 60, 54, WH, prog(t, T1 + 1.0, 0.3), face="Inter Black")

def cam6(t, D): return 1.0, W / 2, 1000
def s6(c, t, D): h.s14(c, t, D)

SC = [(s0, cam0), (s1, cam1), (s2, cam2), (s3, cam3), (s4, cam4), (s5, cam5), (s6, cam6)]

def kcaptions(c, t, words, key, y=1470, size=50):
    if t < words[0][0]: return
    wins, cur = [], []
    for wt in words:
        cur.append(wt)
        if len(cur) >= 3 or wt[2][-1] in ".,:?!": wins.append(cur); cur = []
    if cur: wins.append(cur)
    win = wins[-1]
    for wn in wins:
        if t < wn[-1][1] + 0.05: win = wn; break
    sp_ = size * 0.5
    ws = [tw(c, w[2].upper(), size, "Inter Black") for w in win]
    x = W / 2 - (sum(ws) + sp_ * (len(ws) - 1)) / 2
    for (s, e, word), ww in zip(win, ws):
        isk = re.sub(r"[^\w']", "", word.lower()) == re.sub(r"[^\w']", "", key)
        cur_ = s <= t < e + 0.02
        sc = 1.06 if cur_ else 1.0
        c.save(); c.translate(x + ww / 2, y); c.scale(sc, sc)
        text(c, word.upper(), 0, 0, size, GR if isk and t >= s else WH, 1.0 if t >= s else 0.25, face="Inter Black", outline=(9, "#000000"))
        c.restore()
        x += ww + sp_

class BV(Video):
    def __init__(self):
        Video.__init__(self, "billion", [s for s, _ in SC], "dark")
        self.dur = [round((d + e) * FPS) / FPS for d, e in zip(self.dur, EXTRA)]
        lines = open(f"{self.base}/lines.txt").read().strip().split("\n")
        self.words = [word_times(l, fx.LEAD, v) for l, v in zip(lines, self.vo)]

    def frame(self, i, t):
        D = self.dur[i]
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
        z, cx, cy = SC[i][1](t, D)
        punch = 1 + 0.06 * (1 - ease(clamp(t / 0.25)))      # punch-in on every cut
        sh = 0
        for tt in self.hits.get(i, []):
            if tt <= t < tt + 0.3: sh = 14 * (1 - (t - tt) / 0.3)
        c.save(); c.translate(W / 2 + sh * math.sin(t * 90), 1000 + sh * math.cos(t * 77))
        c.scale(z * punch, z * punch); c.translate(-cx, -cy)
        self.scenes[i](c, t, D)
        c.restore()
        s.flush(); bloom(s, 0.6, 150); vignette(s); s.mark_dirty()
        c = cairo.Context(s)
        if i < len(self.scenes) - 1: kcaptions(c, t, self.words[i], KEYS[i])
        fade = clamp((D - t) / 0.06) if i == len(self.scenes) - 1 else 1
        if fade < 1: c.set_source_rgba(0, 0, 0, 1 - fade); c.paint()
        watermark(c)
        s.flush(); return s

    @property
    def hits(self):
        d = self.dur
        return {2: [d[2] - EXTRA[2] - 0.15], 3: [0.15], 4: [d[4] - EXTRA[4] - 0.25], 5: [0.9 + 1.6]}

    def audio(self):
        SR = 44100; total = sum(self.dur); N = int(total * SR) + SR
        st = np.cumsum([0] + self.dur[:-1])
        vo = np.zeros(N)
        for i in range(len(self.dur)):
            a, sr = sf.read(f"{self.base}/vo/{i}.wav")
            x = np.interp(np.arange(0, len(a), sr / SR), np.arange(len(a)), a)
            p = int((st[i] + fx.LEAD) * SR); vo[p:p + len(x)] += x[:N - p]
        vo = vo / np.abs(vo).max() * 0.9
        rng = np.random.default_rng(1)
        sfx = np.zeros(N)
        def put(sig, tsec, g=1.0):
            p = int(tsec * SR)
            if p < N: sfx[p:p + len(sig)] += g * sig[:N - p]
        def env(n, dec): return np.exp(-np.arange(n) / SR * dec)
        def whoosh(L=0.35):
            n = int(L * SR); w = rng.standard_normal(n)
            # moving low-pass via cumulative smoothing with varying alpha
            out = np.zeros(n); y = 0
            for k in range(n):
                al = 0.02 + 0.3 * math.sin(math.pi * k / n); y += al * (w[k] - y); out[k] = y
            return out * np.sin(np.linspace(0, math.pi, n)) * 1.4
        def impact():
            n = int(0.9 * SR); tt = np.arange(n) / SR
            f = 45 + 90 * np.exp(-tt * 18)
            return 0.9 * np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 4) + 0.25 * rng.standard_normal(n) * env(n, 30)
        def tick():
            n = int(0.04 * SR); return 0.5 * rng.standard_normal(n) * env(n, 160) + 0.3 * np.sin(2 * np.pi * 2400 * np.arange(n) / SR) * env(n, 120)
        def ding():
            n = int(1.4 * SR); tt = np.arange(n) / SR
            return 0.25 * sum(np.sin(2 * np.pi * f * tt) * env(n, d) for f, d in ((1568, 3), (2349, 4), (3136, 6)))
        def riser(L):
            n = int(L * SR); tt = np.arange(n) / SR; f = 200 * 2 ** (tt / L * 2.5)
            return 0.22 * np.sin(2 * np.pi * np.cumsum(f) / SR) * (tt / L) ** 2 + 0.1 * rng.standard_normal(n) * (tt / L) ** 3
        def coin():
            n = int(0.25 * SR); tt = np.arange(n) / SR
            return 0.18 * (np.sin(2 * np.pi * 3000 * tt) + np.sin(2 * np.pi * 4100 * tt)) * env(n, 22)
        for i in range(1, len(self.dur)): put(whoosh(), st[i] - 0.18, 0.5)
        for i, ts in self.hits.items():
            for tt in ts: put(impact(), st[i] + tt, 0.9)
        for k in range(int(self.dur[1] * 3)):
            put(tick(), st[1] + k / 3, 0.6); put(coin(), st[1] + k / 3 + 0.4, 0.5)
        put(ding(), st[2] + self.hits[2][0], 0.8)
        put(riser(self.dur[3] - 0.2), st[3] + 0.2, 1.0)
        put(ding(), st[4] + self.hits[4][0], 0.8)
        for k in range(30): put(tick(), st[2] + k * 0.1, 0.25)          # time-lapse ticks
        # music: dark half-time pulse in C minor
        t = np.arange(N) / SR; hz = lambda m: 440 * 2 ** ((m - 69) / 12)
        bpm = 96; beat = 60 / bpm; mus = np.zeros(N)
        chords = [[48, 51, 55], [44, 48, 51], [46, 50, 53], [43, 47, 50]]
        for b in range(int(total / (4 * beat)) + 1):
            ch = chords[b % 4]; s0_ = int(b * 4 * beat * SR); n = int(4 * beat * SR)
            if s0_ >= N: break
            tt = np.arange(min(n, N - s0_)) / SR
            pad = sum(np.sin(2 * np.pi * hz(m + 12) * tt) + 0.5 * np.sin(2 * np.pi * hz(m + 12) * 1.005 * tt) for m in ch)
            mus[s0_:s0_ + len(tt)] += 0.05 * pad * np.minimum(1, tt / 0.4)
            for k in range(4):  # sub + kick on 1 and 3, hat offbeats
                p = s0_ + int(k * beat * SR)
                if p >= N: break
                if k % 2 == 0:
                    m_ = int(0.5 * SR); tk = np.arange(m_) / SR
                    kick = np.sin(2 * np.pi * np.cumsum(50 + 80 * np.exp(-tk * 30)) / SR) * env(m_, 6)
                    mus[p:p + m_] += 0.5 * kick[:N - p]
                    sub_ = np.sin(2 * np.pi * hz(ch[0] - 12) * tk) * env(m_, 2.5)
                    mus[p:p + m_] += 0.35 * sub_[:N - p]
                q = p + int(beat / 2 * SR); m_ = int(0.05 * SR)
                if q < N: mus[q:q + m_] += 0.06 * rng.standard_normal(m_)[:N - q] * env(m_, 80)[:N - q]
        mus /= np.abs(mus).max()
        envv = np.convolve(np.abs(vo), np.ones(4410) / 4410, mode="same")
        duck = 1 - 0.5 * np.clip(envv / 0.05, 0, 1)
        # music drops out under "But a billion?" for drama
        drop = np.ones(N); a3, b3 = int(st[3] * SR), int(st[4] * SR); drop[a3:b3] = 0.15
        fade = np.minimum(1, t / 0.2) * np.clip((total - t) / 0.6, 0, 1)
        mix = (vo + 0.28 * mus * duck * drop * fade + 0.55 * sfx)[:int(total * SR)]
        mix = np.tanh(mix * 1.2) / np.tanh(1.2)
        mix = mix / np.abs(mix).max() * 0.95
        sf.write(f"{self.base}/mix.wav", np.stack([mix, mix], 1), SR)

V = BV()
if __name__ == "__main__": main(V, "Million vs billion")
