import bpy, math, sys, random, mathutils
from mathutils import Vector
def setup(nframes, res=0.42):
    global sc
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    _render_settings(nframes, res)
    return sc
def _render_settings(nframes, RES):
    sc = bpy.context.scene
    sc.render.resolution_x, sc.render.resolution_y = 1080, 1920; sc.render.resolution_percentage = int(RES*100)
    sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = 6; sc.cycles.use_denoising = True
    sc.cycles.adaptive_threshold = 0.06; sc.cycles.max_bounces = 3; sc.cycles.diffuse_bounces = 2; sc.cycles.glossy_bounces = 1
    sc.cycles.transmission_bounces = 1; sc.cycles.transparent_max_bounces = 4; sc.render.use_persistent_data = True
    sc.frame_start = 1; sc.frame_end = nframes; sc.render.fps = 30
    try: sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Punchy'
    except Exception: pass
    sc.render.image_settings.file_format = 'PNG'

def mat(name, col, rough=0.6, emit=None, estr=0, alpha=1.0, sss=0):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*col, 1); b.inputs["Roughness"].default_value = rough
    if emit: b.inputs["Emission Color"].default_value = (*emit, 1); b.inputs["Emission Strength"].default_value = estr
    if alpha < 1: b.inputs["Alpha"].default_value = alpha
    if sss: b.inputs["Subsurface Weight"].default_value = sss
    return m
def link_bump(m, scale=6, strength=0.25):
    nt = m.node_tree; N = nt.nodes; L = nt.links
    n = N.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value = scale; n.inputs["Detail"].default_value = 6
    bp = N.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = strength
    L.new(n.outputs["Fac"], bp.inputs["Height"]); L.new(bp.outputs["Normal"], N["Principled BSDF"].inputs["Normal"])

def snow_mat():
    m = mat("snow", (0.93, 0.96, 1.0), 0.55, sss=0.15); link_bump(m, 3, 0.35); return m
def sky(c0=(0.55, 0.8, 1), c1=(0.05, 0.32, 0.95), strength=0.9, exposure=0.5):
    sc = bpy.context.scene
    # world: bright saturated sky gradient
    w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; nt = w.node_tree; N = nt.nodes; L = nt.links
    bgn = N["Background"]; grad = N.new("ShaderNodeTexGradient"); tc = N.new("ShaderNodeTexCoord"); sep = N.new("ShaderNodeSeparateXYZ")
    ramp = N.new("ShaderNodeValToRGB"); L.new(tc.outputs["Generated"], sep.inputs[0]); L.new(sep.outputs["Z"], ramp.inputs[0])
    ramp.color_ramp.elements[0].position = 0.0; ramp.color_ramp.elements[0].color = (*c0, 1)
    ramp.color_ramp.elements[1].position = 0.35; ramp.color_ramp.elements[1].color = (*c1, 1)
    L.new(ramp.outputs[0], bgn.inputs[0]); bgn.inputs[1].default_value = strength
    sc.view_settings.exposure = exposure


def add_ground(m=None):
    bpy.ops.mesh.primitive_plane_add(size=80); g = bpy.context.object
    if m: g.data.materials.append(m)
    return g
def tree(x, y, s):
    tm = mat(f"pine{x}", (0.05, 0.25, 0.16), 0.8); sm = snow_mat()
    for k in range(3):
        bpy.ops.mesh.primitive_cone_add(vertices=10, radius1=1.1*s*(1-0.25*k), depth=1.6*s, location=(x, y, s*(0.9+0.85*k)))
        o = bpy.context.object; o.data.materials.append(tm)
        bpy.ops.mesh.primitive_cone_add(vertices=10, radius1=0.55*s*(1-0.25*k), depth=0.8*s, location=(x, y, s*(1.35+0.85*k)))
        bpy.context.object.data.materials.append(sm)
def forest(seed=4, n=26, rmin=7, rmax=22, avoid=None):
    rnd = random.Random(seed)
    for _ in range(n):
        a = rnd.uniform(0, 2*math.pi); r = rnd.uniform(rmin, rmax)
        x, y = r*math.cos(a), r*math.sin(a)
        if avoid and avoid(x, y): continue
        tree(x, y, rnd.uniform(0.9, 1.6))
