import sys, math, random
sys.path.insert(0, "/home/claude")
from lib3d import *
import bpy
from mathutils import Vector
args = sys.argv[1:]
SC = int(args[0]); MODE = args[1] if len(args) > 1 else "anim"; RES = float(args[2]) if len(args) > 2 else 0.42
DUR = [100, 85, 65, 85, 110]
T = DUR[SC]
setup(T, RES)
import os
if os.environ.get('VT'): bpy.context.scene.view_settings.view_transform=os.environ['VT']
if os.environ.get('LOOK'): bpy.context.scene.view_settings.look=os.environ['LOOK']
sky((0.95, 0.85, 0.7), (0.9, 0.6, 0.45), 0.35, -0.25)
sun((50, 0, 200), 2.8, (1, 0.93, 0.82))
bpy.ops.object.light_add(type='AREA', location=(-2, -3, 3)); a = bpy.context.object; a.data.energy = 120; a.data.size = 3; a.rotation_euler = (math.radians(50), 0, math.radians(-35))
bpy.ops.object.light_add(type='AREA', location=(2.5, -1, 2)); a = bpy.context.object; a.data.energy = 50; a.data.size = 2; a.data.color = (0.7, 0.85, 1); a.rotation_euler = (math.radians(60), 0, math.radians(60))
# cosy room
WALL = mat("wall", (0.95, 0.42, 0.3), 0.85)
bpy.ops.mesh.primitive_plane_add(size=30, location=(0, 3, 4), rotation=(math.pi/2, 0, 0)); bpy.context.object.data.materials.append(WALL)
FLOOR = mat("floor", (0.62, 0.4, 0.24), 0.6); link_bump(FLOOR, 25, 0.1); add_ground(FLOOR)
RUG = mat("rug", (0.2, 0.55, 0.75), 0.9)
bpy.ops.mesh.primitive_cylinder_add(radius=1.6, depth=0.02, location=(0, 0.3, 0.01), vertices=64); bpy.context.object.data.materials.append(RUG)
SOFA = mat("sofa", (0.25, 0.3, 0.75), 0.8)
for loc, s in (((0, 2.4, 0.45), (2.6, 0.45, 0.45)), ((0, 2.75, 1.0), (2.6, 0.2, 0.55)), ((-2.5, 2.4, 0.75), (0.25, 0.5, 0.7)), ((2.5, 2.4, 0.75), (0.25, 0.5, 0.7))):
    bpy.ops.mesh.primitive_cube_add(location=loc); o = bpy.context.object; o.scale = s; o.data.materials.append(SOFA)
    b = o.modifiers.new("b", 'BEVEL'); b.width = 0.15; b.segments = 4; bpy.ops.object.shade_smooth()
for x, col in ((-1.3, (1, 0.8, 0.2)), (1.4, (0.95, 0.3, 0.45))):
    bpy.ops.mesh.primitive_cube_add(location=(x, 2.1, 1.05)); o = bpy.context.object; o.scale = (0.32, 0.12, 0.3); o.rotation_euler = (0.2, 0, 0.2 if x > 0 else -0.2)
    o.data.materials.append(mat("pil", col, 0.9)); b = o.modifiers.new("b", 'BEVEL'); b.width = 0.1; b.segments = 3; bpy.ops.object.shade_smooth()
# lamp
LAMP = mat("lamp", (1, 0.9, 0.6), 0.5, emit=(1, 0.85, 0.5), estr=4)
bpy.ops.mesh.primitive_cylinder_add(radius=0.03, depth=1.9, location=(-2.4, 1.6, 0.95)); bpy.context.object.data.materials.append(mat("pole", (0.2, 0.2, 0.2), 0.4))
bpy.ops.mesh.primitive_cone_add(radius1=0.38, radius2=0.2, depth=0.45, location=(-2.4, 1.6, 2.0)); bpy.context.object.data.materials.append(LAMP)

