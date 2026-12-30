import sys, math, random
sys.path.insert(0, "/home/claude")
from lib3d import *
import bpy
from mathutils import Vector
args = sys.argv[1:]
SC = int(args[0]); MODE = args[1] if len(args) > 1 else "anim"; RES = float(args[2]) if len(args) > 2 else 0.42
DUR = [100, 75, 75, 55, 110, 95]
T = DUR[SC]
setup(T, RES)
sky((0.6, 0.8, 1.0), (0.2, 0.5, 0.95), 0.6, 0.0)
sun((48, 0, 200), 3.5, (1, 0.94, 0.85))
bpy.ops.object.light_add(type='AREA', location=(-1.5, -2, 2.5)); a = bpy.context.object; a.data.energy = 35; a.data.size = 3; a.rotation_euler = (math.radians(50), 0, math.radians(-35))
# room: wall + table
WALL = mat("wall", (0.12, 0.5, 0.95), 0.8)
bpy.ops.mesh.primitive_plane_add(size=30, location=(0, 3, 4), rotation=(math.pi/2, 0, 0)); bpy.context.object.data.materials.append(WALL)
STRIPE = mat("stripe", (0.45, 0.25, 0.12), 0.7)
bpy.ops.mesh.primitive_cube_add(location=(0, 2.95, 0.45)); s_ = bpy.context.object; s_.scale = (15, 0.05, 0.55); s_.data.materials.append(STRIPE)
WOOD = mat("wood", (0.62, 0.38, 0.2), 0.55); link_bump(WOOD, 30, 0.15)
bpy.ops.mesh.primitive_cube_add(location=(0, 0.3, -0.06)); tb = bpy.context.object; tb.scale = (3.5, 2.2, 0.06); tb.data.materials.append(WOOD)
FLOOR = mat("floor", (0.5, 0.42, 0.35), 0.8); add_ground(FLOOR).location.z = -1.2
CARD = mat("card", (0.85, 0.66, 0.42), 0.8); WHITE = mat("pw", (0.95, 0.93, 0.88), 0.7); RED = mat("red", (0.85, 0.12, 0.1), 0.6)
CRUST = mat("crust", (0.85, 0.55, 0.25), 0.7); CHEESE = mat("cheese", (1.0, 0.78, 0.25), 0.5, sss=0.2); PEP = mat("pep", (0.7, 0.1, 0.08), 0.5)
GOLD = bpy.data.materials.new("gold"); GOLD.use_nodes = True; b_ = GOLD.node_tree.nodes["Principled BSDF"]
b_.inputs["Base Color"].default_value = (1.0, 0.68, 0.12, 1); b_.inputs["Metallic"].default_value = 1.0; b_.inputs["Roughness"].default_value = 0.28
b_.inputs["Emission Color"].default_value = (1, 0.7, 0.2, 1); b_.inputs["Emission Strength"].default_value = 0.0
def box(loc, lid_open=0.0):
    root = bpy.data.objects.new("BOX", None); bpy.context.collection.objects.link(root); root.location = loc
    bpy.ops.mesh.primitive_cube_add(location=(0, 0, 0.06)); base = bpy.context.object; base.scale = (0.45, 0.45, 0.06); base.data.materials.append(CARD); base.parent = root
    hinge = bpy.data.objects.new("HINGE", None); bpy.context.collection.objects.link(hinge); hinge.parent = root; hinge.location = (0, 0.45, 0.12)
    bpy.ops.mesh.primitive_cube_add(location=(0, -0.45, 0.012)); lid = bpy.context.object; lid.scale = (0.455, 0.455, 0.012); lid.data.materials.append(CARD); lid.parent = hinge
    bpy.ops.mesh.primitive_cylinder_add(radius=0.17, depth=0.004, location=(0, -0.45, 0.026)); lg = bpy.context.object; lg.data.materials.append(RED); lg.parent = hinge
    hinge.rotation_euler = (lid_open, 0, 0); return root, hinge
def pizza(loc):
    root = bpy.data.objects.new("PIZZA", None); bpy.context.collection.objects.link(root); root.location = loc
    bpy.ops.mesh.primitive_cylinder_add(radius=0.38, depth=0.035, location=(0, 0, 0)); c = bpy.context.object; c.data.materials.append(CRUST); c.parent = root
    bpy.ops.mesh.primitive_cylinder_add(radius=0.34, depth=0.02, location=(0, 0, 0.015)); c = bpy.context.object; c.data.materials.append(CHEESE); c.parent = root
    r = random.Random(2)
    for _ in range(11):
        a = r.uniform(0, 6.28); d = r.uniform(0.03, 0.26)
        bpy.ops.mesh.primitive_cylinder_add(radius=0.045, depth=0.01, location=(d*math.cos(a), d*math.sin(a), 0.027)); p = bpy.context.object; p.data.materials.append(PEP); p.parent = root
    return root
