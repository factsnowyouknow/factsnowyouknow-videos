"""Reference style (Dec 2026): dark neon illustrated metaphors, bloom, gentle push-in,
word-by-word karaoke captions in the upper third with a boxed keyword."""
import math, re
import numpy as np, cv2
import cairocffi as cairo
import fx
from fx import *

fx.LEAD, fx.TAIL = 0.12, 0.28

def night(c, top="#0A0E24", bottom="#05060F", glow=None, gy=1100, gr=900):
    bg(c, top, bottom)
    if glow:
        g = cairo.RadialGradient(W / 2, gy, 0, W / 2, gy, gr)
        g.add_color_stop_rgba(0, *hx(glow, 0.55)); g.add_color_stop_rgba(1, *hx(glow, 0.0))
        c.set_source(g); c.paint()

def dust(c, t, seed=1, n=60, col="#FFFFFF", a=0.5):
    rng = np.random.default_rng(seed)
    for _ in range(n):
        x0, y0, sp, r = rng.random() * W, rng.random() * H, 10 + rng.random() * 30, 1 + rng.random() * 3
        y = (y0 - sp * t) % H
        circle(c, x0 + math.sin(t + x0) * 8, y, r, fill=col, a=a * (0.4 + 0.6 * rng.random()))

def word_times(line, start, dur):
    words = line.split()
    w = [len(x) + 1 + (6 if x.endswith("...") else 3 if x[-1] in ".:?!" else 2 if x[-1] == "," else 0) for x in words]
    tot = sum(w); out = []; t = start
    for x, k in zip(words, w):
        d = dur * k / tot; out.append((t, t + d, x)); t += d
    return out

def karaoke(c, t, words, key, y=430, size=50, maxw=880):
    key = re.sub(r"[^\w']", "", key.lower())
    """Show the current window of words (≤2 lines), spoken dim, current bold, keyword boxed."""
    if t < words[0][0]: return
    # split into windows of ~6 words
    wins = []; cur = []
    for wt in words:
        cur.append(wt)
        if len(cur) >= 6 or wt[2][-1] in ".:?!": wins.append(cur); cur = []
    if cur: wins.append(cur)
    win = wins[-1]
    for wn in wins:
        if t < wn[-1][1]: win = wn; break
    # layout into lines
    lines = [[]]; lw = 0; sp = size * 0.3
    for wt in win:
        ww = tw(c, wt[2], size, "Inter")
        if lw + ww > maxw and lines[-1]: lines.append([]); lw = 0
        lines[-1].append((wt, ww)); lw += ww + sp
    for li, ln in enumerate(lines):
        total = sum(ww for _, ww in ln) + sp * (len(ln) - 1)
        x = W / 2 - total / 2; yy = y + li * size * 1.3
        for (s, e, word), ww in ln:
            if t < s: x += ww + sp; continue
            clean = re.sub(r"[^\w']", "", word).lower()
            is_key = clean == key
            current = s <= t < e
            if is_key:
                p = ease((t - s) / 0.15)
                rrect(c, x - 10, yy - size * 0.72, ww + 20, size * 1.4, 6, fill="#1E3A8A", a=0.45 * p)
                rrect(c, x - 10, yy - size * 0.72, ww + 20, size * 1.4, 6, stroke="#5B8CFF", lw=3, a=p)
                for (cx, cy) in ((x - 10, yy - size * 0.72), (x + ww + 10, yy + size * 0.68)):
                    rrect(c, cx - 5, cy - 5, 10, 10, 2, fill="#FFFFFF", stroke="#5B8CFF", lw=2, a=p)
                text(c, word, x + ww / 2, yy, size, "#FFFFFF", 1, face="Inter Black")
            elif current:
                text(c, word, x + ww / 2, yy, size, "#FFFFFF", 1, face="Inter Black")
            else:
                text(c, word, x + ww / 2, yy, size, "#C9CCE0", 0.7, face="Inter")
            x += ww + sp

def bloom(surface, strength=0.9, thresh=110):
    buf = np.ndarray((H, W, 4), np.uint8, surface.get_data())
    small = cv2.resize(buf[:, :, :3], (W // 4, H // 4), interpolation=cv2.INTER_AREA)
    small = cv2.subtract(small, np.full_like(small, thresh))
    small = cv2.GaussianBlur(small, (0, 0), 9)
    big = cv2.resize(small, (W, H), interpolation=cv2.INTER_LINEAR)
    buf[:, :, :3] = cv2.addWeighted(buf[:, :, :3], 1.0, big, strength * 2.2, 0)

_VIG = None
def vignette(surface):
    global _VIG
    if _VIG is None:
        yy, xx = np.mgrid[0:H, 0:W]
        r = np.sqrt(((xx - W / 2) / (W * 0.7)) ** 2 + ((yy - H / 2) / (H * 0.6)) ** 2)
        _VIG = (np.clip(1.1 - 0.6 * r ** 2, 0.35, 1) * 255).astype(np.uint8)
    buf = np.ndarray((H, W, 4), np.uint8, surface.get_data())
    for k in range(3): buf[:, :, k] = cv2.multiply(buf[:, :, k], _VIG, scale=1 / 255)

class NeoVideo(Video):
    def __init__(self, name, scenes, keys, music="space"):
        super().__init__(name, scenes, music)
        lines = open(f"{self.base}/lines.txt").read().strip().split("\n")
        self.words = [word_times(l, fx.LEAD, v) for l, v in zip(lines, self.vo)]
        self.keys = keys

    def frame(self, i, t):
        D = self.dur[i]
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
        z = 1 + 0.035 * clamp(t / D)
        c.save(); fx.safe(c, "neo", (0.016, 0.02, 0.06)); c.translate(W / 2, H * 0.55); c.scale(z, z); c.translate(-W / 2, -H * 0.55)
        self.scenes[i](c, t, D)
        c.restore()
        s.flush(); bloom(s); vignette(s); s.mark_dirty()
        c = cairo.Context(s)
        g = cairo.LinearGradient(0, 250, 0, 700)
        g.add_color_stop_rgba(0, 0, 0, 0, 0.0); g.add_color_stop_rgba(0.4, 0, 0, 0, 0.35); g.add_color_stop_rgba(1, 0, 0, 0, 0)
        c.rectangle(0, 250, W, 450); c.set_source(g); c.fill()
        karaoke(c, t, self.words[i], self.keys[i])
        fade = min(clamp(t / 0.12), clamp((D - t) / 0.1))
        if fade < 1: c.set_source_rgba(0, 0, 0, 1 - fade); c.paint()
        watermark(c)
        s.flush()
        return s
