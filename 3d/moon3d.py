import bpy, math
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
sc.render.resolution_x=sc.render.resolution_y=900; sc.render.resolution_percentage=72; sc.render.use_persistent_data=True; sc.cycles.adaptive_threshold=0.05
sc.render.engine='CYCLES'; sc.cycles.device='CPU'; sc.cycles.samples=8; sc.cycles.use_denoising=True
sc.cycles.max_bounces=3; sc.render.film_transparent=True
sc.frame_start=47; sc.frame_end=120; sc.render.fps=30
sc.render.image_settings.file_format='PNG'; sc.render.image_settings.color_mode='RGBA'
sc.view_settings.view_transform='Filmic' if 'Filmic' in [i.identifier for i in sc.view_settings.bl_rna.properties['view_transform'].enum_items] else 'AgX'
bpy.ops.mesh.primitive_uv_sphere_add(segments=128, ring_count=64, radius=1)
moon=bpy.context.object; bpy.ops.object.shade_smooth()
m=bpy.data.materials.new("moon"); m.use_nodes=True; nt=m.node_tree; N=nt.nodes; L=nt.links
bs=N["Principled BSDF"]; bs.inputs["Roughness"].default_value=0.95
tc=N.new("ShaderNodeTexCoord")
vor=N.new("ShaderNodeTexVoronoi"); vor.inputs["Scale"].default_value=5; vor.feature='DISTANCE_TO_EDGE' if False else 'F1'
vor2=N.new("ShaderNodeTexVoronoi"); vor2.inputs["Scale"].default_value=14
noi=N.new("ShaderNodeTexNoise"); noi.inputs["Scale"].default_value=3; noi.inputs["Detail"].default_value=10
dis=N.new('ShaderNodeTexNoise'); dis.inputs['Scale'].default_value=2.5
L.new(tc.outputs['Object'], dis.inputs['Vector'])
mix=N.new('ShaderNodeVectorMath'); mix.operation='ADD'; L.new(tc.outputs['Object'], mix.inputs[0])
sc_=N.new('ShaderNodeVectorMath'); sc_.operation='SCALE'; sc_.inputs['Scale'].default_value=0.25; L.new(dis.outputs['Color'], sc_.inputs[0]); L.new(sc_.outputs[0], mix.inputs[1])
for t in (noi,): L.new(tc.outputs["Object"], t.inputs["Vector"])
L.new(mix.outputs[0], vor.inputs['Vector']); L.new(mix.outputs[0], vor2.inputs['Vector'])
cr1=N.new("ShaderNodeMapRange"); cr1.inputs[1].default_value=0.0; cr1.inputs[2].default_value=0.3
L.new(vor.outputs["Distance"], cr1.inputs[0])
cr2=N.new("ShaderNodeMapRange"); cr2.inputs[1].default_value=0.0; cr2.inputs[2].default_value=0.26
L.new(vor2.outputs["Distance"], cr2.inputs[0])
mul=N.new("ShaderNodeMath"); mul.operation='MINIMUM'
L.new(cr1.outputs[0], mul.inputs[0]); L.new(cr2.outputs[0], mul.inputs[1])
add=N.new("ShaderNodeMath"); add.operation='ADD'; L.new(mul.outputs[0], add.inputs[0]); L.new(noi.outputs["Fac"], add.inputs[1])
bump=N.new("ShaderNodeBump"); bump.inputs["Strength"].default_value=0.35; bump.inputs["Distance"].default_value=0.08
L.new(add.outputs[0], bump.inputs["Height"]); L.new(bump.outputs["Normal"], bs.inputs["Normal"])
ramp=N.new("ShaderNodeValToRGB"); ramp.color_ramp.elements[0].color=(0.30,0.30,0.31,1); ramp.color_ramp.elements[0].position=0.4; ramp.color_ramp.elements[1].position=0.62; ramp.color_ramp.elements[1].color=(0.75,0.74,0.72,1)
maria=N.new("ShaderNodeTexNoise"); maria.inputs["Scale"].default_value=1.8; maria.inputs["Detail"].default_value=4
L.new(tc.outputs["Object"], maria.inputs["Vector"]); L.new(maria.outputs["Fac"], ramp.inputs[0])
L.new(ramp.outputs[0], bs.inputs["Base Color"])
moon.data.materials.append(m)
moon.rotation_euler=(0.2,0,0)
moon.keyframe_insert("rotation_euler", frame=1); moon.rotation_euler=(0.2,0,math.radians(55)); moon.keyframe_insert("rotation_euler", frame=120)
for fc in moon.animation_data.action.fcurves if hasattr(moon.animation_data.action,'fcurves') else []:
    for k in fc.keyframe_points: k.interpolation='LINEAR'
bpy.ops.object.light_add(type='SUN', location=(4,-2,1.5)); s=bpy.context.object; s.data.energy=5.5; s.rotation_euler=(math.radians(60),0,math.radians(55)); s.data.angle=0.02
bpy.ops.object.light_add(type='SUN'); r=bpy.context.object; r.data.energy=1.2; r.data.color=(0.6,0.75,1); r.rotation_euler=(math.radians(100),0,math.radians(-120))
w=bpy.data.worlds.new("w"); sc.world=w; w.use_nodes=True; w.node_tree.nodes["Background"].inputs[1].default_value=0.02
bpy.ops.object.camera_add(location=(0,-4.2,0), rotation=(math.pi/2,0,0)); sc.camera=bpy.context.object; sc.camera.data.lens=50
# camera push-in
cam=sc.camera; cam.keyframe_insert("location", frame=1); cam.location=(0,-3.6,0); cam.keyframe_insert("location", frame=120)
sc.render.filepath="/home/claude/b3d/moonseq/f_"
import sys
if "still" in sys.argv: sc.frame_set(75); sc.render.filepath="/home/claude/b3d/still.png"; bpy.ops.render.render(write_still=True)
else: bpy.ops.render.render(animation=True)
