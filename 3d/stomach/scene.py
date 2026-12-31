import sys, math, random, os
sys.path.insert(0, "/home/claude")
from lib3d import *
import bpy
from mathutils import Vector
args = sys.argv[1:]
SC = int(args[0]); MODE = args[1] if len(args) > 1 else "anim"; RES = float(args[2]) if len(args) > 2 else 0.42
DUR = [100, 75, 70, 100, 100]
T = DUR[SC]
setup(T, RES)
sky((0.55, 0.12, 0.2), (0.16, 0.02, 0.08), 1.0, 0.0)
sun((40, 0, 210), 3.0, (1, 0.92, 0.85))
bpy.ops.object.light_add(type='AREA', location=(-2, -3, 2.5)); a = bpy.context.object; a.data.energy = 150; a.data.size = 3; a.rotation_euler = (math.radians(55), 0, math.radians(-35))
bpy.ops.object.light_add(type='AREA', location=(2.5, -1.5, 0.5)); a = bpy.context.object; a.data.energy = 90; a.data.size = 2; a.data.color = (0.5, 0.8, 1); a.rotation_euler = (math.radians(80), 0, math.radians(60))
rnd = random.Random(3)
# floating blood cells in the background
RBC = mat("rbc", (0.75, 0.05, 0.08), 0.35, sss=0.2)
cells_bg = []
for _ in range(12):
    x, y, z = rnd.uniform(-3.5, 3.5), rnd.uniform(4, 8), rnd.uniform(-2, 3.5)
    bpy.ops.mesh.primitive_torus_add(major_radius=0.22, minor_radius=0.11, location=(x, y, z)); o = bpy.context.object
    o.scale.z = 0.6; o.rotation_euler = (rnd.uniform(0, 3), rnd.uniform(0, 3), 0); o.data.materials.append(RBC); bpy.ops.object.shade_smooth()
    z0 = o.location.z; sp = rnd.uniform(0.15, 0.35)
    o.keyframe_insert("location", frame=1); o.location.z = z0 + sp*T/30; o.rotation_euler.x += 0.6; o.keyframe_insert("location", frame=T); o.keyframe_insert("rotation_euler", frame=T)
    o.rotation_euler.x -= 0.6; o.keyframe_insert("rotation_euler", frame=1)

PTS = [(-0.28, 0, 1.45), (-0.2, 0, 1.12), (-0.42, 0, 0.72), (-0.42, 0, 0.25), (-0.1, 0, -0.12), (0.38, 0, -0.12), (0.66, 0, 0.12), (0.78, 0, 0.36)]
RAD = [0.13, 0.16, 0.56, 0.58, 0.5, 0.36, 0.22, 0.14]
def stomach_curve(name, m, rs=1.0):
    cu = bpy.data.curves.new(name, 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = 1.0; cu.bevel_resolution = 10; cu.resolution_u = 24; cu.use_fill_caps = True
    sp = cu.splines.new('NURBS'); sp.points.add(len(PTS) - 1); sp.use_endpoint_u = True; sp.order_u = 4
    for p, q, r in zip(sp.points, PTS, RAD): p.co = (*q, 1); p.radius = r*rs
    ob = bpy.data.objects.new(name, cu); bpy.context.collection.objects.link(ob); cu.materials.append(m)
    bpy.context.view_layer.objects.active = ob; ob.select_set(True); bpy.ops.object.shade_smooth(); ob.select_set(False)
    return ob
TRANSP = SC in (1, 2)
SK = mat("stom", (1.0, 0.42, 0.5), 0.35, sss=0.25) if not TRANSP else mat("stomg", (1.0, 0.5, 0.58), 0.2, alpha=0.3)
link_bump(SK, 9, 0.2)
root = bpy.data.objects.new("ST", None); bpy.context.collection.objects.link(root)
if SC != 4:
    st = stomach_curve("stomach", SK); st.parent = root
    WH = mat("eyew", (0.97, 0.97, 0.95), 0.25); PU = mat("pupil", (0.03, 0.03, 0.05), 0.1); MO = mat("mouth", (0.35, 0.05, 0.08), 0.5)
    eyes = []
    for sx in (-1, 1):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=(-0.4 + sx*0.17, -0.5, 0.62)); e = bpy.context.object; e.scale = (0.12, 0.08, 0.14); e.data.materials.append(WH); bpy.ops.object.shade_smooth(); e.parent = root
        bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=(-0.4 + sx*0.16, -0.575, 0.6)); p = bpy.context.object; p.scale = (0.055, 0.04, 0.065); p.data.materials.append(PU); bpy.ops.object.shade_smooth(); p.parent = root
        eyes.append((e, p))
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=(-0.4, -0.56, 0.38)); mo = bpy.context.object; mo.scale = (0.1, 0.04, 0.035); mo.data.materials.append(MO); bpy.ops.object.shade_smooth(); mo.parent = root
    for f in range(1, T + 1, 3):
        root.location = (0, 0, 0.04*math.sin(f*0.07)); root.rotation_euler = (0, 0.03*math.sin(f*0.05), 0)
        root.keyframe_insert("location", frame=f); root.keyframe_insert("rotation_euler", frame=f)