# ---------- blob character ----------
TRANSP = SC in (3, 4)
BODY = mat("body", (1.0, 0.72, 0.12), 0.45, sss=0.15) if not TRANSP else mat("bodyg", (1.0, 0.75, 0.2), 0.3, alpha=0.28)
WH = mat("eyew", (0.97, 0.97, 0.95), 0.25); PU = mat("pupil", (0.03, 0.03, 0.05), 0.1); MO = mat("mouth", (0.35, 0.05, 0.08), 0.5)
CH = mat("cheek", (1, 0.45, 0.45), 0.6); TONGUE = mat("tongue", (0.95, 0.4, 0.45), 0.5)
root = bpy.data.objects.new("BLOB", None); bpy.context.collection.objects.link(root)
def part(l, s, m, kind='s', parent=None):
    if kind == 's': bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=l, segments=40, ring_count=20)
    o = bpy.context.object; o.scale = s; o.data.materials.append(m); bpy.ops.object.shade_smooth(); o.parent = parent or root; return o
body = part((0, 0, 0.82), (0.7, 0.62, 0.8), BODY)
for sx in (-1, 1): part((sx*0.32, 0, 0.08), (0.2, 0.26, 0.1), BODY)
face = bpy.data.objects.new("FACE", None); bpy.context.collection.objects.link(face); face.parent = root
eyes = []
for sx in (-1, 1):
    e = part((sx*0.22, -0.5, 1.12), (0.16, 0.1, 0.19), WH, parent=face)
    p = part((sx*0.21, -0.6, 1.1), (0.07, 0.05, 0.085), PU, parent=face); eyes.append((e, p))
    part((sx*0.4, -0.5, 0.86), (0.09, 0.04, 0.06), CH, parent=face)
mouth = part((0, -0.6, 0.78), (0.14, 0.05, 0.04), MO, parent=face)
tongue = part((0, -0.63, 0.74), (0.08, 0.03, 0.025), TONGUE, parent=face)
def arm(name, pts):
    cu = bpy.data.curves.new(name, 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = 0.075; cu.bevel_resolution = 4; cu.use_fill_caps = True
    sp = cu.splines.new('NURBS'); sp.points.add(len(pts) - 1); sp.use_endpoint_u = True; sp.order_u = 3
    for p, q in zip(sp.points, pts): p.co = (*q, 1)
    ob = bpy.data.objects.new(name, cu); bpy.context.collection.objects.link(ob); ob.parent = root; cu.materials.append(BODY)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.12, location=pts[-1]); h = bpy.context.object; h.data.materials.append(BODY); bpy.ops.object.shade_smooth(); h.parent = root
    return ob, h
def set_arm(ob, h, pts, f):
    for p, q in zip(ob.data.splines[0].points, pts): p.co = (*q, 1); p.keyframe_insert("co", frame=f)
    h.location = pts[-1]; h.keyframe_insert("location", frame=f)
REST_L = [(-0.62, 0, 0.85), (-0.85, -0.05, 0.6), (-0.82, -0.1, 0.35)]
REST_R = [(0.62, 0, 0.85), (0.85, -0.05, 0.6), (0.82, -0.1, 0.35)]
armL = arm("armL", REST_L); armR = arm("armR", REST_R)
def self_tickle(f):  # right hand wiggles at its own left side / belly
    t = f/30; w = 0.04*math.sin(t*22)
    return [(0.62, -0.1, 0.9), (0.55, -0.6, 0.75), (0.05 + w, -0.66, 0.6 + w)]
def face_mode(f, mode):
    if mode == "laugh":
        mouth.scale = (0.24, 0.06, 0.12 + 0.03*math.sin(f*0.9)); tongue.scale = (0.12, 0.035, 0.045)
        for e, p in eyes: e.scale = (0.16, 0.1, 0.05); p.scale = (0.0, 0.0, 0.0)
    elif mode == "flat":
        mouth.scale = (0.12, 0.04, 0.018); tongue.scale = (0, 0, 0)
        for e, p in eyes: e.scale = (0.16, 0.1, 0.12); p.scale = (0.07, 0.05, 0.075)
    else:
        mouth.scale = (0.11, 0.04, 0.035); tongue.scale = (0, 0, 0)
        for e, p in eyes: e.scale = (0.16, 0.1, 0.19); p.scale = (0.07, 0.05, 0.085)
    for o in [mouth, tongue] + [x for ep in eyes for x in ep]: o.keyframe_insert("scale", frame=f)
