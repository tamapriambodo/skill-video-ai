"""Create a unique project under the reference directory."""
import argparse
from itertools import count
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument("title", nargs="?", default="")
parser.add_argument("--root", type=Path, default=Path.home() / "Documents" / "AI VID")
args = parser.parse_args()
title = args.title.strip()
if title.startswith(".") or "/" in title or "\\" in title or not title.isprintable() and title:
    parser.error("Use a plain project title")
args.root.mkdir(parents=True, exist_ok=True)
for index in count(1):
    name = f"project-{index:03d}"
    if title:
        name = title if index == 1 else f"{title}-{index:03d}"
    project = args.root / name
    try:
        project.mkdir()
    except FileExistsError:
        continue
    for folder in ("assets", "blender", "2d", "id", "en"):
        (project / folder).mkdir()
    print(project)
    break