if SC == 0:
    # glowing renewal wave sweeping along the stomach: rings travelling down the curve
    gm, mix = glow_mat((1, 0.95, 0.7), 5)
    def along(u):
        n = len(PTS) - 1; x = u*n; i = min(int(x), n - 1); fr = x - i
        a, b = Vector(PTS[i]), Vector(PTS[i + 1]); return a.lerp(b, fr), RAD[i]*(1 - fr) + RAD[i + 1]*fr, (b - a).normalized()
    for k in range(2):
        bpy.ops.mesh.primitive_torus_add(major_radius=1, minor_radius=0.025, major_segments=64, minor_segments=8); rg = bpy.context.object; rg.data.materials.append(gm); rg.parent = root
        for f in range(1, T + 1, 2):
            u = ((f - 1)/T*1.0 + k*0.5) % 1; u = 0.12 + 0.76*u
            p, r, d = along(u); rg.location = p; rg.scale = (r*1.04,)*3
            rg.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); rg.keyframe_insert("location", frame=f); rg.keyframe_insert("scale", frame=f); rg.keyframe_insert("rotation_euler", frame=f)
    # sparkles
    sm, _ = glow_mat((1, 1, 0.85), 8)
    for k in range(14):
        a = rnd.uniform(0, 6.28); p = Vector((rnd.uniform(-0.8, 0.9), -0.65, rnd.uniform(-0.3, 1.3)))
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=0.03, location=p); o = bpy.context.object; o.data.materials.append(sm)
        ph = rnd.randint(0, 40)
        for f in range(1, T + 1, 4):
            s = max(0, math.sin((f + ph)*0.15))**3; o.scale = (s,)*3; o.keyframe_insert("scale", frame=f)
    c, lk = cam((0.15, -4.7, 0.6), (0.15, 0, 0.55), 33); c.keyframe_insert("location", frame=1); c.location = (0.15, -4.2, 0.58); c.keyframe_insert("location", frame=T)
elif SC in (1, 2):
    AC, amix = glow_mat((0.12, 1.0, 0.03), 2.2)
    acid = stomach_curve("acid", AC, 0.86)
    bpy.ops.object.select_all(action='DESELECT'); bpy.context.view_layer.objects.active = acid; acid.select_set(True); bpy.ops.object.convert(target='MESH'); acid = bpy.context.object
    # cut the acid at a level: boolean with a box so it looks like a pool
    bpy.ops.mesh.primitive_cube_add(location=(0, 0, 1.4)); cutter = bpy.context.object; cutter.scale = (2, 2, 0.9); cutter.hide_render = True
    bm = acid.modifiers.new("cut", 'BOOLEAN'); bm.object = cutter; bm.operation = 'DIFFERENCE'; acid.parent = root
    bub, _ = glow_mat((0.7, 1, 0.5), 4)
    for k in range(26):
        x = rnd.uniform(-0.6, 0.6); z0 = rnd.uniform(-0.2, 0.3)
        if x > 0.2: z0 = rnd.uniform(-0.15, 0.1)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=rnd.uniform(0.02, 0.05), location=(x, rnd.uniform(-0.2, 0.1), z0), segments=12, ring_count=6); o = bpy.context.object; o.data.materials.append(bub); o.parent = root
        sp = rnd.uniform(0.25, 0.5); ph = rnd.uniform(0, 1)
        for f in range(1, T + 1, 3):
            u = ((f/30)*sp + ph) % 1; o.location.z = z0 + u*0.35; o.keyframe_insert("location", frame=f)
    if SC == 1:
        c, lk = cam((0.5, -4.4, 0.7), (0.1, 0, 0.45), 33); c.keyframe_insert("location", frame=1); c.location = (0.4, -3.9, 0.68); c.keyframe_insert("location", frame=T)
    else:
        # alarm: stomach wall flashes red, eyes widen in shock
        b = SK.node_tree.nodes["Principled BSDF"]
        for f in range(1, T + 1, 4):
            on = (f // 8) % 2 == 1 and f > 10
            b.inputs["Emission Color"].default_value = (1, 0.05, 0.05, 1); b.inputs["Emission Strength"].default_value = 1.6 if on else 0.0
            b.inputs["Emission Strength"].keyframe_insert("default_value", frame=f)
        for e, p in eyes:
            e.keyframe_insert("scale", frame=8); e.scale = (0.15, 0.08, 0.19); e.keyframe_insert("scale", frame=14)
            p.keyframe_insert("scale", frame=8); p.scale = (0.035, 0.03, 0.04); p.keyframe_insert("scale", frame=14)
        mo.keyframe_insert("scale", frame=8); mo.scale = (0.07, 0.04, 0.09); mo.keyframe_insert("scale", frame=14)
        c, lk = cam((-0.6, -4.5, 0.7), (0.05, 0, 0.5), 33); c.keyframe_insert("location", frame=1); c.location = (-0.5, -4.1, 0.68); c.keyframe_insert("location", frame=T)
elif SC == 3:
    SL = bpy.data.materials.new("slime"); SL.use_nodes = True; b = SL.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (0.55, 0.85, 1.0, 1); b.inputs["Roughness"].default_value = 0.05
    b.inputs["Transmission Weight"].default_value = 0.85; b.inputs["IOR"].default_value = 1.33; b.inputs["Alpha"].default_value = 0.45
    b.inputs["Emission Color"].default_value = (0.4, 0.8, 1, 1); b.inputs["Emission Strength"].default_value = 0.25
    slime = stomach_curve("slime", SL, 1.0); slime.parent = root
    for f, s in ((1, 0.94), (12, 0.97), (55, 1.12), (T, 1.13)):
        for p, r in zip(slime.data.splines[0].points, RAD): p.radius = r*s; p.keyframe_insert("radius", frame=f)
    # drips
    for k in range(8):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.05, location=(rnd.uniform(-0.7, 0.6), -0.45, rnd.uniform(0.0, 1.0))); o = bpy.context.object; o.scale.z = 1.6; o.data.materials.append(SL); bpy.ops.object.shade_smooth(); o.parent = root
        z0 = o.location.z; o.keyframe_insert("location", frame=1); o.location.z = z0 - 0.35; o.keyframe_insert("location", frame=T)
    c, lk = cam((0.8, -4.6, 0.8), (0.12, 0, 0.5), 33); c.keyframe_insert("location", frame=1); c.location = (0.65, -4.1, 0.75); c.keyframe_insert("location", frame=T)
