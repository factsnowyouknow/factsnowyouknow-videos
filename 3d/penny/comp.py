import sys; sys.path.insert(0, "/home/claude")
from compkit import *
SHOW = ["Making ONE penny cost almost FOUR cents!", "So the more pennies America made... the more money it LOST!",
        "That's why, after 232 years, the last penny was made in 2025.", "But wait... are yours worthless now? NOPE! They're still real money.",
        "And about 300 billion are still out there... maybe in your couch?", "Send this to the friend with a jar full of pennies... because..."]
def ov(c, sc, t):
    D = S.OUT[sc]/FPS
    if sc == 0:
        fx.text(c, "1¢", 270, 170, 130, "#ffffff", 1, outline=(12, "#101010"), scale=fx.pop(t, 0.3, 0.3))
        emo.emoji(c, "1f4b8", 520, 170, 105*fx.pop(t, 0.6, 0.3))
        fx.text(c, "3.7¢", 780, 170, 130, "#FF4B4B", 1, outline=(12, "#2a0505"), scale=fx.pop(t, 0.9, 0.3))
    if sc == 5:
        k = 1 - fx.pop(t, D - 0.45, 0.35)
        emo.emoji(c, "1fad9", W/2, 260, 170*fx.pop(t, 0.3, 0.3)*k)
    if sc == 1:
        emo.emoji(c, "1f4c9", W/2, 250, 170*fx.pop(t, 0.4, 0.3))
        if t > 0.55*D: fx.text(c, "LOST!", W/2, 1120, 150, "#FF4B4B", 1, outline=(14, "#2a0505"), scale=fx.pop(t, 0.55*D, 0.3))
    if sc == 2:
        fx.text(c, "232 YEARS", W/2, 230, 130, "#FFD54A", 1, outline=(12, "#2a1a00"), scale=fx.pop(t, 0.5, 0.3))
        if t > 0.55*D: fx.text(c, "LAST ONE: 2025", W/2, 1120, 100, "#ffffff", 1, outline=(10, "#101010"), scale=fx.pop(t, 0.55*D, 0.3))
    if sc == 3:
        emo.emoji(c, "1f914", W/2, 250, 160*fx.pop(t, 0.3, 0.3)*(1 - fx.pop(t, 0.45*D, 0.2)))
        if t > 0.45*D:
            emo.emoji(c, "2705", 250, 250, 130*fx.pop(t, 0.45*D, 0.3))
            fx.text(c, "STILL MONEY", 620, 250, 100, "#3BE37A", 1, outline=(10, "#08250f"), scale=fx.pop(t, 0.45*D + 0.1, 0.3))
    if sc == 4:
        fx.text(c, "300 BILLION", W/2, 230, 130, "#FFD54A", 1, outline=(12, "#2a1a00"), scale=fx.pop(t, 0.9, 0.3))
        emo.emoji(c, "1f6cb-fe0f", 330, 390, 120*fx.pop(t, 1.6, 0.3)); emo.emoji(c, "1f440", 750, 390, 120*fx.pop(t, 1.9, 0.3))
S = Story("/home/claude/penny", [110, 75, 80, 80, 80], SHOW, "Making one penny cost almost 4 cents", ov)
S.GRADE = (1.25, 1.12)
if __name__ == "__main__": S.cli(sys.argv, "bright")
