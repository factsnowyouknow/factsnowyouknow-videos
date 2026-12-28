"""FACTS NOW YOU KNOW brand kit. Black + white + signal green. Symbol: a bold '!' whose dot is a glowing green bulb."""
import cairocffi as cairo, math
GREEN = (0x3D/255, 0xFF/255, 0x8A/255); WHITE = (1, 1, 1); BLACK = (0, 0, 0); INK = (0.04, 0.04, 0.045)
def rr(c, x, y, w, h, r):
    c.new_sub_path(); c.arc(x+w-r, y+r, r, -math.pi/2, 0); c.arc(x+w-r, y+h-r, r, 0, math.pi/2)
    c.arc(x+r, y+h-r, r, math.pi/2, math.pi); c.arc(x+r, y+r, r, math.pi, 1.5*math.pi); c.close_path()
def glow(c, x, y, r, col, a):
    g = cairo.RadialGradient(x, y, 0, x, y, r); g.add_color_stop_rgba(0, *col, a); g.add_color_stop_rgba(1, *col, 0)
    c.set_source(g); c.arc(x, y, r, 0, 2*math.pi); c.fill()
def symbol(c, cx, cy, h):
    """'!' of total height h centred at (cx, cy)."""
    w = h * 0.30; top = cy - h/2
    stem_h = h * 0.62
    # tapered stem
    c.move_to(cx - w/2, top + w*0.25); c.curve_to(cx - w/2, top - w*0.05, cx + w/2, top - w*0.05, cx + w/2, top + w*0.25)
    c.line_to(cx + w*0.30, top + stem_h); c.curve_to(cx + w*0.30, top + stem_h + w*0.18, cx - w*0.30, top + stem_h + w*0.18, cx - w*0.30, top + stem_h)
    c.close_path(); c.set_source_rgb(*WHITE); c.fill()
    dy = cy + h/2 - w*0.55
    glow(c, cx, dy, w*1.6, GREEN, 0.55)
    c.arc(cx, dy, w*0.55, 0, 2*math.pi); c.set_source_rgb(*GREEN); c.fill()
def text(c, s, x, y, size, col, face="Inter", weight=cairo.FONT_WEIGHT_BOLD, anchor="c", spacing=0):
    c.select_font_face(face, cairo.FONT_SLANT_NORMAL, weight); c.set_font_size(size)
    if spacing:
        widths = [c.text_extents(ch)[4] for ch in s]; tot = sum(widths) + spacing*(len(s)-1)
        xx = x - tot/2 if anchor == "c" else x
        for ch, w_ in zip(s, widths):
            c.move_to(xx, y); c.set_source_rgb(*col); c.show_text(ch); xx += w_ + spacing
        return tot
    e = c.text_extents(s); xx = x - e[4]/2 if anchor == "c" else x
    c.move_to(xx, y); c.set_source_rgb(*col); c.show_text(s); return e[4]
def wordmark(c, x, y, size, anchor="l"):
    c.select_font_face("Inter Black", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
    w1 = c.text_extents("FACTS ")[4]; w2 = c.text_extents("NOW YOU KNOW")[4]
    x0 = x - (w1+w2)/2 if anchor == "c" else x
    c.move_to(x0, y); c.set_source_rgb(*WHITE); c.show_text("FACTS ")
    c.move_to(x0+w1, y); c.set_source_rgb(*GREEN); c.show_text("NOW YOU KNOW")
    return w1 + w2

def profile(path, S=1080, svg=False):
    surf = cairo.SVGSurface(path, S, S) if svg else cairo.ImageSurface(cairo.FORMAT_ARGB32, S, S)
    c = cairo.Context(surf)
    g = cairo.RadialGradient(S/2, S*0.45, 0, S/2, S/2, S*0.75); g.add_color_stop_rgb(0, 0.09, 0.10, 0.11); g.add_color_stop_rgb(1, 0, 0, 0)
    c.set_source(g); c.paint()
    c.arc(S/2, S/2, S*0.44, 0, 2*math.pi); c.set_source_rgba(*GREEN, 0.9); c.set_line_width(S*0.022); c.stroke()
    symbol(c, S/2, S/2 + S*0.01, S*0.56)
    if not svg: surf.write_to_png(path)
    surf.finish()

def banner(path):
    W, H = 2560, 1440; surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    c.set_source_rgb(*BLACK); c.paint()
    for k, x in enumerate((640, 1280, 1920)):   # three spotlights, like the videos
        g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgba(0, 1, 1, 1, 0.10); g.add_color_stop_rgba(1, 1, 1, 1, 0.0)
        c.move_to(x-90, 0); c.line_to(x+90, 0); c.line_to(x+420, H); c.line_to(x-420, H); c.close_path(); c.set_source(g); c.fill()
    # safe area for all devices: 1546 x 423 centred -> keep everything inside 1400 x 360
    cy = H/2
    c.select_font_face("Inter Black", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(96)
    wm = c.text_extents("FACTS NOW YOU KNOW")[4]
    sym_w = 120; gap = 40; total = sym_w + gap + wm; x0 = 1280 - total/2
    symbol(c, x0 + sym_w/2, cy + 2, 250)
    tx = x0 + sym_w + gap
    wordmark(c, tx, cy + 22, 96)
    text(c, "MONEY  ·  SPACE  ·  HUMAN BODY  ·  HISTORY", tx, cy - 70, 30, GREEN, "Inter", cairo.FONT_WEIGHT_BOLD, "l")
    text(c, "Mind-blowing facts in 15 seconds  ·  New daily", tx, cy + 92, 42, (0.85, 0.85, 0.85), "Inter", cairo.FONT_WEIGHT_BOLD, "l")
    print("banner content x:", round(x0), "->", round(tx + wm), "(safe 517-2043)")
    surf.write_to_png(path)

def cover(path):
    W, H = 1080, 1920; surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    c.set_source_rgb(*BLACK); c.paint()
    g = cairo.LinearGradient(0, 0, 0, 1400); g.add_color_stop_rgba(0, 1, 1, 1, 0.12); g.add_color_stop_rgba(1, 1, 1, 1, 0)
    c.move_to(470, 0); c.line_to(610, 0); c.line_to(900, 1400); c.line_to(180, 1400); c.close_path(); c.set_source(g); c.fill()
    symbol(c, W/2, 300, 220)
    text(c, "YOUR HOOK HERE", W/2, 760, 92, WHITE, "Inter Black")
    text(c, "BIG NUMBER", W/2, 900, 120, GREEN, "Inter Black")
    text(c, "short line of context", W/2, 1010, 46, (0.8, 0.8, 0.8), "Inter")
    wordmark(c, W/2, 1380, 48, "c")
    c.set_source_rgba(1, 0.2, 0.2, 0.6); c.set_line_width(3); c.set_dash([12, 10])
    c.rectangle(60, 150, 900, 1330); c.stroke()   # safe zone guide (delete in final covers)
    surf.write_to_png(path)

def watermark(path):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, 900, 120); c = cairo.Context(surf)
    symbol(c, 60, 62, 90); text(c, "@factsnowyouknow", 130, 80, 56, WHITE, "Inter", anchor="l"); surf.write_to_png(path)

profile("profile-1080.png"); profile("profile.svg", svg=True)
profile("profile-400.png", 400)
banner("youtube-banner-2560x1440.png"); cover("cover-template-1080x1920.png"); watermark("watermark.png")
# small-size legibility check
import subprocess; subprocess.run(["python3", "-c", "from PIL import Image; im=Image.open('profile-1080.png'); [im.resize((s,s)).save(f'check-{s}.png') for s in (40,110)]"])
