"""Export kit timings as short subtitle cues with explicit narration offset."""
import argparse
import json
from pathlib import Path

def stamp(seconds):
    minutes, ms = divmod(round(seconds * 1000), 60000)
    hours, minutes = divmod(minutes, 60)
    return f"{hours:02}:{minutes:02}:{ms//1000:02},{ms%1000:03}"

parser = argparse.ArgumentParser()
parser.add_argument("--offset", type=float, required=True)
args = parser.parse_args()
words = json.loads(Path("words.json").read_text())["words"]
groups = []
for sid, word, start, end in words:
    if not 0 <= start < end or start + args.offset < 0:
        parser.error("Invalid word timing")
    if (not groups or sid != groups[-1][0] or start - groups[-1][3] > .45
            or len(groups[-1][1]) + len(word) >= 38 or len(groups[-1][1].split()) >= 6):
        groups.append([sid, word, start, end])
    else:
        groups[-1][1] += " " + word
        groups[-1][3] = end
if not groups:
    parser.error("No cues")
with Path("subtitle.srt").open("x", encoding="utf-8") as output:
    for n, (_, text, start, end) in enumerate(groups, 1):
        output.write(f"{n}\n{stamp(start+args.offset)} --> {stamp(end+args.offset)}\n{text}\n\n")
