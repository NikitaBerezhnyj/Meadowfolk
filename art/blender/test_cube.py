import sys
from pathlib import Path

import bpy
from mathutils import Matrix

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "art"))
from palette import uv  # noqa: E402

bpy.ops.wm.read_factory_settings(use_empty=True)

bpy.ops.mesh.primitive_cube_add(size=1.0)
cube = bpy.context.active_object
cube.name = "TestCube"
cube.data.transform(Matrix.Translation((0.0, 0.0, 0.5)))

bevel = cube.modifiers.new("Bevel", "BEVEL")
bevel.width = 0.12
bevel.segments = 2
bpy.ops.object.modifier_apply(modifier=bevel.name)

material = bpy.data.materials.new("palette")
cube.data.materials.append(material)

mesh = cube.data
uv_layer = mesh.uv_layers.active
for polygon in mesh.polygons:
    color = "grass_mid" if polygon.normal.z > 0.5 else "soil_mid"
    for loop_index in polygon.loop_indices:
        uv_layer.data[loop_index].uv = uv(color)

bpy.ops.object.shade_flat()

bpy.ops.export_scene.gltf(
    filepath=str(ROOT / "assets" / "models" / "test_cube.glb"),
    export_format="GLB",
    use_selection=True,
    export_yup=True,
)
