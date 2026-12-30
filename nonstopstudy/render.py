"""NonStopStudy promo renderer: app screenshots in a phone card + animated caption + Apple emojis + synth beat.

usage:
  python3 render.py SPECS.json ID [ID...]            -> out/ID.mp4 (1080x1920, 30 fps, AAC)
  STILLS=0.2,2.5 python3 render.py SPECS.json ID     -> out/stills_ID.jpg (contact sheet to check framing)

Spec: {"id","scenes":[{"img":"en_uni/results","d":1.5,"pan":[a,b,t0,t1],"tap":[x,y],"tapT":0.6,"pop":true}],
       "caps":[{"t0":0,"text":"Hook with *highlight* 🔥","big":true}, ...]}
"""
import json, os, re, subprocess, sys, base64, time
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out"); os.makedirs(OUT, exist_ok=True)
EMO = os.path.join(HERE, "emoji"); os.makedirs(EMO, exist_ok=True)
FPS = 30


def emojis(text):
    # same rule as tpl.html (Extended_Pictographic runs joined by ZWJ / FE0F)
    import unicodedata
    out, cur = [], ""
    for ch in text:
        o = ord(ch)
        pict = o >= 0x1F000 or 0x2600 <= o <= 0x27BF or 0x2190 <= o <= 0x21FF or 0x2B00 <= o <= 0x2BFF or o in (0x203C, 0x2049, 0x2122, 0x2139, 0x231A, 0x231B, 0x2328, 0x23CF, 0x24C2, 0x25B6, 0x25C0, 0x3030, 0x303D, 0x3297, 0x3299) or 0x23E9 <= o <= 0x23FA or 0x25AA <= o <= 0x25FE
        if pict or (cur and o in (0xFE0F, 0x200D)) or (cur.endswith("\u200d") and pict):
            cur += ch
        else:
            if cur: out.append(cur); cur = ""
    if cur: out.append(cur)
    return out


def fetch_emoji(e):
    cps = [f"{ord(c):x}" for c in e]
    name = "-".join(c for c in cps if c != "fe0f")
    dst = os.path.join(EMO, name + ".png")
    if os.path.exists(dst): return True
    for cand in (name, "-".join(cps), name + "-fe0f"):
        url = f"https://raw.githubusercontent.com/iamcal/emoji-data/master/img-apple-160/{cand}.png"
        if subprocess.run(["curl", "-s", "-f", "-o", dst, url]).returncode == 0: return True
    print("WARN emoji not found:", e, name); return False


def render(pg, spec, stills=None):
    want = os.path.join(HERE, "aes.html" if spec.get("tpl") == "aes" else "tpl.html")
    if not pg.url.endswith(os.path.basename(want)):
        pg.goto("file://" + want); pg.wait_for_timeout(500)
    for c in spec["caps"] + ([{"text": spec["end"].get("label", "")}] if spec.get("end") else []):
        for e in emojis(c["text"]): fetch_emoji(e)
    total = pg.evaluate("s=>setup(s)", spec); pg.wait_for_timeout(400)
    pg.evaluate("()=>Promise.all([...document.images].map(i=>i.decode().catch(()=>0)))")
    pg.evaluate("document.fonts.ready")
    if stills:
        files = []
        for t in stills:
            pg.evaluate(f"render({t})"); f = f"/tmp/st_{spec['id']}_{t}.jpg"
            pg.screenshot(path=f, type="jpeg", quality=88); files.append(f)
        sheet = os.path.join(OUT, f"stills_{spec['id']}.jpg")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error"] + sum([["-i", f] for f in files], []) +
                       ["-filter_complex", f"hstack=inputs={len(files)}" if len(files) > 1 else "null", sheet])
        print("stills:", sheet); return
    n = int(round(total * FPS)); vid = f"/tmp/{spec['id']}.v.mp4"
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(FPS), "-c:v", "mjpeg", "-i", "-",
                           "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", vid], stdin=subprocess.PIPE)
    cdp = pg.context.new_cdp_session(pg)
    for i in range(n):
        pg.evaluate(f"render({i / FPS})")
        ff.stdin.write(base64.b64decode(cdp.send("Page.captureScreenshot", {"format": "jpeg", "quality": 93, "optimizeForSpeed": True,
                                                                            "clip": {"x": 0, "y": 0, "width": 540, "height": 960, "scale": 2}})["data"]))
    cdp.detach(); ff.stdin.close(); ff.wait()
    if ff.returncode: raise SystemExit("ffmpeg video failed")
    js = f"/tmp/{spec['id']}.spec.json"; json.dump([spec], open(js, "w"), ensure_ascii=False)
    wav = f"/tmp/{spec['id']}.wav"
    subprocess.run(["python3", os.path.join(HERE, "lofi.py" if spec.get("tpl") == "aes" else "music.py"), js, spec["id"], wav], check=True)
    final = os.path.join(OUT, spec["id"] + ".mp4"); tmp = final + ".part.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", vid, "-i", wav, "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", tmp], check=True)
    os.replace(tmp, final); print("ok", final, round(total, 2), "s")


if __name__ == "__main__":
    specs = json.load(open(sys.argv[1])); ids = sys.argv[2:] or [s["id"] for s in specs]
    st = os.environ.get("STILLS"); st = [float(x) for x in st.split(",")] if st else None
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": 540, "height": 960}, device_scale_factor=2)
        pg.goto("file://" + os.path.join(HERE, "tpl.html")); pg.wait_for_timeout(600)
        for s in specs:
            if s["id"] in ids: t0 = time.time(); render(pg, s, st); print(" ", round(time.time() - t0, 1), "s")
        b.close()
