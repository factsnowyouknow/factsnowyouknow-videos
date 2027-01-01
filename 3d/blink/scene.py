import sys, math, random
sys.path.insert(0, "/home/claude")
from lib3d import *
import bpy
from mathutils import Vector
args = sys.argv[1:]
SC = int(args[0]); MODE = args[1] if len(args) > 1 else "anim"; RES = float(args[2]) if len(args) > 2 else 0.42
DUR = [120, 70, 80, 85]
T = DUR[SC]
setup(T, RES)

def sph(l, s, m, parent=None, seg=40):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=l, segments=seg, ring_count=seg//2)
    o = bpy.context.object; o.scale = s; o.data.materials.append(m); bpy.ops.object.shade_smooth()
    if parent: o.parent = parent
    return o

sky((0.75, 0.9, 1.0), (0.2, 0.5, 1.0), 0.9, 0.35)
world_bg = bpy.context.scene.world.node_tree.nodes["Background"]
sun((50, 0, 200), 3.6, (1, 0.94, 0.82)); SUN = bpy.context.object
bpy.ops.object.light_add(type='AREA', location=(-2, -3, 3)); FILL = bpy.context.object; FILL.data.energy = 120; FILL.data.size = 3; FILL.rotation_euler = (math.radians(50), 0, math.radians(-35)); FILL.visible_glossy = False
# sunny park: grass, round trees, flowers
GRASS = mat("grass", (0.25, 0.62, 0.18), 0.8); link_bump(GRASS, 30, 0.2); add_ground(GRASS)
TRUNK = mat("trunk", (0.4, 0.24, 0.12), 0.8); CROWN = mat("crown", (0.2, 0.55, 0.15), 0.7); link_bump(CROWN, 6, 0.3)
for x, y, s in ((-2.6, 4, 1.2), (2.2, 5, 1.5), (0.3, 7, 1.3), (-4.5, 7, 1.6), (4.8, 6.5, 1.2), (-1.2, 9, 1.4)):
    bpy.ops.mesh.primitive_cylinder_add(radius=0.12*s, depth=1.6*s, location=(x, y, 0.8*s)); bpy.context.object.data.materials.append(TRUNK)
    sph((x, y, 2.0*s), (0.9*s, 0.9*s, 0.8*s), CROWN, None, 24)
rnd = random.Random(1)
for k in range(40):
    x, y = rnd.uniform(-3, 3), rnd.uniform(-1.5, 4)
    if abs(x) < 1.0 and -1 < y < 1: continue
    col = rnd.choice([(1, 0.85, 0.1), (1, 0.4, 0.6), (1, 1, 1), (0.6, 0.5, 1)])
    sph((x, y, 0.06), (0.06, 0.06, 0.04), mat("fl", col, 0.5), None, 12)

TRANSP = SC == 3
BODY = mat("body", (1.0, 0.33, 0.04), 0.45, sss=0.15) if not TRANSP else mat("bodyg", (0.95, 0.5, 0.25), 0.3, alpha=0.25)
LID = mat("lid", (1.0, 0.33, 0.04), 0.45, sss=0.15)
WH = mat("eyew", (0.97, 0.97, 0.95), 0.2); IRIS = mat("iris", (0.15, 0.55, 0.95), 0.2); PU = mat("pupil", (0.02, 0.02, 0.03), 0.1)
MO = mat("mouth", (0.35, 0.05, 0.08), 0.5); CH = mat("cheek", (1, 0.5, 0.5), 0.6); SHINE = mat("shine", (1, 1, 1), 0.1, emit=(1, 1, 1), estr=2)
root = bpy.data.objects.new("BLOB", None); bpy.context.collection.objects.link(root)
body = sph((0, 0, 0.82), (0.7, 0.62, 0.8), BODY, root)
for sx in ((-1, 1) if not TRANSP else ()): sph((sx*0.32, 0, 0.08), (0.2, 0.26, 0.1), BODY, root)
lids = []
for sx in (-1, 1):
    sph((sx*0.22, -0.48, 1.12), (0.19, 0.12, 0.22), WH, root)
    sph((sx*0.2, -0.585, 1.1), (0.1, 0.03, 0.115), IRIS, root)
    sph((sx*0.2, -0.607, 1.1), (0.055, 0.02, 0.065), PU, root)
    sph((sx*0.17, -0.62, 1.16), (0.022, 0.01, 0.026), SHINE, root, 12)
    lid = sph((sx*0.22, -0.49, 1.12), (0.205, 0.165, 0.235), LID, root); lids.append(lid)
    sph((sx*0.42, -0.5, 0.86), (0.09, 0.04, 0.06), CH, root)
