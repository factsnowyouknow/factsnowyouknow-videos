import sys
sys.path.insert(0, "/home/claude/facts"); sys.path.insert(0, "/home/claude/facts/short"); sys.path.insert(0, "/home/claude/facts/m25")
from kit import *
from emo import emoji
from mt import autokey
fx.LEAD, fx.TAIL = 0.03, 0.12
PINK, YEL, BLU = PAL["pink"], PAL["gold"], PAL["blue"]

def energy_bar(c, frac, y=1560, col=YEL, a=1.0):
    rrect(c, 140, y - 40, 800, 80, 40, fill="#141A3A", stroke=col, lw=5, a=a)
    if frac > 0: rrect(c, 150, y - 30, 780 * frac, 60, 30, fill=col, a=a)

def b0(c, t, D):
    scene_bg(c, t, PINK if t < 1.9 else YEL)
    pulse_ = 1 + 0.04 * math.sin(t * 8)
    emoji(c, "1f9e0", CX, 1080, 470 * pulse_)
    if t < 1.9:
        # 2% of the body: small slice of a body silhouette
        text(c, "2%", W / 2, 1520, 170, "#FFFFFF", 1, face="Inter Black", outline=(12, "#0A0E26"))
        sub(c, "OF YOUR BODY WEIGHT", 1640, 44)
    else:
        u = clamp((t - 1.9) / 0.5)
        sc = lerp(2.0, 1.0, ease(u))
        c.save(); c.translate(W / 2, 1500); c.scale(sc, sc)
        text(c, "20%", 0, 0, 170, YEL, u, face="Inter Black", outline=(12, "#0A0E26"))
        c.restore()
        sub(c, "OF YOUR ENERGY", 1620, 44, a=u)
        for k in range(6):
            ang = t * 2.2 + k * math.pi / 3
            emoji(c, "26a1", CX + 330 * math.cos(ang), 1080 + 330 * math.sin(ang), 110, a=u)
        if 1.9 <= t < 2.05: c.set_source_rgba(1, 1, 1, 0.5 * (1 - (t - 1.9) / 0.15)); c.paint()

def b1(c, t, D):
    scene_bg(c, t, YEL)
    on = 0.6 + 0.4 * abs(math.sin(t * 3))
    halo(c, CX, 1000, 520, "#FFE9A8", 0.5 * on)
    emoji(c, "1f4a1", CX, 1000, 440 * min(1, pop(t, 0, 0.35) + 0.01))
    v = counter(t, 0.1, 1.1, 0, 20)
    text(c, f"{int(v)} WATTS", W / 2, 1500, 140, "#FFFFFF", 1, face="Inter Black", outline=(12, "#0A0E26"))
    sub(c, "≈ A DIM LIGHT BULB", 1620, 44, a=prog(t, 0.6))

def b2(c, t, D):
    scene_bg(c, t, BLU)
    emoji(c, "1f319", 840, 700, 200)
    emoji(c, "1f634", 380, 1150, 320 * min(1, pop(t, 0, 0.35) + 0.01))
    emoji(c, "1f9e0", 760, 1100, 300 * (1 + 0.06 * math.sin(t * 10)))
    for k in range(4):
        u = (t * 1.2 + k / 4) % 1
        circle(c, 760, 1100, 160 + 220 * u, stroke=PINK, lw=6, a=1 - u)
    label(c, "NEVER SWITCHES OFF", 1560, 64, PINK, prog(t, 0.3))

def b3(c, t, D):
    T_follow(PAL["cyan"])(c, t, D)
    emoji(c, "1f9e0", CX, 880, 220 * min(1, pop(t, 0.1, 0.3) + 0.01))

class Short(NeoVideo):
    def frame(self, i, t):
        D = self.dur[i]
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
        z = (1 + 0.05 * clamp(t / D)) * (1 + 0.05 * (1 - ease(clamp(t / 0.2))) if i else 1)
        c.save(); fx.safe(c, "neo", (0.016, 0.02, 0.06)); c.translate(W / 2, H * 0.55); c.scale(z, z); c.translate(-W / 2, -H * 0.55)
        self.scenes[i](c, t, D)
        c.restore()
        s.flush(); bloom(s); vignette(s); s.mark_dirty()
        c = cairo.Context(s)
        g = cairo.LinearGradient(0, 250, 0, 700)
        g.add_color_stop_rgba(0, 0, 0, 0, 0.0); g.add_color_stop_rgba(0.4, 0, 0, 0, 0.35); g.add_color_stop_rgba(1, 0, 0, 0, 0)
        c.rectangle(0, 250, W, 450); c.set_source(g); c.fill()
        if i < len(self.scenes) - 1: karaoke(c, t, self.words[i], self.keys[i])
        if i == len(self.scenes) - 1:
            f = clamp((D - t) / 0.1)
            if f < 1: c.set_source_rgba(0, 0, 0, 1 - f); c.paint()
        watermark(c)
        s.flush(); return s

lines = open("/home/claude/facts/short/brain/lines.txt").read().strip().split("\n")
keys = ["twenty", "watts", "sleep", "follow"]
V = Short("short/brain", [b0, b1, b2, b3], keys=keys, music="bright")
V.dur = [round((d + e) * FPS) / FPS for d, e in zip(V.dur, (0.6, 0.7, 0.8, 0.5))]
if __name__ == "__main__": main(V, "Your brain burns 20 percent")
