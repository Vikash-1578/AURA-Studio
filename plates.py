"""Play a rendered image sequence as a timeline layer.

A 3D set is rendered once into a plate folder beside the timeline. The compositor then
reuses those frames, so re-cutting, retyping or regrading a shot costs no render time
and one shot can be rebuilt without touching the others.
"""
from functools import lru_cache
from pathlib import Path
import re


def folder_for(root, name):
    if not isinstance(name, str) or not re.fullmatch("[a-z0-9][a-z0-9-]{0,40}", name):
        raise ValueError("Use a simple lowercase plate name")
    base = Path(root).resolve()
    path = base/name
    if not path.is_dir() or path.is_symlink() or path.resolve().parent != base:
        raise ValueError("Missing or redirected plate folder: "+name)
    return path


@lru_cache(maxsize=64)
def listing(path):
    files = sorted(p for p in Path(path).iterdir() if p.suffix.lower() == ".png")
    if not 1 <= len(files) <= 3600:
        raise ValueError("Expected 1-3600 PNG frames in "+str(path))
    return tuple(str(p) for p in files)


@lru_cache(maxsize=192)
def read(path):
    from PIL import Image
    with Image.open(path) as image:
        if image.width*image.height > 16_000_000:
            raise ValueError("Plate frame above 16 MP")
        return image.convert("RGBA").copy()


def frame(root, name, progress):
    files = listing(str(folder_for(root, name)))
    index = min(len(files)-1, max(0, round(float(progress)*(len(files)-1))))
    return read(files[index])


def clear():
    listing.cache_clear()
    read.cache_clear()
