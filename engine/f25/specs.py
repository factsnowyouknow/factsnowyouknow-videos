import sys, re
sys.path.insert(0, "/home/claude/facts/f25")
sys.path.insert(0, "/home/claude/facts/m25")
from icons import *
from mt import autokey

P = PAL
def M(col, items, big=None, small=None, extra=None):
    """items: (icon, x, y, scale, start, kwargs)"""
    def f(c, t, D):
        scene_bg(c, t, col)
        for it in items:
            ic, x, y, s_, st = it[:5]; kw = it[5] if len(it) > 5 else {}
            p = pop(t, st, 0.45)
            if p > 0.01: ic(c, x, y, s_ * p, t, col, **kw)
        if extra: extra(c, t, D)
        if big: label(c, big, a=prog(t, 0.6))
        if small: sub(c, small, a=prog(t, 0.9))
    return f

def I(icon, col, big=None, small=None, s=1.0, **kw): return T_icon(icon, col, big, small, s, **kw)
def stars_field(n=60):
    def f(c, t, D):
        for k in range(n): circle(c, (k * 197) % W, 600 + (k * 131) % 1100, 2 + k % 3, fill="#FFFFFF", a=0.4 + 0.4 * math.sin(t * 2 + k))
    return f
def text_at(s, y, col, size=60, start=0.5):
    return lambda c, t, D: text(c, s, W / 2, y, size, col, prog(t, start), face="Inter Black")

