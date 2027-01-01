import sys, math, random
sys.path.insert(0, "/home/claude")
from lib3d import *
import bpy
from mathutils import Vector
args = sys.argv[1:]
SC = int(args[0]); MODE = args[1] if len(args) > 1 else "anim"; RES = float(args[2]) if len(args) > 2 else 0.42
DUR = [120, 70, 80, 75, 75]
T = DUR[SC]
setup(T, RES)
sc = bpy.context.scene
# golden-hour sky + warm low sun
sky((1.0, 0.55, 0.3), (0.25, 0.45, 0.95), 1.0, 0.35)
sun((68, 0, 160), 3.2, (1, 0.82, 0.6))
bpy.ops.object.light_add(type='AREA', location=(0, 3, 3)); a = bpy.context.object; a.data.energy = 160; a.data.size = 4
a.rotation_euler = (math.radians(-45), 0, 0); a.data.color = (1, 0.9, 0.8); a.visible_glossy = False

# ---------- ocean ----------
bpy.ops.mesh.primitive_plane_add(size=2, location=(0, 0, 0)); sea = bpy.context.object
om = sea.modifiers.new("ocean", 'OCEAN'); om.resolution = 12; om.spatial_size = 30; om.repeat_x = 2; om.repeat_y = 2
om.wave_scale = 0.6 if SC == 2 else 0.3; om.choppiness = 0.8; om.use_normals = True
sea.location = (-30, -30, 0)
om.time = 1.0; om.keyframe_insert("time", frame=1); om.time = 1.0 + T/30*0.9; om.keyframe_insert("time", frame=T)
for fc in (sea.animation_data.action.fcurves if hasattr(sea.animation_data.action, "fcurves") else []):
    for k in fc.keyframe_points: k.interpolation = 'LINEAR'
WATER = mat("water", (0.02, 0.22, 0.32), 0.06)
b = WATER.node_tree.nodes["Principled BSDF"]; b.inputs["Specular IOR Level"].default_value = 0.7
sea.data.materials.append(WATER); bpy.ops.object.shade_smooth()

FUR = mat("fur", (0.32, 0.18, 0.09), 0.8); link_bump(FUR, 40, 0.15)
FACE = mat("face", (0.66, 0.5, 0.36), 0.8); link_bump(FACE, 40, 0.1)
CREAM = mat("cream", (0.92, 0.85, 0.74), 0.7)
BLACK = mat("black", (0.02, 0.015, 0.015), 0.25)
PAW = mat("paw", (0.2, 0.11, 0.06), 0.7)
KELP = mat("kelp", (0.22, 0.3, 0.04), 0.5, sss=0.1)
BULB = mat("bulb", (0.55, 0.5, 0.12), 0.35)

def sph(l, s, m, parent, seg=32):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=l, segments=seg, ring_count=seg//2)
    o = bpy.context.object; o.scale = s; o.data.materials.append(m); bpy.ops.object.shade_smooth(); o.parent = parent; return o
