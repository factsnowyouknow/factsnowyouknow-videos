"""Template engine for the 25 money videos (Million-vs-billion style)."""
import sys, re, math
sys.path.insert(0, "/home/claude/facts/money")
import mkit as K
from mkit import *

NUMW = set("zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty thirty forty fifty sixty seventy eighty ninety hundred thousand million billion trillion quadrillion quintillion sextillion percent".split())
def autokey(line):
    ws = [re.sub(r"[^\w'-]", "", w.lower()) for w in line.split()]
    nums = [w for w in ws if any(p in NUMW for p in w.split("-")) and w not in ("one", "a")]
    big = [w for w in nums if any(p in ("million", "billion", "trillion", "thousand", "percent", "quadrillion", "quintillion", "sextillion") for p in w.split("-"))]
    if big: return big[0]
    if nums: return nums[-1]
    return max(ws, key=len)

def fm(v, kind="$"):
    if callable(kind): return kind(v)
    if kind == "$": return "${:,.0f}".format(v)
    if kind == "$c": return "${:,.2f}".format(v)
    if kind == "n": return "{:,.0f}".format(v)
    return kind.format(v)

# ---------- extra icons ----------
def cup(c, x, s=1.0, a=1.0):
    c.save(); c.translate(x, FY); c.scale(s, s)
    poly(c, [(-110, -300), (110, -300), (85, 0), (-85, 0)], fill=WH, a=a)
    rrect(c, -125, -330, 250, 40, 14, fill=G1, a=a)
    rrect(c, -100, -200, 200, 70, 6, fill="#6B4423", a=a)
    c.new_path(); c.arc(120, -170, 55, -1.3, 1.3); src(c, WH, a); c.set_line_width(20); c.stroke()
    for k in range(3):
        u = (time_ph[0] * 0.6 + k / 3) % 1
        curve(c, [(-40 + k * 40, -360 - u * 120), (-20 + k * 40, -400 - u * 120), (-40 + k * 40, -440 - u * 120)], WH, 8, 0.5 * (1 - u))
    c.restore()
time_ph = [0.0]

def phone(c, x, s=1.0, a=1.0):
    c.save(); c.translate(x, FY); c.scale(s, s)
    rrect(c, -120, -500, 240, 480, 40, fill="#0A0A0A", stroke=WH, lw=8, a=a)
    rrect(c, -100, -470, 200, 410, 20, fill="#1C2A22", a=a)
    rrect(c, -40, -490, 80, 12, 6, fill=WH, a=a)
    text(c, "$1,200", 0, -265, 46, GR, a, face="Inter Black")
    c.restore()

def goldcube(c, x, s=1.0, a=1.0):
    d = 180 * s; y = FY
    front = [(x - d, y - 2 * d), (x + d * 0.7, y - 2 * d), (x + d * 0.7, y), (x - d, y)]
    top = [(x - d, y - 2 * d), (x - d * 0.4, y - 2.5 * d), (x + d * 1.3, y - 2.5 * d), (x + d * 0.7, y - 2 * d)]
    side = [(x + d * 0.7, y - 2 * d), (x + d * 1.3, y - 2.5 * d), (x + d * 1.3, y - d * 0.5), (x + d * 0.7, y)]
    poly(c, front, fill="#E9B949", a=a); poly(c, top, fill="#FFD978", a=a); poly(c, side, fill="#B8862A", a=a)

