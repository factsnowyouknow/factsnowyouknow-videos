import sys; sys.path.insert(0, "/home/claude")
from compkit import *
SHOW = ["You can't tickle yourself, no matter how hard you try!", "When someone else does it? You can't stop laughing!", "But your own fingers? Nothing.",
        "Why? Your brain predicts every move you make", "so it already KNOWS what's coming and turns the feeling down", "Go on, try it right now and you'll see"]
def ov(c, sc, t):
    if sc == 0: emo.emoji(c, "1f914", W/2, 380, 190*fx.pop(t, 0.5, 0.3))
    if sc == 5: emo.emoji(c, "1f914", W/2, 380, 190)
    if sc == 1:
        emo.emoji(c, "1f923", 330, 360, 170*fx.pop(t, 0.5, 0.3)); emo.emoji(c, "1f602", 750, 330, 150*fx.pop(t, 0.8, 0.3))
    if sc == 2: emo.emoji(c, "1f610", W/2, 380, 190*fx.pop(t, 0.6, 0.3))
    if sc == 3: emo.emoji(c, "1f9e0", W/2, 330, 180*fx.pop(t, 0.3, 0.3))
    if sc == 4:
        p = fx.pop(t, 0.5, 0.3); fx.text(c, "KNOWS", W/2, 400, 190, "#3BE37A", 1, outline=(16, "#08250f"), scale=p)
        emo.emoji(c, "1f509" if t < 2.0 else "1f507", W/2, 565, 115*fx.pop(t, 1.0, 0.3))
S = Story("/home/claude/tickle", [100, 85, 65, 85, 110], SHOW, "You cant tickle yourself", ov)
S.GRADE = (1.3, 1.25)
if __name__ == "__main__": S.cli(sys.argv, "space")
