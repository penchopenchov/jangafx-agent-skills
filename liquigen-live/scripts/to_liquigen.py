"""Run in Blender background mode with -- --demo, or pass a .blend before -P.
Exports the LG_COLLIDERS collection and active camera. Never saves a source file.
"""
import argparse
import json
import sys
from pathlib import Path

import bpy
from mathutils import Vector


def demo(folder):
    if bpy.data.filepath:
        raise ValueError("Run the demo in a factory-startup session")
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.render.fps = 120
    scene.frame_end = 64
    scene.unit_settings.system = 'METRIC'
    group = bpy.data.collections.new("LG_COLLIDERS")
    scene.collection.children.link(group)

    def block(name, position, size):
        bpy.ops.mesh.primitive_cube_add(size=1, location=position)
        obj = bpy.context.object
        obj.name = name
        obj.dimensions = size
        bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
        mod = obj.modifiers.new("Edge", 'BEVEL')
        mod.width = .001
        mod.segments = 2
        group.objects.link(obj)
        scene.collection.objects.unlink(obj)

    block("Splitter", (.024, 0, .034), (.026, .046, .068))
    block("Left reference", (-.100, .045, .012), (.014, .016, .024))
    bpy.ops.object.camera_add(location=(.145, -.475, .234))
    cam = bpy.context.object
    cam.name = 'PourCam'
    cam.data.lens = 48
    cam.data.clip_start = .005
    cam.rotation_euler = (Vector((0, 0, .065)) - cam.location).to_track_quat('-Z', 'Y').to_euler()
    scene.camera = cam
    bpy.ops.object.select_all(action='DESELECT')
    bpy.ops.wm.save_as_mainfile(filepath=str(folder / "Stage.blend"))


def export(args):
    folder = args.out.resolve()
    targets = [folder / 'Set.fbx', folder / 'Set.json']
    if args.demo:
        targets.append(folder / 'Stage.blend')
    if any(path.exists() for path in targets):
        raise FileExistsError("Choose a new --out folder")
    folder.mkdir(exist_ok=True, parents=True)
    if args.demo:
        if not bpy.app.background:
            raise ValueError('Demo requires Blender background mode')
        demo(folder)
    scene = bpy.context.scene
    group = bpy.data.collections.get(args.collection)
    if not group:
        raise ValueError(f"Add proxy meshes to collection {args.collection!r}")
    meshes = [o for o in group.all_objects if o.type == 'MESH']
    if not meshes:
        raise ValueError("No proxy meshes")
    scene.frame_set(scene.frame_start)
    if args.require_camera and not scene.camera:
        raise ValueError("Set the active shot camera in Blender")
    render = scene.render
    gate = dict(size=[render.resolution_x, render.resolution_y],
                percent=render.resolution_percentage,
                pixel_aspect=[render.pixel_aspect_x, render.pixel_aspect_y])
    pose = None
    if scene.camera:
        cam = scene.camera.evaluated_get(bpy.context.evaluated_depsgraph_get())
        lens = cam.data
        pose = dict(matrix_world_bu=[list(row) for row in cam.matrix_world],
                    type=lens.type, lens_mm=lens.lens, sensor_fit=lens.sensor_fit,
                    sensor_mm=[lens.sensor_width, lens.sensor_height],
                    shift=[lens.shift_x, lens.shift_y], clip_bu=[lens.clip_start, lens.clip_end])
    bpy.ops.object.select_all(action='DESELECT')
    objects = meshes + ([scene.camera] if scene.camera else [])
    for obj in objects:
        if obj.name not in bpy.context.view_layer.objects or not obj.visible_get() or obj.hide_select:
            raise ValueError("Make proxy and camera visible and selectable: " + obj.name)
        obj.select_set(True)
    bpy.context.view_layer.objects.active = objects[0]
    if set(bpy.context.selected_objects) != set(objects):
        raise ValueError("Unexpected object selection")
    result = bpy.ops.export_scene.fbx(
        filepath=str(targets[0]), use_selection=True, object_types={'MESH', 'CAMERA'},
        axis_forward='-Z', axis_up='Y', apply_unit_scale=True,
        apply_scale_options='FBX_SCALE_NONE', use_mesh_modifiers=True,
        bake_anim=args.animated, bake_anim_use_all_actions=False,
        bake_anim_use_nla_strips=False, bake_anim_simplify_factor=0.0)
    if 'FINISHED' not in result:
        raise RuntimeError(str(result))
    scene.frame_set(scene.frame_start)
    pts = [obj.matrix_world @ Vector(pt) for obj in meshes for pt in obj.bound_box]
    info = dict(source=bpy.data.filepath, fps=scene.render.fps / scene.render.fps_base,
                frames=[scene.frame_start, scene.frame_end], animated=args.animated,
                meters_per_unit=scene.unit_settings.scale_length,
                camera=scene.camera.name if scene.camera else None,
                first_camera=pose, render_gate=gate,
                meshes=[o.name for o in meshes],
                first_frame_bounds_bu=[[func(v[i] for v in pts) for i in range(3)]
                                       for func in (min, max)])
    targets[1].write_text(json.dumps(info, indent=2), encoding='utf-8')
    print(info)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--demo', action='store_true')
    parser.add_argument('--collection', default='LG_COLLIDERS')
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--animated', action='store_true')
    parser.add_argument('--require-camera', action='store_true')
    export(parser.parse_args(sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []))
