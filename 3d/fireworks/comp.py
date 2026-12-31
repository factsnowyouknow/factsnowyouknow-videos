import sys; sys.path.insert(0, "/home/claude")
from compkit import *
SHOW = ["Every color in a firework comes from a METAL!", "Red? That's strontium.", "Green comes from barium",
        "And blue? Copper! Experts say it's the HARDEST color to make", "Yellow? Sodium, the same stuff in your table salt!", "So last night, when you looked up, remember?"]
EL = {1: ("Sr", "STRONTIUM", "#FF3B3B"), 2: ("Ba", "BARIUM", "#33E05A"), 3: ("Cu", "COPPER", "#3B7BFF"), 4: ("Na", "SODIUM", "#FFC21F")}
def tile(c, sym, name, col, p):
    if p <= 0: return
    c.save(); c.translate(W/2, 400); c.scale(p, p)
    w, h, r = 300, 300, 36
    r_, g_, b_ = int(col[1:3], 16)/255, int(col[3:5], 16)/255, int(col[5:7], 16)/255
    c.new_path(); c.arc(-w/2 + r, -h/2 + r, r, 3.1416, 4.712); c.arc(w/2 - r, -h/2 + r, r, 4.712, 0); c.arc(w/2 - r, h/2 - r, r, 0, 1.5708); c.arc(-w/2 + r, h/2 - r, r, 1.5708, 3.1416); c.close_path()
    c.set_source_rgba(0.04, 0.04, 0.1, 0.78); c.fill_preserve(); c.set_line_width(10); c.set_source_rgb(r_, g_, b_); c.stroke()
    c.restore()
    fx.text(c, sym, W/2, 380, 170*p, col, 1, outline=(8, "#050510"))
    fx.text(c, name, W/2, 505, 52*p, "#ffffff", 1)
def ov(c, sc, t):
    if sc == 0:
        emo.emoji(c, "1f9ea", W/2, 360, 170*fx.pop(t, 0.5, 0.3))
        if t > 1.9: fx.text(c, "METAL!", W/2, 560, 170, "#FFD54A", 1, outline=(14, "#2a1a00"), scale=fx.pop(t, 1.9, 0.3))
    if sc == 5: emo.emoji(c, "1f9ea", W/2, 360, 170)
    if sc in EL:
        sym, name, col = EL[sc]; tile(c, sym, name, col, fx.pop(t, 0.45, 0.3))
    if sc == 3: fx.text(c, "HARDEST", W/2, 640, 120, "#3B7BFF", 1, outline=(12, "#050520"), scale=fx.pop(t, 1.9, 0.3))
    if sc == 4: emo.emoji(c, "1f9c2", 830, 640, 140*fx.pop(t, 1.4, 0.3))
class FW(Story):
    def load(self, sc, f):   # bloom: glow around the bright sparks
        im = super().load(sc, f).astype(np.float32)
        br = np.clip(im - 120, 0, 255); g = cv2.GaussianBlur(br, (0, 0), 14) * 1.1 + cv2.GaussianBlur(br, (0, 0), 40) * 0.8
        return np.clip(im + g, 0, 255).astype(np.uint8)
S = FW("/home/claude/fireworks", [100, 70, 70, 100, 90], SHOW, "Every firework color is a metal", ov)
S.GRADE = (1.25, 1.15)
if __name__ == "__main__": S.cli(sys.argv, "space")
