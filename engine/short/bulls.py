import sys
sys.path.insert(0, "/home/claude/facts"); sys.path.insert(0, "/home/claude/facts/short")
from kit import *
from emo import emoji
from emojiwrap import fetch
import shortcls as B
fx.LEAD, fx.TAIL = 0.03, 0.12
RED, CYN, GOLD, BLU, GRN = PAL["red"], PAL["cyan"], PAL["gold"], PAL["blue"], PAL["green"]
for cp in ("1f402", "274c", "1f440", "1f4a8", "1f4a5", "2705"): fetch(cp)

def cape(c, x, y, w, h, t, col="#E8283C", wave=1.0, a=1.0):
    pts = []
    for k in range(21):
        u = k / 20; pts.append((x - w / 2 + w * u, y - h / 2 + 18 * wave * math.sin(t * 7 + u * 5)))
    for k in range(21):
        u = 1 - k / 20; pts.append((x - w / 2 + w * u + 25 * wave * math.sin(t * 6 + u * 4), y + h / 2 + 30 * wave * math.sin(t * 7 + u * 5 + 1)))
    poly(c, pts, fill=col, a=a)
    line(c, x - w / 2 - 20, y - h / 2, x + w / 2 + 20, y - h / 2, "#C9A36B", 14, a)

def b0(c, t, D):
    scene_bg(c, t, RED)
    cape(c, 740, 950, 330, 400, t)
    c.save(); c.translate(340, 1150); c.scale(-1, 1); emoji(c, "1f402", 0, 0, 520 * (1 + 0.03 * math.sin(t * 9))); c.restore()
    p = min(1, pop(t, 0.35, 0.3) + 0.01)
    circle(c, 740, 950, 135 * p, fill="#0A0E26", stroke="#FFFFFF", lw=8, a=0.9 if p > 0.02 else 0)
    emoji(c, "274c", 740, 950, 200 * p)
    text(c, "CAN'T SEE RED", W / 2, 1520, 116, "#FFFFFF", 1, face="Inter Black", outline=(14, "#0A0E26"))

def b1(c, t, D):
    scene_bg(c, t, GOLD)
    u = prog(t, 0.2, 0.5)
    for k, (who, col) in enumerate((("YOU", "#E8283C"), ("BULL", "#8A7F57"))):
        x = 300 + k * 480
        rrect(c, x - 170, 820, 340, 420, 40, fill=col, a=u if k else 1)
        rrect(c, x - 170, 820, 340, 420, 40, stroke="#FFFFFF", lw=6, a=0.8)
        text(c, who, x, 1320, 70, "#FFFFFF", 1, face="Inter Black")
    emoji(c, "1f440", 300, 740, 150)
    emoji(c, "1f402", 780, 740, 170)
    label(c, "COLORBLIND TO RED", 1480, 74, GOLD, prog(t, 0.3))

def b2(c, t, D):
    scene_bg(c, t, BLU)
    for k, col in enumerate(("#E8283C", "#2F6BFF", "#C8CCDA")):
        x = 230 + k * 310; t0 = 0.15 + 0.55 * k
        cape(c, x, 980, 200, 260, t + k, col=col, wave=0.5)
        p = pop(t, t0, 0.3)
        if p > 0:
            emoji(c, "1f4a5", x, 1220, 170 * p)
            emoji(c, "2705", x, 760, 100 * p)
    emoji(c, "1f402", W / 2, 1440, 270)
    label(c, "CHARGED ALL THREE", 1640, 72, BLU, prog(t, 0.6))

def b3(c, t, D):
    scene_bg(c, t, GRN)
    cape(c, 780, 980, 300, 380, t, wave=2.2)
    u = ease(clamp(t / (D * 0.8)))
    bx = lerp(170, 470, u)
    for k in range(3): emoji(c, "1f4a8", bx - 170 - k * 60, 1210 + 20 * k, 110, a=0.8 - 0.25 * k)
    c.save(); c.translate(bx, 1130); c.scale(-1, 1); emoji(c, "1f402", 0, 0, 380); c.restore()
    label(c, "IT'S THE MOVEMENT", 1500, 74, GRN, prog(t, 0.4))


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
b4 = follow2(RED, "1f402")

keys = ["see", "colorblind", "alike", "moving", "follow"]
V = B.Short("short/bulls", [b0, b1, b2, b3, b4], keys=keys, music="bright")
V.dur = [round((d + e) * FPS) / FPS for d, e in zip(V.dur, (0.6, 0.6, 0.4, 0.6, 0.5))]
if __name__ == "__main__": main(V, "Bulls cant see red")
