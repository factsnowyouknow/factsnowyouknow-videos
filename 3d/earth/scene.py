import sys, math, random
sys.path.insert(0, "/home/claude")
from lib3d import *
from kit2 import *
import bpy
args = sys.argv[1:]
SC = int(args[0]); MODE = args[1] if len(args) > 1 else "anim"; RES = float(args[2]) if len(args) > 2 else 0.42
DUR = [110, 70, 80, 85, 80]
T = DUR[SC]
setup(T, RES)
sc = bpy.context.scene

def earth_mat():
    m = bpy.data.materials.new("earth"); m.use_nodes = True; nt = m.node_tree; N = nt.nodes; L = nt.links; b = N["Principled BSDF"]
    tc = N.new("ShaderNodeTexCoord"); no = N.new("ShaderNodeTexNoise"); no.inputs["Scale"].default_value = 1.6; no.inputs["Detail"].default_value = 8
    no.inputs["Roughness"].default_value = 0.6
    ramp = N.new("ShaderNodeValToRGB"); e = ramp.color_ramp.elements
    e[0].position = 0.5; e[0].color = (0.02, 0.15, 0.55, 1); e[1].position = 0.53; e[1].color = (0.15, 0.5, 0.12, 1)
    e3 = e.new(0.62); e3.color = (0.55, 0.45, 0.2, 1)
    L.new(tc.outputs["Object"], no.inputs["Vector"]); L.new(no.outputs["Fac"], ramp.inputs[0])
    # polar ice
    sep = N.new("ShaderNodeSeparateXYZ"); L.new(tc.outputs["Object"], sep.inputs[0]); ab = N.new("ShaderNodeMath"); ab.operation = 'ABSOLUTE'
    L.new(sep.outputs["Z"], ab.inputs[0]); ice = N.new("ShaderNodeMath"); ice.operation = 'GREATER_THAN'; ice.inputs[1].default_value = 0.86; L.new(ab.outputs[0], ice.inputs[0])
    mix = N.new("ShaderNodeMix"); mix.data_type = 'RGBA'; L.new(ice.outputs[0], mix.inputs["Factor"]); L.new(ramp.outputs[0], mix.inputs[6]); mix.inputs[7].default_value = (0.95, 0.97, 1, 1)
    L.new(mix.outputs[2], b.inputs["Base Color"]); b.inputs["Roughness"].default_value = 0.55
    return m
def cloud_mat():
    m = bpy.data.materials.new("cloud"); m.use_nodes = True; nt = m.node_tree; N = nt.nodes; L = nt.links
    for n in list(N): N.remove(n)
    out = N.new("ShaderNodeOutputMaterial"); df = N.new("ShaderNodeBsdfDiffuse"); df.inputs[0].default_value = (1, 1, 1, 1)
    tr = N.new("ShaderNodeBsdfTransparent"); mx = N.new("ShaderNodeMixShader"); tc = N.new("ShaderNodeTexCoord"); no = N.new("ShaderNodeTexNoise")
    no.inputs["Scale"].default_value = 3.5; no.inputs["Detail"].default_value = 6
    rp = N.new("ShaderNodeValToRGB"); rp.color_ramp.elements[0].position = 0.52; rp.color_ramp.elements[0].color = (0, 0, 0, 1)
    rp.color_ramp.elements[1].position = 0.66; rp.color_ramp.elements[1].color = (0.9, 0.9, 0.9, 1)
    L.new(tc.outputs["Object"], no.inputs["Vector"]); L.new(no.outputs["Fac"], rp.inputs[0]); L.new(rp.outputs[0], mx.inputs[0])
    L.new(tr.outputs[0], mx.inputs[1]); L.new(df.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], out.inputs[0]); return m
