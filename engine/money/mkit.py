"""Shared kit for the money series (style of 'Million vs billion')."""
import sys, math, json
sys.path.insert(0, "/home/claude/facts/billion")
sys.path.insert(0, "/home/claude/facts/hachi")
import billion as B
from billion import *

KEYS = json.load(open("/home/claude/facts/money/keys.json"))
RED = "#FF4D5E"

def static(z=1.0, cy=1000):
    return lambda t, D: (z + 0.04 * clamp(t / D), W / 2, cy)

def pullout(z0=1.6, cx0=W / 2, cy0=1000, dur=1.4, z1=1.0):
    def f(t, D):
        u = ease(clamp(t / dur)); return lerp(z0, z1, u), lerp(cx0, W / 2, u), lerp(cy0, 1000, u)
    return f

def pushin(z1=1.25, cy=1000):
    return lambda t, D: (lerp(1.0, z1, ease(clamp(t / D))), W / 2, cy)

def bignum(c, label_, val, col=WH, a=1.0, y=430, size=120):
    text(c, label_, W / 2, y - 95, 30, "#BDBDBD", a, face="Inter Black")
    text(c, val, W / 2, y, size, col, a, face="Inter Black")

def house(c, x, s=1.0, a=1.0, col=WH):
    c.save(); c.translate(x, FY); c.scale(s, s)
    rrect(c, -200, -260, 400, 260, 6, fill="#0A0A0A", stroke=col, lw=6, a=a)
    poly(c, [(-240, -255), (0, -440), (240, -255)], fill=col, a=a)
    rrect(c, -50, -150, 100, 150, 6, fill=col, a=a)
    for k in (-1, 1): rrect(c, k * 130 - 45, -210, 90, 80, 6, fill=G1, a=a)
    c.restore()

def car(c, x, s=1.0, a=1.0, col=WH):
    c.save(); c.translate(x, FY); c.scale(s, s)
    rrect(c, -260, -150, 520, 110, 40, fill=col, a=a)
    poly(c, [(-150, -150), (-90, -240), (110, -240), (180, -150)], fill=col, a=a)
    for k in (-1, 1): rrect(c, k * 75 - 70 + (10 if k > 0 else 0), -225, 120, 70, 10, fill="#202020", a=a)
    for k in (-1, 1): circle(c, k * 160, -40, 50, fill="#111111", stroke=col, lw=10, a=a); circle(c, k * 160, -40, 18, fill=G2, a=a)
    c.restore()

def penny(c, x, y, r, a=1.0):
    circle(c, x, y, r, fill="#E8A86B", a=a); circle(c, x, y, r * 0.8, stroke="#B5743C", lw=max(2, r * 0.08), a=a)
    text(c, "1¢", x, y, r * 0.8, "#7A4520", a, face="Inter Black")

def ticket(c, x, y, s=1.0, rot=0.0, a=1.0, win=False):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    rrect(c, -110, -60, 220, 120, 10, fill=GR if win else "#F2F2F2", a=a)
    for k in range(6): circle(c, -80 + k * 32, -15, 12, stroke="#111111", lw=3, a=a)
    rrect(c, -90, 20, 180, 14, 4, fill="#9A9A9A", a=a)
    c.restore()

def wheel(c, x, y, r, ang, a=1.0):
    n = 38
    for k in range(n):
        a0 = ang + k * 2 * math.pi / n; a1 = a0 + 2 * math.pi / n
        col = GR if k in (0, 19) else ("#E8E8E8" if k % 2 else "#1A1A1A")
        c.move_to(x, y); c.arc(x, y, r, a0, a1); c.close_path(); src(c, col, a); c.fill()
    circle(c, x, y, r, stroke=WH, lw=8, a=a)
    circle(c, x, y, r * 0.55, fill="#0A0A0A", stroke=WH, lw=5, a=a)
    for k in range(4):
        aa = ang * 1.0 + k * math.pi / 2; line(c, x, y, x + r * 0.45 * math.cos(aa), y + r * 0.45 * math.sin(aa), G1, 8, a)

def building(c, x, h, w=120, a=1.0, col=G1, spire=0):
    poly(c, [(x - w / 2, FY), (x - w * 0.18, FY - h), (x + w * 0.18, FY - h), (x + w / 2, FY)], fill="#151515", stroke=col, lw=4, a=a)
    if spire: line(c, x, FY - h, x, FY - h - spire, col, 5, a)

def bar(c, x, w, h, col, a=1.0, label_=None, val=None):
    rrect(c, x - w / 2, FY - h, w, h, 14, fill=col, a=a)
    if label_: text(c, label_, x, FY + 50, 36, "#CFCFCF", a, face="Inter Black")
    if val: text(c, val, x, FY - h - 50, 56, col, a, face="Inter Black")

