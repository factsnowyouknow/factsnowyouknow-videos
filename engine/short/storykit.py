"""Shared helpers for illustrated story shorts (style of secret.py): full-frame sets, emoji-faced characters,
camera moves, kinetic captions, sound design. Use: from storykit import *; V = Story("short/<slug>", SC, keys, extra, hits, events)."""
import sys
sys.path.insert(0, "/home/claude/facts/short"); sys.path.insert(0, "/home/claude/facts/m25"); sys.path.insert(0, "/home/claude/facts")
from mt import *
from emo import emoji
from emojiwrap import fetch
fx.LEAD, fx.TAIL = 0.04, 0.10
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
def big(c, t, t0, txt, y, size, col=WH): slam(c, t, t0, txt, y, size, col)
def stars_(c, n=60, a=0.7, t=0):
    for k in range(n): circle(c, R[k, 0] * 1300 - 100, R[k, 1] * 1000 - 100, 2 + 3 * R[k, 2], fill=WH, a=a * (0.6 + 0.4 * sin(t * 3 + k)))

def person(c, x, y, s=1.0, head="1f469", coat="#4B6A9B", pants="#2A3553", lh=(-120, -190), rh=(120, -190), walk=0.0, lean=0.0, tilt=0.0, skirt=False):
    c.save(); c.translate(x, y); c.scale(s, s)
    for k in (-1, 1):
        fxx = k * 34 + 46 * sin(walk) * k
        line(c, k * 30, -180, fxx, -14, pants if not skirt else SKIN, 54 if not skirt else 30); ellipse(c, fxx + 12, -6, 42, 18, fill="#0B0F1C")
    c.rotate(lean); sh = -345
    def arm(k, hnd, col):
        ex, ey = (k * 78 + hnd[0]) / 2 + k * 26, (sh + hnd[1]) / 2 + 24
        curve(c, [(k * 66, sh), (ex, ey), hnd], col, 44); circle(c, *hnd, 25, fill=SKIN)
    arm(-1, lh, lerp_col(coat, "#000000", 0.25))
    if skirt: poly(c, [(-84, -250), (84, -250), (120, -150), (-120, -150)], fill=pants)
    rrect(c, -84, -392, 168, 232 if not skirt else 150, 52, fill=coat); rrect(c, -84, -392, 60, 150, 40, fill="#FFFFFF", a=0.10)
    arm(1, rh, coat)
    emoji(c, head, 0, -470, 190, 1.0, tilt); c.restore()

class Story(MV):
    def __init__(self, name, SC, keys, extra, hits=None, events=None, bpm=104, safe="money", bloom_=0.35, capy=1455, capsize=None):
        self.sc = SC; self.drop = None; self.bpm = bpm; self.safek = safe; self.bl = bloom_; self.capy = capy; self.capsize = capsize or {}
        self._hits = hits or (lambda d: {}); self._ev = events or (lambda d: [])
        Video.__init__(self, name, [s for s, _ in SC], "dark")
        self.dur = [round((d + e) * FPS) / FPS for d, e in zip(self.dur, extra)]
        L = open(f"{self.base}/lines.txt").read().strip().split("\n")
        self.keys = keys; self.words = [word_times(l, fx.LEAD, v) for l, v in zip(L, self.vo)]
    def frame(self, i, t):
        D = self.dur[i]; s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); c.set_source_rgb(0, 0, 0); c.paint()
        z, cx, cy = self.sc[i][1](t, D); punch = 1 + 0.07 * (1 - ease(clamp(t / 0.25))); sh = 0
        for tt in self.hits.get(i, []):
            if tt <= t < tt + 0.3: sh = 14 * (1 - (t - tt) / 0.3)
        c.save(); fx.safe(c, self.safek, (0, 0, 0)); c.translate(W / 2 + sh * sin(t * 90), 1000 + sh * cos(t * 77)); c.scale(z * punch, z * punch); c.translate(-cx, -cy)
        self.scenes[i](c, t, D); c.restore(); s.flush(); bloom(s, self.bl, 200); s.mark_dirty()
        c = cairo.Context(s); kcaptions(c, t, self.words[i], self.keys[i], y=self.capy, size=self.capsize.get(i, 56)); watermark(c); s.flush(); return s

def cam(z0, z1, cx=W / 2, cy=1000, cy1=None): return lambda t, D: (lerp(z0, z1, eio(t / D)), lerp(W / 2, cx, eio(t / D)), lerp(cy, cy1 or cy, eio(t / D)))