_coin_mesh = None
def coin(loc, rot=(0, 0, 0), s=1.0):
    global _coin_mesh
    if _coin_mesh is None:
        bpy.ops.mesh.primitive_cylinder_add(radius=0.12, depth=0.022, vertices=40); o = bpy.context.object; o.data.materials.append(GOLD)
        bpy.ops.object.shade_smooth(); bev = o.modifiers.new("b", 'BEVEL'); bev.width = 0.004; bev.segments = 2
        bpy.ops.object.modifier_apply(modifier="b"); _coin_mesh = o.data
        # embossed B on top
        bpy.ops.object.text_add(location=(0, 0, 0.012)); t = bpy.context.object; t.data.body = "B"; t.data.size = 0.13; t.data.extrude = 0.004
        t.data.align_x = 'CENTER'; t.data.align_y = 'CENTER'
        try: t.data.font = bpy.data.fonts.load("/usr/share/fonts/opentype/inter/Inter-Black.otf")
        except Exception: pass
        t.data.materials.append(GOLD); bpy.ops.object.convert(target='MESH')
        bpy.context.view_layer.objects.active = o; o.select_set(True); t.select_set(True); bpy.ops.object.join(); _coin_mesh = o.data
        o.location = loc; o.rotation_euler = rot; o.scale = (s,)*3; return o
    o = bpy.data.objects.new("coin", _coin_mesh); bpy.context.collection.objects.link(o); o.location = loc; o.rotation_euler = rot; o.scale = (s,)*3; return o
def stack(base, n, s=1.0):
    out = []
    for i in range(n):
        out.append(coin((base[0] + random.uniform(-0.004, 0.004), base[1], base[2] + 0.011*s + i*0.023*s), (0, 0, random.uniform(0, 6.28)), s))
    return out
def gold_glow(f, v):
    n = GOLD.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; n.default_value = v; n.keyframe_insert("default_value", frame=f)
random.seed(4)
if SC == 0:
    b1, h1 = box((-0.35, 0.35, 0)); b2, h2 = box((-0.35, 0.35, 0.125)); pizza((-0.35, 0.35, 0.27))
    h2.rotation_euler = (0, 0, 0); h2.keyframe_insert("rotation_euler", frame=10); h2.rotation_euler = (math.radians(-105), 0, 0); h2.keyframe_insert("rotation_euler", frame=40)
    # coins rain onto the table at the right
    for k in range(40):
        x, y = 0.75 + random.uniform(-0.3, 0.3), 0.15 + random.uniform(-0.3, 0.3); z1 = 0.012 + (k % 8)*0.023 if k < 24 else 0.012
        o = coin((x, y, 2.5), (random.uniform(0, 3), random.uniform(0, 3), 0))
        f0 = 30 + k
        o.keyframe_insert("location", frame=f0); o.keyframe_insert("rotation_euler", frame=f0)
        o.location = (x, y, 0.012 + random.uniform(0, 0.05)); o.rotation_euler = (random.uniform(-0.15, 0.15), random.uniform(-0.15, 0.15), random.uniform(0, 6))
        o.keyframe_insert("location", frame=f0 + 12); o.keyframe_insert("rotation_euler", frame=f0 + 12)
        o.hide_render = True; o.keyframe_insert("hide_render", frame=1); o.hide_render = False; o.keyframe_insert("hide_render", frame=f0)
    c, lk = cam((0.3, -2.4, 1.1), (0.15, 0.3, 0.2), 24)
    c.keyframe_insert("location", frame=1); c.location = (0.2, -1.9, 0.95); c.keyframe_insert("location", frame=T)
elif SC == 1:
    b1, h1 = box((-0.6, 0.5, 0)); b2, h2 = box((-0.6, 0.5, 0.125)); pizza((-0.6, 0.5, 0.27)); h2.rotation_euler = (math.radians(-105), 0, 0)
    for k, (x, y, n) in enumerate([(0.25, 0.1, 18), (0.5, 0.2, 14), (0.38, -0.12, 10), (0.65, -0.05, 7)]):
        st = stack((x, y, 0), n)
    c, lk = cam((0.75, -1.2, 0.55), (0.42, 0.05, 0.22), 32)
    c.keyframe_insert("location", frame=1); c.location = (0.62, -1.0, 0.5); c.keyframe_insert("location", frame=T)
elif SC == 2:
    b1, h1 = box((-0.35, 0.35, 0)); b2, h2 = box((-0.35, 0.35, 0.125)); pizza((-0.35, 0.35, 0.27))
    h2.rotation_euler = (math.radians(-105), 0, 0); h2.keyframe_insert("rotation_euler", frame=45); h2.rotation_euler = (0, 0, 0); h2.keyframe_insert("rotation_euler", frame=65)
    sts = [stack((0.9, 0.0, 0), 12), stack((1.1, 0.25, 0), 9)]
    for st in sts:
        for o in st:
            p0 = o.location.copy(); o.keyframe_insert("location", frame=8)
            o.location = (p0.x - 0.55, p0.y + 0.05, p0.z); o.keyframe_insert("location", frame=40)
    c, lk = cam((0.35, -2.3, 1.0), (0.2, 0.25, 0.2), 26)
    c.keyframe_insert("location", frame=1); c.location = (0.25, -2.0, 0.9); c.keyframe_insert("location", frame=T)
