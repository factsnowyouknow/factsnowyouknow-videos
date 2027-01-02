import sys, math, random
sys.path.insert(0, "/home/claude")
from lib3d import *
from kit2 import *
import bpy
args = sys.argv[1:]
SC = int(args[0]); MODE = args[1] if len(args) > 1 else "anim"; RES = float(args[2]) if len(args) > 2 else 0.42
DUR = [110, 75, 80, 80, 80]
T = DUR[SC]
setup(T, RES)
sc = bpy.context.scene

COP = bpy.data.materials.new("copper"); COP.use_nodes = True; b_ = COP.node_tree.nodes["Principled BSDF"]
b_.inputs["Base Color"].default_value = (0.95, 0.48, 0.28, 1); b_.inputs["Metallic"].default_value = 1.0; b_.inputs["Roughness"].default_value = 0.3
_pm = {}
def penny(loc, rot=(0, 0, 0), s=1.0, face=True):
    key = face
    if key not in _pm:
        bpy.ops.mesh.primitive_cylinder_add(radius=0.5, depth=0.07, vertices=64); o = bpy.context.object; o.data.materials.append(COP)
        bv = o.modifiers.new("b", 'BEVEL'); bv.width = 0.012; bv.segments = 3; bpy.ops.object.modifier_apply(modifier="b")
        bpy.ops.object.shade_smooth()
        parts = [o]
        for z in (0.035, -0.035):
            bpy.ops.mesh.primitive_torus_add(major_radius=0.46, minor_radius=0.022, location=(0, 0, z)); r = bpy.context.object; r.data.materials.append(COP); parts.append(r)
        if face:
            for z, rx in ((0.035, 0), (-0.035, math.pi)):
                bpy.ops.object.text_add(location=(0, 0, z), rotation=(rx, 0, 0)); t = bpy.context.object; t.data.body = "1¢"; t.data.size = 0.42; t.data.extrude = 0.012
                t.data.align_x = 'CENTER'; t.data.align_y = 'CENTER'
                try: t.data.font = bpy.data.fonts.load("/usr/share/fonts/opentype/inter/Inter-Black.otf")
                except Exception: pass
                t.data.materials.append(COP); bpy.ops.object.convert(target='MESH'); parts.append(t)
        bpy.ops.object.select_all(action='DESELECT')
        for p in parts: p.select_set(True)
        bpy.context.view_layer.objects.active = o; bpy.ops.object.join(); _pm[key] = o.data
        bpy.data.objects.remove(o)
    ob = bpy.data.objects.new("penny", _pm[key]); bpy.context.collection.objects.link(ob); ob.location = loc; ob.rotation_euler = rot; ob.scale = (s,)*3
    return ob

def studio(col=(0.02, 0.12, 0.16)):
    sky((0.05, 0.25, 0.3), (0.01, 0.05, 0.08), 0.5, 0.2)
    BG = mat("bg", col, 0.8)
    bpy.ops.mesh.primitive_plane_add(size=40, location=(0, 6, 5), rotation=(math.pi/2, 0, 0)); bpy.context.object.data.materials.append(BG)
    FL = mat("fl", (0.03, 0.08, 0.1), 0.25); add_ground(FL)
def spot(loc, tgt, e=1500, size=0.6, col=(1, 0.9, 0.75)):
    from mathutils import Vector
    bpy.ops.object.light_add(type='SPOT', location=loc); s = bpy.context.object; s.data.energy = e; s.data.spot_size = size; s.data.spot_blend = 0.4
    s.data.color = col; s.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); return s

def room():
    sky((0.9, 0.8, 0.7), (0.5, 0.6, 0.9), 0.6, 0.2)
    sun((50, 0, 200), 2.5, (1, 0.9, 0.75))
    WALL = mat("wall", (0.95, 0.7, 0.35), 0.8)
    bpy.ops.mesh.primitive_plane_add(size=30, location=(0, 2.2, 4), rotation=(math.pi/2, 0, 0)); bpy.context.object.data.materials.append(WALL)
    FLOOR = mat("floor", (0.55, 0.35, 0.2), 0.5); link_bump(FLOOR, 25, 0.1); add_ground(FLOOR)
    RUG = mat("rug", (0.6, 0.12, 0.16), 0.9); link_bump(RUG, 60, 0.2)
    cyl((0, -0.3, 0.005), 1.8, 0.01, RUG)
    # picture frames + plant
    FR = mat("frame", (0.15, 0.1, 0.08), 0.5); ART = mat("art", (0.2, 0.55, 0.9), 0.7)
    for x, w, h in ((-1.6, 0.5, 0.65), (1.5, 0.6, 0.45)):
        bcube((x, 2.15, 2.2), (w, 0.03, h), FR, None, 0.01); bcube((x, 2.11, 2.2), (w*0.85, 0.02, h*0.82), ART, None, 0.005)
    bpy.ops.object.light_add(type='AREA', location=(0, -3, 3)); a = bpy.context.object; a.data.energy = 250; a.data.size = 4; a.rotation_euler = (math.radians(50), 0, 0); a.visible_glossy = False

