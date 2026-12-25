"""Inspect a LiquiGen mesh Alembic in a fresh Blender background process."""
import argparse
import sys
from pathlib import Path
from fractions import Fraction

import bpy
import numpy as np
from mathutils import Vector


def main():
    p = argparse.ArgumentParser()
    p.add_argument("file", type=Path)
    p.add_argument("--fps", type=Fraction, required=True)
    p.add_argument("--expect", nargs=2, type=int, metavar=("START", "END"))
    p.add_argument("--frames", nargs="+", type=int)
    p.add_argument("--all", action="store_true")
    p.add_argument("--velocity", action="store_true")
    p.add_argument("--moving", action="store_true")
    a = p.parse_args(sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else [])
    if not bpy.app.background or bpy.data.filepath:
        p.error("Use background factory startup with no blend loaded")
    if a.frames and a.all:
        p.error("Choose --all or --frames")
    path = a.file.resolve(strict=True)
    if not path.is_file() or path.suffix.lower() != ".abc" or not path.stat().st_size:
        p.error("Provide a nonempty Alembic file")
    if not 1 <= a.fps <= 1000:
        p.error("Pass the Blender review fps in the range 1 to 1000")
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.render.fps = round(a.fps)
    scene.render.fps_base = float(scene.render.fps/a.fps)
    result = bpy.ops.wm.alembic_import(filepath=str(path), set_frame_range=True,
                                       as_background_job=False)
    meshes = [o for o in scene.objects if o.type == 'MESH']
    if 'FINISHED' not in result or not meshes:
        raise ValueError("No mesh objects imported")
    start, end = scene.frame_start, scene.frame_end
    print(path.name, 'bytes', path.stat().st_size, 'fps', a.fps, 'range', start, end)
    if a.expect and [start, end] != a.expect:
        raise ValueError(f"Expected range {a.expect}, saw {[start,end]}")
    frames = range(start, end+1) if a.all else sorted(set(a.frames or [start,(start+end)//2,end]))
    states = set()
    previous = None
    repeated = []
    for f in frames:
        if not start <= f <= end:
            raise ValueError(f"Frame {f} outside imported range")
        scene.frame_set(f)
        graph = bpy.context.evaluated_depsgraph_get()
        sample = []
        for o in meshes:
            obj = o.evaluated_get(graph)
            m = obj.data
            n, faces = len(m.vertices), len(m.polygons)
            if not n or not faces:
                continue
            coords = np.empty((n,3), dtype=np.float32)
            m.vertices.foreach_get("co",coords.ravel())
            if not np.isfinite(coords).all():
                raise ValueError(f"Invalid coordinates at {f} in {o.name}")
            bounds = np.array([obj.matrix_world @ Vector(v)
                               for v in obj.bound_box])
            if not np.isfinite(bounds).all():
                raise ValueError("Invalid transform")
            vel = m.attributes.get("velocity")
            if a.velocity and (not vel or vel.domain != "POINT" or
                               vel.data_type != "FLOAT_VECTOR" or len(vel.data) != n):
                raise ValueError(f"Missing point velocity vectors at {f} in {o.name}")
            if a.velocity:
                vel.data.foreach_get("vector",coords.ravel())
                if not np.isfinite(coords).all():
                    raise ValueError(f"Invalid velocity at {f} in {o.name}")
            row = (o.name,n,faces,*bounds.min(axis=0).round(6).tolist(),
                   *bounds.max(axis=0).round(6).tolist())
            sample.append(row)
            if len(frames)<=10 or f in (frames[0],frames[-1],frames[len(frames)//2]):
                print("Frame",f,"name, vertices, faces, min/max world bounds",row,
                      "velocity",bool(vel))
        if not sample:
            raise ValueError(f"No nonempty mesh at {f}. Check emission or choose occupied frames.")
        state = tuple(sample)
        if previous == state:
            repeated.append(f)
        states.add(state)
        previous = state
    if repeated:
        print("Review unchanged counts and bounds versus previous sample at", repeated[:25],
              "total", len(repeated), "possible holds or motion inside fixed bounds")
    if a.moving and len(states)<2:
        raise ValueError("No change in vertex count, face count or world bounds across samples")
    print("OK",len(frames),"evaluated Blender frames and",len(states),"distinct count/bounds states")


if __name__ == "__main__":
    main()
