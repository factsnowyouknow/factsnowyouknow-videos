import sys; sys.path.insert(0, "/home/claude")
from compkit import *
SHOW = ["In 2010, a man bought two pizzas with 10,000 bitcoin", "Back then? That was worth about $40", "And he was thrilled someone actually took the deal!",
        "But today... those same coins...", "would be worth HUNDREDS of millions of dollars!", "Now every May 22nd, people celebrate Bitcoin Pizza Day",
        "And it all started because..."]
def ov(c, sc, t):
    if sc == 0: emo.emoji(c, "1f355", 300, 330, 160*fx.pop(t, 0.6, 0.3), rot=-0.2); emo.emoji(c, "1fa99", 800, 330, 150*fx.pop(t, 2.0, 0.3), rot=0.2)
    if sc == 1:
        p = fx.pop(t, 0.6, 0.3); fx.text(c, "$40", W/2, 470, 240, "#3DFF8A", 1, outline=(18, "#0a2a14"), scale=p)
    if sc == 2: emo.emoji(c, "1f91d", W/2, 380, 190*fx.pop(t, 0.5, 0.3))
    if sc == 3: emo.emoji(c, "1f440", W/2, 380, 170*fx.pop(t, 0.3, 0.3))
    if sc == 4:
        p = fx.pop(t, 0.5, 0.3); fx.text(c, "HUNDREDS", W/2, 420, 170, "#FFD23F", 1, outline=(16, "#2a1d05"), scale=p)
        fx.text(c, "OF MILLIONS", W/2, 580, 120, "#ffffff", 1, outline=(14, "#101010"), scale=fx.pop(t, 0.75, 0.3))
        emo.emoji(c, "1f4b0", W/2, 760, 170*fx.pop(t, 1.1, 0.3))
    if sc == 5: emo.emoji(c, "1f389", 270, 330, 160*fx.pop(t, 0.5, 0.3), rot=-0.2); emo.emoji(c, "1f355", 820, 330, 160*fx.pop(t, 0.7, 0.3), rot=0.2)
S = Story("/home/claude/pizza", [100, 75, 75, 55, 110, 95], SHOW, "Two pizzas for 10000 bitcoin", ov)
if __name__ == "__main__": S.cli(sys.argv, "default")