def atmo_mat():
    m = bpy.data.materials.new("atmo"); m.use_nodes = True; nt = m.node_tree; N = nt.nodes; L = nt.links
    for n in list(N): N.remove(n)
    out = N.new("ShaderNodeOutputMaterial"); em = N.new("ShaderNodeEmission"); em.inputs[0].default_value = (0.3, 0.6, 1, 1); em.inputs[1].default_value = 1.2
    tr = N.new("ShaderNodeBsdfTransparent"); mx = N.new("ShaderNodeMixShader"); lw = N.new("ShaderNodeLayerWeight"); lw.inputs[0].default_value = 0.25
    pw = N.new("ShaderNodeMath"); pw.operation = 'POWER'; pw.inputs[1].default_value = 2.0
    L.new(lw.outputs["Facing"], pw.inputs[0]); L.new(pw.outputs[0], mx.inputs[0]); L.new(tr.outputs[0], mx.inputs[1]); L.new(em.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], out.inputs[0])
    return m
EM, CM, AM = earth_mat(), cloud_mat(), atmo_mat()
def earth(loc, r=1.0, tilt=0.0, spin=0.3, alpha=1.0):
    root = bpy.data.objects.new("EARTH", None); bpy.context.collection.objects.link(root); root.location = loc
    root.rotation_euler = (0, tilt, 0)
    e = sph((0, 0, 0), r, EM, root, 64); c = sph((0, 0, 0), r*1.012, CM, root, 64); a = sph((0, 0, 0), r*1.05, AM, root, 48)
    for o in (e, c):
        o.rotation_euler = (0, 0, 0); o.keyframe_insert("rotation_euler", frame=1)
        o.rotation_euler = (0, 0, spin*(1.0 if o is e else 1.15)); o.keyframe_insert("rotation_euler", frame=T)
    return root
def sunball(loc, r, estr=4.0):
    m = bpy.data.materials.new("sun"); m.use_nodes = True; nt = m.node_tree; N = nt.nodes; L = nt.links
    for n in list(N): N.remove(n)
    out = N.new("ShaderNodeOutputMaterial"); em = N.new("ShaderNodeEmission"); em.inputs[1].default_value = estr
    tc = N.new("ShaderNodeTexCoord"); no = N.new("ShaderNodeTexNoise"); no.inputs["Scale"].default_value = 4; no.inputs["Detail"].default_value = 8
    rp = N.new("ShaderNodeValToRGB"); e = rp.color_ramp.elements; e[0].position = 0.4; e[0].color = (1.0, 0.18, 0.0, 1); e[1].position = 0.62; e[1].color = (1.0, 0.8, 0.25, 1)
    L.new(tc.outputs["Object"], no.inputs["Vector"]); L.new(no.outputs["Fac"], rp.inputs[0]); L.new(rp.outputs[0], em.inputs[0]); L.new(em.outputs[0], out.inputs[0])
    s = sph(loc, r, m, None, 64); s.visible_shadow = False
    h = bpy.data.materials.new("halo"); h.use_nodes = True; nt = h.node_tree; N = nt.nodes; L = nt.links
    for n in list(N): N.remove(n)
    out = N.new("ShaderNodeOutputMaterial"); em = N.new("ShaderNodeEmission"); em.inputs[0].default_value = (1, 0.35, 0.03, 1); em.inputs[1].default_value = 1.6
    tr = N.new("ShaderNodeBsdfTransparent"); mx = N.new("ShaderNodeMixShader"); lw = N.new("ShaderNodeLayerWeight"); lw.inputs[0].default_value = 0.5
    iv = N.new("ShaderNodeMath"); iv.operation = 'POWER'; iv.inputs[1].default_value = 3.0
    L.new(lw.outputs["Facing"], iv.inputs[0]); om = N.new("ShaderNodeMath"); om.operation = 'SUBTRACT'; om.inputs[0].default_value = 1.0; L.new(iv.outputs[0], om.inputs[1])
    L.new(om.outputs[0], mx.inputs[0]); L.new(tr.outputs[0], mx.inputs[1]); L.new(em.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], out.inputs[0])
    hh = sph(loc, r*1.35, h, None, 48); hh.visible_shadow = False
    return s
