"""Animated fun-facts engine: cairo drawing, kinetic captions, watermark, VO + original music."""
import math, os, subprocess, sys, json
import numpy as np
import soundfile as sf
import cairocffi as cairo

W, H, FPS = 1080, 1920, 30
LEAD, TAIL = 0.15, 0.32
ROOT = "/home/claude/facts"
# Safe zone for TikTok / Reels / Shorts UI: scenes are drawn scaled by SAFE_S around (W/2, SAFE_Y).
SAFE_NEO = (0.80, 120)
SAFE_MONEY = (0.88, 120)
def safe(c, kind, bg):
    s, ay = SAFE_NEO if kind == "neo" else SAFE_MONEY
    c.set_source_rgb(*bg); c.paint()
    c.translate(W / 2, ay); c.scale(s, s); c.translate(-W / 2, -ay)

# ---------- timing ----------
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease(x): x = clamp(x); return 1 - (1 - x) ** 3
def eio(x): x = clamp(x); return x * x * (3 - 2 * x)
def prog(t, s, l=0.35): return ease((t - s) / l)
def pop(t, s, l=0.35):
    x = clamp((t - s) / l)
    if x <= 0: return 0.0
    return ease(x) * (1 + 0.18 * math.sin(math.pi * x))
def lerp(a, b, u): return a + (b - a) * u

# ---------- colour ----------
def hx(h, a=1.0):
    h = h.lstrip("#"); return (int(h[0:2], 16) / 255, int(h[2:4], 16) / 255, int(h[4:6], 16) / 255, a)
def src(c, col, a=None):
    if isinstance(col, str): col = hx(col)
    if a is not None: col = (col[0], col[1], col[2], col[3] * a if len(col) > 3 else a)
    c.set_source_rgba(*col)

# ---------- primitives ----------
def bg(c, top, bottom):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *hx(top)); g.add_color_stop_rgba(1, *hx(bottom))
    c.set_source(g); c.paint()

def circle(c, x, y, r, fill=None, stroke=None, lw=6, a=1.0):
    if r <= 0 or a <= 0: return
    c.new_path(); c.arc(x, y, r, 0, 2 * math.pi)
    if fill: src(c, fill, a); c.fill_preserve() if stroke else c.fill()
    if stroke: src(c, stroke, a); c.set_line_width(lw); c.stroke()

def ellipse(c, x, y, rx, ry, fill=None, stroke=None, lw=6, a=1.0, rot=0):
    if rx <= 0 or ry <= 0 or a <= 0: return
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(rx, ry); c.new_path(); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    if fill: src(c, fill, a); c.fill_preserve() if stroke else c.fill()
    if stroke: src(c, stroke, a); c.set_line_width(lw); c.stroke()

def rrect(c, x, y, w, h, r, fill=None, stroke=None, lw=6, a=1.0):
    if w <= 0 or h <= 0 or a <= 0: return
    r = min(r, w / 2, h / 2)
    c.new_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); c.close_path()
    if fill: src(c, fill, a); c.fill_preserve() if stroke else c.fill()
    if stroke: src(c, stroke, a); c.set_line_width(lw); c.stroke()

def poly(c, pts, fill=None, stroke=None, lw=6, a=1.0, close=True):
    if a <= 0 or len(pts) < 2: return
    c.new_path(); c.move_to(*pts[0])
    for p in pts[1:]: c.line_to(*p)
    if close: c.close_path()
    if fill: src(c, fill, a); c.fill_preserve() if stroke else c.fill()
    if stroke:
        src(c, stroke, a); c.set_line_width(lw); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    c.new_path()

def line(c, x1, y1, x2, y2, col, lw=6, a=1.0, dash=None):
    if a <= 0: return
    src(c, col, a); c.set_line_width(lw); c.set_line_cap(cairo.LINE_CAP_ROUND)
    if dash: c.set_dash(dash)
    c.move_to(x1, y1); c.line_to(x2, y2); c.stroke(); c.set_dash([])

