import sys; sys.path.insert(0, "/home/claude")
from compkit import *
SHOW = ["Right now, you're breathing mostly through ONE nostril", "Don't believe me? Check, which side feels easier?", "Your nose takes TURNS! One side swells up a little and the other does the work",
        "And every few hours they SWAP!", "Most people never notice, but now you will, because"]
def ov(c, sc, t):
    D = S.OUT[sc]/FPS
    if sc == 0: emo.emoji(c, "1f443", W/2, 330, 170*fx.pop(t, 0.35, 0.3))
    if sc == 4:
        k = 1 - fx.pop(t, D - 0.45, 0.35); emo.emoji(c, "1f440", W/2, 330, 170*fx.pop(t, 0.3, 0.3)*k)
    if sc == 1: emo.emoji(c, "1f914", W/2, 330, 170*fx.pop(t, 0.3, 0.3))
    if sc == 2: emo.emoji(c, "1f504", W/2, 260, 150*fx.pop(t, 0.3, 0.3))
    if sc == 3: emo.emoji(c, "23f0", 250, 300, 130*fx.pop(t, 0.2, 0.3))
class NoseStory(Story):
    def src_frame(self, sc, j):
        im = super().src_frame(sc, j)
        if sc in (2, 3):   # lift the tunnels above the caption line; bottom band = squeezed copy of the (plain) lower wall
            sh = 280; top = im[sh:]; bot = cv2.resize(im[H - 2*sh:], (W, sh), interpolation=cv2.INTER_AREA)
            im = np.vstack([top, bot]); y0 = H - sh
            band = im[y0 - 90:y0 + 90].astype(np.float32); im[y0 - 90:y0 + 90] = cv2.GaussianBlur(band, (1, 0), sigmaX=0.1, sigmaY=40).astype(np.uint8)
        return im
S = NoseStory("/home/claude/nose", [110, 75, 80, 80], SHOW, "You breathe through one nostril at a time", ov)
S.GRADE = (1.35, 1.15)
if __name__ == "__main__": S.cli(sys.argv, "bright")
