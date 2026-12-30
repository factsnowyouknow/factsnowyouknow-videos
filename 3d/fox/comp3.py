import sys, os, subprocess
sys.path.insert(0, "/home/claude/fox"); sys.path.insert(0, "/home/claude/facts"); sys.path.insert(0, "/home/claude/facts/short")
import fx, emo, numpy as np, cairocffi as cairo, cv2, soundfile as sf
import comp as C
W, H, FPS = 1080, 1920, 30; B = "/home/claude/fox3"; SRC = [81, 78, 57, 48, 120, 75]
SHOW = ["Foxes might hunt using Earth's magnetic field", "Under deep snow, a fox can actually hear a mouse moving",
        "So it turns to face the north-east", "and JUMPS!", "Jumps to the north-east catch their prey about 73% of the time",
        "Any other direction? Only 18%", "And scientists think that's because"]
vod = [sf.info(f"{B}/vo/{i}.wav").duration for i in range(7)]
OUT = [max(int(round((d + fx.LEAD + (0.12 if i == 6 else 0.3)) * FPS)), 40) for i, d in enumerate(vod)]
OUT[4] = max(OUT[4], 120)
C.CAP = [C.chunks(l, d) for l, d in zip(SHOW, vod)]
def src_frame(sc, j):
    if sc == 6:  # S0 played backwards so the last frame == the very first frame (seamless loop)
        return C.load(0, max(1, OUT[6] - j + 1))
    n = SRC[sc]; x = 1 + (j - 1) * (n - 1) / max(1, OUT[sc] - 1); a = int(x); fr = x - a
    im = C.load(sc, a)
    if fr > 0.01 and a + 1 <= n: im = cv2.addWeighted(im, 1 - fr, C.load(sc, a + 1), fr, 0)
    return im
def frame(sc, j):
    t = (j - 1) / FPS
    img = (src_frame(sc, j).astype(np.float32) * C.vignette()).astype(np.uint8)
    bgra = cv2.cvtColor(img, cv2.COLOR_BGR2BGRA); s = cairo.ImageSurface.create_for_data(memoryview(bgra.reshape(-1)), cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    if sc == 0: emo.emoji(c, "1f9f2", 860, 300, 190 * fx.pop(t, 1.2, 0.3), rot=0.2)
    if sc == 1: emo.emoji(c, "1f42d", 830, 330, 170 * fx.pop(t, 0.9, 0.3), rot=-0.15)
    if sc == 2: emo.emoji(c, "1f9ed", 840, 320, 190 * fx.pop(t, 0.3, 0.3), rot=0.1)
    if sc == 4:
        p = fx.pop(t, 1.3, 0.35); v = fx.counter(t, 1.3, 0.9, 0, 73)
        fx.text(c, f"{int(round(v))}%", W/2, 470, 260, "#3DFF8A", 1, outline=(18, "#0a2a14"), scale=p)
        fx.text(c, "SUCCESS", W/2, 640, 70, "#ffffff", fx.prog(t, 1.6), outline=(10, "#101010"))
        emo.emoji(c, "2705", 860, 330, 150 * fx.pop(t, 1.7, 0.3))
    if sc == 5:
        p = fx.pop(t, 1.0, 0.35); v = fx.counter(t, 1.0, 0.7, 0, 18)
        fx.text(c, f"{int(round(v))}%", W/2, 470, 260, "#FF3B4A", 1, outline=(18, "#2a0a0d"), scale=p)
        emo.emoji(c, "274c", 860, 330, 150 * fx.pop(t, 1.3, 0.3))
    C.cap(c, t, sc); fx.watermark(c); s.flush()
    return cv2.cvtColor(bgra, cv2.COLOR_BGRA2RGB)
def render(sc):
    out = f"{B}/sc{sc}.tmp.mp4"
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
        "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-profile:v", "high", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for j in range(1, OUT[sc] + 1): ff.stdin.write(frame(sc, j).tobytes())
    ff.stdin.close(); ff.wait()
    if ff.returncode == 0: os.rename(out, f"{B}/sc{sc}.mp4")
def audio():
    SR = 44100; dur = [o / FPS for o in OUT]; T = sum(dur); NT = int(T * SR)
    # music: render longer, then wrap the overflow onto the start so it loops seamlessly
    class A: pass
    a = A(); a.dur = dur + [3.0]; a.base = "/tmp/foxmus"; a.music = "space"
    os.makedirs("/tmp/foxmus/vo", exist_ok=True)
    for i in range(len(a.dur)): sf.write(f"/tmp/foxmus/vo/{i}.wav", np.zeros(2400), 24000)
    sf.write(f"/tmp/foxmus/vo/0.wav", np.r_[np.zeros(100), 0.001], 24000)
    fx.Video.audio(a); mus, _ = sf.read("/tmp/foxmus/mix.wav"); mus = mus[:, 0]
    # undo engine fades: rebuild with a plain music bed instead
    t = np.arange(len(mus)) / SR
    mus = mus / (np.abs(mus).max() + 1e-9)
    bed = mus[:NT].copy(); ov = mus[NT:NT + SR]; bed[:len(ov)] = bed[:len(ov)] * np.linspace(0, 1, len(ov)) + ov * np.linspace(1, 0, len(ov))
    vo = np.zeros(NT); t0 = 0
    for i, d in enumerate(dur):
        x, sr = sf.read(f"{B}/vo/{i}.wav"); x = np.interp(np.arange(0, len(x), sr / SR), np.arange(len(x)), x)
        s0 = int((t0 + fx.LEAD) * SR); vo[s0:s0 + len(x)] += x[:NT - s0]; t0 += d
    vo = vo / np.abs(vo).max() * 0.9
    env = np.convolve(np.abs(vo), np.ones(4410) / 4410, mode="same"); duck = 1 - 0.45 * np.clip(env / 0.05, 0, 1)
    mix = vo + 0.22 * bed * duck; mix = mix / np.abs(mix).max() * 0.95
    sf.write(f"{B}/mix.wav", np.stack([mix, mix], 1), SR)
if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "still": sc, j = int(sys.argv[2]), int(sys.argv[3]); cv2.imwrite(f"{B}/c{sc}_{j}.jpg", cv2.cvtColor(frame(sc, j), cv2.COLOR_RGB2BGR))
    elif cmd == "r":
        for sc in map(int, sys.argv[2:]): render(sc)
    elif cmd == "final":
        audio()
        open(f"{B}/list.txt", "w").write("".join(f"file 'sc{i}.mp4'\n" for i in range(7)))
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{B}/list.txt", "-c", "copy", f"{B}/v.mp4"], check=True)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{B}/v.mp4", "-i", f"{B}/mix.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                        "-c:a", "aac", "-b:a", "192k", "-shortest", f"{B}/Foxes hunt with a magnetic compass.mp4"], check=True)
