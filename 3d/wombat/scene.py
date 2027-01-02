import sys, math, random
sys.path.insert(0, "/home/claude")
from lib3d import *
from kit2 import *
import bpy
args = sys.argv[1:]
SC = int(args[0]); MODE = args[1] if len(args) > 1 else "anim"; RES = float(args[2]) if len(args) > 2 else 0.42
DUR = [110, 75, 80, 85, 85]
T = DUR[SC]
setup(T, RES)
sc = bpy.context.scene

FUR = mat("fur", (0.36, 0.27, 0.2), 0.85); link_bump(FUR, 45, 0.25)
FUR2 = mat("fur2", (0.3, 0.22, 0.16), 0.85); link_bump(FUR2, 45, 0.25)
NOSE = mat("nose", (0.06, 0.05, 0.05), 0.35)
EYE = mat("eye", (0.02, 0.02, 0.02), 0.08); SHINE = mat("shine", (1, 1, 1), 0.1, emit=(1, 1, 1), estr=2)
PINK = mat("pink", (0.75, 0.45, 0.4), 0.7)
POO = mat("poo", (0.24, 0.14, 0.07), 0.75); link_bump(POO, 30, 0.35)
ROCK = mat("rock", (0.33, 0.28, 0.25), 0.8); link_bump(ROCK, 4, 0.4)

def wombat(loc, yaw=0, s=1.0):
    """bare-nosed wombat facing -y. returns (root, head)"""
    root = bpy.data.objects.new("WOMBAT", None); bpy.context.collection.objects.link(root)
    root.location = loc; root.rotation_euler = (0, 0, yaw); root.scale = (s, s, s)
    sph((0, 0.1, 0.36), (0.38, 0.55, 0.32), FUR, root, 40)
    sph((0, 0.5, 0.34), (0.34, 0.25, 0.28), FUR, root, 32)             # rump
    head = bpy.data.objects.new("HEAD", None); bpy.context.collection.objects.link(head); head.parent = root; head.location = (0, -0.48, 0.42)
    sph((0, 0, 0), (0.29, 0.26, 0.24), FUR2, head, 40)
    sph((0, -0.2, -0.04), (0.17, 0.12, 0.13), FUR2, head, 32)           # muzzle
    sph((0, -0.3, -0.01), (0.115, 0.06, 0.08), NOSE, head, 24)          # big bare nose
    for sx in (-1, 1):
        sph((sx*0.13, -0.2, 0.09), (0.035, 0.03, 0.035), EYE, head, 16)
        sph((sx*0.12, -0.225, 0.105), (0.011, 0.008, 0.011), SHINE, head, 8)
        e = sph((sx*0.17, 0.02, 0.22), (0.07, 0.035, 0.08), FUR2, head, 16); e.rotation_euler = (0, sx*0.35, 0)
        sph((sx*0.17, -0.005, 0.22), (0.045, 0.02, 0.055), PINK, head, 16).rotation_euler = (0, sx*0.35, 0)
        for sy in (-0.3, 0.42):
            cyl((sx*0.24, sy, 0.09), 0.085, 0.18, FUR2, root)
            sph((sx*0.24, sy - 0.03, 0.02), (0.1, 0.12, 0.05), FUR2, root, 16)
    return root, head

def cube_poo(loc, s=0.045, rot=0.0):
    o = bcube(loc, (s, s*1.15, s*0.95), POO, None, s*0.35); o.rotation_euler = (0, 0, rot); return o

def rock(loc, s, seed=0):
    bpy.ops.mesh.primitive_ico_sphere_add(radius=1, subdivisions=3, location=loc); o = bpy.context.object
    o.scale = s; d = o.modifiers.new("d", 'DISPLACE'); tx = bpy.data.textures.new(f"rt{seed}", 'CLOUDS'); tx.noise_scale = 0.8; d.texture = tx; d.strength = 0.25
    o.data.materials.append(ROCK); bpy.ops.object.shade_smooth(); return o

