"""python3 voice.py <video_dir> [speed]  -> reads <dir>/lines.txt, writes <dir>/vo/<i>.wav with the channel voice."""
import numpy as np, soundfile as sf, subprocess, sys, os
from kokoro_onnx import Kokoro
d = sys.argv[1]; base = float(sys.argv[2]) if len(sys.argv) > 2 else 1.12
k = Kokoro("/home/claude/tts/kokoro.onnx", "/home/claude/tts/voices.bin")
v = k.get_voice_style("am_puck") * 0.5 + k.get_voice_style("am_fenrir") * 0.5
os.makedirs(f"{d}/vo", exist_ok=True)
for i, line in enumerate(open(f"{d}/lines.txt").read().strip().split("\n")):
    sp = 1.0 if len(line) < 25 else base
    s, sr = k.create(line, voice=v, speed=sp, lang="en-us")
    idx = np.where(np.abs(s) > 0.01)[0]; s = s[max(0, idx[0]-300): idx[-1]+1200]
    sf.write("/tmp/v.wav", s, sr)
    subprocess.run(["ffmpeg","-v","error","-y","-i","/tmp/v.wav","-af",
      "highpass=f=80,equalizer=f=120:t=q:w=1:g=3,equalizer=f=2800:t=q:w=1.2:g=2.5,equalizer=f=8000:t=q:w=1:g=-2,"
      "acompressor=threshold=-22dB:ratio=3.5:attack=6:release=100:makeup=3,aecho=0.85:0.4:28|47:0.07|0.04",
      "-ar","24000",f"{d}/vo/{i}.wav"], check=True)
    print(i, round(len(s)/sr, 2))