elif SC == 3:
    for k, (x, y, n) in enumerate([(0.0, 0.1, 18), (0.25, 0.2, 14), (-0.2, 0.25, 12), (0.12, -0.12, 9)]): stack((x, y, 0), n)
    gold_glow(1, 0.0); gold_glow(T, 0.9)
    c, lk = cam((0.0, -1.3, 0.25), (0.0, 0.1, 0.2), 30)
    c.keyframe_insert("location", frame=1); lk.keyframe_insert("location", frame=1)
    c.location = (0.0, -1.0, 0.75); lk.location = (0.0, 0.1, 0.35); c.keyframe_insert("location", frame=T); lk.keyframe_insert("location", frame=T)
elif SC == 4:
    pile = bpy.data.objects.new("PILE", None); bpy.context.collection.objects.link(pile)
    rr = random.Random(9)
    for k in range(420):
        u = rr.random(); h = 1 - math.sqrt(u); rad = (1 - h) * 1.2 * math.sqrt(rr.random())
        a = rr.uniform(0, 6.28); o = coin((rad*math.cos(a), rad*math.sin(a), h*1.3), (rr.uniform(-0.6, 0.6), rr.uniform(-0.6, 0.6), rr.uniform(0, 6.28)))
        o.parent = pile
    pile.location = (0, 0.4, 0); pile.scale = (0.15,)*3; pile.keyframe_insert("scale", frame=1); pile.scale = (1,)*3; pile.keyframe_insert("scale", frame=70)
    gold_glow(1, 0.12)
    c, lk = cam((0.0, -1.6, 0.6), (0, 0.4, 0.3), 26)
    c.keyframe_insert("location", frame=1); lk.keyframe_insert("location", frame=1)
    c.location = (0.4, -3.6, 1.6); lk.location = (0, 0.4, 0.7); c.keyframe_insert("location", frame=T); lk.keyframe_insert("location", frame=T)
elif SC == 5:
    # calendar on the wall + confetti
    bpy.ops.mesh.primitive_cube_add(location=(0, 2.9, 1.9)); cal = bpy.context.object; cal.scale = (0.55, 0.03, 0.62); cal.data.materials.append(WHITE)
    bpy.ops.mesh.primitive_cube_add(location=(0, 2.86, 2.38)); top = bpy.context.object; top.scale = (0.55, 0.035, 0.14); top.data.materials.append(RED)
    blk = mat("blk", (0.05, 0.05, 0.06), 0.5); wht = glow_mat((1, 1, 1), 2)[0]
    label3d("MAY", (0, 2.82, 2.38), 0.17, wht, rot=(math.pi/2, 0, 0)); label3d("22", (0, 2.86, 1.82), 0.6, blk, rot=(math.pi/2, 0, 0))
    b1, h1 = box((-0.35, 0.35, 0)); pizza((-0.35, 0.35, 0.13)); h1.rotation_euler = (math.radians(-105), 0, 0)
    stack((0.6, 0.2, 0), 10); stack((0.85, 0.05, 0), 7)
    rr = random.Random(3); cols = [(1, .2, .3), (.2, .8, .3), (1, .8, .1), (.3, .5, 1), (1, .5, .1)]
    cms = [mat(f"cf{i}", c_, 0.5) for i, c_ in enumerate(cols)]
    for k in range(70):
        x, y = rr.uniform(-1.4, 1.4), rr.uniform(-0.4, 2.0); z0 = rr.uniform(2.2, 3.5)
        bpy.ops.mesh.primitive_plane_add(size=0.06, location=(x, y, z0)); o = bpy.context.object; o.data.materials.append(cms[k % 5])
        o.keyframe_insert("location", frame=1); o.rotation_euler = (rr.uniform(0, 6), rr.uniform(0, 6), 0); o.keyframe_insert("rotation_euler", frame=1)
        o.location = (x + rr.uniform(-0.3, 0.3), y, z0 - rr.uniform(2.0, 3.2)); o.rotation_euler = (rr.uniform(6, 14), rr.uniform(6, 14), 0)
        o.keyframe_insert("location", frame=T); o.keyframe_insert("rotation_euler", frame=T)
    c, lk = cam((0.2, -2.6, 1.3), (0.0, 1.2, 1.2), 24)
    c.keyframe_insert("location", frame=1); c.location = (0.1, -2.2, 1.35); c.keyframe_insert("location", frame=T)
output(f"pizza/r{SC}", T, MODE, int(args[3]) if len(args) > 3 else None)
