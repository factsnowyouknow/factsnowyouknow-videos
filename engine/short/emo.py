"""Apple emoji images (160 px PNGs) drawn into cairo frames."""
import cairocffi as cairo, math
_cache = {}
def emoji(c, cp, x, y, size, a=1.0, rot=0.0):
    if a <= 0 or size <= 1: return
    if cp not in _cache:
        _cache[cp] = cairo.ImageSurface.create_from_png(f"/home/claude/emoji/{cp}.png")
    im = _cache[cp]; s = size / im.get_width()
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.set_source_surface(im, -im.get_width() / 2, -im.get_height() / 2)
    c.get_source().set_filter(cairo.FILTER_BEST)
    c.paint_with_alpha(a); c.restore()