else:
    # close-up of the lining: old cells sink away, fresh ones pop up in a wave
    OLD = mat("old", (0.55, 0.38, 0.32), 0.7); NEW = mat("new", (1.0, 0.45, 0.55), 0.3, sss=0.3)
    FLOOR = mat("under", (0.5, 0.06, 0.12), 0.6); add_ground(FLOOR).location.z = -0.08
    bpy.ops.mesh.primitive_cube_add(size=1); proto_c = bpy.context.object; proto_c.scale = (0.22, 0.22, 0.16); bpy.ops.object.transform_apply(scale=True)
    bv = proto_c.modifiers.new("b", 'BEVEL'); bv.width = 0.035; bv.segments = 4; bpy.ops.object.shade_smooth()
    bpy.ops.object.modifier_apply(modifier="b"); mesh = proto_c.data; bpy.data.objects.remove(proto_c)
    GLOW, _ = glow_mat((1, 0.95, 0.75), 4)
    N = 9; sp = 0.24
    for i in range(N):
        for j in range(N + 4):
            x = (i - (N - 1)/2)*sp; y = (j - 2)*sp
            def cell(m, z):
                o = bpy.data.objects.new("c", mesh.copy()); o.data.materials.clear(); o.data.materials.append(m); bpy.context.collection.objects.link(o)
                o.location = (x + rnd.uniform(-0.01, 0.01), y, z); o.rotation_euler.z = rnd.uniform(-0.08, 0.08); return o
            old = cell(OLD, 0.0); new = cell(NEW, -0.35); new.scale = (0.2,)*3
            t0 = 14 + int(4*(j + abs(i - 4)*0.7)) + rnd.randint(0, 6)
            for o, z_a, z_b, s_a, s_b, f_a, f_b in ((old, 0.0, -0.3, 1, 0.3, t0, t0 + 10), (new, -0.35, 0.02, 0.2, 1, t0 + 6, t0 + 18)):
                o.location.z = z_a; o.scale = (s_a,)*3; o.keyframe_insert("location", frame=1); o.keyframe_insert("scale", frame=1)
                o.keyframe_insert("location", frame=f_a); o.keyframe_insert("scale", frame=f_a)
                o.location.z = z_b; o.scale = (s_b,)*3; o.keyframe_insert("location", frame=f_b); o.keyframe_insert("scale", frame=f_b)
    c, lk = cam((0.0, -1.2, 2.0), (0, 0.4, 0.0), 30)
    c.keyframe_insert("location", frame=1); c.location = (0.0, -1.0, 1.7); c.keyframe_insert("location", frame=T)
output(f"stomach/r{SC}", T, MODE, int(args[3]) if len(args) > 3 else None)
