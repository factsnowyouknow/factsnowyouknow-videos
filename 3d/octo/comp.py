import sys; sys.path.insert(0, "/home/claude")
from compkit import *
SHOW = ["An octopus has THREE hearts and blue blood!", "Two of them pump blood through its gills", "The third one sends it to the rest of the body",
        "But here's the crazy part...", "When an octopus swims, that main heart actually STOPS beating!", "That's why octopuses would rather crawl than swim",
        "And it's all because, believe it or not..."]
def ov(c, sc, t):
    if sc == 0:
        for k in range(3): emo.emoji(c, "2764-fe0f", 330 + k*210, 330, 150*fx.pop(t, 0.9 + 0.25*k, 0.3))
        emo.emoji(c, "1f499", 880, 560, 120*fx.pop(t, 2.4, 0.3))
    if sc == 1: emo.emoji(c, "1f499", 380, 330, 140*fx.pop(t, 0.3, 0.3)); emo.emoji(c, "1f499", 700, 330, 140*fx.pop(t, 0.45, 0.3))
    if sc == 2: emo.emoji(c, "2764-fe0f", W/2, 330, 170*fx.pop(t, 0.3, 0.3))
    if sc == 3: emo.emoji(c, "1f92f", W/2, 360, 180*fx.pop(t, 0.2, 0.3))
    if sc == 4:
        p = fx.pop(t, 1.6, 0.3); fx.text(c, "STOPS", W/2, 470, 210, "#FF3B4A", 1, outline=(18, "#2a0a0d"), scale=p)
        emo.emoji(c, "1f494", W/2, 680, 160*fx.pop(t, 1.9, 0.3))
    if sc == 5: emo.emoji(c, "1f40c", 850, 360, 150*fx.pop(t, 0.4, 0.3))
S = Story("/home/claude/octo", [95, 70, 75, 45, 120, 75], SHOW, "An octopus has three hearts", ov)
if __name__ == "__main__": S.cli(sys.argv, "space")