def tube(pts, r, m, parent, name="t"):
    cu = bpy.data.curves.new(name, 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = 4; cu.use_fill_caps = True
    sp = cu.splines.new('NURBS'); sp.points.add(len(pts) - 1); sp.use_endpoint_u = True; sp.order_u = min(3, len(pts))
    for p, q in zip(sp.points, pts): p.co = (*q, 1)
    ob = bpy.data.objects.new(name, cu); bpy.context.collection.objects.link(ob); ob.parent = parent; cu.materials.append(m); return ob

def otter(loc, yaw=0, hand=0, awake=False, s=1.0):
    """otter floating on its back; local +x = head. hand: +1 reaches to +y neighbour, -1 to -y, 0 paws on chest"""
    root = bpy.data.objects.new("OTTER", None); bpy.context.collection.objects.link(root)
    root.location = loc; root.rotation_euler = (0, 0, yaw); root.scale = (s, s, s)
    sph((0, 0, 0.0), (0.55, 0.25, 0.19), FUR, root)
    sph((0.12, 0, 0.1), (0.3, 0.19, 0.1), FUR, root)            # chest
    sph((0.63, 0, 0.1), (0.19, 0.17, 0.15), FACE, root)          # head
    sph((0.77, 0, 0.12), (0.08, 0.1, 0.065), CREAM, root)      # muzzle
    sph((0.845, 0, 0.19), (0.028, 0.04, 0.022), BLACK, root)    # nose
    for y in (-1, 1):
        sph((0.53, y*0.16, 0.2), (0.035, 0.035, 0.03), FUR, root)   # ears
        sph((0.79, y*0.05, 0.17), (0.012, 0.012, 0.012), BLACK, root)  # whisker dots
        if awake: sph((0.7, y*0.085, 0.23), (0.032, 0.032, 0.032), BLACK, root, 16)
        else: sph((0.7, y*0.085, 0.235), (0.012, 0.034, 0.006), BLACK, root, 16)
        sph((-0.6, y*0.13, 0.1), (0.13, 0.06, 0.03), PAW, root)     # hind flippers sticking up
        if hand == y:
            tube([(0.3, y*0.12, 0.12), (0.3, y*0.24, 0.17), (0.3, y*0.34, 0.16)], 0.045, FUR, root)
            sph((0.3, y*0.35, 0.16), (0.055, 0.05, 0.04), PAW, root)
        else:
            sph((0.32, y*0.07, 0.22), (0.055, 0.045, 0.04), PAW, root)
    t = sph((-0.82, 0, 0.0), (0.3, 0.09, 0.035), FUR, root); t.rotation_euler = (0, 0.15, 0)
    return root

_HC = {}
def sea_h(f, x, y):
    """height of the ocean surface at (x, y) on frame f (nearest evaluated vertex)"""
    if f not in _HC:
        from mathutils import kdtree
        bpy.context.scene.frame_set(f); dg = bpy.context.evaluated_depsgraph_get(); ev = sea.evaluated_get(dg); me = ev.data; mw = ev.matrix_world
        pts = [mw @ v.co for v in me.vertices]; pts = [p for p in pts if abs(p.x) < 4 and abs(p.y) < 5]
        kd = kdtree.KDTree(len(pts))
        for i, p in enumerate(pts): kd.insert((p.x, p.y, 0), i)
        kd.balance(); _HC[f] = (kd, [p.z for p in pts])
    kd, zs = _HC[f]; near = kd.find_n((x, y, 0), 6)
    return sum(zs[i] for _, i, _ in near)/len(near)
def bob(o, ph=0.0, amp=0.03, rock=0.05, strong=1.0, drift=(0, 0, 0)):
    base = o.location.copy(); r0 = o.rotation_euler.copy()
    for f in list(range(1, T + 1, 3)) + [T]:
        t = f/30
        p = base + Vector(drift)*(f/T)
        o.location = p + Vector((0, 0, sea_h(f, p.x, p.y) + 0.35*amp*strong*math.sin(t*2.2 + ph)))
        o.rotation_euler = (r0.x + rock*strong*math.sin(t*1.7 + ph), r0.y + rock*0.6*strong*math.sin(t*2.0 + ph + 1), r0.z)
        o.keyframe_insert("location", frame=f); o.keyframe_insert("rotation_euler", frame=f)

def kelp_strand(p0, ang, L, seed, parent=None):
    rnd = random.Random(seed); pts = []
    for k in range(7):
        u = k/6; pts.append((p0[0] + math.cos(ang)*L*u + 0.12*math.sin(u*9 + seed), p0[1] + math.sin(ang)*L*u + 0.12*math.cos(u*7 + seed), 0.05))
    ob = tube(pts, 0.035, KELP, parent, "kelp"); ob.data.bevel_depth = 0.03
    for k in (2, 4, 6): sph(pts[k], (0.05, 0.05, 0.05), BULB, parent, 16)
    return ob

H = math.pi/2  # head toward +y (camera side)
if SC == 0:
    A = otter((-0.27, 0, 0.0), H, hand=-1); B = otter((0.27, 0, 0.0), H, hand=1)   # local -y of A... mirrored below
    # with yaw 90deg local +y -> world -x: A at -x reaches +x => hand=-1; B reaches -x => hand=+1
    bob(A, 0.0); bob(B, 0.0)
    for k, (x, y, a) in enumerate(((-1.3, -1.2, 0.4), (1.2, -1.6, 2.2), (1.5, 0.6, 1.2))): kelp_strand((x, y), a, 1.6, k)
    c, lk = cam((0.55, 2.75, 1.15), (-0.05, 0.1, 0.12), 34); c.keyframe_insert("location", frame=1); c.location = (0.45, 2.35, 1.0); c.keyframe_insert("location", frame=T)
elif SC == 1:
    A = otter((0, 0, 0.0), H + 0.5); bob(A, 0.5)
    c, lk = cam((-1.0, 2.0, 1.05), (0, 0.05, 0.08), 35); c.keyframe_insert("location", frame=1); c.location = (-0.75, 1.75, 0.95); c.keyframe_insert("location", frame=T)
elif SC == 2:
    A = otter((0, 0.0, 0.0), H, awake=True); bob(A, 0.0, strong=2.2)
    B = otter((-0.25, -0.9, 0.0), H + 0.6); bob(B, 1.0, strong=1.6, drift=(-0.3, -2.6, 0))
    c, lk = cam((0.5, 2.6, 1.5), (-0.3, -0.3, 0.05), 34); c.keyframe_insert("location", frame=1); c.location = (0.4, 2.2, 1.35); c.keyframe_insert("location", frame=T)
elif SC == 3:
    A = otter((0, 0, 0.0), H)
    # kelp wrapped around the belly + long strands anchoring it
    for xx in (0.12, -0.18):
        tube([(xx, -0.32, 0.0), (xx, -0.2, 0.2), (xx + 0.03, 0, 0.26), (xx, 0.2, 0.2), (xx, 0.32, 0.0)], 0.04, KELP, A, "wrap")
        sph((xx + 0.03, 0.0, 0.29), (0.05, 0.05, 0.05), BULB, A, 16)
    bob(A, 0.3)
    for k, (x, y, a) in enumerate(((0.3, -0.2, -0.3), (-0.3, -0.3, -2.4), (0.6, -0.1, 0.5), (-0.5, 0.1, 3.3), (0.1, -0.6, -1.6))): kelp_strand((x, y), a, 2.2, k + 5)
    c, lk = cam((0.9, 2.2, 1.6), (0, 0.0, 0.05), 36); c.keyframe_insert("location", frame=1); c.location = (0.55, 1.85, 1.4); c.keyframe_insert("location", frame=T)
else:
    rnd = random.Random(3)
    spots = [(-0.55, 0.3, 0.1, -1), (0.0, 0.35, -0.05, 1), (0.6, 0.25, 0.15, 0), (-0.4, -0.7, 0.3, 1), (0.25, -0.75, -0.2, -1), (0.95, -0.6, 0.4, 0), (-1.0, -0.4, -0.3, 0)]
    for k, (x, y, yw, hd) in enumerate(spots):
        o = otter((x*0.72, y*0.9, 0), H + yw, hand=hd, s=0.8); bob(o, k*0.9)
    for k, (x, y, a) in enumerate(((-1.6, 0.8, 0.3), (1.6, -1.4, 2.0), (-1.4, -1.6, 1.0))): kelp_strand((x, y), a, 1.8, k + 11)
    c, lk = cam((0, 1.9, 2.9), (0, -0.2, 0), 31); c.keyframe_insert("location", frame=1); c.location = (0, 2.3, 3.3); c.keyframe_insert("location", frame=T)
bpy.context.scene.frame_set(1)
output(f"otters/r{SC}", T, MODE, int(args[3]) if len(args) > 3 else None)