def couch(loc):
    FAB = mat("fab", (0.1, 0.5, 0.55), 0.85); link_bump(FAB, 50, 0.2)
    CUS = mat("cus", (0.12, 0.58, 0.62), 0.85); link_bump(CUS, 50, 0.2)
    x0, y0, z0 = loc
    bcube((x0, y0, z0 + 0.25), (1.5, 0.55, 0.22), FAB, None, 0.08)
    bcube((x0, y0 + 0.45, z0 + 0.8), (1.5, 0.15, 0.55), FAB, None, 0.1)
    for sx in (-1, 1): bcube((x0 + sx*1.5, y0, z0 + 0.55), (0.16, 0.6, 0.35), FAB, None, 0.1)
    for sx in (-0.67, 0.67): bcube((x0 + sx, y0 - 0.05, z0 + 0.6), (0.65, 0.48, 0.13), CUS, None, 0.11)
    for sx in (-0.67, 0.67): bcube((x0 + sx, y0 + 0.28, z0 + 1.0), (0.62, 0.12, 0.35), CUS, None, 0.11)
    WOOD = mat("legs", (0.25, 0.15, 0.08), 0.5)
    for sx in (-1.4, 1.4):
        for sy in (-0.45, 0.45): cyl((x0 + sx, y0 + sy, z0 + 0.03), 0.05, 0.06, WOOD)

if SC == 0:
    studio()
    bcube((0, 0, 0.2), (1.2, 1.2, 0.2), mat("ped", (0.05, 0.05, 0.06), 0.2), None, 0.05)
    P = penny((0, 0, 1.0 + 0.4), (math.pi/2, 0, 0), 1.8)
    P.keyframe_insert("rotation_euler", frame=1); P.rotation_euler = (math.pi/2, 0, math.radians(50)); P.keyframe_insert("rotation_euler", frame=T)
    spot((2.5, -3.5, 5), (0, 0, 1.4), 2500, 0.7); spot((-3, -1, 3), (0, 0, 1.4), 900, 0.8, (0.6, 0.8, 1))
    spot((0, 3, 4), (0, 0, 1.4), 1200, 0.6, (1, 0.6, 0.3))
    rnd = random.Random(2)
    for k in range(26):   # coins raining in the background
        x = rnd.uniform(-3, 3); y = rnd.uniform(2.0, 4.5); z0 = rnd.uniform(0, 7); v = rnd.uniform(1.5, 2.5)/30
        o = penny((x, y, 0), (rnd.uniform(0, 3), rnd.uniform(0, 3), 0), 0.35, False)
        for f in (1, T):
            o.location = (x, y, 7.2 - ((7.2 - z0) + v*(f - 1)) % 7.5); o.keyframe_insert("location", frame=f)
            o.rotation_euler = (rnd.uniform(0, 3) if f == 1 else o.rotation_euler.x + 2.0, o.rotation_euler.y + (1.5 if f == T else 0), 0); o.keyframe_insert("rotation_euler", frame=f)
    c, lk = cam((0.3, -5.2, 2.0), (0, 0, 0.55), 38); c.keyframe_insert("location", frame=1); c.location = (0.25, -4.7, 1.9); c.keyframe_insert("location", frame=T)
elif SC == 1:
    # the more pennies they made, the more money they lost: penny tower grows, dollar stack shrinks
    studio((0.1, 0.12, 0.16))
    bcube((0, 0, 0.15), (2.0, 1.0, 0.15), mat("ped", (0.06, 0.06, 0.07), 0.25), None, 0.04)
    BILL = mat("bill", (0.3, 0.62, 0.32), 0.7); BAND = mat("band", (0.95, 0.9, 0.7), 0.6)
    N = 22
    for k in range(N):
        p = penny((-0.75, 0, 0.34 + k*0.075), (0, 0, k*0.7), 0.9, False)
        f0 = 3 + int(k*(T - 20)/N)
        p.scale = (0.001,)*3; p.keyframe_insert("scale", frame=1); p.keyframe_insert("scale", frame=f0)
        p.scale = (0.95,)*3; p.keyframe_insert("scale", frame=f0 + 3); p.scale = (0.9,)*3; p.keyframe_insert("scale", frame=f0 + 5)
    for k in range(N):
        bl = bcube((0.85, 0, 0.34 + k*0.075), (0.62, 0.3, 0.033), BILL, None, 0.01)
        if k % 6 == 0: bcube((0.85, 0, 0.34 + k*0.075), (0.12, 0.305, 0.036), BAND, bl, 0.005).location = (0, 0, 0)
        f0 = 3 + int((N - 1 - k)*(T - 20)/N)
        bl.keyframe_insert("scale", frame=1); bl.keyframe_insert("scale", frame=f0); bl.scale = (0.001,)*3; bl.keyframe_insert("scale", frame=f0 + 4)
    spot((2, -4, 6), (0, 0, 1), 3000, 0.9); spot((-3, -2, 4), (0, 0, 1), 1200, 0.9, (0.6, 0.8, 1)); spot((0, 3, 4), (0, 0, 1), 900, 0.7, (1, 0.6, 0.3))
    c, lk = cam((0, -5.4, 2.6), (0, 0, 0.55), 34); c.keyframe_insert("location", frame=1); c.location = (0, -4.9, 2.45); c.keyframe_insert("location", frame=T)
