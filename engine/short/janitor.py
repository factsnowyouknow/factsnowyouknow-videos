import sys
sys.path.insert(0, "/home/claude/facts/short"); sys.path.insert(0, "/home/claude/facts/m25")
from mt import *
from emo import emoji
from emojiwrap import fetch
fx.LEAD, fx.TAIL = 0.03, 0.12
EXTRA = [0.5, 0.45, 0.35, 0.4, 0.6]
for cp in ("1f9f9", "26fd", "1f697", "1f9f7", "1f4c8", "1f3e5", "1f4da", "1f92b", "1f4b0"): fetch(cp)

def em(c, cp, x, y, s, t, t0):
    emoji(c, cp, x, y, s * min(1, pop(t, t0, 0.3) + 0.01))

def j0(c, t, D):
    stage(c, t); spot(c, W / 2, 1.0)
    prof(c, W / 2, 1.4, 1.0, hat=False)
    em(c, "1f9f9", W / 2 + 230, FY - 230, 300, t, 0.0)
    em(c, "1f92b", W / 2, FY - 300 * 1.4 - 5, 135, t, 0.25)
    slam(c, t, -0.2, "$8,000,000", 450, 132, GR)
    sign(c, W / 2, 640, "JANITOR", prog(t, 0.3, 0.3), size=58)

def j1(c, t, D):
    stage(c, t)
    for k, (cp, lab, t0) in enumerate((("26fd", "GAS", 0.0), ("1f9f9", "FLOORS", 0.45))):
        x = 300 + k * 480; spot(c, x, 0.9 if t >= t0 else 0.15, w0=50, w1=200)
        p = pop(t, t0, 0.3)
        if p > 0:
            emoji(c, cp, x, FY - 190, 300 * p)
            text(c, lab, x, FY + 85, 64, WH, 1, face="Inter Black")
    slam(c, t, 0.9, "HUMBLE JOBS", 640, 120, WH)

def j2(c, t, D):
    stage(c, t)
    for k, (cp, lab, t0) in enumerate((("1f697", "USED CAR", 0.0), ("1f9f7", "SAFETY PINS", 0.9))):
        x = 290 + k * 500; spot(c, x, 0.9 if t >= t0 else 0.15, w0=50, w1=210)
        p = pop(t, t0, 0.3)
        if p > 0:
            emoji(c, cp, x, FY - 190, 290 * p)
            text(c, lab, x, FY + 85, 58, WH, 1, face="Inter Black")
    if t >= 1.2: slam(c, t, 1.2, "NO FLEX", 640, 120, WH)

def j3(c, t, D):
    stage(c, t); spot(c, W / 2, 1.0, w1=380)
    tower(c, W / 2 - 290, FY, 12, 34, 30, 12, n=408 * ease(clamp(t / (D * 0.85))))
    em(c, "1f4c8", W / 2 + 270, 790, 180, t, 0.2)
    slam(c, t, 0.9, "NEVER SOLD", 520, 120, GR)

def j4(c, t, D):
    stage(c, t)
    for k, (cp, lab, val, t0) in enumerate((("1f3e5", "HOSPITAL", "$4.8M", 0.15), ("1f4da", "LIBRARY", "$1.2M", 0.75))):
        x = 290 + k * 500; spot(c, x, 0.9 if t >= t0 else 0.15, w0=50, w1=210)
        p = pop(t, t0, 0.3)
        if p > 0:
            emoji(c, cp, x, FY - 190, 290 * p)
            text(c, lab, x, FY + 85, 58, WH, 1, face="Inter Black")
            text(c, val, x, FY - 400, 84, GR, p, face="Inter Black", outline=(10, "#000000"))
    flash(c, t, 0.15, 0.4)
    slam(c, t, D - 1.0, "QUIET WEALTH", 500, 112, WH)

class JV(MV):
    def __init__(self):
        scenes = [(j0, static()), (j1, static()), (j2, static()), (j3, pushin(1.08)), (j4, static()), follow_scene]
        self.sc = scenes; self.drop = None; self.bpm = 100
        self._hits = lambda d: {0: [0.05], 1: [0.0, 0.45, 0.9], 2: [0.0, 0.9, 1.2], 3: [0.9], 4: [0.15, 0.75, d[4] - 1.0]}
        self._ev = lambda d: [(3, 0.1, f"riser{d[3]:.2f}", 0.9), (4, 0.15, "ding", 0.7)]
        Video.__init__(self, "short/janitor", [s for s, _ in scenes], "dark")
        self.dur = [round((d + e) * FPS) / FPS for d, e in zip(self.dur, EXTRA + [0.4])]
        lines = open(f"{self.base}/lines.txt").read().strip().split("\n")
        self.keys = ["million", "floors", "pinned", "stocks", "million", "follow"]
        self.words = [word_times(l, fx.LEAD, v) for l, v in zip(lines, self.vo)]

V = JV()
if __name__ == "__main__": main(V, "A janitor quietly saved 8 million")