def snowbumps(seed=1, n=40, rmax=12):
    rnd = random.Random(seed)
    for _ in range(n):
        a = rnd.uniform(0, 2*math.pi); r = rnd.uniform(2.5, rmax)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=rnd.uniform(0.4, 1.4), location=(r*math.cos(a), r*math.sin(a), -0.3))
        o = bpy.context.object; o.scale.z = 0.35; o.data.materials.append(snow_mat()); bpy.ops.object.shade_smooth()

def import_fox():
    bpy.ops.import_scene.gltf(filepath="/home/claude/assets/Fox.glb")
    arm = [o for o in bpy.context.scene.objects if o.type == 'ARMATURE'][0]
    meshes = [o for o in bpy.context.scene.objects if o.type == 'MESH' and o.parent == arm]
    # normalise: fox length -> 1.0 m
    bb = [arm.matrix_world @ (m.matrix_world @ Vector(c)) for m in meshes for c in m.bound_box] if False else None
    arm.scale = (0.0125,)*3
    root = bpy.data.objects.new("FOX", None); bpy.context.collection.objects.link(root); arm.parent = root
    for m in meshes:
        for s in m.material_slots:
            if s.material and s.material.use_nodes:
                b = s.material.node_tree.nodes.get("Principled BSDF")
                if b:
                    b.inputs["Roughness"].default_value = 0.75
                    for l in list(b.inputs["Alpha"].links): s.material.node_tree.links.remove(l)
                    b.inputs["Alpha"].default_value = 1.0
    for m in meshes:
        bpy.context.view_layer.objects.active = m; m.select_set(True); bpy.ops.object.shade_smooth(); m.select_set(False)
    return root, arm
def play(arm, name, speed=1.0, start=1, offset=0):
    act = [a for a in bpy.data.actions if a.name.lower().startswith(name.lower())][0]
    ad = arm.animation_data or arm.animation_data_create()
    ad.action = act
    try:
        if hasattr(act, "slots") and len(act.slots): ad.action_slot = act.slots[0]
    except Exception: pass
    # NLA strip for speed/offset
    tr = ad.nla_tracks.new(); st = tr.strips.new(act.name, start, act)
    st.scale = 1/speed; st.repeat = 20; st.action_frame_start = act.frame_range[0] + offset
    ad.action = None
def freeze(arm, name, frame):
    play(arm, name); tr = arm.animation_data.nla_tracks[-1]; st = tr.strips[0]
    st.action_frame_start = frame; st.action_frame_end = frame + 1; st.repeat = 200; st.scale = 1
def key(o, path, f, v, interp='BEZIER'):
    setattr(o, path, v); o.keyframe_insert(path, frame=f)
def cam(loc, look, lens=24):
    c = bpy.data.objects.get("CAM")
    if not c:
        bpy.ops.object.camera_add(); c = bpy.context.object; c.name = "CAM"; bpy.context.scene.camera = c
        t = bpy.data.objects.new("LOOK", None); bpy.context.collection.objects.link(t)
        con = c.constraints.new('TRACK_TO'); con.target = t; con.track_axis = 'TRACK_NEGATIVE_Z'; con.up_axis = 'UP_Y'
    c.data.lens = lens; c.location = loc; bpy.data.objects["LOOK"].location = look; return c, bpy.data.objects["LOOK"]
def sun(rot=(50, 0, 140), e=4.0, col=(1, 0.93, 0.82)):
    bpy.ops.object.light_add(type='SUN'); s = bpy.context.object; s.data.energy = e; s.data.color = col
    s.rotation_euler = tuple(math.radians(a) for a in rot); s.data.angle = math.radians(3)
