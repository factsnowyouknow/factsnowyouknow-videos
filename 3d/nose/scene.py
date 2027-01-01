import sys, math, random
sys.path.insert(0, "/home/claude")
from lib3d import *
import bpy
from mathutils import Vector
args = sys.argv[1:]
SC = int(args[0]); MODE = args[1] if len(args) > 1 else "anim"; RES = float(args[2]) if len(args) > 2 else 0.42
DUR = [110, 75, 80, 80]
T = DUR[SC]
setup(T, RES)
sky((0.85, 0.92, 1.0), (0.6, 0.75, 1.0), 0.4, -0.1)
sun((55, 0, 210), 2.6, (1, 0.95, 0.85))
bpy.ops.object.light_add(type='AREA', location=(-2, -3, 3)); a = bpy.context.object; a.data.energy = 130; a.data.size = 3; a.rotation_euler = (math.radians(50), 0, math.radians(-35)); a.visible_glossy = False
bpy.ops.object.light_add(type='AREA', location=(2.5, -1.5, 2)); a = bpy.context.object; a.data.energy = 60; a.data.size = 2; a.data.color = (1, 0.8, 0.9); a.rotation_euler = (math.radians(60), 0, math.radians(60)); a.visible_glossy = False

def sph(l, s, m, parent=None, seg=40):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=l, segments=seg, ring_count=seg//2)
    o = bpy.context.object; o.scale = s; o.data.materials.append(m); bpy.ops.object.shade_smooth()
    if parent: o.parent = parent
    return o
gm, _ = glow_mat((0.2, 0.75, 1.0), 2.5)
gm_dim, _ = glow_mat((0.2, 0.75, 1.0), 0.9)