def bush():
    sky((1.0, 0.72, 0.45), (0.3, 0.55, 0.95), 1.0, 0.4)
    sun((55, 0, 215), 3.8, (1, 0.85, 0.62))
    bpy.ops.object.light_add(type='AREA', location=(-2, -3, 3)); a = bpy.context.object; a.data.energy = 160; a.data.size = 4; a.rotation_euler = (math.radians(50), 0, math.radians(-35)); a.visible_glossy = False
    DIRT = mat("dirt", (0.55, 0.22, 0.09), 0.9); link_bump(DIRT, 12, 0.3); add_ground(DIRT)
    BARK = mat("bark", (0.82, 0.78, 0.7), 0.7); LEAF = mat("leaf", (0.36, 0.5, 0.3), 0.7); link_bump(LEAF, 6, 0.3)
    for x, y, h in ((-3.0, 5, 4.0), (2.6, 6.5, 4.5), (-0.6, 9, 5), (4.5, 4.5, 3.6), (-5, 8, 4.4)):
        tube([(x, y, 0), (x + 0.2, y, h*0.5), (x - 0.1, y, h)], 0.13, BARK)
        for k in range(4):
            sph((x + 0.7*math.cos(k*1.6), y + 0.5*math.sin(k*1.6), h + 0.2*k), (0.9, 0.8, 0.55), LEAF, None, 20)
    GR = mat("grass", (0.7, 0.62, 0.25), 0.8); rnd = random.Random(4)
    for k in range(60):
        x, y = rnd.uniform(-4, 4), rnd.uniform(-1.5, 5)
        if abs(x) < 1.3 and y < 1.5: continue
        bpy.ops.mesh.primitive_cone_add(vertices=6, radius1=0.12, depth=rnd.uniform(0.25, 0.5), location=(x, y, 0.1)); bpy.context.object.data.materials.append(GR)
    for k, (x, y, s) in enumerate(((-2.4, 3, 0.5), (2.9, 2.5, 0.6), (-3.5, 1.2, 0.35))):
        rock((x, y, 0.1), (s*1.3, s, s*0.7), k + 10)

if SC == 0:
    bush()
    W, Hd = wombat((0.3, 0.3, 0), yaw=math.radians(-22))
    rk = rock((-0.33, -0.45, 0.02), (0.3, 0.26, 0.22), 1)
    for k, (dx, dy, dz, r) in enumerate(((0, 0, 0, 0.2), (0.13, 0.03, 0, -0.3), (0.06, 0.0, 0.11, 0.5), (-0.12, 0.06, 0, 0.9))):
        cube_poo((-0.33 + dx, -0.5 + dy, 0.27 + dz), 0.06, r)
    for f in range(1, T + 1, 4):
        Hd.rotation_euler = (0.06*math.sin(f*0.11), 0, 0.12*math.sin(f*0.06)); Hd.keyframe_insert("rotation_euler", frame=f)
    c, lk = cam((0.0, -2.6, 0.8), (0.0, 0, 0.16), 28); c.keyframe_insert("location", frame=1); c.location = (0.0, -2.25, 0.72); c.keyframe_insert("location", frame=T)
elif SC == 1:
    bush()
    W, Hd = wombat((0.35, 1.1, 0), yaw=math.radians(-25))
    LOG = mat("log", (0.45, 0.3, 0.18), 0.8); link_bump(LOG, 20, 0.4)
    cyl((0, 0, 0.18), 0.2, 1.8, LOG, None, (0, math.pi/2, 0.2))
    rnd = random.Random(3); k = 0; cubes = []
    for layer, n in ((0, 7), (1, 5), (2, 3)):
        for i in range(n):
            x = (i - (n - 1)/2)*0.11; cubes.append(cube_poo((x*math.cos(0.2), x*math.sin(0.2) - 0.02, 0.43 + layer*0.092), 0.047, rnd.uniform(-0.3, 0.3)))
    rest = [cube_poo((rnd.uniform(-0.7, 0.7), rnd.uniform(0.3, 0.7), 0.045), 0.045, rnd.uniform(0, 3)) for _ in range(8)]
    for i, o in enumerate(cubes + rest):
        f0 = 2 + int(i*45/len(cubes + rest)); s0 = o.scale.copy()
        o.scale = (0.001,)*3; o.keyframe_insert("scale", frame=1); o.keyframe_insert("scale", frame=f0)
        o.scale = s0*1.15; o.keyframe_insert("scale", frame=f0 + 3); o.scale = s0; o.keyframe_insert("scale", frame=f0 + 5)
    c, lk = cam((0.35, -2.4, 1.0), (0, 0.1, 0.25), 32)
    for f in (1, T):
        a = math.radians(-8 + 16*(f - 1)/(T - 1)); c.location = (2.4*math.sin(a) + 0.1, -2.4*math.cos(a), 1.0); c.keyframe_insert("location", frame=f)
