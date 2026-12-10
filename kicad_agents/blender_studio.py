"""Blender background entry point. All studio distances are relative to the assembly."""
import json
import math
import sys
import struct
from pathlib import Path

import bpy
from mathutils import Vector


def surface(name, color, roughness):
    material = bpy.data.materials.new(name)
    material.use_nodes = True
    shader = material.node_tree.nodes.get("Principled BSDF")
    shader.inputs['Base Color'].default_value = (*color, 1)
    shader.inputs['Roughness'].default_value = roughness
    return material


def cad_colour_materials(source):
    """STEP colours often arrive with no metallic/roughness values in the GLB."""
    with source.open('rb') as stream:
        stream.seek(12)
        size, kind = struct.unpack('<II', stream.read(8))
        if kind != 0x4E4F534A:
            raise ValueError('Expected a GLB JSON chunk')
        materials = json.loads(stream.read(size)).get('materials', [])
    return {m['name'] for m in materials if 'name' in m and
            'metallicFactor' not in m.get('pbrMetallicRoughness', {})}


def finish_materials(source, finish):
    colour_only = cad_colour_materials(source)
    for material in bpy.data.materials:
        if not material.use_nodes:
            continue
        shader = next((n for n in material.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'), None)
        if shader is None:
            continue
        pins = shader.inputs
        rgb = list(pins['Base Color'].default_value)[:3]
        alpha = pins['Alpha'].default_value
        if material.name in colour_only:
            # A STEP surface colour alone does not make plastic or ceramic a mirror.
            mostly_neutral = min(rgb) >= 0.65 * max(rgb)
            satin = mostly_neutral and max(rgb) > 0.18
            pins['Metallic'].default_value = finish['satin_metallic'] if satin else 0.0
            pins['Roughness'].default_value = finish['metal_roughness'] if satin else finish['body_roughness']
            pins['Specular IOR Level'].default_value = finish['body_specular']
        elif alpha < 0.99 and max(rgb) - min(rgb) > 0.035:
            pins['Base Color'].default_value = (*[v*0.45 for v in rgb], 1.0)
            pins['Alpha'].default_value = 0.96
            pins['Roughness'].default_value = finish['mask_roughness']
            pins['Specular IOR Level'].default_value = finish['mask_specular']
            pins['Coat Weight'].default_value = finish['mask_coat']
            pins['Coat Roughness'].default_value = finish['mask_roughness']
        elif pins['Metallic'].default_value > 0.7:
            pins['Roughness'].default_value = finish['metal_roughness']
        elif alpha < 0.99 and min(rgb) > 0.8:
            pins['Roughness'].default_value = 0.82



def finish_headers(finish):
    # OOMP's generated header STEP contains one unpainted insulator and N narrow contacts.
    body = surface('Header thermoplastic', (0.018, 0.021, 0.025), finish['body_roughness'])
    pins = surface('Plated header contacts', (0.71, 0.48, 0.19), finish['metal_roughness'])
    pins.node_tree.nodes.get('Principled BSDF').inputs['Metallic'].default_value = 0.90
    for assembly in bpy.context.scene.objects:
        if not assembly.name.startswith('oomp_header_'):
            continue
        widths = {}
        for obj in [assembly, *assembly.children_recursive]:
            if obj.type == 'MESH':
                corners = obj.bound_box
                widths[obj] = min(max(p[i] for p in corners) - min(p[i] for p in corners) for i in range(3))
        if len(widths) >= 2:
            largest = max(widths.values())
            for obj, width in widths.items():
                obj.data.materials.clear()
                obj.data.materials.append(pins if width < largest * 0.6 else body)


def aim(obj, target):
    obj.rotation_euler = (target - obj.location).to_track_quat('-Z', 'Y').to_euler()


def render(source, config, output, save_scene=False):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=str(source))
    meshes = [obj for obj in bpy.context.scene.objects if obj.type == 'MESH']
    if not meshes:
        raise ValueError('KiCad export contains no geometry')
    corners = [obj.matrix_world @ Vector(corner) for obj in meshes for corner in obj.bound_box]
    low = Vector([min(p[i] for p in corners) for i in range(3)])
    high = Vector([max(p[i] for p in corners) for i in range(3)])
    center = (low + high) * 0.5
    span = max(high - low)
    if not math.isfinite(span) or span <= 0:
        raise ValueError('Invalid assembly dimensions')
    finish_materials(source, config['materials'])
    finish_headers(config['materials'])
    scene = bpy.context.scene
    scene.world = bpy.data.worlds.new('Studio ambient')
    scene.world.use_nodes = True
    scene.world.node_tree.nodes.get('Background').inputs['Strength'].default_value = 0.35
    bpy.ops.mesh.primitive_plane_add(size=span * 200, location=(center.x, center.y, low.z - span * 0.001))
    bpy.context.object.data.materials.append(surface('Charcoal studio floor', config['background'], 0.88))
    for light in config['lights']:
        position = center + Vector(light['position']) * span
        bpy.ops.object.light_add(type='AREA', location=position)
        obj = bpy.context.object
        obj.name = light['name']
        obj.data.energy = light['power'] * span ** 2
        obj.data.shape = 'DISK'
        obj.data.size = light['size'] * span
        aim(obj, center)
    bpy.ops.object.camera_add(location=center + Vector(config['camera']).normalized() * span * 3)
    camera = bpy.context.object
    aim(camera, center)
    scene.camera = camera
    camera.data.type = 'ORTHO'
    view = camera.rotation_euler.to_matrix().transposed()
    projected = [view @ (point - center) for point in corners]
    aspect = config['width'] / config['height']
    camera.data.ortho_scale = 2.22 * max(max(abs(p.x), aspect * abs(p.y)) for p in projected)
    camera.data.clip_start = span * 0.001
    camera.data.clip_end = span * 250
    scene.render.engine = 'CYCLES'
    scene.cycles.samples = config['samples']
    scene.cycles.seed = 0
    scene.cycles.use_denoising = True
    scene.render.resolution_percentage = 100
    scene.render.resolution_x = config['width']
    scene.render.resolution_y = config['height']
    scene.render.image_settings.file_format = 'PNG'
    scene.render.filepath = str(output)
    if save_scene:
        bpy.ops.wm.save_as_mainfile(filepath=str(output))
    else:
        bpy.ops.render.render(write_still=True)


if __name__ == '__main__':
    args = sys.argv[sys.argv.index('--') + 1:]
    source, preset, output = map(Path, args[:3])
    render(source, json.loads(preset.read_text(encoding='utf-8')), output, save_scene='--save-scene' in args[3:])
