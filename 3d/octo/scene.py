import sys, math, random
sys.path.insert(0, "/home/claude")
from lib3d import *
import bpy
from mathutils import Vector
args = sys.argv[1:]
SC = int(args[0]); MODE = args[1] if len(args) > 1 else "anim"; RES = float(args[2]) if len(args) > 2 else 0.42
DUR = [95, 70, 75, 45, 120, 75]
T = DUR[SC]
setup(T, RES)
sky((0.12, 0.62, 0.82), (0.0, 0.16, 0.38), 1.0, 0.55)
sun((25, 0, 160), 3.2, (0.85, 0.95, 1.0))
SAND = mat("sand", (0.86, 0.74, 0.52), 0.85); link_bump(SAND, 4, 0.4)
G = add_ground(SAND)
rnd = random.Random(5)
ROCK = mat("rock", (0.35, 0.38, 0.42), 0.9)
for _ in range(22):
    a = rnd.uniform(0, 6.28); r = rnd.uniform(2.2, 11)
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=rnd.uniform(0.25, 0.9), location=(r*math.cos(a), r*math.sin(a) + 2, 0))
    o = bpy.context.object; o.scale.z = rnd.uniform(0.4, 0.8); o.data.materials.append(ROCK)
    if o.location.y < 1.6: o.location.y += 3.5
KELP = mat("kelp", (0.12, 0.55, 0.25), 0.7)
kelps = []
for _ in range(16):
    a = rnd.uniform(0.3, 2.8); r = rnd.uniform(2.5, 9)
    h = rnd.uniform(1.8, 4.0); x, y = r*math.cos(a), r*math.sin(a) + 1.5
    bpy.ops.mesh.primitive_cylinder_add(radius=0.06, depth=h, location=(x, y, h/2), vertices=8)
    o = bpy.context.object; o.data.materials.append(KELP); kelps.append((o, rnd.uniform(0, 6)))
for o, ph in kelps:
    for f in range(1, T+1, 6):
        o.rotation_euler = (0.08*math.sin(f*0.08 + ph), 0.06*math.cos(f*0.07 + ph), 0); o.keyframe_insert("rotation_euler", frame=f)
# bubbles
BUB = glow_mat((0.8, 0.92, 1.0), 0.8)[0]
for _ in range(30):
    x, y = rnd.uniform(-2.5, 2.5), rnd.uniform(0.8, 4); s = rnd.uniform(0.015, 0.04)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=s, location=(x, y, rnd.uniform(0, 1)), segments=12, ring_count=6)
    o = bpy.context.object; o.data.materials.append(BUB); z0 = o.location.z; sp = rnd.uniform(0.02, 0.04)
    o.location.z = z0; o.keyframe_insert("location", frame=1); o.location.z = z0 + sp*T; o.keyframe_insert("location", frame=T)
    for fc in []: pass