def card(c, x, y, s=1.0, rot=0, a=1.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    rrect(c, -200, -125, 400, 250, 24, fill="#1A1A1A", stroke=WH, lw=6, a=a)
    rrect(c, -150, -60, 70, 52, 8, fill="#E9B949", a=a)
    for k in range(4): text(c, "••••", -120 + k * 85, 50, 34, G1, a, face="Inter Black")
    c.restore()

def bignote(c, x, y, s=1.0, txt="100 000 000 000 000", a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -330, -150, 660, 300, 14, fill="#D9EFE2", a=a)
    rrect(c, -310, -130, 620, 260, 10, stroke=GRD, lw=4, a=a)
    text(c, txt, 0, -70, 38, GRD, a, face="Inter Black")
    circle(c, -200, 40, 60, stroke=GRD, lw=4, a=a)
    text(c, "TRILLION", 80, 40, 54, GRD, a, face="Inter Black")
    c.restore()

def scale_icon(c, x, s=1.0, a=1.0, txt="1 TON"):
    c.save(); c.translate(x, FY); c.scale(s, s)
    rrect(c, -220, -110, 440, 110, 20, fill="#1A1A1A", stroke=WH, lw=6, a=a)
    rrect(c, -170, -90, 340, 60, 8, fill="#0B2A17", a=a)
    text(c, txt, 0, -60, 40, GR, a, face="Inter Black")
    c.restore()

def tablet(c, x, s=1.0, a=1.0):
    c.save(); c.translate(x, FY); c.scale(s, s)
    rrect(c, -160, -420, 320, 400, 30, fill="#B59A74", stroke=WH, lw=5, a=a)
    for r in range(6):
        for q in range(5): poly(c, [(-120 + q * 55, -370 + r * 60), (-95 + q * 55, -370 + r * 60), (-108 + q * 55, -335 + r * 60)], fill="#5A4630", a=a)
    c.restore()

def note_icon(c, x, y, s=1.0, a=1.0, txt="$100,000"):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -330, -150, 660, 300, 14, fill="#F2E6C9", a=a)
    rrect(c, -310, -130, 620, 260, 10, stroke="#C27A1E", lw=5, a=a)
    circle(c, 0, 0, 90, fill="#E6D3A8", stroke="#C27A1E", lw=5, a=a)
    prof(c, 0, 0.25, a, y=70, col="#8A6A3A", hat=False)
    text(c, txt, -190, -90, 42, "#C27A1E", a, face="Inter Black"); text(c, "GOLD CERTIFICATE", 0, 110, 30, "#C27A1E", a, face="Inter Black")
    c.restore()

def vis(c, kind, t, u, x=W / 2, s=1.0):
    if not kind: return
    if kind == "tower": tower(c, x - 190, FY, 20, 50, 18, 11, n=1000 * u)
    elif kind == "stack": tower(c, x - 150, FY, 10, 30, 28, 14, n=300 * u)
    elif kind == "small": tower(c, x - 90, FY, 6, 12, 26, 14, n=max(1, 72 * u))
    elif kind == "cup": cup(c, x, s)
    elif kind == "phone": phone(c, x, s)
    elif kind == "gold": goldcube(c, x - 30, s * (0.3 + 0.7 * u))
    elif kind == "card": card(c, x, 950, s)
    elif kind == "house": house(c, x, s)
    elif kind == "car": car(c, x, s)
    elif kind == "bank": vids_bank(c, x, s)
    elif kind == "person": prof(c, x, s, 1, hat=False)
    elif kind == "clock": clock(c, x, 900, 200 * s, t * 4, spin=t * 3)
    elif kind == "rain": [bill(c, (k * 173) % W, -100 + ((t * 0.4 + k * 0.13) % 1) * (FY + 100), 0.55, t * 2 + k, 0.7) for k in range(18)]
    elif kind == "elephants": [elephant_(c, 330 + k * 420, s) for k in range(2)]
    elif kind == "tablet": tablet(c, x, s)
    elif kind == "zim": bignote(c, x, 980, s)
    elif kind == "pengo": bignote(c, x, 980, s, "100 000 000 000 000 000 000")
    elif kind == "note100k": note_icon(c, x, 980, s)
    elif kind == "scale": scale_icon(c, x, s)
    elif kind == "lotto": [ticket(c, x - 200 + k * 100, 1000 + (k % 2) * 60, 0.9, (k - 2) * 0.2) for k in range(5)]
    elif kind == "coins": coinstack(c, x, u)

def elephant_(c, x, s):
    c.save(); c.translate(x, FY); c.scale(s, s)
    ellipse(c, 0, -230, 190, 130, fill=G1); circle(c, 170, -280, 95, fill=G1)
    ellipse(c, 120, -270, 60, 85, fill=G2)
    curve(c, [(240, -250), (275, -150), (250, -60)], G1, 34)
    for dx in (-120, -50, 50, 120): rrect(c, dx - 25, -140, 50, 140, 14, fill=G1)
    c.restore()

def coinstack(c, x, u):
    n = int(40 * u)
    for k in range(n):
        q, r = divmod(k, 14); cx = x + (q - 1) * 150; cy = FY - 14 - r * 26
        ellipse(c, cx, cy + 6, 68, 18, fill=G2); ellipse(c, cx, cy, 68, 18, fill=WH)

# ---------- templates ----------
class Tpl:
    ex = 0.3; slam_t = None; drop = False; evs = ()
    def end(self, D): return D - self.ex - 0.12
    def hits(self, D): return [self.end(D)] if self.slam_t else []
    def events(self, D): return list(self.evs)

