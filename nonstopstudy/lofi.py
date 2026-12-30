"""Soft lo-fi bed (chords + soft kick/hat + vinyl noise) for the photo 'aes' format.
usage: python3 lofi.py spec.json id out.wav"""
import numpy as np, json, sys, wave
SR = 44100
spec = [s for s in json.load(open(sys.argv[1])) if s['id'] == sys.argv[2]][0]
T = sum(s['d'] for s in spec['scenes']) + (spec.get('end', {}).get('d', 1.6) if spec.get('end') else 0)
N = int((T + 0.5) * SR); t = np.arange(N) / SR
rng = np.random.default_rng(3)
BPM = 78; B = 60 / BPM
def note(f): return 440 * 2 ** ((f - 69) / 12)
CH = [[57, 60, 64, 67], [53, 57, 60, 64], [48, 52, 55, 59], [55, 59, 62, 65]]  # Am7 Fmaj7 Cmaj7 G7
out = np.zeros(N)
bar = 4 * B
for k in range(int(T / bar) + 2):
    t0 = k * bar; ch = CH[k % 4]; i0 = int(t0 * SR); n = min(N - i0, int(bar * SR) + SR)
    if n <= 0: break
    tt = np.arange(n) / SR; env = np.minimum(1, tt / 0.25) * np.exp(-tt / 2.6)
    sig = sum(np.sin(2 * np.pi * note(m) * tt + 0.3 * np.sin(2 * np.pi * 0.7 * tt)) * (0.9 if j else 0.6) for j, m in enumerate(ch))
    sig += 0.5 * np.sin(2 * np.pi * note(ch[0] - 12) * tt)
    out[i0:i0 + n] += 0.09 * sig * env
for k in range(int(T / B) + 1):  # soft kick on 1/3, hat on off-beats
    i0 = int(k * B * SR); n = int(0.25 * SR)
    if i0 + n >= N: break
    tt = np.arange(n) / SR
    if k % 2 == 0:
        f = 110 * np.exp(-tt * 18) + 45; out[i0:i0 + n] += 0.32 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 9)
    h0 = i0 + int(B / 2 * SR); m = int(0.05 * SR)
    if h0 + m < N: out[h0:h0 + m] += 0.03 * rng.standard_normal(m) * np.exp(-np.arange(m) / SR * 60)
out += 0.006 * rng.standard_normal(N)  # vinyl hiss
cr = rng.random(N) < 0.0004; out[cr] += 0.08 * rng.choice([-1, 1], cr.sum())
# gentle lowpass
a = np.exp(-2 * np.pi * 3800 / SR); y = np.empty_like(out); z = 0.0
for i in range(N): z = (1 - a) * out[i] + a * z; y[i] = z
fade = np.ones(N); fi = int(0.4 * SR); fade[:fi] = np.linspace(0, 1, fi); fade[-fi:] = np.linspace(1, 0, fi)
y = y * fade; y = y / (np.abs(y).max() + 1e-9) * 0.7
st = np.stack([y, np.roll(y, 220)], 1)
with wave.open(sys.argv[3], 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st * 32767).astype('<i2').tobytes())
