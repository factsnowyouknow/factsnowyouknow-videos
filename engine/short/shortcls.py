import sys
sys.path.insert(0, '/home/claude/facts'); sys.path.insert(0, '/home/claude/facts/short')
from kit import *
class Short(NeoVideo):
    def frame(self, i, t):
        D = self.dur[i]
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
        z = (1 + 0.05 * clamp(t / D)) * (1 + 0.05 * (1 - ease(clamp(t / 0.2))) if i else 1)
        c.save(); fx.safe(c, "neo", (0.016, 0.02, 0.06)); c.translate(W / 2, H * 0.55); c.scale(z, z); c.translate(-W / 2, -H * 0.55)
        self.scenes[i](c, t, D)
        c.restore()
        s.flush(); bloom(s); vignette(s); s.mark_dirty()
        c = cairo.Context(s)
        g = cairo.LinearGradient(0, 250, 0, 700)
        g.add_color_stop_rgba(0, 0, 0, 0, 0.0); g.add_color_stop_rgba(0.4, 0, 0, 0, 0.35); g.add_color_stop_rgba(1, 0, 0, 0, 0)
        c.rectangle(0, 250, W, 450); c.set_source(g); c.fill()
        if i < len(self.scenes) - 1: karaoke(c, t, self.words[i], self.keys[i])
        if i == len(self.scenes) - 1:
            f = clamp((D - t) / 0.1)
            if f < 1: c.set_source_rgba(0, 0, 0, 1 - f); c.paint()
        watermark(c)
        s.flush(); return s

