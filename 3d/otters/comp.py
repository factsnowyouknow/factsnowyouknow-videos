import sys; sys.path.insert(0, "/home/claude")
from compkit import *
SHOW = ["Sea otters hold HANDS when they sleep, so they don't drift apart!", "Imagine falling asleep on the open ocean", "One big wave and you wake up ALL ALONE? No thanks!",
        "So they grab a paw or wrap up in kelp", "And a whole group floating together? It's called a RAFT!", "Send this to the one you'd never let go, because"]
def ov(c, sc, t):
    D = S.OUT[sc]/FPS
    if sc == 0: emo.emoji(c, "1f9a6", 390, 380, 170*fx.pop(t, 0.35, 0.3)); emo.emoji(c, "1f91d", 690, 380, 150*fx.pop(t, 0.6, 0.3))
    if sc == 5:
        k = 1 - fx.pop(t, D - 0.45, 0.35)
        emo.emoji(c, "1f495", W/2, 380, 180*fx.pop(t, 0.3, 0.3)*k)
    if sc == 1: emo.emoji(c, "1f634", 400, 380, 170*fx.pop(t, 0.3, 0.3)); emo.emoji(c, "1f30a", 680, 390, 150*fx.pop(t, 0.9, 0.3))
    if sc == 2: emo.emoji(c, "1f631", W/2, 380, 190*fx.pop(t, 0.7, 0.3))
    if sc == 3: emo.emoji(c, "1f33f", 400, 380, 160*fx.pop(t, 0.9, 0.3)); emo.emoji(c, "1f91d", 680, 380, 150*fx.pop(t, 0.3, 0.3))
    if sc == 4:
        p = fx.pop(t, 1.6, 0.3); fx.text(c, "RAFT", W/2, 360, 190, "#3BE37A", 1, outline=(16, "#08250f"), scale=p)
        for k, x in enumerate((330, 540, 750)): emo.emoji(c, "1f9a6", x, 560, 110*fx.pop(t, 0.3 + 0.15*k, 0.3))
S = Story("/home/claude/otters", [120, 70, 80, 75, 75], SHOW, "Sea otters hold hands when they sleep", ov)
S.GRADE = (1.3, 1.15)
if __name__ == "__main__": S.cli(sys.argv, "bright")