# ---------- octopus ----------
SKIN = mat("octo", (0.98, 0.28, 0.10), 0.4, sss=0.2)
def octopus(alpha=1.0):
    root = bpy.data.objects.new("OCTO", None); bpy.context.collection.objects.link(root)
    m = SKIN if alpha >= 1 else mat("octo_glass", (0.92, 0.36, 0.20), 0.3, alpha=alpha)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=(0, 0.12, 0.85), segments=48, ring_count=24)
    mantle = bpy.context.object; mantle.scale = (0.5, 0.52, 0.68); mantle.rotation_euler = (math.radians(-18), 0, 0)
    mantle.data.materials.append(m); bpy.ops.object.shade_smooth(); mantle.parent = root
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=(0, -0.05, 0.38), segments=48, ring_count=24)
    head = bpy.context.object; head.scale = (0.42, 0.4, 0.3); head.data.materials.append(m); bpy.ops.object.shade_smooth(); head.parent = root
    W_ = mat("eyew", (0.95, 0.95, 0.9), 0.3); P_ = mat("pupil", (0.02, 0.02, 0.03), 0.1)
    for sx in (-1, 1):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.11, location=(sx*0.2, -0.32, 0.5)); e = bpy.context.object; e.data.materials.append(W_); bpy.ops.object.shade_smooth(); e.parent = root
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.06, location=(sx*0.21, -0.41, 0.5)); p = bpy.context.object; p.scale.x = 0.6; p.data.materials.append(P_); bpy.ops.object.shade_smooth(); p.parent = root
    tents = []
    for k in range(8):
        cu = bpy.data.curves.new(f"t{k}", 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = 0.075; cu.bevel_resolution = 4; cu.use_fill_caps = True
        sp = cu.splines.new('NURBS'); sp.points.add(13); sp.use_endpoint_u = True; sp.order_u = 4
        for i, p in enumerate(sp.points): p.radius = 1.0 - 0.88 * i / 13
        ob = bpy.data.objects.new(f"tent{k}", cu); bpy.context.collection.objects.link(ob); ob.parent = root; cu.materials.append(SKIN)
        tents.append(ob)
    return root, mantle, tents
def tent_pose(tents, t, mode, amp=1.0):
    for k, ob in enumerate(tents):
        a0 = 2*math.pi*k/8 + math.pi/8; pts = ob.data.splines[0].points; n = len(pts)
        for i, p in enumerate(pts):
            u = i/(n-1)
            if mode == "swim":
                r = 0.22 + 0.32*u*(0.75 + 0.25*math.sin(4*t + k)); z = 0.3 - 1.7*u
                a = a0 + 0.15*math.sin(3*t + u*4 + k)
            else:
                L = 1.55; r = 0.22 + L*u; z = 0.3 - 0.28*u + 0.1*u*math.sin(2.2*t + k*1.1 + u*5)*amp
                z = max(0.06 + 0.04*(1-u), z)
                a = a0 + 0.22*math.sin(1.6*t + k*1.7 + u*3.5)*u*amp
                if mode == "crawl": z += 0.22*max(0, math.sin(5*t + k*math.pi/2))*math.sin(math.pi*u)
                curl = max(0, u - 0.78)/0.22; z += 0.25*curl*curl*(0.6 + 0.4*math.sin(t*2 + k))
            p.co = (r*math.cos(a), r*math.sin(a), z, 1)
def anim_tents(tents, mode_of, amp=1.0, step=2):
    for f in list(range(1, T+1, step)) + [T]:
        t = f / 30; tent_pose(tents, t, mode_of(f), amp)
        for ob in tents:
            for p in ob.data.splines[0].points: p.keyframe_insert("co", frame=f)
def hearts(root, sys_col=(1, 0.1, 0.15)):
    out = []
    for name, loc, col, r in (("bl", (-0.22, 0.12, 0.72), (0.05, 0.25, 1), 0.07), ("br", (0.22, 0.12, 0.72), (0.05, 0.25, 1), 0.07), ("sys", (0, 0.15, 0.85), sys_col, 0.11)):
        gm, mix = glow_mat(col, 6); bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=loc); h = bpy.context.object
        h.data.materials.append(gm); h.parent = root; out.append((h, gm))
    return out
def beat(h, f0, f1, rate=10, amp=0.25, stop_at=None):
    for f in range(f0, f1 + 1, 2):
        s = 1 + amp*max(0, math.sin(2*math.pi*f/rate)) if (stop_at is None or f < stop_at) else 0.85
        h.scale = (s, s, s); h.keyframe_insert("scale", frame=f)
def emis(gm, f, v):
    em = [n for n in gm.node_tree.nodes if n.type == 'EMISSION'][0]; em.inputs[1].default_value = v; em.inputs[1].keyframe_insert("default_value", frame=f)

