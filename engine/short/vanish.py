import sys
sys.path.insert(0, "/home/claude/facts/short"); sys.path.insert(0, "/home/claude/facts/m25")
from mt import *
from emo import emoji
fx.LEAD, fx.TAIL = 0.03, 0.12
EXTRA = [0.6, 0.55, 0.65, 0.6, 0.7]

def v0(c, t, D):
    stage(c, t); spot(c, W / 2, 1.0 - 0.7 * prog(t, 0.5, 0.8))
    a = 1 - prog(t, 0.4, 0.8)
    prof(c, W / 2, 1.0, a, hat=False)
    prof(c, W / 2, 1.0, 0.8 * prog(t, 0.6, 0.6), dashed=True)
    slam(c, t, 0.0, "DISAPPEAR", 520, 120, WH)
    sign(c, W / 2, 780, "1 YEAR", prog(t, 0.5, 0.4), size=56)

def v1(c, t, D):
    stage(c, t); spot(c, W / 2, 0.5)
    prof(c, W / 2, 1.0, 0.7, dashed=True)
    for k, x in enumerate((140, 300, 780, 940)):
        prof(c, x, 0.55, 0.3 * (1 - prog(t, 0.6, 0.5)), hat=False, col="#9E9E9E")
    emoji(c, "1f92b", W / 2, 760, 200 * min(1, pop(t, 0.05, 0.3) + 0.01))
    if t < 0.75: slam(c, t, 0.0, "NO NOISE", 470, 110, WH)
    else: slam(c, t, 0.75, "NO EXCUSES", 470, 110, WH)

def v2(c, t, D):
    stage(c, t)
    items = (("1f4b0", "SAVE", 0.0), ("1f4da", "LEARN", 0.35), ("1f6e0-fe0f", "BUILD", 0.7))
    for k, (cp, lab, t0) in enumerate(items):
        x = 200 + k * 340; spot(c, x, 0.9 if t >= t0 else 0.2, w0=50, w1=170)
        p = pop(t, t0, 0.3)
        if p > 0:
            emoji(c, cp, x, FY - 140, 210 * p)
            text(c, lab, x, FY + 60, 52, GR if k == 2 else WH, 1, face="Inter Black")
    tower(c, W / 2 - 90, FY - 330, 6, 6, 26, 12, n=36 * prog(t, 0.6, 0.6), a=0.0)

def v3(c, t, D):
    stage(c, t); spot(c, W / 2, 0.35)
    prof(c, W / 2, 1.0, 0.5, dashed=True)
    for k, x in enumerate((150, 330, 750, 930)):
        prof(c, x, 0.6, 0.55, hat=False, col="#9E9E9E")
        emoji(c, "1f440", x, FY - 260 * 0.6 - 70, 80 * min(1, pop(t, 0.1 + k * 0.12, 0.25) + 0.01))
    text(c, "?", W / 2, 700, 160, WH, prog(t, 0.4) * (0.6 + 0.4 * math.sin(t * 6)), face="Inter Black")

def v4(c, t, D):
    stage(c, t)
    T = 0.25
    if t >= T: spot(c, W / 2, 1.0); spot(c, 830, 0.7)
    prof(c, W / 2 - 120, 1.0, prog(t, T, 0.25), hat=False, arms=0.0)
    tower(c, 700, FY, 10, 30, 22, 14, n=300 * ease(clamp((t - T) / (D - 0.9))))
    emoji(c, "1f60e", W / 2 - 120, FY - 300 - 40, 150 * min(1, pop(t, T + 0.2, 0.3) + 0.01))
    emoji(c, "1f4c8", 840, 640, 180 * min(1, pop(t, T + 0.6, 0.3) + 0.01))
    flash(c, t, T, 0.5)
    slam(c, t, D - 0.9, "RESULTS", 470, 130, GR)

class VS(MV):
    def __init__(self):
        scenes = [(v0, static()), (v1, static()), (v2, static()), (v3, pushin(1.1)), (v4, pullout(1.25, W / 2, 1100, 1.2)), follow_scene]
        self.sc = scenes; self.drop = None; self.bpm = 100
        self._hits = lambda d: {0: [0.0], 1: [0.0, 0.75], 2: [0.0, 0.35, 0.7], 4: [0.25, d[4] - 0.9]}
        self._ev = lambda d: [(3, 0.1, f"riser{d[3]:.2f}", 0.9), (4, d[4] - 0.9, "ding", 0.7)]
        Video.__init__(self, "short/vanish", [s for s, _ in scenes], "dark")
        self.dur = [round((d + e) * FPS) / FPS for d, e in zip(self.dur, EXTRA + [0.4])]
        lines = open(f"{self.base}/lines.txt").read().strip().split("\n")
        self.keys = ["disappear", "excuses", "build", "wonder", "results", "follow"]
        self.words = [word_times(l, fx.LEAD, v) for l, v in zip(lines, self.vo)]

V = VS()
if __name__ == "__main__": main(V, "Disappear for one year")
