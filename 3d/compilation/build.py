"""Weekly YouTube compilation: python3 build.py out.mp4 title  (reads items.json: [[file, chapter title], ...])"""
import sys, json, os, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D = "/home/claude/comp_week"; out = sys.argv[1]; TITLE = sys.argv[2]
items = json.load(open(f"{D}/items.json"))
FB = "/usr/share/fonts/opentype/inter/Inter-Black.otf"; FS = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
def font(p, s):
    try: return ImageFont.truetype(p, s)
    except Exception: return ImageFont.truetype(FB, s)
def frame_of(v, t=1.0):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", v, "-frames:v", "1", f"{D}/f.png"], check=True)
    return Image.open(f"{D}/f.png").convert("RGB")
def wrap(d, txt, f, maxw):
    words, lines, cur = txt.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= maxw: cur = t
        else: lines.append(cur); cur = w
    lines.append(cur); return lines
def card(img_src, top, big, path, emoji_row=None):
    bg = img_src.resize((1920, int(1920*img_src.height/img_src.width))).crop((0, 0, 1920, 1080)) if img_src.width/img_src.height > 16/9 else \
         img_src.resize((1920, int(1920*img_src.height/img_src.width)))
    bg = bg.crop((0, (bg.height - 1080)//2, 1920, (bg.height - 1080)//2 + 1080)).filter(ImageFilter.GaussianBlur(28))
    bg = Image.blend(bg, Image.new("RGB", bg.size, (8, 10, 20)), 0.55); d = ImageDraw.Draw(bg)
    f1 = font(FS, 54); f2 = font(FB, 96)
    d.text((960, 330), top, font=f1, fill=(255, 213, 74), anchor="mm")
    lines = wrap(d, big, f2, 1600); y = 540 - (len(lines) - 1)*58
    for l in lines:
        d.text((960 + 5, y + 6), l, font=f2, fill=(0, 0, 0), anchor="mm"); d.text((960, y), l, font=f2, fill=(255, 255, 255), anchor="mm", stroke_width=4, stroke_fill=(16, 16, 16)); y += 116
    d.text((960, 960), "@factsnowyouknow", font=font(FS, 40), fill=(255, 255, 255, 180), anchor="mm")
    bg.save(path)
def still_clip(png, dur, path):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-t", str(dur), "-i", png, "-f", "lavfi", "-t", str(dur), "-i", "anullsrc=r=44100:cl=stereo",
                    "-vf", "fps=30,format=yuv420p,fade=t=in:st=0:d=0.25", "-c:v", "libx264", "-crf", "20", "-preset", "medium", "-c:a", "aac", "-b:a", "192k", "-shortest", path], check=True)
def video_clip(v, path):
    fc = ("[0:v]fps=30,split[a][b];[a]scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,gblur=sigma=40,eq=brightness=-0.22:saturation=1.1[bg];"
          "[b]scale=-2:1080[fg];[bg][fg]overlay=(W-w)/2:0,format=yuv420p[v]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", v, "-filter_complex", fc, "-map", "[v]", "-map", "0:a", "-c:v", "libx264", "-crf", "20", "-preset", "medium",
                    "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-ac", "2", path], check=True)
parts = []; t = 0.0; chapters = []
card(frame_of(items[0][0]), "THIS WEEK ON @factsnowyouknow", TITLE, f"{D}/title.png"); still_clip(f"{D}/title.png", 3, f"{D}/p_title.mp4"); parts.append("p_title.mp4"); t += 3
chapters.append((0, "Intro"))
for i, (v, name) in enumerate(items):
    card(frame_of(v, 1.5), f"FACT #{i + 1}", name, f"{D}/c{i}.png"); still_clip(f"{D}/c{i}.png", 2, f"{D}/p_c{i}.mp4")
    if not os.path.exists(f"{D}/p_v{i}.mp4"): video_clip(v, f"{D}/p_v{i}.mp4")
    chapters.append((t, name)); parts += [f"p_c{i}.mp4", f"p_v{i}.mp4"]
    t += 2 + float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f"{D}/p_v{i}.mp4"], capture_output=True, text=True).stdout)
    print(i, name, round(t, 1), flush=True)
open(f"{D}/list.txt", "w").write("".join(f"file '{p}'\n" for p in parts))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{D}/list.txt", "-c", "copy", "-movflags", "+faststart", out], check=True)
with open(f"{D}/chapters.txt", "w") as f:
    for s, n in chapters: f.write(f"{int(s)//60}:{int(s)%60:02d} {n}\n")
print(open(f"{D}/chapters.txt").read())