if SC == 0:
    root, mantle, tents = octopus(); anim_tents(tents, lambda f: "idle")
    for f, z in ((1, 0.0), (T, 0.0)): root.location = (0, 0, z); root.keyframe_insert("location", frame=f)
    c, lk = cam((0.5, -3.4, 0.55), (0, 0, 0.6), 24)
    c.keyframe_insert("location", frame=1); c.location = (0.3, -2.6, 0.6); c.keyframe_insert("location", frame=T)
elif SC in (1, 2, 3):
    root, mantle, tents = octopus(alpha=0.3); anim_tents(tents, lambda f: "idle", 0.6)
    hs = hearts(root)
    if SC == 1:
        for h, gm in hs[:2]: beat(h, 1, T, 12, 0.3); emis(gm, 1, 0.8); emis(gm, 15, 3.5)
        beat(hs[2][0], 1, T, 12, 0.0); emis(hs[2][1], 1, 0.6)
        c, lk = cam((0.9, -1.9, 0.9), (0, 0.1, 0.75), 30); c.keyframe_insert("location", frame=1); c.location = (0.6, -1.6, 0.85); c.keyframe_insert("location", frame=T)
    elif SC == 2:
        for h, gm in hs[:2]: beat(h, 1, T, 12, 0.15); emis(gm, 1, 1.5)
        beat(hs[2][0], 1, T, 12, 0.35); emis(hs[2][1], 1, 1.0); emis(hs[2][1], 12, 10)
        c, lk = cam((-0.7, -1.7, 0.95), (0, 0.12, 0.8), 30); c.keyframe_insert("location", frame=1); c.location = (-0.4, -1.5, 0.9); c.keyframe_insert("location", frame=T)
    else:
        beat(hs[2][0], 1, T, 12, 0.35); emis(hs[2][1], 1, 9)
        for h, gm in hs[:2]: emis(gm, 1, 1.2)
        c, lk = cam((0, -2.6, 0.9), (0, 0.15, 0.85), 28); c.keyframe_insert("location", frame=1); c.location = (0, -0.75, 0.86); c.keyframe_insert("location", frame=T)
elif SC == 4:
    root, mantle, tents = octopus(alpha=0.35); hs = hearts(root)
    anim_tents(tents, lambda f: "idle" if f < 18 else "swim")
    for h, gm in hs[:2]: beat(h, 1, T, 12, 0.25); emis(gm, 1, 2)
    beat(hs[2][0], 1, T, 12, 0.35, stop_at=38); emis(hs[2][1], 1, 9); emis(hs[2][1], 36, 9); emis(hs[2][1], 44, 0.0)
    for f in range(1, T+1, 2):
        u = max(0, (f - 15) / (T - 15)); root.location = (0, 0.6*u, 2.2*(u**0.85)); root.rotation_euler = (math.radians(-12*min(1, u*4)), 0, 0)
        root.keyframe_insert("location", frame=f); root.keyframe_insert("rotation_euler", frame=f)
    c, lk = cam((1.2, -3.6, 0.7), (0, 0, 0.8), 24)
    for f in range(1, T+1, 4):
        u = max(0, (f - 15) / (T - 15)); lk.location = (0, 0.3*u, 0.8 + 1.9*(u**0.85)); lk.keyframe_insert("location", frame=f)
        c.location = (1.2, -3.6, 0.7 + 1.5*u); c.keyframe_insert("location", frame=f)
elif SC == 5:
    root, mantle, tents = octopus(); anim_tents(tents, lambda f: "crawl")
    root.rotation_euler = (0, 0, math.radians(90))
    for f in range(1, T+1, 2):
        root.location = (-0.9 + 1.6*f/T, 0, 0.03*math.sin(f*0.35)); root.keyframe_insert("location", frame=f)
    c, lk = cam((0.0, -3.3, 0.5), (0, 0, 0.55), 24)
    for f in (1, T): lk.location = (-0.5 + 1.0*f/T, 0, 0.55); lk.keyframe_insert("location", frame=f)
output(f"octo/r{SC}", T, MODE, int(args[3]) if len(args) > 3 else None)