elif SC == 2:
    bush()
    W, Hd = wombat((0.4, 0.55, 0), yaw=math.radians(-15))
    rk = rock((-0.35, -0.35, 0.05), (0.38, 0.32, 0.25), 2)
    cube_poo((-0.35, -0.4, 0.33), 0.055, 0.3)
    # magnifying glass sweeping over the cube
    MG = root = bpy.data.objects.new("MAG", None); bpy.context.collection.objects.link(MG)
    GOLDM = mat("rim", (0.9, 0.65, 0.2), 0.3); GOLDM.node_tree.nodes["Principled BSDF"].inputs["Metallic"].default_value = 1
    bpy.ops.mesh.primitive_torus_add(major_radius=0.22, minor_radius=0.022, location=(0, 0, 0), rotation=(math.pi/2, 0, 0)); t = bpy.context.object; t.data.materials.append(GOLDM); t.parent = MG
    GL = bpy.data.materials.new("lens"); GL.use_nodes = True; g = GL.node_tree.nodes["Principled BSDF"]; g.inputs["Alpha"].default_value = 0.12; g.inputs["Roughness"].default_value = 0.02; g.inputs["Coat Weight"].default_value = 1
    cyl((0, 0, 0), 0.21, 0.01, GL, MG, (math.pi/2, 0, 0))
    HAN = mat("handle", (0.35, 0.12, 0.08), 0.5); cyl((0.2, 0, -0.27), 0.03, 0.34, HAN, MG, (0, math.radians(-35), 0))
    for f in range(1, T + 1, 4):
        u = (f - 1)/(T - 1); MG.location = (-0.3 + 0.1*math.sin(u*math.pi*2), -0.7, 0.45 + 0.04*math.sin(u*math.pi*4)); MG.keyframe_insert("location", frame=f)
        Hd.rotation_euler = (0, 0.25*math.sin(u*math.pi*1.5), 0.15); Hd.keyframe_insert("rotation_euler", frame=f)
    c, lk = cam((-0.15, -2.6, 0.75), (-0.05, 0, 0.2), 30); c.keyframe_insert("location", frame=1); c.location = (-0.15, -2.3, 0.7); c.keyframe_insert("location", frame=T)
