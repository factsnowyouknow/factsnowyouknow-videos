"""Shared helpers for the 2027-01-03 scenes (on top of lib3d)."""
import bpy, math, random
from lib3d import mat, link_bump

def sph(l, s, m, parent=None, seg=32, smooth=True):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=l, segments=seg, ring_count=seg//2)
    o = bpy.context.object; o.scale = s if isinstance(s, tuple) else (s, s, s); o.data.materials.append(m)
    if smooth: bpy.ops.object.shade_smooth()
    if parent: o.parent = parent
    return o

def bcube(l, s, m, parent=None, bevel=0.15, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(location=l, rotation=rot); o = bpy.context.object; o.scale = s
    bv = o.modifiers.new("b", 'BEVEL'); bv.width = bevel; bv.segments = 4; bv.affect = 'EDGES'
    o.data.materials.append(m); bpy.ops.object.shade_smooth()
    try: o.data.shade_smooth()
    except Exception: pass
    if parent: o.parent = parent
    return o

def cyl(l, r, d, m, parent=None, rot=(0, 0, 0), v=48):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=d, location=l, rotation=rot, vertices=v); o = bpy.context.object
    o.data.materials.append(m); bpy.ops.object.shade_smooth()
    if parent: o.parent = parent
    return o

def tube(pts, r, m, parent=None, name="t"):
    cu = bpy.data.curves.new(name, 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = 4; cu.use_fill_caps = True
    sp = cu.splines.new('NURBS'); sp.points.add(len(pts) - 1); sp.use_endpoint_u = True; sp.order_u = min(3, len(pts))
    for p, q in zip(sp.points, pts): p.co = (*q, 1)
    ob = bpy.data.objects.new(name, cu); bpy.context.collection.objects.link(ob); cu.materials.append(m)
    if parent: ob.parent = parent
    return ob

def blob(loc, col=(0.2, 0.55, 1.0), scarf=None, yaw=0, s=1.0, mood="happy"):
    """cute blob character facing -y (camera side at -y). returns root"""
    root = bpy.data.objects.new("BLOB", None); bpy.context.collection.objects.link(root)
    root.location = loc; root.rotation_euler = (0, 0, yaw); root.scale = (s, s, s)
    BODY = mat("body", col, 0.45, sss=0.12)
    WH = mat("eyew", (0.97, 0.97, 0.95), 0.2); IRIS = mat("iris", (0.35, 0.2, 0.08), 0.2); PU = mat("pupil", (0.02, 0.02, 0.03), 0.1)
    MO = mat("mouth", (0.35, 0.05, 0.08), 0.5); CH = mat("cheek", (1, 0.5, 0.55), 0.6); SHINE = mat("shine", (1, 1, 1), 0.1, emit=(1, 1, 1), estr=2)
    sph((0, 0, 0.82), (0.7, 0.62, 0.8), BODY, root, 40)
    for sx in (-1, 1): sph((sx*0.32, 0, 0.08), (0.2, 0.26, 0.1), BODY, root)
    for sx in (-1, 1):
        sph((sx*0.22, -0.48, 1.12), (0.19, 0.12, 0.22), WH, root)
        sph((sx*0.2, -0.585, 1.1), (0.1, 0.03, 0.115), IRIS, root)
        sph((sx*0.2, -0.607, 1.1), (0.055, 0.02, 0.065), PU, root)
        sph((sx*0.17, -0.62, 1.16), (0.022, 0.01, 0.026), SHINE, root, 12)
        sph((sx*0.42, -0.5, 0.86), (0.09, 0.04, 0.06), CH, root)
    if mood == "cold":
        sph((0, -0.6, 0.74), (0.09, 0.05, 0.035), MO, root)       # small tight mouth
        for sx in (-1, 1):  # brows worried
            b = sph((sx*0.22, -0.55, 1.38), (0.1, 0.025, 0.025), MO, root); b.rotation_euler = (0, sx*0.35, 0)
    elif mood == "wow":
        sph((0, -0.6, 0.72), (0.09, 0.05, 0.1), MO, root)
    else:
        sph((0, -0.6, 0.76), (0.13, 0.05, 0.05), MO, root)
    arms = []
    for sx in (-1, 1):
        pts = [(sx*0.62, 0, 0.85), (sx*0.85, -0.05, 0.6), (sx*0.82, -0.1, 0.35)]
        arms.append(tube(pts, 0.075, BODY, root, "arm")); sph(pts[-1], (0.12,)*3, BODY, root)
    if scarf:
        SC = mat("scarf", scarf, 0.8); link_bump(SC, 40, 0.3)
        t = bpy.ops.mesh.primitive_torus_add(major_radius=0.6, minor_radius=0.12, location=(0, 0, 0.62)); tt = bpy.context.object
        tt.scale = (1.05, 0.95, 1); tt.data.materials.append(SC); bpy.ops.object.shade_smooth(); tt.parent = root
        e = bcube((0.3, -0.62, 0.35), (0.11, 0.04, 0.25), SC, root, 0.03); e.rotation_euler = (0.1, 0.1, 0)
        HAT = mat("hat", scarf, 0.8); link_bump(HAT, 40, 0.3)
        h = sph((0, 0.05, 1.52), (0.5, 0.45, 0.32), HAT, root); sph((0, 0.05, 1.9), (0.13,)*3, mat("pom", (1, 1, 1), 0.9), root)
    return root

def shiver(o, T, amp=0.05, speed=40):
    r0 = o.rotation_euler.copy(); l0 = o.location.copy()
    for f in range(1, T + 1, 2):
        o.rotation_euler = (r0.x, r0.y + amp*math.sin(f*speed*0.0174), r0.z); o.keyframe_insert("rotation_euler", frame=f)
        o.location = (l0.x + 0.015*math.sin(f*1.9), l0.y, l0.z); o.keyframe_insert("location", frame=f)

def snowfall(T, n=160, box=(-4, 4, -3, 4, 0, 5), seed=1, size=0.025):
    rnd = random.Random(seed); SN = mat("flake", (1, 1, 1), 0.5, emit=(1, 1, 1), estr=0.4)
    bpy.ops.mesh.primitive_ico_sphere_add(radius=size, subdivisions=1); base = bpy.context.object; base.data.materials.append(SN); me = base.data
    bpy.data.objects.remove(base)
    for k in range(n):
        o = bpy.data.objects.new("fl", me); bpy.context.collection.objects.link(o)
        x, y = rnd.uniform(box[0], box[1]), rnd.uniform(box[2], box[3]); z0 = rnd.uniform(box[4], box[5]); v = rnd.uniform(0.5, 0.9)/30
        H = box[5] - box[4]
        for f in (1, T):
            z = box[4] + ((z0 - box[4]) - v*(f - 1)) % H
            o.location = (x + 0.1*math.sin(f*0.05 + k), y, z); o.keyframe_insert("location", frame=f)
        # loop-safe: linear
        try:
            for fc in o.animation_data.action.fcurves:
                for kp in fc.keyframe_points: kp.interpolation = 'LINEAR'
        except Exception: pass

def linear_all():
    for a in bpy.data.actions:
        try:
            for fc in a.fcurves:
                for kp in fc.keyframe_points: kp.interpolation = 'LINEAR'
        except Exception: pass

def star_world(strength=1.0, bg=(0.004, 0.006, 0.02)):
    sc = bpy.context.scene; w = bpy.data.worlds.new("space"); sc.world = w; w.use_nodes = True; nt = w.node_tree; N = nt.nodes; L = nt.links
    bgn = N["Background"]; tc = N.new("ShaderNodeTexCoord"); vo = N.new("ShaderNodeTexVoronoi"); vo.inputs["Scale"].default_value = 180
    ramp = N.new("ShaderNodeValToRGB"); ramp.color_ramp.elements[0].position = 0.0; ramp.color_ramp.elements[0].color = (1, 1, 1, 1)
    ramp.color_ramp.elements[1].position = 0.045; ramp.color_ramp.elements[1].color = (*bg, 1)
    L.new(tc.outputs["Generated"], vo.inputs["Vector"]); L.new(vo.outputs["Distance"], ramp.inputs[0]); L.new(ramp.outputs[0], bgn.inputs[0])
    bgn.inputs[1].default_value = strength
