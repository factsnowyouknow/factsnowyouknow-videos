import sys; sys.path.insert(0, "/home/claude")
from compkit import *
SHOW = ["Your stomach builds a brand-new lining every few days!", "Why? The acid in there is so strong", "it would digest your stomach ITSELF!",
        "So it coats the walls in a thick layer of slime", "and keeps swapping worn-out cells for fresh ones", "Right now, yours is doing it, and that's why"]
def ov(c, sc, t):
    if sc == 0: emo.emoji(c, "2728", 300, 400, 150*fx.pop(t, 0.4, 0.3)); emo.emoji(c, "2728", 790, 330, 110*fx.pop(t, 0.6, 0.3))
    if sc == 5: emo.emoji(c, "2728", 300, 400, 150); emo.emoji(c, "2728", 790, 330, 110)
    if sc == 1: emo.emoji(c, "1f9ea", W/2, 360, 180*fx.pop(t, 0.3, 0.3))
    if sc == 2:
        p = fx.pop(t, 1.6, 0.3); fx.text(c, "ITSELF!", W/2, 330, 180, "#FF3B4A", 1, outline=(16, "#2a0a0d"), scale=p)
        emo.emoji(c, "1f631", 840, 560, 140*fx.pop(t, 0.3, 0.3))
    if sc == 3: emo.emoji(c, "1f6e1-fe0f", W/2, 360, 170*fx.pop(t, 0.6, 0.3))
    if sc == 4:
        p = fx.pop(t, 0.3, 0.3); fx.text(c, "EVERY FEW DAYS", W/2, 360, 92, "#3BE37A", 1, outline=(12, "#08250f"), scale=p)
S = Story("/home/claude/stomach", [100, 75, 70, 100, 100], SHOW, "Your stomach builds a new lining", ov)
S.GRADE = (1.25, 1.2)
if __name__ == "__main__": S.cli(sys.argv, "dark")
