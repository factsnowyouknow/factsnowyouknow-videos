import sys
sys.path.insert(0, "/home/claude/facts"); sys.path.insert(0, "/home/claude/facts/short")
from kit import *
from emo import emoji
import brain as B
fx.LEAD, fx.TAIL = 0.03, 0.12
CY_, GREY, CYN = 1180, "#C9CCD6", PAL["cyan"]

def moon_ground(c, t, top=1250):
    g = cairo.LinearGradient(0, top, 0, H)
    g.add_color_stop_rgb(0, 0.55, 0.56, 0.60); g.add_color_stop_rgb(1, 0.20, 0.21, 0.25)
    c.move_to(-400, top + 90); c.curve_to(300, top - 20, 780, top - 20, W + 400, top + 90)
    c.line_to(W + 400, H + 900); c.line_to(-400, H + 900); c.close_path(); c.set_source(g); c.fill()
    for (x, y, r) in ((160, top + 160, 60), (820, top + 120, 45), (520, top + 320, 80), (950, top + 330, 55)):
        ellipse(c, x, y, r, r * 0.35, fill="#7D8089", a=0.8)

def bootprint(c, x, y, s, rot=0.0, a=1.0, glow=False):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    if glow: halo(c, 0, 0, 220, "#38E1FF", 0.35)
    rrect(c, -55, -150, 110, 300, 50, fill="#5E616A", a=a)
    for k in range(9): rrect(c, -45, -130 + k * 30, 90, 12, 5, fill="#3E4048", a=a)
    c.restore()

def m0(c, t, D):
    scene_bg(c, t, CYN)
    emoji(c, "1f30d", 840, 640, 150)
    moon_ground(c, t)
    for k in range(4):
        p = prog(t, 0.05 + k * 0.25, 0.2)
        if p > 0: bootprint(c, 330 + k * 140, 1420 - k * 70, 0.38, 0.15 * (-1) ** k, p)
    emoji(c, "1f463", CX, 930, 230)
    text(c, "MILLIONS OF YEARS", W / 2, 1150, 92, "#FFFFFF", 1, face="Inter Black", outline=(12, "#0A0E26"))

def m1(c, t, D):
    scene_bg(c, t, PAL["red"])
    moon_ground(c, t, 1350)
    for k, (cp, x) in enumerate((("1f32c-fe0f", 320), ("1f327-fe0f", 760))):
        p = min(1, pop(t, 0.05 + k * 0.5, 0.3) + 0.001)
        emoji(c, cp, x, 950, 270 * p)
        if t > 0.35 + k * 0.5: emoji(c, "1f6ab", x, 950, 330 * min(1, pop(t, 0.35 + k * 0.5, 0.25) + 0.001), a=0.9)
    label(c, "NOTHING WIPES THEM", 1260, 64, PAL["red"], prog(t, 0.9))

def m2(c, t, D):
    scene_bg(c, t, PAL["blue"])
    n = int(clamp(t / (D * 0.7)) * 12 + 0.999)
    for k in range(min(n, 12)):
        r, q = divmod(k, 4)
        emoji(c, "1f468-200d-1f680", 240 + q * 200, 720 + r * 190, 150 * min(1, pop(t, k * D * 0.7 / 12, 0.25) + 0.001))
    text(c, f"{min(n, 12)} ASTRONAUTS", W / 2, 1360, 96, "#FFFFFF", 1, face="Inter Black", outline=(12, "#0A0E26"))
    label(c, "1969 – 1972", 1470, 56, CYN, prog(t, 0.6))

def m3(c, t, D):
    scene_bg(c, t, CYN)
    emoji(c, "1f30d", 820, 620, 160)
    moon_ground(c, t, 1150)
    bootprint(c, CX, 1050, 1.15 * min(1, pop(t, 0.0, 0.4) + 0.001), -0.12, glow=True)
    label(c, "STILL THERE TODAY", 1460, 64, CYN, prog(t, 0.5))

def m4(c, t, D):
    T_follow(CYN)(c, t, D)
    emoji(c, "1f315", CX, 880, 220 * min(1, pop(t, 0.1, 0.3) + 0.001))

keys = ["millions", "wind", "astronauts", "still", "follow"]
V = B.Short("short/moonsteps", [m0, m1, m2, m3, m4], keys=keys, music="space")
V.dur = [round((d + e) * FPS) / FPS for d, e in zip(V.dur, (0.3, 0.25, 0.15, 0.4, 0.3))]
if __name__ == "__main__": main(V, "Moon footprints last millions of years")
