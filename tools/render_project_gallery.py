"""Run from the repository root with blender -b -P tools/render_project_gallery.py.

Uses the cached studio scenes from action_render.bat. Pass -- --preview for a draft.
"""
import math
import sys
from pathlib import Path

import bpy
from mathutils import Matrix, Vector


ROOT = Path(__file__).resolve().parents[1]
PREVIEW = "--preview" in sys.argv
TEAL = (0.006, 0.175, 0.145)
BLUE = (0.009, 0.074, 0.32)
RED = (0.37, 0.021, 0.035)
VIOLET = (0.14, 0.035, 0.32)
# Folder suffix, centre on the work surface (mm), angle, illustrative solder mask.
BOARDS = [
    ("dangerousprototypes_buspirate5_hardware_current", 0, 0, 0, TEAL),
    ("adafruit_circuit_playground_express_current", -74, -8, 10, RED),
    ("adafruit_feather_rp2040_current", -72, -58, 0, BLUE),
    ("adafruit_metro_rp2350_current", 82, 0, 0, BLUE),
    ("adafruit_is31_fl3731_charlie_plex_grid_current", 69, 51, 0, VIOLET),
    ("adafruit_pca9685_current", 6, -60, 0, RED),
    ("adxl345_stemma_qt_current", -66, 33, 0, VIOLET),
    ("adafruit_qt_py_rp2040_current", 58, -44, 0, TEAL),
]


def add_board(suffix, x, y, angle, mask):
    folder, = (ROOT / "parts").glob(f"*{suffix}")
    source = folder / "data_not_in_git/studio.blend"
    with bpy.data.libraries.load(str(source), link=False) as (available, loaded):
        loaded.objects = available.objects
    objects = [obj for obj in loaded.objects if obj.type in {"EMPTY", "MESH"}
               and not obj.name.startswith("Plane")]
    for obj in objects:
        bpy.context.scene.collection.objects.link(obj)
    bpy.context.view_layer.update()
    meshes = [obj for obj in objects if obj.type == "MESH"]
    points = [obj.matrix_world @ Vector(c) for obj in meshes for c in obj.bound_box]
    low = Vector(map(min, zip(*points)))
    high = Vector(map(max, zip(*points)))
    pivot = (low + high) / 2
    pivot.z = low.z
    transform = (Matrix.Rotation(math.radians(-13), 4, 'Z')
                 @ Matrix.Translation((x, y, 0.05))
                 @ Matrix.Rotation(math.radians(angle), 4, 'Z')
                 @ Matrix.Scale(1000, 4) @ Matrix.Translation(-pivot))
    for obj in objects:
        if obj.parent is None:
            obj.matrix_world = transform @ obj.matrix_world
    for mat in {m for obj in meshes for m in obj.data.materials if m and m.node_tree}:
        shader = mat.node_tree.nodes.get("Principled BSDF")
        if not shader:
            continue
        inputs = shader.inputs
        if abs(inputs['Alpha'].default_value - 0.96) < 0.001:
            inputs['Base Color'].default_value = (*mask, 1)
            inputs['Roughness'].default_value = 0.42
        if tuple(round(c, 2) for c in inputs['Base Color'].default_value[:3]) in {
            (0.7, 0.61, 0), (0.5, 0.5, 0.5)
        }:
            inputs['Base Color'].default_value = (0.93, 0.51, 0.11, 1)
            inputs['Metallic'].default_value = 0.68
            inputs['Roughness'].default_value = 0.34


def light(name, xyz, size, power, color):
    bpy.ops.object.light_add(type='AREA', location=xyz)
    obj = bpy.context.object
    obj.name = name
    obj.rotation_euler = (-obj.location).to_track_quat('-Z', 'Y').to_euler()
    obj.data.shape = 'DISK'
    obj.data.size = size
    obj.data.energy = power
    obj.data.color = color


def render():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    for board in BOARDS:
        add_board(*board)
    bpy.ops.mesh.primitive_plane_add(size=1000)
    floor = bpy.data.materials.new("Midnight work surface")
    if not floor.node_tree:
        floor.use_nodes = True
    surface = floor.node_tree.nodes.get("Principled BSDF").inputs
    surface['Base Color'].default_value = (0.009, 0.017, 0.032, 1)
    surface['Roughness'].default_value = 0.73
    surface['Specular IOR Level'].default_value = 0.14
    bpy.context.object.data.materials.append(floor)
    scene.world = bpy.data.worlds.new('Studio')
    scene.world.color = (0.17, 0.19, 0.24)
    light("Softbox", (-125, -90, 220), 175, 950000, (1, 0.92, 0.8))
    light("Cool fill", (145, 35, 155), 140, 490000, (0.58, 0.8, 1))
    light("Rim", (5, 155, 90), 115, 520000, (0.84, 0.93, 1))
    bpy.ops.object.camera_add(location=(0, -285, 307))
    camera = bpy.context.object
    camera.rotation_euler = (-camera.location).to_track_quat('-Z', 'Y').to_euler()
    camera.data.type = 'ORTHO'
    camera.data.ortho_scale = 213
    scene.camera = camera
    scene.render.engine = 'CYCLES'
    scene.view_settings.look = 'AgX - Very High Contrast'
    scene.view_settings.exposure = -0.55
    scene.cycles.samples = 3 if PREVIEW else 32
    scene.cycles.use_denoising = True
    scene.render.resolution_x = 2160
    scene.render.resolution_y = 960
    scene.render.resolution_percentage = 40 if PREVIEW else 100
    scene.render.image_settings.file_format = 'PNG'
    output = ROOT / ("build/gallery-preview.png" if PREVIEW else "docs/project-gallery.png")
    output.parent.mkdir(exist_ok=True)
    scene.render.filepath = str(output)
    bpy.ops.render.render(write_still=True)


if __name__ == "__main__":
    render()
