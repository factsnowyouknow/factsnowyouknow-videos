import sys, math, os, subprocess, glob
sys.path.insert(0, "/home/claude/facts"); sys.path.insert(0, "/home/claude/facts/short")
import fx, emo, numpy as np, cairocffi as cairo, cv2, soundfile as sf
W, H, FPS = 1080, 1920, 30
D = [81, 78, 57, 48, 120, 75, 42]; B = "/home/claude/fox"
LINES = ["Foxes might hunt using Earth's magnetic field.", "Under deep snow, a fox can hear a mouse moving.",
         "It turns to face the north-east...", "and jumps.", "Jumps to the north-east catch prey about 73% of the time.",
         "In other directions? Only 18%.", "Follow for more."]
vod = [sf.info(f"{B}/vo/{i}.wav").duration for i in range(7)]
def chunks(line, dur):
    w = line.split(); groups = []; i = 0
    while i < len(w):
        n = 3 if len(" ".join(w[i:i+3])) <= 16 else 2
        if len(w) - i == 4: n = 2
        groups.append(" ".join(w[i:i+n])); i += n
    tot = sum(len(g) + 2 for g in groups); t = fx.LEAD; out = []
    for g in groups:
        d = dur * (len(g) + 2) / tot; out.append((t, t + d, g)); t += d
    return out
CAP = [chunks(l, d) for l, d in zip(LINES, vod)]
def cap(c, t, sc):
    for (a, b, g) in CAP[sc]:
        if a <= t < (b if (a, b, g) != CAP[sc][-1] else 99):
            p = fx.pop(t, a, 0.12); s = 0.9 + 0.1 * p
            for dx, dy in ((0, 7), (0, 5)):  # soft drop shadow
                fx.text(c, g, W/2 + dx, 1290 + dy, 92, "#000000", 0.45, scale=s)
            fx.text(c, g, W/2, 1290, 92, "#ffffff", 1, outline=(10, "#101010"), scale=s)
def load(sc, f):
    im = cv2.imread(f"{B}/r{sc}/f_{f:04d}.png")
    im = cv2.resize(im, (W, H), interpolation=cv2.INTER_CUBIC)
    bl = cv2.GaussianBlur(im, (0, 0), 2.0); return cv2.addWeighted(im, 1.5, bl, -0.5, 0)
VIG = None
def vignette():
    global VIG
    if VIG is None:
        y, x = np.mgrid[0:H, 0:W]; r = np.sqrt(((x - W/2)/(W*0.75))**2 + ((y - H*0.45)/(H*0.7))**2)
        VIG = np.clip(1 - 0.35*np.clip(r - 0.55, 0, 1)**1.5, 0, 1)[..., None].astype(np.float32)
    return VIG
def frame(sc, f):
    t = (f - 1) / FPS
    if sc < 6: img = load(sc, f)
    else:
        img = cv2.GaussianBlur(load(5, D[5]), (0, 0), 14); img = (img * 0.55).astype(np.uint8)
    img = (img.astype(np.float32) * vignette()).astype(np.uint8)
    bgra = cv2.cvtColor(img, cv2.COLOR_BGR2BGRA); s = cairo.ImageSurface.create_for_data(memoryview(bgra.reshape(-1)), cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    if sc == 0: emo.emoji(c, "1f9f2", 860, 300, 190 * fx.pop(t, 1.1, 0.3), rot=0.2)
    if sc == 1: emo.emoji(c, "1f42d", 830, 330, 170 * fx.pop(t, 0.9, 0.3), rot=-0.15)
    if sc == 2: emo.emoji(c, "1f9ed", 840, 320, 190 * fx.pop(t, 0.3, 0.3), rot=0.1)
    if sc == 4:
        p = fx.pop(t, 1.25, 0.35); v = fx.counter(t, 1.25, 0.9, 0, 73)
        fx.text(c, f"{int(round(v))}%", W/2, 470, 260, "#3DFF8A", 1, outline=(18, "#0a2a14"), scale=p)
        fx.text(c, "SUCCESS", W/2, 640, 70, "#ffffff", fx.prog(t, 1.6), outline=(10, "#101010"))
        emo.emoji(c, "2705", 860, 330, 150 * fx.pop(t, 1.7, 0.3))
    if sc == 5:
        p = fx.pop(t, 1.0, 0.35); v = fx.counter(t, 1.0, 0.7, 0, 18)
        fx.text(c, f"{int(round(v))}%", W/2, 470, 260, "#FF3B4A", 1, outline=(18, "#2a0a0d"), scale=p)
        emo.emoji(c, "274c", 860, 330, 150 * fx.pop(t, 1.3, 0.3))
    if sc == 6:
        p = fx.pop(t, 0.05, 0.3)
        fx.text(c, "FOLLOW", W/2, 760, 150, "#ffffff", 1, outline=(14, "#101010"), scale=p)
        fx.text(c, "FOR MORE", W/2, 920, 110, "#3DFF8A", 1, outline=(12, "#101010"), scale=fx.pop(t, 0.2, 0.3))
        emo.emoji(c, "1f98a", W/2, 1130, 220 * fx.pop(t, 0.35, 0.3))
    if sc < 6: cap(c, t, sc)
    else: cap(c, t, 6) if False else None
    fx.watermark(c); s.flush()
    return cv2.cvtColor(bgra, cv2.COLOR_BGRA2RGB)
def render(sc):
    out = f"{B}/sc{sc}.tmp.mp4"
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
        "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-profile:v", "high", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for f in range(1, D[sc] + 1): ff.stdin.write(frame(sc, f).tobytes())
    ff.stdin.close(); ff.wait()
    if ff.returncode == 0: os.rename(out, f"{B}/sc{sc}.mp4")
class A: pass
def audio():
    a = A(); a.dur = [d / FPS for d in D]; a.base = B; a.music = "space"; fx.Video.audio(a)
if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "still":
        sc, f = int(sys.argv[2]), int(sys.argv[3]); cv2.imwrite(f"{B}/c{sc}_{f}.jpg", cv2.cvtColor(frame(sc, f), cv2.COLOR_RGB2BGR))
    elif cmd == "r":
        for sc in map(int, sys.argv[2:]): render(sc)
    elif cmd == "final":
        audio()
        open(f"{B}/list.txt", "w").write("".join(f"file 'sc{i}.mp4'\n" for i in range(7)))
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{B}/list.txt", "-c", "copy", f"{B}/v.mp4"], check=True)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{B}/v.mp4", "-i", f"{B}/mix.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                        "-c:a", "aac", "-b:a", "192k", "-shortest", f"{B}/Foxes hunt with a magnetic compass.mp4"], check=True)