def curve(c, pts, col, lw=6, a=1.0):
    poly(c, pts, stroke=col, lw=lw, a=a, close=False)

# ---------- text ----------
def font(c, size, face="Inter Black"):
    c.select_font_face(face, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)

def tw(c, s, size, face="Inter Black"):
    font(c, size, face); e = c.text_extents(s); return e[4]

def text(c, s, x, y, size, col="#ffffff", a=1.0, face="Inter Black", align="c", outline=None, scale=1.0):
    if a <= 0 or scale <= 0: return
    c.save(); c.translate(x, y); c.scale(scale, scale)
    font(c, size, face); e = c.text_extents(s)
    ox = {"c": -e[4] / 2, "l": 0, "r": -e[4]}[align]
    oy = size * 0.36
    c.move_to(ox, oy); c.text_path(s)
    if outline:
        src(c, outline[1], a); c.set_line_width(outline[0]); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve()
    src(c, col, a); c.fill(); c.restore()

def wrap(c, s, size, maxw, face="Inter Black"):
    words = s.split(); lines = []; cur = ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if tw(c, t, size, face) <= maxw or not cur: cur = t
        else: lines.append(cur); cur = w_
    if cur: lines.append(cur)
    return lines

def caption(c, s, t, start, y=360, size=84, col="#ffffff", hl=None, out="#111111", maxw=920):
    """Big kinetic on-screen text. hl: word to colour as highlight."""
    p = pop(t, start, 0.32)
    if p <= 0: return
    lines = wrap(c, s, size, maxw)
    lh = size * 1.12
    y0 = y - (len(lines) - 1) * lh / 2
    for k, ln in enumerate(lines):
        if hl and hl[0] in ln:
            # draw word-by-word to colour the highlighted word
            words = ln.split(" "); sp_ = size * 0.28
            full = sum(tw(c, wd, size) for wd in words) + sp_ * (len(words) - 1); x = W / 2 - full * p / 2
            for wd in words:
                ww = tw(c, wd, size)
                colw = hl[1] if hl[0] in wd else col
                text(c, wd, x + ww * p / 2, y0 + k * lh, size, colw, 1, align="c", outline=(14, out), scale=p)
                x += (ww + sp_) * p
        else:
            text(c, ln, W / 2, y0 + k * lh, size, col, 1, outline=(14, out), scale=p)

def label(c, s, x, y, size=40, col="#ffffff", a=1.0, bgcol="#111111", pad=22, face="Inter Black"):
    if a <= 0: return
    w_ = tw(c, s, size, face)
    rrect(c, x - w_ / 2 - pad, y - size * 0.75, w_ + 2 * pad, size * 1.5, size * 0.4, fill=bgcol, a=a)
    text(c, s, x, y, size, col, a, face)

def watermark(c):
    text(c, "@factsnowyouknow", W / 2, H / 2, 44, "#ffffff", 0.33, face="Inter")

def counter(t, s, l, v0, v1): return v0 + (v1 - v0) * ease((t - s) / l)

# ---------- map ----------
_GEO = None
def geo():
    global _GEO
    if _GEO is None:
        d = json.load(open(f"{ROOT}/data/ne50.geojson")); _GEO = {}
        for f in d["features"]:
            p = f["properties"]; key = p.get("ADM0_A3")
            g = f["geometry"]
            polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
            _GEO[key] = polys
    return _GEO

class Proj:
    def __init__(self, lon0, lon1, lat0, lat1, x0, y0, w, h):
        self.lon0, self.lon1, self.lat0, self.lat1 = lon0, lon1, lat0, lat1
        k = math.cos(math.radians((lat0 + lat1) / 2))
        sx = w / ((lon1 - lon0) * k); sy = h / (lat1 - lat0); s = min(sx, sy)
        self.s, self.k = s, k
        self.cx = x0 + w / 2; self.cy = y0 + h / 2
        self.clon = (lon0 + lon1) / 2; self.clat = (lat0 + lat1) / 2
    def __call__(self, lon, lat):
        return (self.cx + (lon - self.clon) * self.k * self.s, self.cy - (lat - self.clat) * self.s)

