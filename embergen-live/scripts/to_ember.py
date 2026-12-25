"""Run in Blender background mode with -- --demo, or pass a .blend before -P.
Exports the EG_COLLIDERS collection and active camera. Never saves a source file.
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
    scene.render.fps = 60
    scene.frame_end = 120
    scene.unit_settings.system = 'METRIC'
    group = bpy.data.collections.new("EG_COLLIDERS")
    scene.collection.children.link(group)

    def block(name, position, size):
        bpy.ops.mesh.primitive_cube_add(size=1, location=position)
        obj = bpy.context.object
        obj.name = name
        obj.dimensions = size
        bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
        mod = obj.modifiers.new("Edge", 'BEVEL')
        mod.width = .065
        mod.segments = 2
        group.objects.link(obj)
        scene.collection.objects.unlink(obj)

    for y, label in [(-2.6, "Left"), (2.6, "Right")]:
        block(label + " pier", (1.4, y, 2), (1.6, 1.2, 4))
        block(label + " plinth", (1.4, y, .35), (2.1, 1.75, .7))
    block("Lintel", (1.4, 0, 4.5), (1.9, 7.4, 1))
    block("Right marker", (1.4, 2.6, 5.6), (1, 1, 1.2))
    block("Return wall", (-.8, -2.6, 1.5), (2.8, 1, 3))
    bpy.ops.object.camera_add(location=(19, -6, 3.5))
    cam = bpy.context.object
    cam.name = 'ShotCam'
    cam.data.lens = 40
    cam.rotation_euler = (Vector((0, 0, 3)) - cam.location).to_track_quat('-Z', 'Y').to_euler()
    scene.camera = cam
    bpy.ops.object.select_all(action='DESELECT')
    bpy.ops.wm.save_as_mainfile(filepath=str(folder / "Stage.blend"))


def export(args):
    folder = args.out.resolve()
    targets = [folder / 'Set.fbx', folder / 'Set.json']
    if args.demo:
        targets.append(folder / 'Stage.blend')
    if any(path.exists() for path in targets) and not args.replace:
        raise FileExistsError("Choose a new --out folder or explicitly pass --replace")
    folder.mkdir(exist_ok=True, parents=True)
    if args.demo:
        demo(folder)
    scene = bpy.context.scene
    group = bpy.data.collections.get(args.collection)
    if not group:
        raise ValueError(f"Add proxy meshes to collection {args.collection!r}")
    meshes = [o for o in group.all_objects if o.type == 'MESH']
    if not meshes:
        raise ValueError("No proxy meshes")
    scene.frame_set(scene.frame_start)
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
    pts = [obj.matrix_world @ Vector(pt) for obj in meshes for pt in obj.bound_box]
    info = dict(source=bpy.data.filepath, fps=scene.render.fps / scene.render.fps_base,
                frames=[scene.frame_start, scene.frame_end], animated=args.animated,
                meters_per_unit=scene.unit_settings.scale_length,
                camera=scene.camera.name if scene.camera else None,
                meshes=[o.name for o in meshes],
                first_frame_bounds_bu=[[func(v[i] for v in pts) for i in range(3)]
                                       for func in (min, max)])
    targets[1].write_text(json.dumps(info, indent=2), encoding='utf-8')
    print(info)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--demo', action='store_true')
    parser.add_argument('--collection', default='EG_COLLIDERS')
    parser.add_argument('--out', type=Path, default=Path(__file__).parent)
    parser.add_argument('--animated', action='store_true')
    parser.add_argument('--replace', action='store_true')
    export(parser.parse_args(sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []))
