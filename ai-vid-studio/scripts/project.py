"""Create a unique project under the reference directory."""
import argparse
from itertools import count
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument("title", nargs="?", default="")
parser.add_argument("--root", type=Path, default=Path.home() / "Documents" / "AI VID")
parser.add_argument("--lang", choices=("en","id","both"), default="en")
args = parser.parse_args()
langs = ("en","id") if args.lang == "both" else (args.lang,)
skill = (Path(__file__).resolve().parents[1] / "SKILL.md").read_text(encoding="utf-8")
heading = "## RAISCOVERY Shorts Production V2"
brief = skill[skill.index(heading):].split("\n## ", 1)[0].strip()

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
    for folder in ("assets", "blender", "2d", "storyboard", *langs):
        (project / folder).mkdir()
    for lang in langs:
        (project / "output" / lang).mkdir(parents=True)
    edition = ", ".join(langs)
    (project / "BRIEF.md").write_text(
        f"# {name}\n\nEdisi aktif {edition}. Gunakan bahasa dan output/<bahasa>/ edisi aktif jika berbeda dari default.\n\n{brief}\n",
        encoding="utf-8")
    print(project)
    break
