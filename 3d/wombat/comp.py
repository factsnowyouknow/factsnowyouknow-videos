import sys; sys.path.insert(0, "/home/claude")
from compkit import *
SHOW = ["Wombats... poop CUBES!", "Yes, actual little cubes... up to 100 a day!", "So how do you poop a SQUARE? Scientists finally found out...",
        "Their gut has STIFF parts... and STRETCHY parts... that squeeze out the corners!",
        "But why cubes? Scientists think they don't ROLL off the rocks... where wombats use them to mark their turf!",
        "Send this to someone who needs to know... that..."]
def ov(c, sc, t):
    D = S.OUT[sc]/FPS
    if sc == 0:
        emo.emoji(c, "1f4a9", 390, 270, 160*fx.pop(t, 0.3, 0.3)); emo.emoji(c, "1f9ca", 690, 270, 150*fx.pop(t, 0.55, 0.3))
    if sc == 5:
        k = 1 - fx.pop(t, D - 0.45, 0.35)
        emo.emoji(c, "1f602", W/2, 260, 170*fx.pop(t, 0.3, 0.3)*k)
    if sc == 1:
        fx.text(c, "100 A DAY", W/2, 250, 140, "#FFD54A", 1, outline=(12, "#2a1a00"), scale=fx.pop(t, 1.2, 0.3))
    if sc == 2:
        emo.emoji(c, "1f914", 330, 260, 150*fx.pop(t, 0.3, 0.3)); emo.emoji(c, "1f50d", 750, 260, 140*fx.pop(t, 0.6, 0.3))
    if sc == 3:
        fx.text(c, "STIFF", W/2, 200, 110, "#FF3B55", 1, outline=(10, "#200508"), scale=fx.pop(t, 0.4, 0.3))
        fx.text(c, "+ STRETCHY", W/2, 320, 100, "#FFC2CA", 1, outline=(10, "#200508"), scale=fx.pop(t, 1.0, 0.3))
        if t > 0.6*D: fx.text(c, "= CORNERS!", W/2, 1120, 110, "#FFD54A", 1, outline=(10, "#2a1a00"), scale=fx.pop(t, 0.6*D, 0.3))
    if sc == 4:
        emo.emoji(c, "274c", 280, 250, 130*fx.pop(t, 0.35*D, 0.3)); emo.emoji(c, "2705", 800, 250, 130*fx.pop(t, 0.45*D, 0.3))
        if t > 0.7*D: emo.emoji(c, "1f6a9", W/2, 260, 130*fx.pop(t, 0.7*D, 0.3))
S = Story("/home/claude/wombat", [110, 75, 80, 85, 85], SHOW, "Wombats poop cubes", ov)
S.GRADE = (1.3, 1.15)
if __name__ == "__main__": S.cli(sys.argv, "bright")