def breathe(f, amp=0.02):
    s = 1 + amp*math.sin(f*0.12); body.scale = (0.7*s, 0.62*s, 0.8/s**0.5); body.keyframe_insert("scale", frame=f)

if SC in (0, 2):
    for f in list(range(1, T + 1, 2)) + [T]:
        set_arm(*armR, self_tickle(f), f); set_arm(*armL, REST_L, f); breathe(f)
        face_mode(f, "flat" if SC == 2 else "neutral")
        # pupils look down at the hand
        for e, p in eyes: p.location.z = 1.05; p.keyframe_insert("location", frame=f)
        if SC == 2 and 30 <= f <= 36:  # slow blink
            for e, p in eyes: e.scale.z = 0.02; p.scale.z = 0; e.keyframe_insert("scale", frame=f); p.keyframe_insert("scale", frame=f)
    if SC == 0:
        c, lk = cam((0.0, -4.6, 1.15), (0, 0, 0.85), 38); c.keyframe_insert("location", frame=1); c.location = (0.0, -3.9, 1.05); c.keyframe_insert("location", frame=T)
    else:
        c, lk = cam((-1.7, -3.9, 1.2), (0.05, 0, 0.82), 40); c.keyframe_insert("location", frame=1); c.location = (-1.45, -3.5, 1.1); c.keyframe_insert("location", frame=T)
elif SC == 1:
    # someone else's hand with a feather
    FE = mat("feather", (0.98, 0.98, 1.0), 0.6, sss=0.2); STEM = mat("stem", (0.9, 0.85, 0.75), 0.5)
    fe = bpy.data.objects.new("FEATHER", None); bpy.context.collection.objects.link(fe)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=(0, 0, 0.35)); v = bpy.context.object; v.scale = (0.11, 0.015, 0.38); v.data.materials.append(FE); bpy.ops.object.shade_smooth(); v.parent = fe
    for k in range(9):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=(0, 0, 0.05 + 0.075*k)); b_ = bpy.context.object; b_.scale = (0.16 - 0.012*k, 0.012, 0.03); b_.rotation_euler = (0, 0.3, 0); b_.data.materials.append(FE); bpy.ops.object.shade_smooth(); b_.parent = fe
    bpy.ops.mesh.primitive_cylinder_add(radius=0.012, depth=0.9, location=(0, 0, 0.2)); s_ = bpy.context.object; s_.data.materials.append(STEM); s_.parent = fe
    HAND = mat("hand2", (0.55, 0.85, 0.4), 0.5)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.14, location=(0, 0, -0.2)); hd = bpy.context.object; hd.data.materials.append(HAND); bpy.ops.object.shade_smooth(); hd.parent = fe
    bpy.ops.mesh.primitive_cylinder_add(radius=0.08, depth=2, location=(0, 0, -1.2)); ar = bpy.context.object; ar.data.materials.append(HAND); ar.parent = fe
    fe.rotation_euler = (0, math.radians(-55), 0)
    for f in list(range(1, T + 1, 2)) + [T]:
        t = f/30; u = min(1, f/14)
        fe.location = (0.72 + 1.6*(1 - u), -0.75, 0.62 + 0.09*math.sin(t*24)); fe.rotation_euler = (0, math.radians(-55 + 14*math.sin(t*20)), 0)
        fe.keyframe_insert("location", frame=f); fe.keyframe_insert("rotation_euler", frame=f)
        lau = f > 10
        face_mode(f, "laugh" if lau else "neutral")
        sh = 0.05*math.sin(t*40) if lau else 0; bo = 0.12*abs(math.sin(t*9)) if lau else 0
        root.location = (sh, 0, bo); root.rotation_euler = (0, sh*2, 0); root.keyframe_insert("location", frame=f); root.keyframe_insert("rotation_euler", frame=f)
        up = [(-0.62, 0, 0.9), (-0.95, -0.1, 1.15), (-0.9 + 0.05*math.sin(t*30), -0.15, 1.45)] if lau else REST_L
        set_arm(*armL, up, f); set_arm(*armR, [(0.62, 0, 0.9), (0.95, -0.1, 1.1), (0.85, -0.2, 1.3)] if lau else REST_R, f)
    c, lk = cam((0.5, -4.2, 1.1), (0.15, 0, 0.85), 36); c.keyframe_insert("location", frame=1); c.location = (0.35, -3.7, 1.05); c.keyframe_insert("location", frame=T)