def mouse(loc, s=0.12):
    mm = mat("mouse", (0.45, 0.33, 0.25), 0.7); pink = mat("pink", (0.95, 0.6, 0.6), 0.5); eye = mat("eye", (0.01, 0.01, 0.01), 0.1)
    root = bpy.data.objects.new("MOUSE", None); bpy.context.collection.objects.link(root); root.location = loc
    def part(kind, l, sc_, m):
        if kind == 's': bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=l)
        else: bpy.ops.mesh.primitive_cylinder_add(radius=1, depth=1, location=l)
        o = bpy.context.object; o.scale = sc_; o.data.materials.append(m); bpy.ops.object.shade_smooth(); o.parent = root; return o
    part('s', (0, 0, s), (s*1.4, s, s*0.9), mm)
    part('s', (s*1.5, 0, s*1.1), (s*0.7, s*0.6, s*0.6), mm)
    for yy in (-1, 1): part('s', (s*1.4, yy*s*0.45, s*1.65), (s*0.12, s*0.32, s*0.32), pink)
    for yy in (-1, 1): part('s', (s*2.0, yy*s*0.25, s*1.3), (s*0.09,)*3, eye)
    part('s', (s*2.15, 0, s*1.05), (s*0.1,)*3, pink)
    t = part('c', (-s*2.2, 0, s*0.5), (s*0.06, s*0.06, s*1.8), pink); t.rotation_euler = (0, math.radians(70), 0)
    return root
def glow_mat(col=(0.24, 1, 0.54), strength=3, alpha=1.0):
    m = bpy.data.materials.new("glow"); m.use_nodes = True; nt = m.node_tree; N = nt.nodes; L = nt.links
    for n in list(N): N.remove(n)
    out = N.new("ShaderNodeOutputMaterial"); em = N.new("ShaderNodeEmission"); em.inputs[0].default_value = (*col, 1); em.inputs[1].default_value = strength
    tr = N.new("ShaderNodeBsdfTransparent"); mix = N.new("ShaderNodeMixShader"); mix.inputs[0].default_value = alpha
    L.new(tr.outputs[0], mix.inputs[1]); L.new(em.outputs[0], mix.inputs[2]); L.new(mix.outputs[0], out.inputs[0])
    return m, mix
def ring(r, loc, mat_, thick=0.03):
    bpy.ops.mesh.primitive_torus_add(major_radius=r, minor_radius=thick, location=loc, major_segments=96, minor_segments=8)
    o = bpy.context.object; o.data.materials.append(mat_); return o
def label3d(txt, loc, size, mat_, rot=(math.pi/2, 0, 0)):
    bpy.ops.object.text_add(location=loc, rotation=rot); o = bpy.context.object; o.data.body = txt; o.data.size = size
    o.data.align_x = 'CENTER'; o.data.align_y = 'CENTER'; o.data.extrude = 0.01; o.data.materials.append(mat_)
    try: o.data.font = bpy.data.fonts.load("/usr/share/fonts/opentype/inter/Inter-Black.otf")
    except Exception: pass
    return o
def arrow(loc, ang, mat_, L_=1.4):
    bpy.ops.mesh.primitive_cylinder_add(radius=0.05, depth=L_, location=(0, 0, 0)); sh = bpy.context.object
    sh.rotation_euler = (0, math.pi/2, 0); sh.location = (L_/2, 0, 0)
    bpy.ops.mesh.primitive_cone_add(radius1=0.16, depth=0.35, location=(L_+0.15, 0, 0)); hd = bpy.context.object; hd.rotation_euler = (0, math.pi/2, 0)
    root = bpy.data.objects.new("ARROW", None); bpy.context.collection.objects.link(root)
    for o in (sh, hd): o.data.materials.append(mat_); o.parent = root
    root.location = loc; root.rotation_euler = (0, 0, ang); return root


def output(name, nframes, mode="anim", still_frame=None):
    import os
    sc = bpy.context.scene; outdir = f"/home/claude/{name}"; os.makedirs(outdir, exist_ok=True)
    if mode == "still":
        sc.frame_set(still_frame or nframes // 2); sc.render.filepath = f"{outdir}/still.png"; bpy.ops.render.render(write_still=True)
    else:
        sc.render.filepath = outdir + "/f_"; bpy.ops.render.render(animation=True)