class TC(Tpl):
    """Counter scene: label + number counting v0->v1 while a visual grows."""
    def __init__(self, label, v0, v1, fmt="$", vis_=None, col=WH, endcol=GR, slam=None, p=1.0, spots=(W / 2,), s=1.0, sub=None, ticks=True, cam=None):
        self.__dict__.update(locals()); self.slam_t = slam
        self.cam = cam or static()
    def __call__(self, c, t, D):
        time_ph[0] = t
        stage(c, t); [spot(c, x) for x in self.spots]
        T = self.end(D) if self.slam else D - 0.3
        u = clamp(t / T) ** self.p
        vis(c, self.vis_, t, u, W / 2, self.s)
        done = t >= T
        bignum(c, self.label, fm(lerp(self.v0, self.v1, u), self.fmt), self.endcol if done else self.col)
        if self.sub: text(c, self.sub, W / 2, 520, 40, "#CFCFCF", prog(t, 0.4), face="Inter Black")
        if self.slam and done: slam(c, t, T, self.slam, 1540, 110, self.endcol); flash(c, t, T)
    def events(self, D):
        e = [(k * 0.12, "tick", 0.22) for k in range(int((D - 0.3) / 0.12))] if self.ticks else []
        if self.slam: e.append((self.end(D), "ding", 0.8))
        return e

class TA(Tpl):
    """Years scene: person ages, calendar flips years, tower grows to final value."""
    def __init__(self, label, f, Y, slam=None, col=GR, lab_done=None, age=True, ylab="YEAR"):
        self.__dict__.update(locals()); self.slam_t = slam; self.cam = K.B.cam4
    def __call__(self, c, t, D):
        stage(c, t); spot(c, 300); spot(c, 760)
        T = self.end(D); u = clamp(t / T); y = self.Y * u
        v = self.f(y); vmax = self.f(self.Y)
        if self.age: figure_age(c, 300, u)
        tower(c, 560, FY, 20, 50, 18, 12, n=1000 * clamp(v / vmax))
        calendar(c, 300, 760, 0.55, self.ylab, str(int(y)))
        done = u >= 1
        bignum(c, (self.lab_done or self.label) if done else self.label, fm(v), self.col if done else WH)
        if self.slam and done: slam(c, t, T, self.slam, 1540, 110, self.col); flash(c, t, T)
    def events(self, D): return [(self.end(D), "ding", 0.8)] if self.slam else []

class TB(Tpl):
    """Bars comparison. items: [(label, value, col)]"""
    def __init__(self, items, slam=None, slamcol=GR, title=None, fmt="$"):
        self.__dict__.update(locals()); self.slam_t = slam; self.cam = static(0.97)
    def __call__(self, c, t, D):
        stage(c, t); n = len(self.items)
        xs = [W / 2 + (k - (n - 1) / 2) * (300 if n > 2 else 430) for k in range(n)]
        for x in xs: spot(c, x, 0.8)
        vmax = max(v for _, v, _ in self.items)
        for k, ((lab, v, col), x) in enumerate(zip(self.items, xs)):
            p = prog(t, 0.1 + k * 0.45, 0.8)
            bar(c, x, 230 if n > 2 else 260, 740 * v / vmax * p + 4, col, prog(t, 0.1 + k * 0.45), lab, fm(v * p, self.fmt))
        if self.title: bignum(c, self.title[0], self.title[1], WH, prog(t, 0, 0.3))
        T = self.end(D)
        if self.slam and t >= T: slam(c, t, T, self.slam, 300, 120, self.slamcol); flash(c, t, T, 0.3)

class TS(Tpl):
    """Dramatic slam: lights out, single spot, big question."""
    drop = True
    def __init__(self, txt, col=WH, vis_=None):
        self.__dict__.update(locals()); self.slam_t = None; self.cam = K.B.cam3
    def hits(self, D): return [0.15]
    def __call__(self, c, t, D):
        stage(c, t)
        if t > 0.12: spot(c, W / 2, 1.0 if t > 0.2 else 0.4)
        vis(c, self.vis_, t, 1, W / 2, 0.8)
        slam(c, t, 0.15, self.txt, 820, 140 if len(self.txt) < 10 else 100, self.col); flash(c, t, 0.15, 0.35)
    def events(self, D): return [(0.2, f"riser{max(0.4, D - 0.25):.2f}", 1.0)]

class TG(Tpl):
    """Sign scene: hanging sign + a visual."""
    def __init__(self, sign_, vis_=None, s=1.0, big=None):
        self.__dict__.update(locals()); self.cam = pushin(1.08)
    def __call__(self, c, t, D):
        time_ph[0] = t
        stage(c, t); spot(c, W / 2)
        vis(c, self.vis_, t, 1, W / 2, self.s)
        sign(c, W / 2, 560, self.sign_, prog(t, 0.05, 0.4), size=60 if len(self.sign_) < 16 else 46, sway=0.05 * math.exp(-t * 2) * math.sin(t * 7))

