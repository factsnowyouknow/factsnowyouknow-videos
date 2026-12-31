"""python3 regen.py dir idx seed [idx seed ...] : regenerate single lines (same processing as cbvoice.py)"""
import sys, os, subprocess, torch, numpy as np, soundfile as sf
from chatterbox.tts import ChatterboxTTS
ref = "/home/claude/factsnowyouknow-videos/engine/voice_ref.wav"
m = ChatterboxTTS.from_pretrained(device="cpu")
a = sys.argv[1:]
jobs = [(a[k], int(a[k+1]), int(a[k+2])) for k in range(0, len(a), 3)]
for d, i, seed in jobs:
    line = open(f"{d}/lines.txt").read().strip().split("\n")[i]
    torch.manual_seed(seed)
    w = m.generate(line, audio_prompt_path=ref, exaggeration=0.8, cfg_weight=0.4).squeeze(0).numpy()
    idx = np.where(np.abs(w) > 0.01)[0]; w = w[max(0, idx[0] - 400): idx[-1] + 1600]
    sf.write("/tmp/cb.wav", w, m.sr)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "/tmp/cb.wav", "-af",
        "highpass=f=80,equalizer=f=3000:t=q:w=1.4:g=1.5,acompressor=threshold=-20dB:ratio=2.2:attack=8:release=120:makeup=2",
        "-ar", "24000", f"{d}/vo/{i}.wav"], check=True)
    print(d, i, round(len(w)/m.sr, 2), flush=True)
