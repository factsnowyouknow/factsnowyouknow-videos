import sys, cv2, numpy as np, subprocess, soundfile as sf
f = sys.argv[1]; out = sys.argv[2]
cap = cv2.VideoCapture(f); n = int(cap.get(7)); fr = []
idx = np.linspace(0, n - 1, 12).astype(int); first = last = None; k = 0
while True:
    ok, im = cap.read()
    if not ok: break
    if k == 0: first = im
    last = im
    if k in idx: fr.append(cv2.resize(im, (270, 480)))
    k += 1
print("frames", k, "loop diff", round(float(np.abs(first.astype(int) - last.astype(int)).mean()), 2))
sheet = np.vstack([np.hstack(fr[:6]), np.hstack(fr[6:12])]); cv2.imwrite(out, sheet)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f, "-ac", "1", "-ar", "16000", "/tmp/a.wav"]); a, _ = sf.read("/tmp/a.wav")
print("audio rms start/end", round(float(np.sqrt((a[:8000]**2).mean())), 3), round(float(np.sqrt((a[-8000:]**2).mean())), 3))