elif SC == 3:
    # inside the wombat: gut with stiff (dark) and stretchy (light) bands squeezing a soft lump into a cube
    sky((0.35, 0.08, 0.12), (0.12, 0.02, 0.05), 0.8, 0.3)
    BG = mat("bgw", (0.22, 0.03, 0.06), 0.6, sss=0.1); link_bump(BG, 3, 0.5)
    bpy.ops.mesh.primitive_plane_add(size=30, location=(0, 4, 0), rotation=(math.pi/2, 0, 0)); bpy.context.object.data.materials.append(BG)
    bpy.ops.object.light_add(type='AREA', location=(0, -3, 3)); a = bpy.context.object; a.data.energy = 400; a.data.size = 5; a.rotation_euler = (math.radians(45), 0, 0)
    bpy.ops.object.light_add(type='AREA', location=(2, 2, -2)); a = bpy.context.object; a.data.energy = 200; a.data.size = 3; a.rotation_euler = (math.radians(-130), 0, 0); a.data.color = (1, 0.6, 0.6)
    gm = bpy.data.materials.new("gut"); gm.use_nodes = True; nt = gm.node_tree; N = nt.nodes; L = nt.links; b = N["Principled BSDF"]
    tc = N.new("ShaderNodeTexCoord"); sep = N.new("ShaderNodeSeparateXYZ"); L.new(tc.outputs["Object"], sep.inputs[0])
    s1 = N.new("ShaderNodeMath"); s1.operation = 'ADD'; s2 = N.new("ShaderNodeMath"); s2.operation = 'SUBTRACT'
    L.new(sep.outputs["X"], s1.inputs[0]); L.new(sep.outputs["Y"], s1.inputs[1]); L.new(sep.outputs["X"], s2.inputs[0]); L.new(sep.outputs["Y"], s2.inputs[1])
    az = N.new("ShaderNodeMath"); az.operation = 'ABSOLUTE'; ay = N.new("ShaderNodeMath"); ay.operation = 'ABSOLUTE'
    L.new(s1.outputs[0], az.inputs[0]); L.new(s2.outputs[0], ay.inputs[0]); sub = N.new("ShaderNodeMath"); sub.operation = 'SUBTRACT'
    L.new(az.outputs[0], sub.inputs[0]); L.new(ay.outputs[0], sub.inputs[1]); gt = N.new("ShaderNodeMath"); gt.operation = 'GREATER_THAN'; gt.inputs[1].default_value = 0
    L.new(sub.outputs[0], gt.inputs[0]); mx = N.new("ShaderNodeMix"); mx.data_type = 'RGBA'; L.new(gt.outputs[0], mx.inputs["Factor"])
    mx.inputs[6].default_value = (1.0, 0.78, 0.8, 1); mx.inputs[7].default_value = (0.5, 0.0, 0.05, 1)
    L.new(mx.outputs[2], b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value = 0.35   # stretchy light / stiff dark
    L.new(mx.outputs[2], b.inputs["Base Color"]); b.inputs["Alpha"].default_value = 0.24; b.inputs["Roughness"].default_value = 0.3; b.inputs["Coat Weight"].default_value = 0.6
    segs = []
    for k in range(11):
        x = -2.0 + k*0.4
        bpy.ops.mesh.primitive_cylinder_add(radius=0.42, depth=0.38, location=(x, 0, 0.9), rotation=(0, math.pi/2, 0), vertices=48, end_fill_type='NOTHING')
        o = bpy.context.object; o.rotation_euler = (math.pi/4 * 0, math.pi/2, 0); o.data.materials.append(gm); bpy.ops.object.shade_smooth()
        segs.append(o)
    # lump -> cube
    bpy.ops.mesh.primitive_cube_add(size=0.5, location=(0, 0, 0.9)); lump = bpy.context.object
    ss = lump.modifiers.new("ss", 'SUBSURF'); ss.levels = 3; ss.render_levels = 3
    cm = lump.modifiers.new("cast", 'CAST'); cm.cast_type = 'SPHERE'; lump.data.materials.append(mat('poo2', (0.42, 0.24, 0.1), 0.6)); bpy.ops.object.shade_smooth()
    bv = lump.modifiers.new("b", 'BEVEL'); bv.width = 0.03; bv.segments = 3
    lump.modifiers.move(2, 0)
    bpy.ops.object.light_add(type='POINT', location=(0, -1.2, 1.4)); pl = bpy.context.object; pl.data.energy = 35; pl.data.shadow_soft_size = 0.5; pl.parent = lump
    for f in range(1, T + 1, 3):
        u = (f - 1)/(T - 1)
        lump.location = (-0.9 + 1.8*u, 0, 0.9); lump.keyframe_insert("location", frame=f)
        cm.factor = max(0.0, 1.0 - 1.5*u); cm.keyframe_insert("factor", frame=f)
        lump.rotation_euler = (0, 0, 0); lump.keyframe_insert("rotation_euler", frame=f)
        for k, o in enumerate(segs):
            d = o.location.x - lump.location.x
            sq = 1.0 - 0.28*math.exp(-(d - 0.35)**2/0.05)   # squeeze ring right behind/around the lump
            bl = 1.0 + 0.12*math.exp(-(d)**2/0.06)
            s_ = sq*bl; o.scale = (1, s_, s_); o.keyframe_insert("scale", frame=f)
    c, lk = cam((0.0, -2.5, 1.25), (0, 0, 0.5), 30); c.keyframe_insert("location", frame=1); c.location = (0.0, -2.3, 1.2); c.keyframe_insert("location", frame=T)
else:
    # a ball rolls off the rock, the cube stays put (why cubes)
    bush()
    W, Hd = wombat((0.0, 0.85, 0), yaw=math.radians(-8), s=1.0)
    r1 = rock((-0.5, -0.35, 0.0), (0.28, 0.24, 0.22), 3); r2 = rock((0.5, -0.35, 0.0), (0.28, 0.24, 0.22), 4)
    cube_poo((0.5, -0.38, 0.27), 0.055, 0.25)
    ball = sph((-0.5, -0.38, 0.28), 0.06, POO, None, 24)
    for f in range(1, T + 1, 2):
        u = (f - 1)/(T - 1)
        if u < 0.3: x, z = -0.5, 0.28
        else:
            v = (u - 0.3)/0.7; x = -0.5 - 0.6*v
            z = 0.28 - 0.35*v if v < 0.35 else max(0.06, 0.28 - 0.35*0.35 - 3.0*(v - 0.35)**2)
        ball.location = (x, -0.38, z); ball.rotation_euler = (0, -(x + 0.5)/0.06, 0)
        ball.keyframe_insert("location", frame=f); ball.keyframe_insert("rotation_euler", frame=f)
    for f in range(1, T + 1, 4):
        Hd.rotation_euler = (0.05*math.sin(f*0.12), 0, -0.2 + 0.1*math.sin(f*0.05)); Hd.keyframe_insert("rotation_euler", frame=f)
    c, lk = cam((0, -2.7, 0.85), (0, 0, 0.2), 26); c.keyframe_insert("location", frame=1); c.location = (0, -2.45, 0.8); c.keyframe_insert("location", frame=T)
linear_all()
bpy.context.scene.frame_set(1)
output(f"wombat/r{SC}", T, MODE, int(args[3]) if len(args) > 3 else None)
