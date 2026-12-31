import sys, math, random
sys.path.insert(0, "/home/claude")
from lib3d import *
import bpy
from mathutils import Vector
args = sys.argv[1:]
SC = int(args[0]); MODE = args[1] if len(args) > 1 else "anim"; RES = float(args[2]) if len(args) > 2 else 0.42
DUR = [100, 70, 70, 100, 90]
T = DUR[SC]
setup(T, RES)
sc = bpy.context.scene; sc.cycles.samples = 10
sky((0.12, 0.06, 0.3), (0.01, 0.01, 0.06), 1.0, 0.0)
rnd = random.Random(11)
# moonlight
sun((30, 0, 160), 0.25, (0.6, 0.7, 1.0))
# water
WATER = bpy.data.materials.new("water"); WATER.use_nodes = True; b = WATER.node_tree.nodes["Principled BSDF"]
b.inputs["Base Color"].default_value = (0.01, 0.02, 0.05, 1); b.inputs["Roughness"].default_value = 0.08; b.inputs["Metallic"].default_value = 0.3
link_bump(WATER, 1.5, 0.08)
add_ground(WATER)
# skyline across the water
BLD = mat("bld", (0.03, 0.035, 0.07), 0.8)
WIN = mat("win", (1, 0.8, 0.45), 0.5, emit=(1, 0.75, 0.4), estr=3)
for i in range(34):
    x = -14 + i*0.85 + rnd.uniform(-0.2, 0.2); h = rnd.uniform(0.8, 3.2) * (1.3 if abs(x) < 4 else 1)
    w = rnd.uniform(0.5, 0.8)
    bpy.ops.mesh.primitive_cube_add(location=(x, 16 + rnd.uniform(-0.5, 1.5), h/2)); o = bpy.context.object; o.scale = (w/2, 0.4, h/2); o.data.materials.append(BLD)
    for k in range(int(h*3)):
        if rnd.random() < 0.45:
            bpy.ops.mesh.primitive_plane_add(size=0.09, location=(x + rnd.uniform(-w/2.6, w/2.6), o.location.y - 0.41, rnd.uniform(0.3, h - 0.2)), rotation=(math.pi/2, 0, 0))
            bpy.context.object.data.materials.append(WIN)
COLS = {"red": (1, 0.05, 0.03), "green": (0.1, 1, 0.12), "blue": (0.02, 0.1, 1), "yellow": (1, 0.72, 0.05), "white": (1, 0.95, 0.9),
        "purple": (0.7, 0.15, 1), "orange": (1, 0.35, 0.02)}
_spark = None
def spark_mesh():
    global _spark
    if _spark is None:
        bpy.ops.mesh.primitive_uv_sphere_add(radius=1, segments=10, ring_count=6); o = bpy.context.object; o.scale = (0.07, 0.07, 0.3)
        bpy.ops.object.transform_apply(scale=True); o.data.materials.append(mat('ph', (1, 1, 1))); _spark = o.data; bpy.data.objects.remove(o)
    return _spark
