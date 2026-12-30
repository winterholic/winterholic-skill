"""Blender 4.x/5.x starting point. NOT executed in this pass.
Run: blender -b -P render_study.py -- /absolute/output-dir
Synthetic primitive scene; not a finished scene or production benchmark.
"""
import bpy, math, os, sys
from mathutils import Vector
args=sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else []
out=os.path.abspath(args[0] if args else "creative-render-study")
os.makedirs(out, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
scene=bpy.context.scene
scene.render.engine='CYCLES'
scene.cycles.samples=24
scene.render.resolution_x=640
scene.render.resolution_y=480
scene.render.resolution_percentage=100
scene.world=bpy.data.worlds.new("Study world")
scene.world.use_nodes=True
world=scene.world.node_tree.nodes.get("Background")
def mat(name,color,roughness=.65):
    m=bpy.data.materials.new(name)
    m.use_nodes=True
    n=m.node_tree.nodes.get("Principled BSDF")
    n.inputs["Base Color"].default_value=(*color,1)
    n.inputs["Roughness"].default_value=roughness
    return m
snow=mat("Snow",(.72,.80,.84))
pine=mat("Pine",(.07,.26,.19))
trunk=mat("Bark",(.19,.10,.05))
warm=mat("Landmark",(.66,.24,.10),.5)
def obj_mat(m): bpy.context.object.data.materials.append(m)
bpy.ops.mesh.primitive_plane_add(size=25);obj_mat(snow)
for x,y,h in [(-2,-1,2.6),(2,0,3.3),(-3,3,3.8),(3,4,2.1),(0,5,4.1)]:
    bpy.ops.mesh.primitive_cylinder_add(vertices=10,radius=.13,depth=h*.65,location=(x,y,h*.325));obj_mat(trunk)
    for z,r,d in [(h*.64,h*.30,h*.70),(h*.94,h*.21,h*.55)]:
        bpy.ops.mesh.primitive_cone_add(vertices=7,radius1=r,depth=d,location=(x,y,z));obj_mat(pine)
bpy.ops.mesh.primitive_cube_add(size=1.4,location=(0,1,.7));obj_mat(warm)
bpy.ops.object.camera_add(location=(8,-12,7))
cam=bpy.context.object
cam.rotation_euler=(Vector((0,1.3,1.2))-cam.location).to_track_quat('-Z','Y').to_euler()
cam.data.lens=44
scene.camera=cam
bpy.ops.object.light_add(type='AREA',location=(-4,-4,7))
key=bpy.context.object
key.rotation_euler=(Vector((0,1,0))-key.location).to_track_quat('-Z','Y').to_euler()
key.data.size=5
for name,ambient,energy,size in [('A-ambient',1.0,0,5),('B-directional',.23,1400,4),('C-hard-shape-study',.18,1000,1.2)]:
    world.inputs["Color"].default_value=(.65,.73,.83,1)
    world.inputs["Strength"].default_value=ambient
    key.data.energy=energy
    key.data.size=size
    scene.render.filepath=os.path.join(out,name+".png")
    bpy.ops.render.render(write_still=True)
# C uses a smaller key for shape contrast, not a complete toon shader.
print("Render outputs requested in",out)
