"""Check one VDB or a numbered sequence using Blender. No scene or file saves."""
import argparse
import re
import sys
from pathlib import Path

import bpy


def positive(value):
    n = int(value)
    if n < 1:
        raise argparse.ArgumentTypeError("must be positive")
    return n


def files(args):
    path = args.file.resolve(strict=True)
    if not path.is_file() or path.suffix.lower() != ".vdb":
        raise ValueError("Pass a .vdb file, not a directory")
    if not args.sequence:
        if args.count is not None or args.step != 1 or args.all:
            raise ValueError("--count, --step and --all require --sequence")
        return [path]
    match = re.fullmatch(r"(.*?)([0-9]+)", path.stem)
    if not match:
        raise ValueError("Expected a numbered .vdb suffix")
    pattern = re.compile(re.escape(match[1]) + r"([0-9]+)")
    indexed = {}
    for f in path.parent.iterdir():
        m = pattern.fullmatch(f.stem)
        if f.is_file() and f.suffix.lower() == ".vdb" and m:
            n = int(m[1])
            if n in indexed:
                raise ValueError(f"Duplicate frame number: {indexed[n]} and {f}")
            indexed[n] = f
    keys = sorted(indexed)
    if not keys or indexed[keys[0]] != path:
        raise ValueError("Provide the first file in this take. Check for older matching files.")
    for a, b in zip(keys, keys[1:]):
        if b - a != args.step:
            raise ValueError(f"Unexpected numbering between {a} and {b}, wanted step {args.step}")
    if args.count is not None and len(keys) != args.count:
        raise ValueError(f"Expected {args.count} files, found {len(keys)}")
    return [indexed[i] for i in keys]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("file", type=Path)
    parser.add_argument("--sequence", action="store_true")
    parser.add_argument("--count", type=positive, help="expected file count")
    parser.add_argument("--step", type=positive, default=1, help="filename number increment")
    parser.add_argument("--all", action="store_true", help="inspect grid lists in every file")
    parser.add_argument("--require", nargs="+", default=["density"], help="required grid names")
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else [])
    paths = files(args)
    total = 0
    for path in paths:
        size = path.stat().st_size
        if not size:
            raise ValueError(f"Empty file: {path}")
        total += size
    samples = range(len(paths)) if args.all else sorted({0, len(paths) // 2, len(paths) - 1})
    for i in samples:
        path = paths[i]
        volume = bpy.data.volumes.new("VDB inspection")
        try:
            volume.filepath = str(path)
            volume.grids.load()
            grids = {g.name: g.data_type for g in volume.grids}
            print(path.name, grids, flush=True)
            if not grids:
                raise ValueError(f"No readable grids in {path}: {volume.grids.error_message}")
            missing = sorted(set(args.require).difference(grids))
            if missing:
                raise ValueError(f"{path}: missing grids {missing}")
        finally:
            bpy.data.volumes.remove(volume)
    print(f"OK: {len(paths)} files, {total} bytes, checked grid lists in {len(samples)} files.")


if __name__ == "__main__":
    main()
