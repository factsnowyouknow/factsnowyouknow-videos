"""Add Apple emojis to any scene: E(scene, ("1f9e0", x, y, size), ...). Download missing ones with fetch(cp)."""
import os, subprocess, math, sys
sys.path.insert(0, "/home/claude/facts/short")
from emo import emoji
def fetch(cp):
    p = f"/home/claude/emoji/{cp}.png"
    if not os.path.exists(p):
        subprocess.run(["curl", "-s", "-f", "-o", p, f"https://raw.githubusercontent.com/iamcal/emoji-data/master/img-apple-160/{cp}.png"], check=True)
    return p
def E(scene, *items):
    for it in items: fetch(it[0])
    def f(c, t, D):
        scene(c, t, D)
        for cp, x, y, size, *rest in items:
            start = rest[0] if rest else 0.15
            u = max(0.0, min(1.0, (t - start) / 0.3))
            if u > 0: emoji(c, cp, x, y + 6 * math.sin(t * 3), size * (u if u < 1 else 1), a=1.0)
    return f
