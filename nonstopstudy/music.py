"""Synth an 8 s, 120 BPM loopable pop beat + SFX synced to the video spec.
usage: python3 music.py spec.json id out.wav"""
import numpy as np, json, sys
SR = 44100
BPM = 120; B = 60 / BPM
spec = [s for s in json.load(open(sys.argv[1])) if s['id'] == sys.argv[2]][0]
T = sum(s['d'] for s in spec['scenes'])
N = int(T * SR)
rng = np.random.default_rng(7)
out = np.zeros((2, N + SR * 2))

def add(sig, t, pan=0.0, g=1.0):
    i = int(t * SR); n = len(sig)
    l = g * np.sqrt(0.5 * (1 - pan)); r = g * np.sqrt(0.5 * (1 + pan))
    out[0, i:i + n] += sig * l; out[1, i:i + n] += sig * r

def env(n, a, d):  # attack/exp decay
    t = np.arange(n) / SR
    e = np.exp(-t / d)
    k = int(a * SR)
    if k: e[:k] *= np.linspace(0, 1, k)
    return e

def lp(x, fc):  # one-pole lowpass
    a = np.exp(-2 * np.pi * fc / SR); y = np.empty_like(x); z = 0.0
    for i in range(len(x)):
        z = (1 - a) * x[i] + a * z; y[i] = z
    return y

def hp(x, fc): return x - lp(x, fc)

f = lambda m: 440 * 2 ** ((m - 69) / 12)

# drums
def kick():
    n = int(.45 * SR); t = np.arange(n) / SR
    fr = 48 + 110 * np.exp(-t / .035)
    ph = 2 * np.pi * np.cumsum(fr) / SR
    s = np.sin(ph) * env(n, .001, .16)
    s += 0.25 * rng.standard_normal(n) * env(n, 0, .004)
    return np.tanh(1.6 * s)

def clap():
    n = int(.35 * SR); s = np.zeros(n)
    for o in (0, .011, .022):
        i = int(o * SR); m = n - i
        s[i:] += rng.standard_normal(m) * env(m, 0, .012 if o < .02 else .09)
    s = hp(lp(s, 5200), 900)
    return s * .9

def hat(open_=False):
    n = int((.22 if open_ else .06) * SR)
    s = hp(rng.standard_normal(n), 7000) * env(n, 0, .07 if open_ else .018)
    return s * .35

# instruments
def saw(fr, n, det=0.0):
    t = np.arange(n) / SR
    return 2 * ((t * fr * (1 + det)) % 1) - 1

def pluck(m, dur=.42, g=1.0):
    n = int(dur * SR); fr = f(m)
    s = (saw(fr, n, .004) + saw(fr, n, -.004)) * .5
    s = lp(s, 2600) * env(n, .003, .16)
    return s * g

def bass(m, dur):
    n = int(dur * SR); fr = f(m); t = np.arange(n) / SR
    s = np.sin(2 * np.pi * fr * t) + .35 * np.tanh(3 * np.sin(2 * np.pi * fr * t))
    e = np.minimum(1, t / .005) * np.exp(-t / .5); e[-int(.01 * SR):] *= np.linspace(1, 0, int(.01 * SR))
    return s * e

def pad(ms, dur):
    n = int(dur * SR); s = np.zeros(n)
    for m in ms:
        for d in (-.006, 0, .006): s += saw(f(m), n, d)
    s = lp(s / (3 * len(ms)), 1400); t = np.arange(n) / SR
    e = np.minimum(1, t / .25) * np.minimum(1, (dur - t) / .3)
    return s * e

# progression: Am F C G (one bar = 2 s)
PROGS = [[(57, [57, 60, 64, 69]), (53, [53, 57, 60, 65]), (48, [48, 52, 55, 60]), (55, [55, 59, 62, 67])],
         [(48, [48, 52, 55, 60]), (55, [55, 59, 62, 67]), (57, [57, 60, 64, 69]), (53, [53, 57, 60, 65])],
         [(53, [53, 57, 60, 64]), (55, [55, 59, 62, 67]), (52, [52, 55, 59, 64]), (57, [57, 60, 64, 67])],
         [(50, [50, 53, 57, 60]), (55, [55, 59, 62, 65]), (48, [48, 52, 55, 59]), (57, [57, 60, 64, 67])]]
seed = int(sys.argv[4]) if len(sys.argv) > 4 else 0
tr = [0, 2, -2, 3, -3][seed % 5]
chords = [(r + tr, [n + tr for n in ns]) for r, ns in PROGS[seed % 4]]
bars = int(round(T / (4 * B)))
for b in range(bars):
    t0 = b * 4 * B; root, notes = chords[b % 4]
    add(pad([n + 12 for n in notes[1:]], 4 * B), t0, 0, .32)
    for k in range(8):  # bass 8ths, octave bounce
        add(bass(root - 12 + (12 if k % 4 == 3 else 0), B / 2 * .9), t0 + k * B / 2, 0, .42)
    arp = [notes[0] + 12, notes[1] + 12, notes[2] + 12, notes[3] + 12, notes[2] + 12, notes[1] + 12, notes[3] + 12, notes[2] + 24]
    for k in range(8):  # pluck arp 8ths
        add(pluck(arp[k]), t0 + k * B / 2 + (0.012 if k % 2 else 0), -.35 + .7 * (k % 2), .23)
    for k in range(4):
        add(kick(), t0 + k * B, 0, .95)
        if k % 2: add(clap(), t0 + k * B, .05, .5)
    for k in range(8):
        add(hat(open_=(k % 4 == 3)), t0 + k * B / 2 + (0.02 if k % 2 else 0), .3, .7)

# SFX on cuts, taps, result
def whoosh(dur=.32):
    n = int(dur * SR); x = rng.standard_normal(n); t = np.arange(n) / SR
    fc = 600 + 5000 * np.sin(np.pi * t / dur) ** 2
    y = np.empty(n); z = 0
    for i in range(n):
        a = np.exp(-2 * np.pi * fc[i] / SR); z = (1 - a) * x[i] + a * z; y[i] = z
    return hp(y, 300) * np.sin(np.pi * t / dur) ** 1.5 * .9

def tick():
    n = int(.05 * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * 1900 * t) * env(n, 0, .008) * .6 + np.sin(2 * np.pi * 900 * t) * env(n, 0, .012) * .3

def ding():
    n = int(1.2 * SR); t = np.arange(n) / SR; s = np.zeros(n)
    for m, g in ((84, 1), (88, .7), (91, .55), (96, .3)):
        s += g * np.sin(2 * np.pi * f(m) * t) * env(n, .002, .45)
    return s * .28

def boop():
    n = int(.18 * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * (330 - 120 * t / .18) * t) * env(n, .002, .06) * .35

acc = 0
for i, s in enumerate(spec['scenes']):
    if i: add(whoosh(), max(0, acc - .16), 0, .55)
    if s.get('tap'): add(tick(), acc + s.get('tapT', .6), 0, 1)
    if s.get('img','').endswith('q_wrong'): add(boop(), acc + s.get('tapT', .6) + .08, 0, 1)
    if s.get('pop'): add(ding(), acc + .02, 0, 1)
    acc += s['d']

# loop: fold tail into start
mix = out[:, :N].copy(); tail = out[:, N:]
mix[:, :tail.shape[1]] += tail[:, :N]
mix = np.tanh(mix * 1.1)
mix /= np.abs(mix).max() / 0.89
# tiny fade at loop seam
import wave
pcm = (mix.T * 32767).astype('<i2')
with wave.open(sys.argv[3], 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
print('ok', T)