SP = {
 "trees": ("More trees than stars", [
    T_vs(tree, star, "TREES", "STARS", P["green"], P["green"], P["gold"], ">", 0.7, 1.6),
    T_count(0, 3, lambda v: f"{v:.1f} TRILLION", "TREES ON EARTH", P["green"], tree, 0.6),
    M(P["purple"], [(galaxy, CX, 1050, 1.1, 0)], "100–400 BILLION STARS", "in the Milky Way", stars_field()),
    M(P["green"], [(tree, 300 + k * 240, 1150, 0.45, k * 0.15) for k in range(3)], "TREES WIN", None),
    M(P["gold"], [(star, CX, 900, 1.3, 0)] + [(tree, 200 + k * 170, 1350, 0.3, 0.3 + k * 0.1) for k in range(5)], "MANY TREES PER STAR"),
    ], "space"),
 "venus": ("On Venus the Sun rises in the west", [
    M(P["orange"], [(planet, CX, 1150, 1.2, 0, {"base": "#E8C07A"})], "SUN RISES IN THE WEST", None,
      lambda c, t, D: sun(c, lerp(980, 100, clamp(t / D)), lerp(1000, 760, clamp(t / D)), 70)),
    M(P["orange"], [(planet, CX, 1150, 1.2, 0, {"base": "#E8C07A"})], "IT SPINS BACKWARDS", None,
      lambda c, t, D: [line(c, CX + 260 * math.cos(-t * 2 - k * 0.15), 1150 + 90 * math.sin(-t * 2 - k * 0.15), CX + 260 * math.cos(-t * 2 - k * 0.15 - 0.1), 1150 + 90 * math.sin(-t * 2 - k * 0.15 - 0.1), P["gold"], 10, 1 - k / 8) for k in range(8)]),
    I(clock, P["gold"], "VERY SLOW", None, 1.6, speed=0.15),
    T_count(0, 117, lambda v: f"{int(v)} DAYS", "SUNRISE TO SUNRISE", P["orange"], planet, 0.45),
    I(planet, P["purple"], "NOBODY KNOWS WHY", None, 1.2, base="#E8C07A"),
    ], "space"),
 "andromeda": ("Looking 2.5 million years into the past", [
    M(P["purple"], [(galaxy, CX, 1000, 1.2, 0)], "2.5 MILLION LIGHT YEARS", None, stars_field()),
    M(P["purple"], [(galaxy, CX, 1000, 1.0, 0)], "ANDROMEDA GALAXY", "visible to the naked eye", stars_field()),
    T_count(0, 2.5, lambda v: f"{v:.1f}M YEARS", "OLD LIGHT", P["cyan"], galaxy, 0.7),
    M(P["gold"], [(person, CX, 1450, 2.2, 0)] if False else [(glowperson, CX, 1350, 0.9, 0)], "BEFORE MODERN HUMANS"),
    I(eye, P["cyan"], "LOOKING INTO THE PAST", None, 1.4),
    ], "space"),
 "woodfrog": ("The frog that freezes solid", [
    M(P["cyan"], [(frog, CX, 1150, 1.2, 0, {"frozen": 1.0}), (snowflake, 880, 760, 0.6, 0.3)], "FROZEN SOLID", None),
    I(frog, P["green"], "THE WOOD FROG", "North America", 1.3),
    M(P["red"], [(heart, CX, 1100, 1.4, 0), (cross, CX, 1100, 0.9, 0.8) if False else (snowflake, CX, 1100, 0.01, 0)], "HEART STOPS", "no breathing",
      lambda c, t, D: cross(c, CX, 1100, 0.9, a=prog(t, 0.8))),
    M(P["cyan"], [(cube, 330, 1150, 1.0, 0), (frog, 760, 1150, 0.7, 0.3, {"frozen": 0.6})], "NATURAL ANTIFREEZE", "sugar protects its cells"),
    M(P["green"], [(sun, CX, 760, 0.6, 0) if False else (frog, CX, 1200, 1.1, 0, {"frozen": 0.0})], "THAWS AND HOPS AWAY", None,
      lambda c, t, D: sun(c, CX, 720, 110)),
    ], "bright"),
 "plankton": ("Thank the ocean for your breath", [
    M(P["cyan"], [(lungs, CX, 1100, 1.2, 0)], "EVERY 2ND BREATH", "comes from the ocean"),
    M(P["green"], [(micro, 300 + (k % 4) * 160, 1000 + (k // 4) * 200, 0.6, k * 0.08) for k in range(8)], "PHYTOPLANKTON", "≈ half of Earth's oxygen"),
    T_count(0, 50, lambda v: f"~{int(v)}%", "OF OUR OXYGEN", P["green"], micro, 1.6),
    M(P["gold"], [(micro, 260 + k * 140, 1250, 0.45, k * 0.1) for k in range(5)], "SUNLIGHT POWERED", None,
      lambda c, t, D: (sun(c, CX, 780, 110), water(c, 1180, t, "#1D4ED8", 0.45))),
    I(lungs, P["cyan"], "THANK THE OCEAN", None, 1.3),
    ], "bright"),
 "zanzibar": ("The shortest war in history", [
    M(P["red"], [(clock, CX, 1100, 1.6, 0, {"speed": 3})], "UNDER 40 MINUTES", None),
    M(P["blue"], [(ship, CX, 1250, 1.1, 0)], "1896", "Britain vs Zanzibar", lambda c, t, D: water(c, 1300, t, "#1D4ED8", 0.6)),
    I(clock, P["gold"], "9:00 AM", "war begins", 1.6, speed=0.2),
    I(clock, P["green"], "≈ 9:40 AM", "war over", 1.6, speed=0.2),
    T_count(0, 38, lambda v: f"{int(v)} MIN", "THE WHOLE WAR", P["red"], clock, 0.7),
    ], "dark"),
 "napoleon": ("Napoleon wasn't short", [
    M(P["blue"], [(bicorne, CX, 900, 1.3, 0)], "NAPOLEON WASN'T SHORT", None),
    M(P["blue"], [(ruler, 760, 1400, 1.4, 0, {"frac": 1.0})], "≈ 5 FT 7 IN", "about average for his time",
      lambda c, t, D: (person(c, 400, 1400, 2.1), bicorne(c, 400, 870, 0.45, t, P["blue"]))),
    M(P["gold"], [(ruler, 360, 1400, 1.2, 0, {"frac": 0.8}), (ruler, 720, 1400, 1.2, 0.3, {"frac": 1.0})], "FRENCH INCHES", "were longer than British ones"),
    M(P["pink"], [(bicorne, CX, 1150, 0.5, 0)], "BRITISH CARTOONS", "drew him tiny", lambda c, t, D: person(c, CX, 1400, 0.9)),
    I(bicorne, P["purple"], "A 200-YEAR MYTH", None, 1.3),
    ], "dark"),
 "vikings": ("Vikings never wore horns", [
    M(P["red"], [(helmet, CX, 1150, 1.4, 0)], "NO HORNS", None, lambda c, t, D: cross(c, CX, 1050, 1.1, a=prog(t, 0.6))),
    M(P["gold"], [(helmet, CX, 1150, 1.3, 0)], "NEVER FOUND", "no horned battle helmet", lambda c, t, D: text(c, "?", CX, 760, 140, P["gold"], prog(t, 0.4), face="Inter Black")),
    T_count(1700, 1800, lambda v: f"{int(v)}s", "WHEN THE MYTH GREW", P["purple"], helmet, 0.8),
    M(P["pink"], [(note, 330, 1100, 1.0, 0), (helmet, 760, 1150, 0.8, 0.3)], "OPERA COSTUMES", None),
    I(helmet, P["cyan"], "SIMPLE AND ROUND", None, 1.4, horns=False),
    ], "dark"),
 "goldfish": ("Goldfish memory myth", [
    M(P["orange"], [(fish, CX, 1150, 1.3, 0)], "NOT 3 SECONDS", None, lambda c, t, D: cross(c, 860, 820, 0.35, a=prog(t, 0.5))),
    T_count(0, 5, lambda v: f"{int(v)} MONTHS", "MEMORY", P["orange"], fish, 0.9),
    M(P["gold"], [(fish, 380, 1150, 0.9, 0)], "LEVER TRAINING", None, lambda c, t, D: (rrect(c, 700, 1000, 60, 260, 20, fill="#9FB4FF"), circle(c, 730, 990, 40, fill=P["red"]))),
    M(P["cyan"], [(fish, 380, 1150, 0.9, 0), (note, 780, 1000, 0.7, 0.3)], "COMES TO SOUNDS"),
    I(fish, P["pink"], "IT REMEMBERS YOU", None, 1.3),
    ], "bright"),
 "glow": ("Your body glows in the dark", [
    I(glowperson, P["cyan"], "YOU GLOW", "in the dark", 1.1),
    I(glowperson, P["purple"], "VISIBLE LIGHT", "a tiny amount", 1.1),
    T_count(1, 1000, lambda v: f"{int(v)}× TOO WEAK", "FOR HUMAN EYES", P["cyan"], eye, 0.8),
    I(camera, P["blue"], "ULTRA-SENSITIVE CAMERAS", "Japan", 1.4),
    M(P["gold"], [(glowperson, CX, 1350, 0.9, 0)], "FACE GLOWS MOST", None, lambda c, t, D: halo(c, CX, 830, 200, "#FFE9A8", 0.6)),
    ], "space"),
 "banana": ("Bananas are radioactive", [
    M(P["gold"], [(bananaf, CX, 1150, 1.4, 0)], "RADIOACTIVE", None, lambda c, t, D: halo(c, CX, 1120, 400, "#C6FF5A", 0.25 + 0.1 * math.sin(t * 6))),
    M(P["green"], [(bananaf, 330, 1150, 0.8, 0), (atom, 760, 1100, 0.8, 0.3)], "POTASSIUM-40"),
    I(bananaf, P["cyan"], "YOU'RE SAFE", None, 1.3),
    M(P["gold"], [(bananaf, 160 + (k % 5) * 190, 900 + (k // 5) * 230, 0.4, k * 0.05) for k in range(15)], "IMPOSSIBLE AMOUNT"),
    M(P["purple"], [(person_cells, CX, 1200, 1.1, 0)], "YOU ARE TOO", None, lambda c, t, D: halo(c, CX, 1050, 380, "#C6FF5A", 0.2)),
    ], "bright"),
 "mars": ("Blue sunsets on Mars", [
    M(P["blue"], [], "BLUE SUNSETS", None, lambda c, t, D: (halo(c, CX, 1200, 560, "#3A8BFF", 0.8), sun(c, CX, 1220, 60), dunes(c, CX, 1450, 1.2, t, P["orange"]))),
    M(P["orange"], [(planet, CX, 1150, 1.2, 0, {"base": "#C1440E"})], "NASA ROVERS", "photographed them"),
    M(P["cyan"], [], "DUST SCATTERS BLUE LIGHT", None, lambda c, t, D: ([circle(c, (k * 211 + t * 40) % W, 800 + (k * 97) % 700, 4, fill="#E8B060", a=0.7) for k in range(60)], halo(c, CX, 1200, 380, "#3A8BFF", 0.6))),
    M(P["blue"], [], "BLUE AROUND THE SUN", None, lambda c, t, D: (halo(c, CX, lerp(1050, 1250, clamp(t / D)), 480, "#3A8BFF", 0.9), sun(c, CX, lerp(1050, 1250, clamp(t / D)), 55), dunes(c, CX, 1450, 1.2, t, P["orange"]))),
    T_vs(lambda c, x, y, s, t, col: (halo(c, x, y, 260 * s, "#FF8A3D", 0.9), sun(c, x, y, 60 * s)), lambda c, x, y, s, t, col: (halo(c, x, y, 260 * s, "#3A8BFF", 0.9), sun(c, x, y, 60 * s)), "EARTH", "MARS", P["blue"], P["orange"], P["cyan"], "VS", 1.0, 1.0),
    ], "space"),
 "neptune": ("One year on Neptune", [
    T_count(0, 165, lambda v: f"{int(v)} YEARS", "1 YEAR ON NEPTUNE", P["blue"], planet, 0.5),
    M(P["blue"], [(planet, CX, 1150, 1.1, 0, {"base": "#3A6BFF"})], "DISCOVERED 1846"),
    M(P["cyan"], [], "FIRST ORBIT: 2011", None, lambda c, t, D: (ellipse(c, CX, 1150, 420, 160, stroke="#9FB4FF", lw=3), sun(c, CX, 1150, 70), planet(c, CX + 420 * math.cos(math.pi / 2 + clamp(t / D) * 2 * math.pi), 1150 + 160 * math.sin(math.pi / 2 + clamp(t / D) * 2 * math.pi), 0.2, t, P["cyan"], base="#3A6BFF"))),
    I(cake, P["pink"], "NO FIRST BIRTHDAY", None, 1.2),
    M(P["blue"], [(planet, 820, 1150, 0.35, 0, {"base": "#3A6BFF"})], "SO FAR FROM THE SUN", None, lambda c, t, D: sun(c, 150, 1150, 120)),
    ], "space"),
 "jupiter": ("1,300 Earths inside Jupiter", [
    T_count(0, 1300, lambda v: f"{int(v):,}", "EARTHS INSIDE JUPITER", P["orange"], planet, 0.75),
    I(planet, P["orange"], "BIGGEST PLANET", None, 1.4, bands=["#E8C79A", "#C98A5A", "#F2DDB8", "#B5744A", "#E8C79A"]),
    M(P["gold"], [(planet, 330, 1150, 0.9, 0, {"bands": ["#E8C79A", "#C98A5A", "#F2DDB8", "#B5744A"]})], "2.5× ALL OTHER PLANETS", None,
      lambda c, t, D: [planet(c, 700 + (k % 3) * 110, 1050 + (k // 3) * 140, 0.18, t, P["gold"], base=["#9FB4FF", "#E6C27A", "#38E1FF", "#C1440E", "#E8C07A", "#3A6BFF", "#BBBBBB"][k]) for k in range(7)]),
    M(P["red"], [(planet, CX, 1150, 1.5, 0, {"bands": ["#E8C79A", "#C98A5A", "#F2DDB8", "#B5744A"]})], "STORM BIGGER THAN EARTH", None,
      lambda c, t, D: (ellipse(c, CX + 120, 1230, 120, 70, fill="#C1440E"), earth(c, CX + 120, 1230, 45))),
    I(planet, P["red"], "RAGING FOR CENTURIES", None, 1.3, bands=["#E8C79A", "#C98A5A", "#F2DDB8", "#B5744A"]),
    ], "space"),
 "bones": ("Babies have 300 bones", [
    T_vs(lambda c, x, y, s, t, col: person(c, x, y + 200 * s, 1.2 * s), lambda c, x, y, s, t, col: person(c, x, y + 250 * s, 2.0 * s), "≈ 300", "206", P["cyan"], P["gold"], P["cyan"], "→", 1.0, 1.0),
    I(bone, P["purple"], "WHERE DO THEY GO?", None, 1.4),
    M(P["green"], [(bone, 360, 1100, 0.6, 0, {"rot": 0.3}), (bone, 720, 1100, 0.6, 0, {"rot": -0.3})], "THEY FUSE", None),
    I(skull, P["cyan"], "LIKE YOUR SKULL", None, 1.3),
    I(skull, P["pink"], "BABY SOFT SPOTS", None, 1.0),
    ], "bright"),
 "crows": ("Crows hold grudges", [
    I(crow, P["purple"], "CROWS REMEMBER FACES", None, 1.2),
    M(P["cyan"], [(mask, 330, 1100, 0.8, 0), (crow, 760, 1150, 0.6, 0.3)], "THE MASK EXPERIMENT"),
    M(P["red"], [(mask, 330, 1100, 0.8, 0)] + [(crow, 700 + (k % 2) * 200, 950 + (k // 2) * 260, 0.35, 0.2 + k * 0.15) for k in range(4)], "YEARS LATER", "still scolding the mask"),
    M(P["purple"], [(crow, 220 + k * 220, 1150 + (k % 2) * 80, 0.35, k * 0.12) for k in range(4)], "EVEN NEW CROWS"),
    I(crow, P["gold"], "THEY TEACH EACH OTHER", None, 1.2),
    ], "dark"),
 "rats": ("Rats laugh when tickled", [
    I(rat, P["pink"], "RATS LAUGH", None, 1.1),
    M(P["cyan"], [(mic, 330, 1250, 0.9, 0), (rat, 760, 1150, 0.6, 0.3)], "SPECIAL MICROPHONES", None),
    M(P["purple"], [(rat, CX, 1200, 0.9, 0)], "TOO HIGH TO HEAR", None, lambda c, t, D: waves(c, CX + 300, 1050, 1.0, t, P["purple"], 4, 1)),
    M(P["gold"], [(hand, 330, 1100, 0.9, 0), (rat, 760, 1200, 0.6, 0.2)], "THEY WANT MORE"),
    I(rat, P["green"], "JUST LIKE KIDS", None, 1.1),
    ], "bright"),
 "pineapple": ("A pineapple takes 2 years", [
    T_count(0, 2, lambda v: f"{v:.1f} YEARS", "TO GROW ONE", P["gold"], pineapple, 0.8),
    M(P["green"], [(pineapple, CX, 1250, 1.0, 0)], "ONE FRUIT PER PLANT"),
    I(pineapple, P["gold"], "NOT ONE FRUIT", None, 1.2),
    M(P["pink"], [(berry, 260 + (k % 5) * 140, 950 + (k // 5) * 140, 0.6, k * 0.04) for k in range(15)] if False else [(pineapple, CX, 1200, 1.1, 0)], "DOZENS OF BERRIES", "fused together"),
    I(pineapple, P["orange"], "THINK ABOUT IT", None, 1.2),
    ], "bright"),
 "baikal": ("The deepest, oldest lake", [
    T_count(0, 20, lambda v: f"~{int(v)}%", "OF UNFROZEN SURFACE FRESH WATER", P["cyan"], lake, 0.8),
    I(lake, P["blue"], "LAKE BAIKAL", "Russia", 1.2),
    T_count(0, 1.6, lambda v: f"{v:.1f} KM DEEP", "DEEPEST LAKE", P["blue"], lake, 0.8),
    T_count(0, 25, lambda v: f"{int(v)} MILLION", "YEARS OLD", P["gold"], lake, 0.8),
    I(lake, P["purple"], "OLDEST LAKE ON EARTH", None, 1.2),
    ], "dark"),
 "australia": ("Australia is wider than the Moon", [
    M(P["gold"], [], "AUSTRALIA > MOON", None, lambda c, t, D: (mapc("AUS", Proj(112, 155, -44, -9, 90, 800, 900, 700))(c, 0, 0, 1, t, P["gold"]), moon(c, CX, 1150, 380 * 3474 / 4000 * prog(t, 0.8, 0.6) + 1))),
    T_count(0, 3474, lambda v: f"{int(v):,} KM", "MOON DIAMETER", P["cyan"], lambda c, x, y, s, t, col: moon(c, x, y, 200 * s), 1.0),
    T_count(0, 4000, lambda v: f"~{int(v):,} KM", "AUSTRALIA, EAST TO WEST", P["gold"], lambda c, x, y, s, t, col: mapc("AUS", Proj(112, 155, -44, -9, 140, 760, 900, 640))(c, 0, 0, 1, t, col), 1.0),
    M(P["green"], [], "AUSTRALIA WINS", None, lambda c, t, D: (mapc("AUS", Proj(112, 155, -44, -9, 90, 800, 900, 700))(c, 0, 0, 1, t, P["green"]), moon(c, lerp(-300, CX, ease(clamp(t / 1.2))), 1150, 347, 0.75))),
    I(globe, P["purple"], "SPACE IS SMALLER", None, 1.2),
    ], "bright"),
 "antarctica": ("The biggest desert is ice", [
    I(dunes, P["orange"], "NOT THE SAHARA", None, 1.0),
    M(P["cyan"], [(penguin, CX, 1150, 1.0, 0)], "ANTARCTICA", None, lambda c, t, D: dunes(c, CX, 1450, 1.2, t, P["cyan"], icy=True)),
    M(P["blue"], [(cloud, CX, 900, 1.0, 0)], "DESERT = LITTLE RAIN", "not heat", lambda c, t, D: [circle(c, CX - 150 + k * 100, 1100 + ((t * 300 + k * 80) % 300), 10, fill="#38E1FF") for k in range(4)]),
    T_vs(lambda c, x, y, s, t, col: dunes(c, x, y, 0.5 * s, t, P["orange"]), lambda c, x, y, s, t, col: dunes(c, x, y, 0.5 * s, t, P["cyan"], icy=True), "HOT DESERTS", "ANTARCTICA", P["cyan"], P["orange"], P["cyan"], ">", 1.0, 1.0),
    M(P["cyan"], [(penguin, CX, 1150, 1.0, 0)], "A DESERT OF ICE", None, lambda c, t, D: dunes(c, CX, 1450, 1.2, t, P["cyan"], icy=True)),
    ], "bright"),
 "pluto": ("Russia is bigger than Pluto", [
    T_vs(lambda c, x, y, s, t, col: mapc("RUS", Proj(25, 190, 40, 80, x - 260, y - 160, 520, 280))(c, 0, 0, 1, t, P["red"]), lambda c, x, y, s, t, col: planet(c, x, y, 0.8 * s, t, col, base="#C9B79C"), "RUSSIA", "PLUTO", P["purple"], P["red"], "#C9B79C", ">", 1.0, 1.0),
    T_count(0, 16.7, lambda v: f"{v:.1f}M KM²", "PLUTO'S SURFACE", "#C9B79C", lambda c, x, y, s, t, col: planet(c, x, y, 1.0 * s, t, col, base="#C9B79C"), 1.0),
    T_count(0, 17.1, lambda v: f"{v:.1f}M KM²", "RUSSIA", P["red"], lambda c, x, y, s, t, col: mapc("RUS", Proj(25, 190, 40, 80, 60, 760, 960, 500))(c, 0, 0, 1, t, col), 1.0),
    M(P["red"], [], "MORE LAND THAN PLUTO", None, lambda c, t, D: mapc("RUS", Proj(25, 190, 40, 80, 60, 820, 960, 480))(c, 0, 0, 1, t, P["red"])),
    I(planet, P["purple"], "PLUTO IS SMALL", None, 0.9, base="#C9B79C"),
    ], "space"),
 "stomach": ("Your stomach renews itself", [
    I(stomach, P["pink"], "NEW LINING EVERY FEW DAYS", None, 1.4),
    M(P["green"], [(stomach, CX, 1150, 1.2, 0)], "POWERFUL ACID", "dissolves some metals"),
    M(P["cyan"], [(micro, 300 + (k % 4) * 160, 1000 + (k // 4) * 220, 0.5, k * 0.08, ) for k in range(8)], "CONSTANTLY REPLACED"),
    T_count(0, 5, lambda v: f"3–{max(3, int(v))} DAYS", "FULL RENEWAL", P["pink"], stomach, 0.9),
    I(person_cells, P["purple"], "ALWAYS REBUILDING", None, 1.1),
    ], "bright"),
 "sharks": ("Sharks have no bones", [
    M(P["blue"], [(sharkf, CX, 1150, 1.0, 0)], "ZERO BONES", None, lambda c, t, D: (bone(c, CX, 850, 0.6, t, P["red"]), cross(c, CX, 850, 0.5, a=prog(t, 0.5)))),
    I(sharkf, P["cyan"], "CARTILAGE", None, 1.0),
    M(P["pink"], [(face, CX, 1150, 1.2, 0)], "LIKE YOUR EARS + NOSE"),
    M(P["blue"], [(sharkf, CX, 1150, 1.0, 0)], "LIGHTER THAN BONE", None, lambda c, t, D: water(c, 1450, t, "#1D4ED8", 0.4)),
    M(P["green"], [], "FAST TURNS", None, lambda c, t, D: (c.save(), c.translate(CX, 1150), c.rotate(t * 1.5), sharkf(c, 0, 0, 0.8, t, P["green"]), c.restore())),
    ], "dark"),
 "hummingbird": ("A heart beating 1,000 times a minute", [
    T_count(0, 1200, lambda v: f"{int(v):,} BPM", "HUMMINGBIRD HEART", P["red"], heart, 0.8),
    T_vs(heart, heart, "HUMMINGBIRD", "YOU", P["red"], P["red"], P["pink"], "VS", 0.6, 0.35),
    I(hummingbird, P["green"], "DOZENS OF FLAPS / SECOND", None, 1.3),
    M(P["cyan"], [(hummingbird, CX, 1150, 1.2, 0)], "FLIES BACKWARDS", None),
    I(hummingbird, P["gold"], "ALWAYS EATING", None, 1.3),
    ], "bright"),
}

def get(name):
    title, scenes, music = SP[name]
    col = PAL["cyan"]
    lines = open(f"/home/claude/facts/f25/{name}/lines.txt").read().strip().split("\n")
    keys = [autokey(l) for l in lines]
    v = NeoVideo(f"f25/{name}", scenes + [T_follow(col)], keys=keys, music=music)
    return v, title

if __name__ == "__main__":
    n = sys.argv.pop(1); v, title = get(n); main(v, title)