class MV(Video):
    """scenes: list of (fn, cam). extra: hold after each line. hits(d)->{i:[t]}. events(d)->[(i,t,kind,gain)]."""
    def __init__(self, name, scenes, extra, hits=None, events=None, drop=None, bpm=96):
        self.sc = scenes; self._hits = hits or (lambda d: {}); self._ev = events or (lambda d: []); self.drop = drop; self.bpm = bpm
        Video.__init__(self, f"money/{name}", [s for s, _ in scenes], "dark")
        self.dur = [round((d + e) * FPS) / FPS for d, e in zip(self.dur, extra)]
        self.keys = KEYS[name]
        lines = open(f"{self.base}/lines.txt").read().strip().split("\n")
        self.words = [word_times(l, fx.LEAD, v) for l, v in zip(lines, self.vo)]

    @property
    def hits(self): return self._hits(self.dur)

    def frame(self, i, t):
        D = self.dur[i]
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
        z, cx, cy = self.sc[i][1](t, D)
        punch = 1 + 0.06 * (1 - ease(clamp(t / 0.25)))
        sh = 0
        for tt in self.hits.get(i, []):
            if tt <= t < tt + 0.3: sh = 14 * (1 - (t - tt) / 0.3)
        c.save(); fx.safe(c, "money", (0.0, 0.0, 0.0)); c.translate(W / 2 + sh * math.sin(t * 90), 1000 + sh * math.cos(t * 77))
        c.scale(z * punch, z * punch); c.translate(-cx, -cy)
        self.scenes[i](c, t, D)
        c.restore()
        s.flush(); bloom(s, 0.6, 150); vignette(s); s.mark_dirty()
        c = cairo.Context(s)
        if i < len(self.scenes) - 1: kcaptions(c, t, self.words[i], self.keys[i])
        if i == len(self.scenes) - 1:
            fade = clamp((D - t) / 0.06)
            if fade < 1: c.set_source_rgba(0, 0, 0, 1 - fade); c.paint()
        watermark(c)
        s.flush(); return s

    def audio(self):
        # reuse BV's sound engine with this video's hits/events
        SR = 44100; total = sum(self.dur); N = int(total * SR) + SR
        st = np.cumsum([0] + self.dur[:-1])
        vo = np.zeros(N)
        for i in range(len(self.dur)):
            a, sr = sf.read(f"{self.base}/vo/{i}.wav")
            x = np.interp(np.arange(0, len(a), sr / SR), np.arange(len(a)), a)
            p = int((st[i] + fx.LEAD) * SR); vo[p:p + len(x)] += x[:N - p]
        vo = vo / np.abs(vo).max() * 0.9
        rng = np.random.default_rng(1); sfx = np.zeros(N)
        def put(sig, tsec, g=1.0):
            p = int(tsec * SR)
            if 0 <= p < N: sfx[p:p + len(sig)] += g * sig[:N - p]
        def env(n, dec): return np.exp(-np.arange(n) / SR * dec)
        def whoosh(L=0.35):
            n = int(L * SR); w = rng.standard_normal(n); k_ = np.sin(np.linspace(0, math.pi, n))
            al = 0.02 + 0.3 * k_; out = np.zeros(n); y = 0.0
            for j in range(n): y += al[j] * (w[j] - y); out[j] = y
            return out * k_ * 1.4
        WH_ = whoosh()
        def impact():
            n = int(0.9 * SR); tt = np.arange(n) / SR; f = 45 + 90 * np.exp(-tt * 18)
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
        def buzz():
            n = int(0.5 * SR); tt = np.arange(n) / SR
            return 0.25 * np.sign(np.sin(2 * np.pi * 110 * tt)) * env(n, 5)
        KIND = {"tick": tick, "coin": coin, "ding": ding, "impact": impact, "buzz": buzz}
        for i in range(1, len(self.dur)): put(WH_, st[i] - 0.18, 0.5)
        for i, ts in self.hits.items():
            for tt in ts: put(impact(), st[i] + tt, 0.9)
        for i, tt, kind, g in self._ev(self.dur):
            if kind.startswith("riser"): put(riser(float(kind[5:])), st[i] + tt, g)
            else: put(KIND[kind](), st[i] + tt, g)
        t = np.arange(N) / SR; hz = lambda m: 440 * 2 ** ((m - 69) / 12)
        beat = 60 / self.bpm; mus = np.zeros(N)
        chords = [[48, 51, 55], [44, 48, 51], [46, 50, 53], [43, 47, 50]]
        for b in range(int(total / (4 * beat)) + 1):
            ch = chords[b % 4]; s0_ = int(b * 4 * beat * SR); n = int(4 * beat * SR)
            if s0_ >= N: break
            tt = np.arange(min(n, N - s0_)) / SR
            pad = sum(np.sin(2 * np.pi * hz(m + 12) * tt) + 0.5 * np.sin(2 * np.pi * hz(m + 12) * 1.005 * tt) for m in ch)
            mus[s0_:s0_ + len(tt)] += 0.05 * pad * np.minimum(1, tt / 0.4)
            for k in range(4):
                p = s0_ + int(k * beat * SR)
                if p >= N: break
                if k % 2 == 0:
                    m_ = int(0.5 * SR); tk = np.arange(m_) / SR
                    kick = np.sin(2 * np.pi * np.cumsum(50 + 80 * np.exp(-tk * 30)) / SR) * env(m_, 6)
                    mus[p:p + m_] += 0.5 * kick[:N - p]
                    mus[p:p + m_] += 0.35 * (np.sin(2 * np.pi * hz(ch[0] - 12) * tk) * env(m_, 2.5))[:N - p]
                q = p + int(beat / 2 * SR); m_ = int(0.05 * SR)
                if q < N: mus[q:q + m_] += 0.06 * rng.standard_normal(m_)[:N - q] * env(m_, 80)[:N - q]
        mus /= np.abs(mus).max()
        envv = np.convolve(np.abs(vo), np.ones(4410) / 4410, mode="same")
        duck = 1 - 0.5 * np.clip(envv / 0.05, 0, 1)
        drop = np.ones(N)
        if self.drop is not None:
            drop[int(st[self.drop] * SR):int((st[self.drop] + self.dur[self.drop]) * SR)] = 0.15
        fade = np.minimum(1, t / 0.2) * np.clip((total - t) / 0.6, 0, 1)
        mix = (vo + 0.28 * mus * duck * drop * fade + 0.55 * sfx)[:int(total * SR)]
        mix = np.tanh(mix * 1.2) / np.tanh(1.2); mix = mix / np.abs(mix).max() * 0.95
        sf.write(f"{self.base}/mix.wav", np.stack([mix, mix], 1), SR)

follow_scene = (B.s6, B.cam6)