def burst(center, col, f0, n=130, speed=3.2, life=55, launch=14, strength=6):
    center = Vector(center); m, mix = glow_mat(COLS[col], strength)
    em = [x for x in m.node_tree.nodes if x.type == 'EMISSION'][0]
    # rocket trail rising
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.06, segments=10, ring_count=6); rk = bpy.context.object; rk.data.materials.append(glow_mat((1, 0.85, 0.6), 12)[0])
    start = Vector((center.x + rnd.uniform(-0.5, 0.5), center.y, 0.6))
    for f in range(max(f0 - launch, -20), f0 + 1):
        u = (f - (f0 - launch))/launch; rk.location = start.lerp(center, 1 - (1 - u)**2); rk.scale = (1, 1, 1) if f < f0 else (0, 0, 0)
        rk.keyframe_insert("location", frame=f); rk.keyframe_insert("scale", frame=f)
    rk.scale = (0, 0, 0); rk.keyframe_insert("scale", frame=f0 - launch - 1)
    # flash light
    bpy.ops.object.light_add(type='POINT', location=center); L = bpy.context.object; L.data.color = COLS[col]; L.data.shadow_soft_size = 2
    for f, e in ((f0 - 1, 0), (f0, 9000), (f0 + 10, 3500), (f0 + life, 0)):
        L.data.energy = e; L.data.keyframe_insert("energy", frame=f)
    # sparks: ballistic, stretched along velocity, fading
    for k in range(n):
        z = rnd.uniform(-1, 1); a = rnd.uniform(0, 2*math.pi); r = math.sqrt(1 - z*z)
        v = Vector((r*math.cos(a), r*math.sin(a), z))*speed*rnd.uniform(0.85, 1.0)
        o = bpy.data.objects.new("sp", spark_mesh()); bpy.context.collection.objects.link(o)
        o.material_slots[0].link = 'OBJECT'; o.material_slots[0].material = m
        o.location = center; o.scale = (0, 0, 0); o.keyframe_insert("location", frame=f0 - 1); o.keyframe_insert("scale", frame=f0 - 1)
        for f in range(f0, min(T, f0 + life) + 1, 3):
            t = (f - f0)/30; drag = (1 - math.exp(-2.2*t))/2.2
            p = center + v*drag + Vector((0, 0, -0.9*t*t)); vel = v*math.exp(-2.2*t) + Vector((0, 0, -1.8*t))
            o.location = p; s = max(0.0, 1 - (f - f0)/life)**0.6
            o.scale = (s, s, s*(0.5 + 1.2*min(1, vel.length/speed)))
            o.rotation_euler = vel.to_track_quat('Z', 'Y').to_euler()
            o.keyframe_insert("location", frame=f); o.keyframe_insert("scale", frame=f); o.keyframe_insert("rotation_euler", frame=f)
    for f, e in ((f0, strength*1.6), (f0 + 8, strength), (f0 + life, 0)):
        em.inputs[1].default_value = e; em.inputs[1].keyframe_insert("default_value", frame=f)

if SC == 0:
    burst((0.4, 12, 8.4), "orange", -4, n=130, speed=5.0)
    burst((-1.8, 11, 6.4), "red", 16, n=120, speed=5.0); burst((1.9, 11, 7.2), "green", 24, n=120, speed=5.0); burst((0, 12, 9.4), "blue", 34, n=120, speed=5.0)
    burst((-0.9, 11, 5.4), "yellow", 46, n=100, speed=4.2); burst((1.3, 12, 9.8), "purple", 58, n=100, speed=4.2); burst((-0.5, 11, 7.4), "white", 74, n=150, speed=5.0)
    c, lk = cam((0, -1.5, 0.9), (0, 11, 6.2), 24); c.keyframe_insert("location", frame=1); lk.keyframe_insert("location", frame=1)
    c.location = (0, -0.6, 0.95); lk.location = (0, 11, 6.8); c.keyframe_insert("location", frame=T); lk.keyframe_insert("location", frame=T)
else:
    col = {1: "red", 2: "green", 3: "blue", 4: "yellow"}[SC]
    burst((0, 11, 7.0), col, 12, n=240, speed=7.0, life=60)
    burst((rnd.choice((-1, 1))*1.8, 12, 9.2), col, 34, n=120, speed=4.0, life=45)
    if SC in (3, 4): burst((rnd.choice((-1, 1))*1.2, 11, 7.6), col, 62, n=150, speed=5.0, life=45)
    side = {1: 0.6, 2: -0.6, 3: 0.4, 4: -0.4}[SC]
    c, lk = cam((side, -0.8, 0.8), (0, 11, 6.6), 26); c.keyframe_insert("location", frame=1); lk.keyframe_insert("location", frame=1)
    c.location = (side*0.6, 0.0, 0.85); lk.location = (0, 11, 6.9); c.keyframe_insert("location", frame=T); lk.keyframe_insert("location", frame=T)
output(f"fireworks/r{SC}", T, MODE, int(args[3]) if len(args) > 3 else None)
