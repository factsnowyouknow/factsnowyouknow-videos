"""Generic 3D-story compositor: captions (2-3 words), emojis, overlays, watermark, seamless loop, audio."""
import sys, os, subprocess
sys.path.insert(0, "/home/claude/facts"); sys.path.insert(0, "/home/claude/facts/short")
import fx, emo, numpy as np, cairocffi as cairo, cv2, soundfile as sf
W, H, FPS = 1080, 1920, 30
class Story:
    def __init__(self, base, src, show, title, overlay=None):
        self.B, self.SRC, self.SHOW, self.title, self.overlay = base, src, show, title, overlay or (lambda c, sc, t: None)
        self.vod = [sf.info(f"{base}/vo/{i}.wav").duration for i in range(len(show))]
        self.OUT = [max(int(round((d + fx.LEAD + (0.12 if i == len(show) - 1 else 0.3)) * FPS)), 40) for i, d in enumerate(self.vod)]
        self.CAP = [self.chunks(l, d) for l, d in zip(show, self.vod)]
        y, x = np.mgrid[0:H, 0:W]; r = np.sqrt(((x - W/2)/(W*0.75))**2 + ((y - H*0.45)/(H*0.7))**2)
        self.VIG = np.clip(1 - 0.35*np.clip(r - 0.55, 0, 1)**1.5, 0, 1)[..., None].astype(np.float32)
    def chunks(self, line, dur):
        w = line.split(); groups = []; i = 0
        while i < len(w):
            n = 3 if len(" ".join(w[i:i+3])) <= 16 else 2
            if len(w) - i == 4: n = 2
            groups.append(" ".join(w[i:i+n])); i += n
        tot = sum(len(g) + 2 for g in groups); t = fx.LEAD; out = []
        for g in groups: d = dur*(len(g) + 2)/tot; out.append((t, t + d, g)); t += d
        return out
    def cap(self, c, t, sc):
        cs = self.CAP[sc]
        for k, (a, b, g) in enumerate(cs):
            if a <= t < (b if k < len(cs) - 1 else 99):
                p = fx.pop(t, a, 0.12); s = 0.9 + 0.1*p
                for dy in (7, 5): fx.text(c, g, W/2, 1290 + dy, 92, "#000000", 0.45, scale=s)
                fx.text(c, g, W/2, 1290, 92, "#ffffff", 1, outline=(10, "#101010"), scale=s)
    def load(self, sc, f):
        f = max(1, min(self.SRC[sc], f))
        im = cv2.imread(f"{self.B}/r{sc}/f_{f:04d}.png")
        sat, con = getattr(self, "GRADE", (1.0, 1.0))
        if (sat, con) != (1.0, 1.0):   # colour grade: Cycles+AgX renders come out pastel
            x = im.astype(np.float32)/255; g = x.mean(2, keepdims=True); x = (g + (x - g)*sat - 0.5)*con + 0.5
            im = (np.clip(x, 0, 1)*255).astype(np.uint8)
        im = cv2.resize(im, (W, H), interpolation=cv2.INTER_CUBIC)
        bl = cv2.GaussianBlur(im, (0, 0), 2.0); return cv2.addWeighted(im, 1.5, bl, -0.5, 0)
    def src_frame(self, sc, j):
        last = len(self.SHOW) - 1
        if sc == last: return self.load(0, self.OUT[last] - j + 1)   # opening shot backwards -> last frame == first frame
        n = self.SRC[sc]; x = 1 + (j - 1)*(n - 1)/max(1, self.OUT[sc] - 1); a = int(x); fr = x - a
        im = self.load(sc, a)
        if fr > 0.01 and a + 1 <= n: im = cv2.addWeighted(im, 1 - fr, self.load(sc, a + 1), fr, 0)
        return im
    def frame(self, sc, j):
        t = (j - 1)/FPS
        img = (self.src_frame(sc, j).astype(np.float32)*self.VIG).astype(np.uint8)
        bgra = cv2.cvtColor(img, cv2.COLOR_BGR2BGRA); s = cairo.ImageSurface.create_for_data(memoryview(bgra.reshape(-1)), cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
        self.overlay(c, sc, t); self.cap(c, t, sc); fx.watermark(c); s.flush()
        return cv2.cvtColor(bgra, cv2.COLOR_BGRA2RGB)
    def render(self, sc):
        out = f"{self.B}/sc{sc}.tmp.mp4"
        ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
            "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-profile:v", "high", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
        for j in range(1, self.OUT[sc] + 1): ff.stdin.write(self.frame(sc, j).tobytes())
        ff.stdin.close(); ff.wait()
        if ff.returncode == 0: os.rename(out, f"{self.B}/sc{sc}.mp4")
    def audio(self, music="space"):
        SR = 44100; dur = [o/FPS for o in self.OUT]; NT = int(sum(dur)*SR)
        class A: pass
        a = A(); a.dur = dur + [3.0]; a.base = f"/tmp/mus_{os.path.basename(self.B)}"; a.music = music
        os.makedirs(f"{a.base}/vo", exist_ok=True)
        for i in range(len(a.dur)): sf.write(f"{a.base}/vo/{i}.wav", np.zeros(2400), 24000)
        sf.write(f"{a.base}/vo/0.wav", np.r_[np.zeros(100), 0.001], 24000)
        fx.Video.audio(a); mus, _ = sf.read(f"{a.base}/mix.wav"); mus = mus[:, 0]; mus = mus/(np.abs(mus).max() + 1e-9)
        bed = mus[:NT].copy(); ov = mus[NT:NT + SR]; bed[:len(ov)] = bed[:len(ov)]*np.linspace(0, 1, len(ov)) + ov*np.linspace(1, 0, len(ov))
        vo = np.zeros(NT); t0 = 0
        for i, d in enumerate(dur):
            x, sr = sf.read(f"{self.B}/vo/{i}.wav"); x = np.interp(np.arange(0, len(x), sr/SR), np.arange(len(x)), x)
            s0 = int((t0 + fx.LEAD)*SR); vo[s0:s0 + len(x)] += x[:NT - s0]; t0 += d
        vo = vo/np.abs(vo).max()*0.9
        env = np.convolve(np.abs(vo), np.ones(4410)/4410, mode="same"); duck = 1 - 0.45*np.clip(env/0.05, 0, 1)
        mix = vo + 0.22*bed*duck; mix = mix/np.abs(mix).max()*0.95
        sf.write(f"{self.B}/mix.wav", np.stack([mix, mix], 1), SR)
    def final(self, music="space"):
        self.audio(music); n = len(self.SHOW)
        open(f"{self.B}/list.txt", "w").write("".join(f"file 'sc{i}.mp4'\n" for i in range(n)))
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{self.B}/list.txt", "-c", "copy", f"{self.B}/v.mp4"], check=True)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{self.B}/v.mp4", "-i", f"{self.B}/mix.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                        "-c:a", "aac", "-b:a", "192k", "-shortest", f"{self.B}/{self.title}.mp4"], check=True)
    def cli(self, argv, music="space"):
        cmd = argv[1]
        if cmd == "still":
            sc, j = int(argv[2]), int(argv[3]); cv2.imwrite(f"{self.B}/c{sc}_{j}.jpg", cv2.cvtColor(self.frame(sc, j), cv2.COLOR_RGB2BGR))
        elif cmd == "r":
            for sc in map(int, argv[2:]): self.render(sc)
        elif cmd == "final": self.final(music)