def country(c, code, pr, fill, stroke="#111111", lw=3, a=1.0):
    polys = geo().get(code, [])
    for poly_ in polys:
        c.new_path()
        for ring in poly_:
            for i, (lo, la) in enumerate(ring):
                x, y = pr(lo, la)
                (c.move_to if i == 0 else c.line_to)(x, y)
            c.close_path()
        c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
        if fill: src(c, fill, a); c.fill_preserve()
        if stroke: src(c, stroke, a); c.set_line_width(lw); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
        c.new_path()

def countries_near(pr, pad=2):
    out = []
    for k, polys in geo().items():
        for poly_ in polys:
            ring = poly_[0]
            if any(pr.lon0 - pad <= lo <= pr.lon1 + pad and pr.lat0 - pad <= la <= pr.lat1 + pad for lo, la in ring[::5]):
                out.append(k); break
    return out

# ---------- common icons ----------
def person(c, x, y, s=1.0, col="#ffffff", a=1.0, arm=0.0, leg=0.0):
    """Simple rounded figure, feet at y."""
    lw = 16 * s
    hy = y - 210 * s
    circle(c, x, hy, 34 * s, fill=col, a=a)
    line(c, x, hy + 40 * s, x, y - 90 * s, col, lw, a)
    line(c, x, hy + 70 * s, x - 55 * s, hy + 70 * s + 70 * s * math.cos(arm) , col, lw, a)
    line(c, x, hy + 70 * s, x + 55 * s, hy + 70 * s + 70 * s * math.cos(arm + 1.2), col, lw, a)
    line(c, x, y - 90 * s, x - 40 * s * math.cos(leg) - 10 * s, y, col, lw, a)
    line(c, x, y - 90 * s, x + 40 * s * math.cos(leg) + 10 * s, y, col, lw, a)

def sun(c, x, y, r, a=1.0, t=0, col="#FFC93C"):
    for k in range(12):
        ang = k * math.pi / 6 + t * 0.3
        line(c, x + math.cos(ang) * r * 1.25, y + math.sin(ang) * r * 1.25, x + math.cos(ang) * r * 1.55, y + math.sin(ang) * r * 1.55, col, r * 0.12, a)
    circle(c, x, y, r, fill=col, a=a)

def earth(c, x, y, r, a=1.0):
    circle(c, x, y, r, fill="#2E86DE", a=a)
    c.save(); c.new_path(); c.arc(x, y, r, 0, 2 * math.pi); c.clip()
    for (dx, dy, rx, ry) in [(-0.35, -0.3, 0.38, 0.25), (0.3, 0.1, 0.32, 0.42), (-0.2, 0.45, 0.25, 0.15)]:
        ellipse(c, x + dx * r, y + dy * r, rx * r, ry * r, fill="#3CB371", a=a)
    c.restore()

def moon(c, x, y, r, a=1.0):
    circle(c, x, y, r, fill="#D9D9D9", a=a)
    for (dx, dy, rr) in [(-0.3, -0.2, 0.18), (0.25, 0.25, 0.12), (0.2, -0.35, 0.09), (-0.1, 0.4, 0.1)]:
        circle(c, x + dx * r, y + dy * r, rr * r, fill="#BDBDBD", a=a)

def stars(c, seed=3, n=90, a=1.0, t=0):
    rng = np.random.default_rng(seed)
    pts = rng.random((n, 3))
    for (px, py, ps) in pts:
        tw_ = 0.6 + 0.4 * math.sin(t * 2 + px * 20)
        circle(c, px * W, py * H, 1.5 + ps * 3, fill="#ffffff", a=a * tw_)

