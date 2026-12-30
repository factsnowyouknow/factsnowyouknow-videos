"""python3 cbvoice.py <dir> [exaggeration=0.8] [cfg=0.4] -> <dir>/vo/<i>.wav  (expressive Chatterbox voice, male timbre from ref.wav)"""
import sys, os, subprocess, torch, torchaudio as ta, numpy as np, soundfile as sf
from chatterbox.tts import ChatterboxTTS
d = sys.argv[1]; ex = float(sys.argv[2]) if len(sys.argv) > 2 else 0.8; cfg = float(sys.argv[3]) if len(sys.argv) > 3 else 0.4
ref = os.environ.get("VOICE_REF", os.path.join(os.path.dirname(os.path.abspath(__file__)), "voice_ref.wav"))
m = ChatterboxTTS.from_pretrained(device="cpu"); os.makedirs(f"{d}/vo", exist_ok=True)
for i, line in enumerate(open(f"{d}/lines.txt").read().strip().split("\n")):
    torch.manual_seed(1000 + i)
    w = m.generate(line, audio_prompt_path=ref, exaggeration=ex, cfg_weight=cfg).squeeze(0).numpy()
    idx = np.where(np.abs(w) > 0.01)[0]; w = w[max(0, idx[0] - 400): idx[-1] + 1600]
    sf.write("/tmp/cb.wav", w, m.sr)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "/tmp/cb.wav", "-af",
        "highpass=f=80,equalizer=f=3000:t=q:w=1.4:g=1.5,acompressor=threshold=-20dB:ratio=2.2:attack=8:release=120:makeup=2",
        "-ar", "24000", f"{d}/vo/{i}.wav"], check=True)
    print(i, round(len(w) / m.sr, 2), flush=True)
