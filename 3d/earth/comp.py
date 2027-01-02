import sys; sys.path.insert(0, "/home/claude")
from compkit import *
SHOW = ["Earth is CLOSEST to the Sun... in January!", "So why are you FREEZING right now?", "We're about 5 million km closer than in July!",
        "But seasons don't come from distance... they come from the TILT. And up north, we're tipped AWAY from the Sun.",
        "And here's the twist... Earth moves FASTER right now, so northern winter is about 5 days SHORTER!",
        "Send this to whoever's complaining about the cold... because..."]
def ov(c, sc, t):
    D = S.OUT[sc]/FPS
    if sc == 0:
        emo.emoji(c, "2600-fe0f", 380, 250, 150*fx.pop(t, 0.35, 0.3)); emo.emoji(c, "1f30d", 700, 250, 150*fx.pop(t, 0.55, 0.3))
        if t > 1.3: fx.text(c, "JANUARY", W/2, 1130, 150, "#FFD54A", 1, outline=(14, "#2a1a00"), scale=fx.pop(t, 1.3, 0.3))
    if sc == 5:
        k = 1 - fx.pop(t, D - 0.45, 0.35)
        emo.emoji(c, "1f4e8", W/2, 250, 160*fx.pop(t, 0.3, 0.3)*k)
    if sc == 1:
        emo.emoji(c, "1f976", W/2, 250, 190*fx.pop(t, 0.4, 0.3))
        emo.emoji(c, "2744-fe0f", 230, 330, 110*fx.pop(t, 0.8, 0.3)); emo.emoji(c, "2744-fe0f", 850, 330, 110*fx.pop(t, 1.0, 0.3))
    if sc == 2:
        p = fx.pop(t, 0.4, 0.3); fx.text(c, "5 MILLION KM", W/2, 200, 120, "#3BE37A", 1, outline=(12, "#08250f"), scale=p)
        fx.text(c, "CLOSER", W/2, 310, 80, "#ffffff", 1, outline=(8, "#101010"), scale=fx.pop(t, 0.7, 0.3))
        fx.text(c, "JULY", 780, 480, 64, "#9FC8FF", 1, outline=(7, "#081020"), scale=fx.pop(t, 1.6, 0.3))
        fx.text(c, "JANUARY", 250, 1110, 64, "#FFD54A", 1, outline=(7, "#2a1a00"), scale=fx.pop(t, 1.0, 0.3))
    if sc == 3:
        fx.text(c, "23.5°", 800, 250, 110, "#FFD54A", 1, outline=(10, "#2a1a00"), scale=fx.pop(t, 2.0, 0.3))
        if t > 0.6*D: fx.text(c, "TIPPED AWAY", W/2, 1140, 100, "#6FB4FF", 1, outline=(10, "#081020"), scale=fx.pop(t, 0.6*D, 0.3))
    if sc == 4:
        emo.emoji(c, "1f680", 250, 250, 130*fx.pop(t, 0.3, 0.3))
        fx.text(c, "30 KM/S", 620, 250, 120, "#ffffff", 1, outline=(12, "#101010"), scale=fx.pop(t, 0.9, 0.3))
        if t > 0.55*D: fx.text(c, "5 DAYS SHORTER", W/2, 1140, 100, "#3BE37A", 1, outline=(10, "#08250f"), scale=fx.pop(t, 0.55*D, 0.3))
class Bloom(Story):
    def load(self, sc, f):
        im = super().load(sc, f)
        if sc == 1: return im
        im = im.astype(np.float32)
        br = np.clip(im - 150, 0, 255); br[..., 0] *= 0.5   # warm glow (BGR: damp blue)
        g = cv2.GaussianBlur(br, (0, 0), 18)*1.0 + cv2.GaussianBlur(br, (0, 0), 55)*0.9
        return np.clip(im + g, 0, 255).astype(np.uint8)
S = Bloom("/home/claude/earth", [110, 70, 80, 85, 80], SHOW, "Earth is closest to the Sun in January", ov)
S.GRADE = (1.3, 1.12)
if __name__ == "__main__": S.cli(sys.argv, "space")