mouth = sph((0, -0.6, 0.76), (0.13, 0.05, 0.05), MO, root)
for sx in ((-1, 1) if not TRANSP else ()):
    cu = bpy.data.curves.new("arm", 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = 0.075; cu.bevel_resolution = 4; cu.use_fill_caps = True
    sp = cu.splines.new('NURBS'); pts = [(sx*0.62, 0, 0.85), (sx*0.85, -0.05, 0.6), (sx*0.82, -0.1, 0.35)]; sp.points.add(2); sp.use_endpoint_u = True; sp.order_u = 3
    for p, q in zip(sp.points, pts): p.co = (*q, 1)
    ob = bpy.data.objects.new("arm", cu); bpy.context.collection.objects.link(ob); ob.parent = root; cu.materials.append(BODY)
    sph(pts[-1], (0.12,)*3, BODY, root)
def lid_at(f, closed):
    # closed=0: lid squashed to a thin rim at the top of the eye, 1: covers the whole eye
    for lid, sx in zip(lids, (-1, 1)):
        k = max(0.1, closed)
        lid.scale = (0.205, 0.165, 0.235*k); lid.location = (sx*0.22, -0.49, 1.12 + 0.235*(1 - k)*0.93)
        lid.keyframe_insert("scale", frame=f); lid.keyframe_insert("location", frame=f)
def blink_curve(f, starts, dur=6):
    for s in starts:
        if s <= f <= s + dur:
            u = (f - s)/dur; return math.sin(u*math.pi)
    return 0.0
BLINKS = {0: [40, 92], 1: [22], 2: [], 3: [30]}[SC]
for f in range(1, T + 1):
    if SC == 2:
        c_ = 0.0 if f < 12 else (1.0 if f < 62 else max(0, 1 - (f - 62)/6))
        if f in (1, 12, 18, 62, 68, T) or f % 4 == 0: lid_at(f, c_)
        dark = max(0.0, min(1.0, (f - 12)/6)) * (1 - max(0.0, min(1.0, (f - 62)/6)))
        SUN.data.energy = 3.6*(1 - 0.97*dark); SUN.data.keyframe_insert("energy", frame=f)
        FILL.data.energy = 120*(1 - 0.9*dark); FILL.data.keyframe_insert("energy", frame=f)
        world_bg.inputs[1].default_value = 0.9*(1 - 0.93*dark); world_bg.inputs[1].keyframe_insert("default_value", frame=f)
    else:
        b = blink_curve(f, BLINKS)
        if b > 0 or f % 3 == 0 or f in (1, T) or any(abs(f - s) <= 1 or abs(f - s - 6) <= 1 for s in BLINKS): lid_at(f, b)
    if f % 2 == 1 or f == T:
        s = 1 + 0.02*math.sin(f*0.12); body.scale = (0.7*s, 0.62*s, 0.8/s**0.5); body.keyframe_insert("scale", frame=f)

if SC == 3:
    gm, _ = glow_mat((0.3, 0.9, 1.0), 5)
    BR = mat("brain", (1, 0.45, 0.6), 0.45, emit=(1, 0.35, 0.55), estr=0.5, sss=0.3)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=(0, 0.12, 1.32), segments=64, ring_count=32); br = bpy.context.object
    br.scale = (0.32, 0.36, 0.22); bpy.ops.object.shade_smooth(); br.data.materials.append(BR)
    tx = bpy.data.textures.new("bt", 'VORONOI'); tx.noise_scale = 0.25
    d = br.modifiers.new("d", 'DISPLACE'); d.texture = tx; d.strength = 0.08
    sub = br.modifiers.new("s", 'SUBSURF'); sub.levels = 1; sub.render_levels = 2
    # visual cortex at the back of the brain: bright glowing patch that switches OFF during the blink
    VC = bpy.data.materials.new("vc"); VC.use_nodes = True; N = VC.node_tree.nodes; L = VC.node_tree.links
    for n in list(N): N.remove(n)
    out = N.new("ShaderNodeOutputMaterial"); em = N.new("ShaderNodeEmission"); em.inputs[0].default_value = (1, 0.85, 0.2, 1); L.new(em.outputs[0], out.inputs[0])
    vc = sph((0, 0.5, 1.34), (0.26, 0.08, 0.2), VC, None, 32)
    # optic paths eye -> back of brain
    paths = []
    for sx in (-1, 1):
        a_, b_, c_, d_ = Vector((sx*0.2, -0.45, 1.12)), Vector((sx*0.32, -0.1, 1.05)), Vector((sx*0.2, 0.25, 1.2)), Vector((sx*0.06, 0.46, 1.33))
        bez = (lambda a_, b_, c_, d_: (lambda u: (1-u)**3*a_ + 3*(1-u)**2*u*b_ + 3*(1-u)*u**2*c_ + u**3*d_))(a_, b_, c_, d_)
        for k in range(14): sph(bez(k/13), (0.018,)*3, gm, None, 10)
        paths.append(bez)
    pulses = [sph((0, 0, 0), (0.05,)*3, gm, None, 14) for _ in range(6)]
    for f in range(1, T + 1):
        b = blink_curve(f, BLINKS, 6); off = min(1, b*2.2)
        if f % 2 == 1 or f == T or 27 <= f <= 40:
            em.inputs[1].default_value = 14*(1 - 0.97*off); em.inputs[1].keyframe_insert("default_value", frame=f)
            for k, o in enumerate(pulses):
                u = ((f/30)*1.1 + k/3) % 1; o.location = paths[k % 2](u); s_ = 0.05*(1 - off); o.scale = (s_,)*3
                o.keyframe_insert("location", frame=f); o.keyframe_insert("scale", frame=f)

if SC == 0:
    c, lk = cam((0.0, -3.1, 1.15), (0, 0, 1.02), 45); c.keyframe_insert("location", frame=1); c.location = (0.0, -2.6, 1.12); c.keyframe_insert("location", frame=T)
elif SC == 1:
    c, lk = cam((-1.55, -2.75, 1.2), (0.04, -0.12, 0.98), 42); c.keyframe_insert("location", frame=1); c.location = (-1.35, -2.4, 1.16); c.keyframe_insert("location", frame=T)
elif SC == 2:
    c, lk = cam((0.6, -3.4, 1.0), (0, 0, 0.85), 38); c.keyframe_insert("location", frame=1); c.location = (0.45, -2.9, 0.98); c.keyframe_insert("location", frame=T)
else:
    c, lk = cam((3.5, -0.15, 1.4), (0.0, -0.05, 1.12), 42); c.keyframe_insert("location", frame=1); c.location = (3.1, -0.12, 1.36); c.keyframe_insert("location", frame=T)
output(f"blink/r{SC}", T, MODE, int(args[3]) if len(args) > 3 else None)