elif SC == 2:
    # the very last penny on a velvet cushion under a spotlight
    studio((0.06, 0.03, 0.08))
    VEL = mat("velvet", (0.55, 0.02, 0.08), 0.9, sss=0.05); link_bump(VEL, 80, 0.15)
    bcube((0, 0, 0.6), (0.5, 0.5, 0.6), mat("col", (0.9, 0.88, 0.82), 0.5), None, 0.04)     # column
    bcube((0, 0, 1.3), (0.55, 0.55, 0.1), VEL, None, 0.09)
    P = penny((0, 0, 1.75), (math.radians(70), 0, 0), 0.75)
    P.keyframe_insert("rotation_euler", frame=1); P.rotation_euler = (math.radians(70), 0, math.radians(25)); P.keyframe_insert("rotation_euler", frame=T)
    spot((0, -0.5, 5.5), (0, 0, 1.5), 3500, 0.45)
    spot((-2, -3, 2), (0, 0, 1.5), 400, 0.9, (0.7, 0.8, 1))
    c, lk = cam((0, -2.8, 2.2), (0, 0, 1.4), 40)
    for f in (1, T):
        a = math.radians(-12 + 24*(f - 1)/(T - 1)); c.location = (2.8*math.sin(a), -2.8*math.cos(a), 2.2); c.keyframe_insert("location", frame=f)
elif SC == 3:
    # blob with a jar full of pennies: still real money
    room()
    B = blob((0, 0.3, 0), (0.3, 0.75, 0.4), mood="happy")
    GL = bpy.data.materials.new("glass"); GL.use_nodes = True; g = GL.node_tree.nodes["Principled BSDF"]
    g.inputs["Base Color"].default_value = (0.9, 0.97, 1, 1); g.inputs["Roughness"].default_value = 0.05; g.inputs["Alpha"].default_value = 0.18; g.inputs["Coat Weight"].default_value = 1.0
    jar = cyl((0, -0.55, 0.62), 0.33, 0.6, GL); lid = cyl((0, -0.55, 0.95), 0.34, 0.07, mat("lid", (0.85, 0.7, 0.2), 0.3))
    rnd = random.Random(7)
    for k in range(70):
        a = rnd.uniform(0, 6.28); r = rnd.uniform(0, 0.25); z = 0.37 + (k/70)*0.45 + rnd.uniform(-0.03, 0.03)
        penny((r*math.cos(a), -0.55 + r*math.sin(a), z), (rnd.uniform(-0.6, 0.6), rnd.uniform(-0.6, 0.6), rnd.uniform(0, 3)), 0.14, False)
    for k, (x, y) in enumerate(((-0.9, -0.9), (0.8, -1.1), (1.1, -0.6), (-0.6, -1.4))):
        penny((x, y, 0.02), (0, 0, k), 0.14, True)
    B.keyframe_insert("location", frame=1)
    for f in range(1, T + 1, 4):
        B.location = (0, 0.3, 0.04*abs(math.sin(f*0.13))); B.keyframe_insert("location", frame=f)
        jar.location.z = 0.62 + 0.04*abs(math.sin(f*0.13)); jar.keyframe_insert("location", frame=f)
    c, lk = cam((0.5, -4.0, 1.6), (0, 0, 0.95), 32); c.keyframe_insert("location", frame=1); c.location = (0.4, -3.5, 1.5); c.keyframe_insert("location", frame=T)
else:
    # couch with pennies hiding between the cushions
    room()
    couch((0, 0.9, 0))
    rnd = random.Random(9)
    for k, x in enumerate((-1.2, -0.9, -0.2, 0.05, 0.3, 0.9, 1.15)):
        penny((x, 0.75 + rnd.uniform(-0.1, 0.05), 0.72 + rnd.uniform(-0.02, 0.05)), (math.radians(rnd.uniform(50, 80)), rnd.uniform(-0.3, 0.3), rnd.uniform(-0.3, 0.3)), 0.16, True)
    for x in (-0.02, 0.02): penny((x, 0.8, 0.74), (math.radians(80), 0, 0.2), 0.18, True)
    for k in range(6):
        penny((rnd.uniform(-1.3, 1.3), rnd.uniform(-0.2, 0.2), 0.02), (0, 0, rnd.uniform(0, 3)), 0.15, True)
    gm = glow_mat((1, 0.75, 0.4), 3, 0.9)[0]
    c, lk = cam((0.3, -3.9, 1.2), (0, 0.7, 0.45), 24); c.keyframe_insert("location", frame=1); c.location = (0.15, -3.1, 1.05); c.keyframe_insert("location", frame=T)
linear_all()
bpy.context.scene.frame_set(1)
output(f"penny/r{SC}", T, MODE, int(args[3]) if len(args) > 3 else None)