else:
    # transparent blob, glowing brain inside + prediction signal to the hand
    BR = mat("brain", (1, 0.45, 0.6), 0.45, emit=(1, 0.35, 0.55), estr=0.6, sss=0.3)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=(0, 0.1, 1.38), segments=64, ring_count=32); br = bpy.context.object
    br.scale = (0.3, 0.34, 0.2); bpy.ops.object.shade_smooth(); br.data.materials.append(BR)
    tx = bpy.data.textures.new("bt", 'VORONOI'); tx.noise_scale = 0.25
    d = br.modifiers.new("d", 'DISPLACE'); d.texture = tx; d.strength = 0.08
    sub = br.modifiers.new("s", 'SUBSURF'); sub.levels = 1; sub.render_levels = 2
    gm, mix = glow_mat((0.3, 0.9, 1.0), 6)
    for f in list(range(1, T + 1, 2)) + [T]:
        set_arm(*armR, self_tickle(f), f); set_arm(*armL, REST_L, f); breathe(f); face_mode(f, "flat")
    # glowing pulses travelling brain -> hand along an arc
    path = [Vector((0.22, -0.15, 1.42)), Vector((0.62, -0.6, 1.4)), Vector((0.55, -0.95, 0.85)), Vector((0.1, -0.74, 0.62))]
    def bez(u):
        a, b, c_, d_ = path; return (1-u)**3*a + 3*(1-u)**2*u*b + 3*(1-u)*u**2*c_ + u**3*d_
    for k in range(18):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.025, location=bez(k/17), segments=12, ring_count=6); o = bpy.context.object; o.data.materials.append(gm)
    pulses = []
    for k in range(3):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.065, location=path[0], segments=16, ring_count=8); o = bpy.context.object; o.data.materials.append(gm); pulses.append(o)
    for f in range(1, T + 1, 2):
        for k, o in enumerate(pulses):
            u = ((f/30)*0.9 + k/3) % 1; o.location = bez(u); o.keyframe_insert("location", frame=f)
        br.scale = (0.3, 0.34, 0.2) if f % 12 > 2 else (0.32, 0.36, 0.22); br.keyframe_insert("scale", frame=f)
    if SC == 3:
        c, lk = cam((0.9, -3.4, 1.35), (0.2, -0.2, 0.95), 40); c.keyframe_insert("location", frame=1); c.location = (0.7, -2.6, 1.3); c.keyframe_insert("location", frame=T)
    else:
        # "feeling" meter: bars beside the blob shrink (volume turned down)
        bars = []
        for k in range(5):
            col = [(0.2, 0.9, 0.3), (0.6, 0.95, 0.2), (1, 0.85, 0.1), (1, 0.5, 0.1), (1, 0.15, 0.15)][k]
            gmk, _ = glow_mat(col, 3)
            bpy.ops.mesh.primitive_cube_add(location=(-1.05, -0.4, 0.35 + 0.27*k)); b_ = bpy.context.object; b_.scale = (0.26 - 0.0*k, 0.08, 0.1); b_.data.materials.append(gmk); bars.append(b_)
            b = b_.modifiers.new("b", 'BEVEL'); b.width = 0.03; b.segments = 3
        for k, b_ in enumerate(bars):
            off = 30 + (4 - k)*12
            b_.scale = (0.26, 0.08, 0.1); b_.keyframe_insert("scale", frame=1); b_.keyframe_insert("scale", frame=off)
            sc_ = 0.0 if k > 0 else 1.0
            b_.scale = (0.26*sc_, 0.08*sc_, 0.1*sc_); b_.keyframe_insert("scale", frame=off + 6)
        c, lk = cam((-0.3, -4.3, 1.25), (-0.25, 0, 0.9), 33); c.keyframe_insert("location", frame=1); c.location = (-0.45, -3.6, 1.15); c.keyframe_insert("location", frame=T)
output(f"tickle/r{SC}", T, MODE, int(args[3]) if len(args) > 3 else None)