def car(c, x, y, s=1.0, col="#E74C3C", a=1.0):
    rrect(c, x - 130 * s, y - 70 * s, 260 * s, 70 * s, 22 * s, fill=col, a=a)
    poly(c, [(x - 70 * s, y - 70 * s), (x - 40 * s, y - 120 * s), (x + 50 * s, y - 120 * s), (x + 85 * s, y - 70 * s)], fill=col, a=a)
    poly(c, [(x - 55 * s, y - 75 * s), (x - 33 * s, y - 110 * s), (x + 5 * s, y - 110 * s), (x + 5 * s, y - 75 * s)], fill="#BEE3F8", a=a)
    poly(c, [(x + 15 * s, y - 75 * s), (x + 15 * s, y - 110 * s), (x + 45 * s, y - 110 * s), (x + 70 * s, y - 75 * s)], fill="#BEE3F8", a=a)
    for dx in (-75, 75): circle(c, x + dx * s, y, 32 * s, fill="#222222", a=a); circle(c, x + dx * s, y, 13 * s, fill="#BBBBBB", a=a)

def flag_es(c, x, y, w, a=1.0):
    h = w * 2 / 3
    rrect(c, x - w / 2, y - h / 2, w, h, 6, fill="#C60B1E", a=a); c.rectangle(x - w / 2, y - h / 4, w, h / 2); src(c, "#FFC400", a); c.fill()
def flag_fr(c, x, y, w, a=1.0):
    h = w * 2 / 3
    for k, col in enumerate(["#0055A4", "#FFFFFF", "#EF4135"]):
        c.rectangle(x - w / 2 + k * w / 3, y - h / 2, w / 3 + 1, h); src(c, col, a); c.fill()
def flag_be(c, x, y, w, a=1.0):
    h = w * 2 / 3
    for k, col in enumerate(["#111111", "#FDDA24", "#EF3340"]):
        c.rectangle(x - w / 2 + k * w / 3, y - h / 2, w / 3 + 1, h); src(c, col, a); c.fill()
def flag_nl(c, x, y, w, a=1.0):
    h = w * 2 / 3
    for k, col in enumerate(["#AE1C28", "#FFFFFF", "#21468B"]):
        c.rectangle(x - w / 2, y - h / 2 + k * h / 3, w, h / 3 + 1); src(c, col, a); c.fill()
def flag_us(c, x, y, w, a=1.0):
    h = w * 0.53
    for k in range(13):
        c.rectangle(x - w / 2, y - h / 2 + k * h / 13, w, h / 13 + 0.5); src(c, "#B22234" if k % 2 == 0 else "#FFFFFF", a); c.fill()
    c.rectangle(x - w / 2, y - h / 2, w * 0.4, h * 7 / 13); src(c, "#3C3B6E", a); c.fill()
def flag_ca(c, x, y, w, a=1.0):
    h = w / 2
    c.rectangle(x - w / 2, y - h / 2, w, h); src(c, "#FFFFFF", a); c.fill()
    for dx in (-w / 2, w / 4): c.rectangle(x + dx, y - h / 2, w / 4, h); src(c, "#D52B1E", a); c.fill()
    poly(c, [(x, y - h * 0.32), (x + h * 0.12, y - h * 0.05), (x + h * 0.3, y - h * 0.1), (x + h * 0.15, y + h * 0.12), (x + h * 0.05, y + h * 0.1), (x + h * 0.03, y + h * 0.32), (x - h * 0.03, y + h * 0.32), (x - h * 0.05, y + h * 0.1), (x - h * 0.15, y + h * 0.12), (x - h * 0.3, y - h * 0.1), (x - h * 0.12, y - h * 0.05)], fill="#D52B1E", a=a)
