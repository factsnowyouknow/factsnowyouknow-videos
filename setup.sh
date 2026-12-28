#!/bin/bash
# Prepares a fresh session to make @factsnowyouknow videos. Safe to run twice.
set -e
R=$(cd "$(dirname "$0")" && pwd)
mkdir -p /home/claude/facts /home/claude/tts /home/claude/emoji
cp -rn "$R"/engine/* /home/claude/facts/ 2>/dev/null || cp -r "$R"/engine/* /home/claude/facts/
cp -n "$R"/engine/emoji/*.png /home/claude/emoji/ 2>/dev/null || true
cp "$R"/engine/short/emo.py /home/claude/facts/short/emo.py
pip install -q --break-system-packages kokoro-onnx soundfile cairocffi opencv-python-headless numpy pillow 2>&1 | tail -1 || true
command -v ffmpeg >/dev/null || (apt-get -qq update && apt-get -qq install -y ffmpeg >/dev/null)
fc-list | grep -qi "Inter" || {
  mkdir -p /usr/share/fonts/opentype/inter && cd /tmp &&
  curl -sL -o inter.zip https://github.com/rsms/inter/releases/download/v4.1/Inter-4.1.zip &&
  python3 -c "import zipfile;z=zipfile.ZipFile('/tmp/inter.zip');[open('/usr/share/fonts/opentype/inter/'+n.split('/')[-1],'wb').write(z.read(n)) for n in z.namelist() if n.endswith('.otf') and '/' in n]" &&
  fc-cache -f >/dev/null; }
[ -s /home/claude/tts/kokoro.onnx ] || curl -sL -o /home/claude/tts/kokoro.onnx https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx
[ -s /home/claude/tts/voices.bin ] || curl -sL -o /home/claude/tts/voices.bin https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
mkdir -p /home/claude/facts/out
echo "setup ok"