if SC in (0, 1):
    # bright bedroom: lilac wall, window, plant, bed corner
    WALL = mat("wall", (0.62, 0.5, 0.95), 0.85)
    bpy.ops.mesh.primitive_plane_add(size=30, location=(0, 3, 4), rotation=(math.pi/2, 0, 0)); bpy.context.object.data.materials.append(WALL)
    FLOOR = mat("floor", (0.85, 0.62, 0.38), 0.6); link_bump(FLOOR, 25, 0.1); add_ground(FLOOR)
    WIN = mat("win", (0.8, 0.95, 1), 0.2, emit=(0.75, 0.9, 1), estr=2.5)
    bpy.ops.mesh.primitive_cube_add(location=(1.5, 2.97, 1.9)); o = bpy.context.object; o.scale = (0.7, 0.02, 0.6); o.data.materials.append(WIN)
    FR = mat("frame", (0.97, 0.97, 0.95), 0.4)
    for loc, s in (((1.5, 2.94, 1.9), (0.04, 0.03, 0.62)), ((1.5, 2.94, 1.9), (0.72, 0.03, 0.04)), ((1.5, 2.94, 2.52), (0.76, 0.05, 0.05)), ((1.5, 2.94, 1.28), (0.76, 0.05, 0.05))):
        bpy.ops.mesh.primitive_cube_add(location=loc); o = bpy.context.object; o.scale = s; o.data.materials.append(FR)
    POT = mat("pot", (0.95, 0.45, 0.3), 0.5); LEAF = mat("leaf", (0.15, 0.6, 0.25), 0.5)
    bpy.ops.mesh.primitive_cylinder_add(radius=0.22, depth=0.4, location=(-1.7, 1.6, 0.2)); bpy.context.object.data.materials.append(POT)
    for k in range(7):
        a_ = k*0.9; l = sph((-1.7 + 0.22*math.cos(a_), 1.6 + 0.22*math.sin(a_), 0.75 + 0.1*(k % 3)), (0.1, 0.05, 0.32), LEAF); l.rotation_euler = (0.5*math.sin(a_), 0.5*math.cos(a_), a_)
    BED = mat("bed", (0.98, 0.98, 1), 0.8); BL = mat("blanket", (1, 0.75, 0.2), 0.9)
    bpy.ops.mesh.primitive_cube_add(location=(2.1, 1.7, 0.35)); o = bpy.context.object; o.scale = (0.9, 1.1, 0.3); o.data.materials.append(BL)
    b = o.modifiers.new("b", 'BEVEL'); b.width = 0.12; b.segments = 4; bpy.ops.object.shade_smooth()
    bpy.ops.mesh.primitive_cube_add(location=(2.1, 2.55, 0.75)); o = bpy.context.object; o.scale = (0.75, 0.15, 0.2); o.data.materials.append(BED)
    b = o.modifiers.new("b", 'BEVEL'); b.width = 0.1; b.segments = 4; bpy.ops.object.shade_smooth()

    BODY = mat("body", (0.15, 0.78, 0.7), 0.45, sss=0.15)
    NOSEM = mat("nose", (0.2, 0.86, 0.78), 0.4, sss=0.2)
    WH = mat("eyew", (0.97, 0.97, 0.95), 0.25); PU = mat("pupil", (0.03, 0.03, 0.05), 0.1); MO = mat("mouth", (0.35, 0.05, 0.08), 0.5)
    CH = mat("cheek", (1, 0.5, 0.55), 0.6); HOLE = mat("hole", (0.02, 0.08, 0.07), 0.6)
    root = bpy.data.objects.new("BLOB", None); bpy.context.collection.objects.link(root)
    body = sph((0, 0, 0.82), (0.7, 0.62, 0.8), BODY, root)
    for sx in (-1, 1): sph((sx*0.32, 0, 0.08), (0.2, 0.26, 0.1), BODY, root)
    eyes = []
    for sx in (-1, 1):
        e = sph((sx*0.2, -0.5, 1.2), (0.15, 0.1, 0.17), WH, root)
        p = sph((sx*0.19, -0.6, 1.19), (0.065, 0.05, 0.08), PU, root); eyes.append((e, p))
        sph((sx*0.4, -0.5, 0.88), (0.09, 0.04, 0.06), CH, root)
    nose = sph((0, -0.66, 0.98), (0.16, 0.14, 0.13), NOSEM, root)
    nos = [sph((sx*0.065, -0.76, 0.92), (0.042, 0.035, 0.03), HOLE, root, 20) for sx in (-1, 1)]
    mouth = sph((0, -0.6, 0.74), (0.13, 0.05, 0.04), MO, root)
    def arm(name, pts):
        cu = bpy.data.curves.new(name, 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = 0.075; cu.bevel_resolution = 4; cu.use_fill_caps = True
        sp = cu.splines.new('NURBS'); sp.points.add(len(pts) - 1); sp.use_endpoint_u = True; sp.order_u = 3
        for p, q in zip(sp.points, pts): p.co = (*q, 1)
        ob = bpy.data.objects.new(name, cu); bpy.context.collection.objects.link(ob); ob.parent = root; cu.materials.append(BODY)
        h = sph(pts[-1], (0.12, 0.12, 0.12), BODY, root); return ob, h
    def set_arm(ob, h, pts, f):
        for p, q in zip(ob.data.splines[0].points, pts): p.co = (*q, 1); p.keyframe_insert("co", frame=f)
        h.location = pts[-1]; h.keyframe_insert("location", frame=f)
    REST_L = [(-0.62, 0, 0.85), (-0.85, -0.05, 0.6), (-0.82, -0.1, 0.35)]
    REST_R = [(0.62, 0, 0.85), (0.85, -0.05, 0.6), (0.82, -0.1, 0.35)]
    armL = arm("armL", REST_L); armR = arm("armR", REST_R)
    # air streams: many bright particles into the LEFT nostril (viewer's right = blob's -x? blob faces -y, so its left = +x)
    def stream(target, n, m, speed, f_off=0):
        ps = []
        for k in range(n):
            ps.append(sph(target, (0.025, 0.025, 0.025), m, None, 12))
        rnd = random.Random(int(target.x*100) + n)
        offs = [(rnd.uniform(-0.12, 0.12), rnd.uniform(-0.08, 0.08), rnd.random()) for _ in range(n)]
        for f in list(range(1, T + 1, 2)) + [T]:
            for o, (dx, dz, ph) in zip(ps, offs):
                u = ((f/30)*speed + ph) % 1
                start = target + Vector((0.45 + dx*0.8, -1.2, -0.08 + dz*0.8))
                p = start.lerp(target, u)
                o.location = p; s_ = 0.028*(1 - 0.5*u) if u < 0.97 else 0.0; o.scale = (s_,)*3
                o.keyframe_insert("location", frame=f); o.keyframe_insert("scale", frame=f)
        return ps
    if SC == 0:
        stream(Vector((0.065, -0.76, 0.92)), 22, gm, 0.6)
        stream(Vector((-0.055, -0.75, 0.92)), 4, gm_dim, 0.25)
    for f in list(range(1, T + 1, 2)) + [T]:
        s = 1 + 0.025*math.sin(f*0.13); body.scale = (0.7*s, 0.62*s, 0.8/s**0.5); body.keyframe_insert("scale", frame=f)
        if SC == 0:
            set_arm(*armL, REST_L, f); set_arm(*armR, REST_R, f)
            for e, p in eyes: p.location.z = 1.19; p.keyframe_insert("location", frame=f)
        else:
            # presses the side of its nose with one finger, pupils look down-in (cross-eyed)
            u = min(1, f/18)
            tgt = [(0.62, 0, 0.88), (0.5, -0.62, 0.66), (0.19 - 0.02*u, -0.77, 0.96)]
            pts = [tuple(Vector(a_).lerp(Vector(b_), u)) for a_, b_ in zip(REST_R, tgt)]
            set_arm(*armR, pts, f); set_arm(*armL, REST_L, f)
            for (e, p), sx in zip(eyes, (-1, 1)): p.location = (sx*0.13, -0.6, 1.13); p.keyframe_insert("location", frame=f)
    if SC == 0:
        c, lk = cam((0.0, -3.6, 1.15), (0, 0, 0.98), 42); c.keyframe_insert("location", frame=1); c.location = (0.0, -2.9, 1.08); c.keyframe_insert("location", frame=T)
    else:
        c, lk = cam((-0.45, -2.9, 1.15), (0.02, -0.4, 0.95), 42); c.keyframe_insert("location", frame=1); c.location = (-0.35, -2.5, 1.1); c.keyframe_insert("location", frame=T)
else:
    # inside the nose: two big tunnels in soft pink tissue; one swollen, one open with glowing air
    sky((0.3, 0.05, 0.12), (0.15, 0.02, 0.06), 0.3, 0.2)
    FLESH = mat("flesh", (0.95, 0.42, 0.45), 0.45, sss=0.35); link_bump(FLESH, 8, 0.2)
    SWELL = mat("swell", (1.0, 0.3, 0.38), 0.35, sss=0.4); link_bump(SWELL, 10, 0.15)
    bpy.ops.mesh.primitive_cube_add(location=(0, 1.0, 0)); wall = bpy.context.object; wall.scale = (3, 1, 3)
    holes = []
    for sx in (-1, 1):
        bpy.ops.mesh.primitive_cylinder_add(radius=0.55, depth=4, location=(sx*0.68, 1.0, 0.1), rotation=(math.pi/2, 0, 0), vertices=48); holes.append(bpy.context.object)
    for h in holes:
        bm = wall.modifiers.new("b", 'BOOLEAN'); bm.object = h; bm.operation = 'DIFFERENCE'; h.hide_render = True
    bv = wall.modifiers.new("bv", 'BEVEL'); bv.width = 0.12; bv.segments = 5; bv.limit_method = 'ANGLE'
    wall.data.materials.append(FLESH); bpy.ops.object.shade_smooth()
    # septum highlight + little hairs at the entrance
    HAIR = mat("hair", (0.35, 0.18, 0.15), 0.6)
    rnd = random.Random(2)
    for sx in (-1, 1):
        for k in range(10):
            a_ = rnd.uniform(0, 2*math.pi); r = 0.52
            bpy.ops.mesh.primitive_cone_add(radius1=0.015, depth=0.22, location=(sx*0.68 + r*math.cos(a_), 0.05, 0.1 + r*math.sin(a_)))
            o = bpy.context.object; o.rotation_euler = (math.pi/2 + 0.5*math.sin(a_), 0.5*math.cos(a_), 0); o.data.materials.append(HAIR)
    # swollen tissue (turbinates) inside each tunnel
    sw = []
    for sx in (-1, 1):
        o = sph((sx*0.68 + sx*0.32, 0.55, 0.1), (0.2, 0.35, 0.4), SWELL, None, 48); sw.append(o)
    # open side = left tunnel on screen (-x) at start; scene 3 swaps
    def swell_at(o, sx, amt, f):
        o.location = (sx*0.68 + sx*(0.35 - 0.3*amt), 0.55, 0.1); o.scale = (0.18 + 0.36*amt, 0.35, 0.4 + 0.12*amt); o.keyframe_insert("location", frame=f); o.keyframe_insert("scale", frame=f)
    parts = {sx: [sph((sx*0.68, 0, 0.1), (0.05,)*3, gm, None, 12) for _ in range(14)] for sx in (-1, 1)}
    rnd = random.Random(5); offs = {sx: [(rnd.uniform(-0.3, 0.3), rnd.uniform(-0.3, 0.3), rnd.random()) for _ in range(14)] for sx in (-1, 1)}
    CL = None
    if SC == 3:
        # floating clock above the tunnels
        CW = mat("clockw", (0.98, 0.98, 0.96), 0.3); CR = mat("clockr", (1, 0.75, 0.15), 0.35); CB = mat("clockb", (0.05, 0.05, 0.06), 0.3)
        CL = bpy.data.objects.new("CLOCK", None); bpy.context.collection.objects.link(CL); CL.location = (0, -0.6, 1.0)
        bpy.ops.mesh.primitive_cylinder_add(radius=0.34, depth=0.08, location=(0, 0, 0), rotation=(math.pi/2, 0, 0), vertices=64); o = bpy.context.object; o.data.materials.append(CW); o.parent = CL
        bpy.ops.mesh.primitive_torus_add(major_radius=0.36, minor_radius=0.045, location=(0, 0, 0), rotation=(math.pi/2, 0, 0)); o = bpy.context.object; o.data.materials.append(CR); o.parent = CL
        hands = []
        for L_, w in ((0.24, 0.018), (0.16, 0.026)):
            hp = bpy.data.objects.new("hp", None); bpy.context.collection.objects.link(hp); hp.parent = CL; hp.location = (0, -0.06, 0)
            bpy.ops.mesh.primitive_cube_add(location=(0, 0, L_/2)); o = bpy.context.object; o.scale = (w, 0.01, L_/2); o.data.materials.append(CB); o.parent = hp; hands.append(hp)
        for f in (1, T):
            u = (f - 1)/(T - 1)
            hands[0].rotation_euler = (0, u*4*math.pi, 0); hands[0].keyframe_insert("rotation_euler", frame=f)
            hands[1].rotation_euler = (0, u*math.pi/3, 0); hands[1].keyframe_insert("rotation_euler", frame=f)
    for f in list(range(1, T + 1, 2)) + [T]:
        if SC == 2: amt_l, amt_r = 0.0, min(1, 0.4 + f/40)
        else:
            u = min(1, max(0, (f - 20)/40)); u = u*u*(3 - 2*u); amt_l, amt_r = u, 1 - u
        swell_at(sw[0], -1, amt_l, f); swell_at(sw[1], 1, amt_r, f)
        for sx, amt in ((-1, amt_l), (1, amt_r)):
            for o, (dx, dz, ph) in zip(parts[sx], offs[sx]):
                u2 = ((f/30)*0.7 + ph) % 1
                o.location = (sx*0.68 + dx*(1 - 0.8*amt) - sx*0.0, -1.4 + 3.2*u2, 0.1 + dz*(1 - 0.8*amt))
                s_ = 0.05*(1 - amt) if u2 < 0.92 else 0; o.scale = (s_,)*3
                o.keyframe_insert("location", frame=f); o.keyframe_insert("scale", frame=f)
        if CL: CL.location = (0, -0.6, 1.0 + 0.04*math.sin(f*0.15)); CL.keyframe_insert("location", frame=f)
    bpy.ops.object.light_add(type='POINT', location=(0, -1.5, 1.2)); p = bpy.context.object; p.data.energy = 180; p.data.color = (1, 0.85, 0.8)
    c, lk = cam((0.0, -3.2, 0.55), (0, 0.5, 0.4), 24); c.keyframe_insert("location", frame=1); c.location = (0.0, -2.8, 0.5); c.keyframe_insert("location", frame=T)
output(f"nose/r{SC}", T, MODE, int(args[3]) if len(args) > 3 else None)