def sunlamp(src, dst=(0, 0, 0), e=9.0):
    from mathutils import Vector
    bpy.ops.object.light_add(type='SUN'); L_ = bpy.context.object; L_.data.energy = e; L_.data.color = (1, 0.92, 0.8); L_.data.angle = math.radians(2)
    d = Vector(dst) - Vector(src); L_.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    return L_

star_world(1.0)
sc.view_settings.exposure = 0.0
if SC in (0,):
    # hook: huge glowing sun on the left, Earth close and big in the foreground
    sunball((-6.5, 5, 5.0), 3.4)
    L_ = sunlamp((-9, -3, 3.0))
    bpy.ops.object.light_add(type='AREA', location=(3, -5, 1)); f_ = bpy.context.object; f_.data.energy = 25; f_.data.size = 5; f_.data.color = (0.6, 0.75, 1)
    f_.rotation_euler = (math.radians(80), 0, math.radians(30))
    E = earth((0, 0, 0), 1.35, tilt=math.radians(23.5), spin=0.5)
    c, lk = cam((0.9, -6.8, -0.6), (-0.1, 0, -0.9), 30); c.keyframe_insert("location", frame=1); c.location = (0.8, -6.1, -0.55); c.keyframe_insert("location", frame=T)
elif SC == 1:
    # cold: snowy park, shivering blob with scarf + hat, snow falling
    sky((0.75, 0.85, 0.95), (0.45, 0.6, 0.85), 0.9, 0.3)
    sun((40, 0, 200), 2.5, (1, 0.95, 0.9))
    bpy.ops.object.light_add(type='AREA', location=(-2, -3, 3)); a = bpy.context.object; a.data.energy = 150; a.data.size = 3; a.rotation_euler = (math.radians(50), 0, math.radians(-35)); a.visible_glossy = False
    add_ground(snow_mat()); snowbumps(2, 20, 9)
    forest(5, 20, 4.5, 14, avoid=lambda x, y: y < 2.5)
    B = blob((0, 0, 0), (0.35, 0.65, 1.0), scarf=(0.9, 0.12, 0.15), mood="cold"); shiver(B, T, 0.06, 45)
    snowfall(T, 180, (-3, 3, -2.5, 3, -0.1, 4.5), 3)
    c, lk = cam((0.0, -3.9, 1.35), (0, 0, 1.0), 33); c.keyframe_insert("location", frame=1); c.location = (0.0, -3.4, 1.3); c.keyframe_insert("location", frame=T)
elif SC == 2:
    # orbit: Sun in the middle, glowing elliptical orbit, Earth close (Jan) and ghost Earth far (July)
    sunball((0, 0, 0), 1.3, 4.0)
    bpy.ops.object.light_add(type='POINT', location=(0, 0, 0)); p = bpy.context.object; p.data.energy = 40000; p.data.shadow_soft_size = 1.2
    om, _ = glow_mat((0.45, 0.75, 1.0), 1.6); o = ring(1.0, (0, 0, 0), om, 0.02); o.scale = (3.0, 4.4, 1)
    o.location = (0, 1.2, 0)   # Sun off-centre: Earth (bottom, January) closer, ghost (top, July) farther
    ang0 = -math.pi/2 - 0.35; ang1 = -math.pi/2 + 0.2
    E = earth((0, 0, 0), 0.75, spin=0.6)
    for f in (1, T):
        a = ang0 + (ang1 - ang0)*(f - 1)/(T - 1); E.location = (3.0*math.cos(a), 1.2 + 4.4*math.sin(a), 0); E.keyframe_insert("location", frame=f)
    G = bpy.data.materials.new("ghost"); G.use_nodes = True; bb = G.node_tree.nodes["Principled BSDF"]; bb.inputs["Base Color"].default_value = (0.3, 0.5, 0.9, 1); bb.inputs["Alpha"].default_value = 0.35
    bb.inputs["Emission Color"].default_value = (0.3, 0.5, 1, 1); bb.inputs["Emission Strength"].default_value = 0.4
    sph((0, 1.2 + 4.4, 0), 0.75, G, None, 48)
    c, lk = cam((0, -6.5, 19.5), (0, -1.2, 0), 30); c.keyframe_insert("location", frame=1); c.location = (0, -6.1, 18.5); c.keyframe_insert("location", frame=T)
