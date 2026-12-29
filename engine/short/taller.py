import sys
sys.path.insert(0, "/home/claude/facts"); sys.path.insert(0, "/home/claude/facts/short")
from kit import *
from emo import emoji
from emojiwrap import fetch
import shortcls as B
fx.LEAD, fx.TAIL = 0.03, 0.12
CYN, GOLD, RED, BLU, PUR = PAL["cyan"], PAL["gold"], PAL["red"], PAL["blue"], PAL["purple"]
for cp in ("2600-fe0f", "1f9cd", "1f4cf", "2b07-fe0f", "1f4a7", "1f319", "1f634", "2728"): fetch(cp)

def spine(c, x, ytop, disc, col=CYN, n=6, vh=92, a=1.0):
    y = ytop
    for k in range(n):
        rrect(c, x - 140, y, 280, vh, 30, fill="#5E6687", a=a)
        rrect(c, x - 140, y, 280, vh, 30, stroke="#A9B2D8", lw=5, a=a)
        line(c, x + 140, y + vh / 2, x + 205, y + vh / 2 + 22, "#5E6687", 30, a)
        y += vh
        if k < n - 1:
            ellipse(c, x, y + disc / 2, 130, max(4, disc / 2), fill=col, a=a)
            y += disc
    return y

def s0(c, t, D):
    scene_bg(c, t, GOLD)
    emoji(c, "2600-fe0f", 830, 700, 170)
    grow = 70 * prog(t, 0.15, 0.9)
    # ruler
    rrect(c, 200, 600, 80, 900, 12, fill="#FFE7A8")
    for k in range(17): line(c, 200, 620 + k * 52, 200 + (40 if k % 2 else 26), 620 + k * 52, "#5A4A20", 5)
    emoji(c, "1f9cd", CX + 40, 1110 - grow / 2, 680 + grow)
    yh = 770 - grow
    line(c, 280, yh, 860, yh, GOLD, 8, 1.0, dash=[18, 12])
    s = 1 + 0.08 * math.sin(t * 7)
    c.save(); c.translate(W / 2 + 40, 1560); c.scale(s, s)
    text(c, "+1 CM", 0, 0, 170, "#FFFFFF", 1, face="Inter Black", outline=(14, "#0A0E26"))
    c.restore()

def s1(c, t, D):
    scene_bg(c, t, BLU)
    d = lerp(40, 14, ease(clamp(t / (D * 0.8))))
    h = 6 * 92 + 5 * d
    spine(c, CX - 40, 1180 - h / 2, d)
    for k, x in enumerate((230, 850)):
        yy = 640 + 40 * ((t * 1.6 + k * 0.5) % 1)
        emoji(c, "2b07-fe0f", x, yy, 130 * min(1, pop(t, 0.05 + 0.2 * k, 0.3) + 0.01))
    label(c, "GRAVITY", 1610, 84, BLU, prog(t, 0.3))

def s2(c, t, D):
    scene_bg(c, t, RED)
    d = 14
    h = 6 * 92 + 5 * d
    y0 = 1150 - h / 2
    spine(c, CX - 40, y0, d, col=RED)
    for k in range(5):
        yy = y0 + 92 * (k + 1) + d * k + d / 2
        for side in (-1, 1):
            u = (t * 1.3 + k * 0.17 + (0.5 if side > 0 else 0)) % 1
            emoji(c, "1f4a7", CX - 40 + side * (150 + 230 * u), yy - 30 * u, 70, a=1 - u)
    s = 1 + 0.06 * math.sin(t * 8)
    c.save(); c.translate(W / 2, 1620); c.scale(s, s)
    text(c, "−1 CM", 0, 0, 140, RED, prog(t, 0.2), face="Inter Black", outline=(12, "#0A0E26"))
    c.restore()

def s3(c, t, D):
    scene_bg(c, t, PUR)
    emoji(c, "1f319", 840, 680, 150)
    d = lerp(14, 40, ease(clamp((t - 0.2) / (D * 0.7))))
    c.save(); c.translate(CX + 90, 1130); c.rotate(-math.pi / 2)
    spine(c, 0, -(6 * 92 + 5 * d) / 2, d, col=CYN)
    c.restore()
    emoji(c, "1f634", 170, 1130, 200 * min(1, pop(t, 0.05, 0.3) + 0.01))
    for k in range(3):
        emoji(c, "2728", 380 + k * 250, 880 + 25 * math.sin(t * 4 + k), 80, a=prog(t, 0.4 + 0.2 * k))
    label(c, "FULL HEIGHT AGAIN", 1500, 72, CYN, prog(t, 0.4))


def follow2(col, cp):
    def f(c, t, D):
        scene_bg(c, t, col)
        emoji(c, cp, CX, 880, 240 * min(1, pop(t, 0.1, 0.3) + 0.01))
        p = pop(t, 0.05, 0.4)
        if p > 0:
            rrect(c, W / 2 - 300 * p, 1330 - 80 * p, 600 * p, 160 * p, 80 * p, fill=col)
            if p > 0.3: text(c, "FOLLOW", W / 2, 1330, 80 * min(1, p), "#0A0E26")
        sub(c, "for more facts like this", 1480, 44, a=prog(t, 0.4))
    return f
s4 = follow2(GOLD, "1f4cf")

keys = ["centimeter", "gravity", "shrink", "soak", "follow"]
V = B.Short("short/taller", [s0, s1, s2, s3, s4], keys=keys, music="bright")
V.dur = [round((d + e) * FPS) / FPS for d, e in zip(V.dur, (0.7, 0.5, 0.6, 0.6, 0.5))]
if __name__ == "__main__": main(V, "You are taller in the morning")