class TT(Tpl):
    """Tiles: [(value_text, label, col)] popping in."""
    def __init__(self, tiles, title=None):
        self.__dict__.update(locals()); self.cam = static()
    def __call__(self, c, t, D):
        stage(c, t); n = len(self.tiles)
        for k, (val, lab, col) in enumerate(self.tiles):
            x = W / 2 + (k - (n - 1) / 2) * (480 if n == 2 else 330); spot(c, x, 0.8)
            p = pop(t, 0.1 + k * (D - 0.6) / n, 0.35)
            if p > 0:
                w = 420 if n == 2 else 300
                rrect(c, x - w / 2 * p, 1000 - 150 * p, w * p, 300 * p, 28, fill="#050505", stroke=col, lw=6)
                text(c, val, x, 975, (80 if n == 2 else 64) * p, col, 1, face="Inter Black")
                text(c, lab, x, 1075, 30 * p, "#CFCFCF", 1, face="Inter Black")
        if self.title: bignum(c, self.title[0], self.title[1], self.title[2] if len(self.title) > 2 else WH, prog(t, 0, 0.3))
    def hits(self, D): return [0.1 + k * (D - 0.6) / len(self.tiles) for k in range(len(self.tiles))]

class TF(Tpl):
    """Flow: bills fly from person to a destination."""
    def __init__(self, label, val, dst="bank", col=WH, rate=3):
        self.__dict__.update(locals()); self.cam = static()
    def __call__(self, c, t, D):
        stage(c, t); spot(c, 260); spot(c, 800)
        prof(c, 260, 0.9, 1, hat=False)
        if self.dst == "bank": K.bank(c, 800, 0.8) if hasattr(K, "bank") else vids_bank(c, 800, 0.8)
        else: vis(c, self.dst, t, 1, 800, 0.8)
        K.fly_bills(c, t, self.rate, 300, FY - 200, 780, FY - 260) if hasattr(K, "fly_bills") else None
        bignum(c, self.label, self.val, self.col, prog(t, 0.1))
    def events(self, D): return [(k / self.rate + 0.4, "coin", 0.35) for k in range(int(D * self.rate))]

class TX(Tpl):
    """Intro: visual pops in + label/value (static) + optional slam at a time."""
    def __init__(self, label, val, vis_=None, col=WH, s=1.0, at=None, slam_txt=None, slamcol=GR, sub=None, cam=None):
        self.__dict__.update(locals()); self.cam = cam or static()
    def __call__(self, c, t, D):
        time_ph[0] = t
        stage(c, t); spot(c, W / 2)
        vis(c, self.vis_, t, 1, W / 2, self.s * min(1, pop(t, 0.0, 0.4) + 0.001) if self.vis_ not in ("tower", "stack", "small", "coins", "rain") else self.s)
        if self.label or self.val: bignum(c, self.label, self.val, self.col, prog(t, 0.15, 0.3), size=120 if len(self.val) < 11 else 92)
        if self.sub: text(c, self.sub, W / 2, 1540, 56, "#CFCFCF", prog(t, 0.5), face="Inter Black")
        if self.at is not None and t >= self.at: slam(c, t, self.at, self.slam_txt, 1540, 100, self.slamcol); flash(c, t, self.at, 0.3)
    def hits(self, D): return [self.at] if self.at is not None else []

import vids as V0
vids_bank = V0.bank
K.bank = V0.bank; K.fly_bills = V0.fly_bills

class MV2(MV):
    def __init__(self, name, tpls, extra):
        self.tpls = tpls
        for tp, ex in zip(tpls, extra): tp.ex = ex
        scenes = [(tp, tp.cam) for tp in tpls] + [follow_scene]
        drop = next((i for i, tp in enumerate(tpls) if tp.drop), None)
        def hits(d): return {i: tp.hits(d[i]) for i, tp in enumerate(tpls) if tp.hits(d[i])}
        def events(d): return [(i, tt, kind, g) for i, tp in enumerate(tpls) for tt, kind, g in tp.events(d[i])]
        self.sc = scenes; self._hits = hits; self._ev = events; self.drop = drop; self.bpm = 96
        Video.__init__(self, f"m25/{name}", [s for s, _ in scenes], "dark")
        self.dur = [round((d + e) * FPS) / FPS for d, e in zip(self.dur, list(extra) + [0.6])]
        lines = open(f"{self.base}/lines.txt").read().strip().split("\n")
        self.keys = [autokey(l) for l in lines]
        self.words = [word_times(l, fx.LEAD, v) for l, v in zip(lines, self.vo)]
