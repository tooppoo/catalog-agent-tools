#!/usr/bin/env python3
"""Project Alloy XML instances into a small, read-only JSON view."""
import argparse
import json
from pathlib import Path
import xml.etree.ElementTree as ET

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("xml", type=Path, help="native Alloy solution XML file")
for kind in ("sig", "field", "skolem"):
    parser.add_argument("--" + kind, action="append", default=[], help="exact XML label; repeatable")
args = parser.parse_args()
try:
    root = ET.parse(args.xml).getroot()
    instances = [root] if root.tag == "instance" else root.findall("instance")
    if not instances:
        raise ValueError("no instance elements")
    kinds = ("sig", "field", "skolem")
    selected = {kind: set(getattr(args, kind)) for kind in kinds}
    restricted = any(selected.values())
    seen = {kind: set() for kind in kinds}
    result = []
    for index, instance in enumerate(instances):
        view = {"index": index, "attributes": instance.attrib}
        for kind in kinds:
            if restricted and not selected[kind]:
                continue
            entries = []
            for entry in instance.findall(kind):
                label = entry.attrib["label"]
                if restricted and label not in selected[kind]:
                    continue
                seen[kind].add(label)
                if kind == "sig":
                    values = [atom.attrib["label"] for atom in entry.findall("atom")]
                else:
                    values = [[atom.attrib["label"] for atom in row.findall("atom")]
                              for row in entry.findall("tuple")]
                entries.append({"attributes": entry.attrib, "values": values})
            view[kind] = entries
        result.append(view)
    missing = {kind: sorted(selected[kind] - seen[kind]) for kind in kinds
               if selected[kind] - seen[kind]}
    if missing:
        raise ValueError("unknown XML labels: " + json.dumps(missing))
except (OSError, ET.ParseError, ValueError, KeyError) as error:
    parser.error(f"{args.xml}: {error}")
print(json.dumps({"source": str(args.xml), "instances": result}, ensure_ascii=False, indent=2))
