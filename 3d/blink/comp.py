import sys; sys.path.insert(0, "/home/claude")
from compkit import *
SHOW = ["You go BLIND about 15 times a minute and you never notice!", "Every time you blink, your eyes close for a split second", "So why doesn't the world go DARK?",
        "Your brain switches off part of your vision and fills in the gap!", "Send this to someone who says they never miss a thing, because"]
def ov(c, sc, t):
    D = S.OUT[sc]/FPS
    if sc == 0:
        p = fx.pop(t, 0.35, 0.3); fx.text(c, "15x A MINUTE", W/2, 330, 110, "#FF3B4A", 1, outline=(14, "#2a0a0d"), scale=p)
        emo.emoji(c, "1f441-fe0f", W/2, 480, 120*fx.pop(t, 0.6, 0.3))
    if sc == 4:
        k = 1 - fx.pop(t, D - 0.45, 0.35); emo.emoji(c, "1f440", W/2, 360, 170*fx.pop(t, 0.3, 0.3)*k)
    if sc == 1: emo.emoji(c, "23f1-fe0f", W/2, 330, 160*fx.pop(t, 0.3, 0.3))
    if sc == 2: emo.emoji(c, "1f311", 420, 330, 150*fx.pop(t, 0.3, 0.3)); emo.emoji(c, "2753", 660, 330, 140*fx.pop(t, 0.6, 0.3))
    if sc == 3:
        emo.emoji(c, "1f9e0", W/2 - 150, 330, 150*fx.pop(t, 0.2, 0.3))
        off = (29/84)*D <= t <= (38/84)*D
        fx.text(c, "OFF" if off else "ON", W/2 + 90, 340, 120, "#FF3B4A" if off else "#3BE37A", 1, outline=(14, "#2a0a0d" if off else "#08250f"), scale=fx.pop(t, 0.35, 0.3))
S = Story("/home/claude/blink", [120, 70, 80, 85], SHOW, "You go blind 15 times a minute", ov)
S.GRADE = (1.3, 1.15)
if __name__ == "__main__": S.cli(sys.argv, "bright")
