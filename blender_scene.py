# Created and owned by Shoukhin.
"""Run in Blender, not system Python."""
import sys,json,argparse
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from scene_spec import run
import bpy
from mathutils import Vector
def main():
    p=argparse.ArgumentParser();p.add_argument("input");p.add_argument("directory");p.add_argument("--preview",action="store_true");a=p.parse_args(sys.argv[sys.argv.index("--")+1:])
    with Path(a.input).open("rb") as f:b=f.read(2097153)
    if len(b)>2097152:raise ValueError("input limit")
    plan=run(json.loads(b.decode("utf-8")));out=Path(a.directory).resolve();out.mkdir(exist_ok=False)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene=bpy.context.scene
    for x in plan["objects"]:
        k=x["kind"];pos=x["position"];size=x["size"]
        if k=="cube":bpy.ops.mesh.primitive_cube_add(size=size,location=pos)
        elif k=="sphere":bpy.ops.mesh.primitive_uv_sphere_add(segments=16,ring_count=8,radius=size/2,location=pos)
        else:bpy.ops.mesh.primitive_cylinder_add(vertices=24,radius=size/2,depth=size,location=pos)
        obj=bpy.context.object;obj.name=x["id"]
        mat=bpy.data.materials.new("Material-"+x["id"]);mat.diffuse_color=(*x["color"],1);mat.use_nodes=True
        bs=mat.node_tree.nodes.get("Principled BSDF")
        if bs:bs.inputs["Base Color"].default_value=(*x["color"],1)
        obj.data.materials.append(mat)
    bpy.ops.object.camera_add(location=(9,-12,9))
    cam=bpy.context.object;cam.rotation_euler=(Vector((0,0,0))-cam.location).to_track_quat("-Z","Y").to_euler();cam.data.type="ORTHO";cam.data.ortho_scale=12;scene.camera=cam
    bpy.ops.object.light_add(type="AREA",location=(3,-4,7))
    light=bpy.context.object;light.rotation_euler=(Vector((0,0,0))-light.location).to_track_quat("-Z","Y").to_euler();light.data.energy=1200;light.data.shape="DISK";light.data.size=5
    world=bpy.data.worlds.new("Synthetic World");world.use_nodes=True;world.node_tree.nodes["Background"].inputs[0].default_value=(0.2,0.2,0.2,1);world.node_tree.nodes["Background"].inputs[1].default_value=0.5;scene.world=world
    scene.render.engine="CYCLES";scene.cycles.device="CPU";scene.cycles.samples=1;scene.render.threads_mode="FIXED";scene.render.threads=2
    scene.render.resolution_x=plan["width"];scene.render.resolution_y=plan["height"];scene.render.resolution_percentage=100;scene.render.image_settings.file_format="PNG"
    scene.render.filepath="//preview.png";bpy.ops.wm.save_as_mainfile(filepath=str(out/"scene.blend"))
    if a.preview:
        scene.render.filepath=str(out/"preview.png");bpy.ops.render.render(write_still=True)
    assert (out/"scene.blend").is_file()
    print("UNLIMITEDBD_SCENE_OK",len([o for o in scene.objects if o.type=="MESH"]))
if __name__=="__main__":main()
