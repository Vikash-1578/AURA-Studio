"""Blender subprocess. Only inspect self-contained GLB or construct an original doorway."""
import bpy
import json
from pathlib import Path
import sys

arg=sys.argv[sys.argv.index("--")+1]
bpy.ops.wm.read_factory_settings(use_empty=True)
if arg=="door":
    sys.path.insert(0,str(Path(__file__).resolve().parents[1]/".aura-local/tools/blueprint/kit"))
    import bkit
    bkit.ROOT=bpy.context.scene.collection
    mat=bpy.data.materials.new("Door frame")
    for x in (0,1.1):
        bkit.box("post",x,x+.1,0,.16,0,2.1,mat)
    bkit.box("header",0,1.2,0,.16,2.1,2.2,mat)
    bpy.ops.export_scene.gltf(filepath=sys.argv[-1],export_format="GLB")
else:
    bpy.ops.import_scene.gltf(filepath=arg)
objects=list(bpy.context.scene.objects)
print("AURA_RESULT "+json.dumps(dict(meshes=sum(o.type=="MESH" for o in objects),
    bones=sum(len(o.data.bones) for o in objects if o.type=="ARMATURE"),actions=len(bpy.data.actions),
    vertices=sum(len(o.data.vertices) for o in objects if o.type=="MESH"))))