elif SC == 3:
    # tilt: big Earth with glowing axis, tipped AWAY from the Sun (Sun on the right, north pole leaning left)
    sunball((9, 8, 0), 3.0)
    L_ = sunlamp((9, 3, 0))
    tilt = -math.radians(23.5)
    E = earth((0, 0, 0), 1.5, tilt=tilt, spin=0.9)
    ax, _ = glow_mat((1.0, 0.75, 0.1), 1.5)
    bpy.ops.mesh.primitive_cylinder_add(radius=0.035, depth=4.6, location=(0, 0, 0)); rod = bpy.context.object; rod.data.materials.append(ax); rod.parent = E
    # equator-line reference (dashed vertical) to show the 23.5 deg
    dm, _ = glow_mat((1, 1, 1), 1.5, 0.6)
    for k in range(9):
        bpy.ops.mesh.primitive_cylinder_add(radius=0.018, depth=0.14, location=(0, -0.05, -2.2 + k*0.55)); bpy.context.object.data.materials.append(dm)
    c, lk = cam((0.6, -7.6, 0.6), (0.3, 0, -1.2), 34); c.keyframe_insert("location", frame=1); c.location = (0.5, -6.9, 0.5); c.keyframe_insert("location", frame=T)
else:
    # speed: Earth racing along its orbit with a glowing trail, Sun glowing behind
    sunball((-6.5, 5, 4.5), 3.2)
    L_ = sunlamp((-9, -3, 2.5))
    bpy.ops.object.light_add(type='AREA', location=(3, -5, 1)); f_ = bpy.context.object; f_.data.energy = 25; f_.data.size = 5; f_.data.color = (0.6, 0.75, 1)
    f_.rotation_euler = (math.radians(80), 0, math.radians(30))
    E = earth((0, 0, 0), 1.0, tilt=math.radians(23.5), spin=0.8)
    tm, _ = glow_mat((0.4, 0.75, 1.0), 1.5, 0.7)
    tr_ = tube([(-6.0, 0.9, -0.5), (-3.2, 0.4, -0.2), (-0.7, 0.05, -0.02)], 0.06, tm, None, "trail")
    tr_.parent = E; tr_.matrix_parent_inverse.identity()
    for k, yy in enumerate((0.55, -0.55)):
        t2 = tube([(-5.0, 0.9 + yy, -0.4), (-2.6, 0.4 + yy*0.7, -0.15), (-0.9, yy*0.5, 0)], 0.025, tm, None, "trail2"); t2.parent = E
    for f in (1, T):
        x = -1.2 + 2.4*(f - 1)/(T - 1); E.location = (x, -0.2*(f - 1)/(T - 1), 0); E.keyframe_insert("location", frame=f)
    c, lk = cam((0.6, -5.8, -0.3), (0, 0, -0.8), 30)
    for f in (1, T):
        x = -1.2 + 2.4*(f - 1)/(T - 1); c.location = (x + 0.5, -5.8, -0.3); c.keyframe_insert("location", frame=f)
        lk.location = (x - 0.3, 0, -0.8); lk.keyframe_insert("location", frame=f)
linear_all()
bpy.context.scene.frame_set(1)
output(f"earth/r{SC}", T, MODE, int(args[3]) if len(args) > 3 else None)