def flag_bo(c, x, y, w, a=1.0):
    h = w * 2 / 3
    for k, col in enumerate(["#D52B1E", "#F9E300", "#007934"]):
        c.rectangle(x - w / 2, y - h / 2 + k * h / 3, w, h / 3 + 1); src(c, col, a); c.fill()

def follow_scene(c, t, D, top="#111111", bottom="#333333", accent="#FFD93D"):
    bg(c, top, bottom)
    p = pop(t, 0.05, 0.4)
    rrect(c, W / 2 - 330 * p, 820 - 90 * p, 660 * p, 180 * p, 90 * p, fill=accent, a=1 if p > 0 else 0)
    if p > 0.3: text(c, "FOLLOW", W / 2, 820, 90 * min(1, p), "#111111")
    text(c, "for more facts like this", W / 2, 1010, 46, "#ffffff", prog(t, 0.3), face="Inter")

# ---------- video ----------
class Video:
    def __init__(self, name, scenes, music="bright", subs=None):
        self.name = name; self.base = f"{ROOT}/{name}"; self.scenes = scenes; self.music = music
        self.vo = [sf.info(f"{self.base}/vo/{i}.wav").duration for i in range(len(scenes))]
        self.dur = [round((LEAD + v + TAIL) * FPS) / FPS for v in self.vo]

    def frame(self, i, t):
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
        self.scenes[i](c, t, self.dur[i])
        D = self.dur[i]
        fade = min(clamp(t / 0.12), clamp((D - t) / 0.1))
        if fade < 1:
            c.set_source_rgba(0, 0, 0, 1 - fade); c.paint()
        watermark(c)
        s.flush()
        return s

    def render(self, i):
        D = self.dur[i]; n = int(round(D * FPS))
        out = f"{self.base}/sc{i}.tmp.mp4"
        ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}",
                               "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-profile:v", "high",
                               "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
        for f in range(n):
            s = self.frame(i, f / FPS)
            ff.stdin.write(bytes(s.get_data()))
        ff.stdin.close(); ff.wait()
        if ff.returncode == 0: os.rename(out, f"{self.base}/sc{i}.mp4")

    def still(self, i, frac=0.8, path=None):
        s = self.frame(i, self.dur[i] * frac); s.write_to_png(path or f"{self.base}/still{i}.png")

    def stills(self, frac=0.8):
        from PIL import Image
        ims = []
        for i in range(len(self.scenes)):
            p = f"/tmp/{self.name.replace('/', '_')}_s{i}.png"; self.still(i, frac, p); ims.append(Image.open(p).convert("RGB").resize((270, 480)))
        sheet = Image.new("RGB", (270 * len(ims), 480))
        for k, im in enumerate(ims): sheet.paste(im, (k * 270, 0))
        sheet.save(f"{self.base}/stills.jpg", quality=85)

    def audio(self):
        SR = 44100; total = sum(self.dur); N = int(total * SR) + SR
        vo = np.zeros(N); t0 = 0
        for i, d in enumerate(self.dur):
            a, sr = sf.read(f"{self.base}/vo/{i}.wav")
            if a.ndim > 1: a = a.mean(1)
            x = np.interp(np.arange(0, len(a), sr / SR), np.arange(len(a)), a)
            s = int((t0 + LEAD) * SR); vo[s:s + len(x)] += x[:N - s]; t0 += d
        vo = vo / np.abs(vo).max() * 0.9
        t = np.arange(N) / SR
        hz = lambda m: 440 * 2 ** ((m - 69) / 12)
        if self.music == "dark":
            bpm, chords, bass = 92, [[57, 60, 64], [53, 57, 60], [52, 55, 59], [52, 56, 59]], [45, 41, 40, 40]
        elif self.music == "space":
            bpm, chords, bass = 84, [[60, 64, 67, 71], [57, 60, 64, 67], [53, 57, 60, 64], [55, 59, 62, 66]], [48, 45, 41, 43]
        else:
            bpm, chords, bass = 112, [[60, 64, 67], [55, 59, 62], [57, 60, 64], [53, 57, 60]], [48, 43, 45, 41]
        beat = 60 / bpm; bar = beat * 4
        mus = np.zeros(N)
        rng = np.random.default_rng(7)
        for b in range(int(total / bar) + 2):
            ci = b % 4; s = int(b * bar * SR); e = min(N, int((b + 1) * bar * SR))
            if s >= N: break
            tt = t[s:e] - t[s]
            env = np.minimum(1, tt / 0.25) * np.minimum(1, (bar - tt) / 0.25)
            mus[s:e] += 0.035 * sum(np.sin(2 * np.pi * hz(m) * tt) + 0.4 * np.sin(2 * np.pi * hz(m) * 1.004 * tt + 1) for m in chords[ci]) * env
            mus[s:e] += 0.11 * np.sin(2 * np.pi * hz(bass[ci]) * tt) * env
            steps = 8 if self.music != "space" else 4
            for k in range(steps):
                ps = s + int(k * bar / steps * SR); pe = min(N, ps + int(0.35 * SR))
                if ps >= N: break
                tp = np.arange(pe - ps) / SR
                m = chords[ci][[0, 1, 2, 1, 2, 0, 1, 2][k % 8] % len(chords[ci])] + 12
                mus[ps:pe] += 0.04 * (np.sin(2 * np.pi * hz(m) * tp) + 0.25 * np.sin(4 * np.pi * hz(m) * tp)) * np.exp(-tp * 9)
            if self.music != "space":
                for k in range(4):
                    ks = s + int(k * beat * SR); ke = min(N, ks + int(0.22 * SR))
                    if ks >= N: break
                    tk = np.arange(ke - ks) / SR; f = 52 + 75 * np.exp(-tk * 32)
                    mus[ks:ke] += 0.2 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tk * 15)
                for k in range(8):
                    hs = s + int((k + 0.5) * beat / 2 * SR); he = min(N, hs + int(0.04 * SR))
                    if hs >= N: break
                    mus[hs:he] += 0.018 * rng.standard_normal(he - hs) * np.exp(-np.arange(he - hs) / SR * 90)
        mus /= np.abs(mus).max()
        envv = np.convolve(np.abs(vo), np.ones(4410) / 4410, mode="same")
        duck = 1 - 0.45 * np.clip(envv / 0.05, 0, 1)
        fade = np.minimum(1, t / 0.3) * np.clip((total - t) / 0.8, 0, 1)
        mix = (vo + 0.30 * mus * duck * fade)[:int(total * SR)]
        mix = mix / np.abs(mix).max() * 0.95
        sf.write(f"{self.base}/mix.wav", np.stack([mix, mix], 1), SR)

    def assemble(self, title):
        b = self.base
        with open(f"{b}/list.txt", "w") as fl:
            for i in range(len(self.scenes)): fl.write(f"file 'sc{i}.mp4'\n")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{b}/list.txt", "-c", "copy", f"{b}/v.mp4"], check=True)
        os.makedirs(f"{ROOT}/out", exist_ok=True)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{b}/v.mp4", "-i", f"{b}/mix.wav", "-map", "0:v", "-map", "1:a",
                        "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", f"{ROOT}/out/{title}.mp4"], check=True)

def main(v, title):
    a = sys.argv[1] if len(sys.argv) > 1 else "all"
    if a == "still": v.stills(float(sys.argv[2]) if len(sys.argv) > 2 else 0.8)
    elif a == "r":
        for i in map(int, sys.argv[2:]): v.render(i)
    elif a == "final": v.audio(); v.assemble(title)
    elif a == "all":
        n = len(v.scenes); half = (n + 1) // 2
        pid = os.fork()
        idx = range(0, half) if pid == 0 else range(half, n)
        for i in idx: v.render(i)
        if pid == 0: os._exit(0)
        os.waitpid(pid, 0)
        v.audio(); v.assemble(title)
