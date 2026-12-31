import sys
from faster_whisper import WhisperModel
m = WhisperModel("base.en", device="cpu", compute_type="int8", cpu_threads=1)
for d in sys.argv[1:]:
    lines = open(f"{d}/lines.txt").read().strip().split("\n")
    for i, l in enumerate(lines):
        import soundfile as sf, numpy as np
        x, sr = sf.read(f"{d}/vo/{i}.wav"); x = np.interp(np.arange(0, len(x), sr/16000), np.arange(len(x)), x).astype(np.float32)
        segs, _ = m.transcribe(x, beam_size=1)
        print(d.split('/')[-1], i, "|", l, "||", " ".join(s.text.strip() for s in segs), flush=True)
