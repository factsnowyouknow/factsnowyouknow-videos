"""python3 voice.py <video_dir> [speed=1.05]  -> reads <dir>/lines.txt, writes <dir>/vo/<i>.wav with the channel voice."""
import numpy as np, soundfile as sf, subprocess, sys, os
from kokoro_onnx import Kokoro
d = sys.argv[1]; base = float(sys.argv[2]) if len(sys.argv) > 2 else 1.05
k = Kokoro("/home/claude/tts/kokoro.onnx", "/home/claude/tts/voices.bin")
# curious, natural storyteller voice (Oriol 2026-12-30): brighter, livelier, no echo
v = k.get_voice_style("am_eric") * 0.7 + k.get_voice_style("am_liam") * 0.3
os.makedirs(f"{d}/vo", exist_ok=True)
for i, line in enumerate(open(f"{d}/lines.txt").read().strip().split("\n")):
    sp = base
    s, sr = k.create(line, voice=v, speed=sp, lang="en-us")
    idx = np.where(np.abs(s) > 0.01)[0]; s = s[max(0, idx[0]-300): idx[-1]+1200]
    sf.write("/tmp/v.wav", s, sr)
    subprocess.run(["ffmpeg","-v","error","-y","-i","/tmp/v.wav","-af",
      "highpass=f=90,equalizer=f=200:t=q:w=1:g=1.5,equalizer=f=3200:t=q:w=1.4:g=2,deesser=i=0.3,"
      "acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120:makeup=2",
      "-ar","24000",f"{d}/vo/{i}.wav"], check=True)
    print(i, round(len(s)/sr, 2))
