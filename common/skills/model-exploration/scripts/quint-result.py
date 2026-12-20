#!/usr/bin/env python3
"""Project Quint ITF trace states into a small, read-only JSON view."""
import argparse
import json
from pathlib import Path
import re


def pointer(value, path):
    if not path.startswith("/") or re.search(r"~(?![01])", path):
        raise ValueError(f"invalid JSON Pointer: {path}")
    for token in path[1:].split("/"):
        token = token.replace("~1", "/").replace("~0", "~")
        if isinstance(value, list):
            if not re.fullmatch(r"0|[1-9][0-9]*", token):
                raise ValueError(f"invalid array index in {path}")
            value = value[int(token)]
        elif isinstance(value, dict):
            value = value[token]
        else:
            raise ValueError(f"cannot descend through scalar in {path}")
    return value


def equal(a, b):
    # JSON true and 1 are different values, including in nested ITF encodings.
    return json.dumps(a, sort_keys=True) == json.dumps(b, sort_keys=True)


parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("itf", type=Path, help="native ITF trace file")
parser.add_argument("--select", action="append", default=[], help="JSON Pointer; repeatable")
parser.add_argument("--changes-only", action="store_true", help="omit unchanged selected values after first state")
args = parser.parse_args()
try:
    trace = json.loads(args.itf.read_text(encoding="utf-8"))
    states = trace["states"]
    if not isinstance(states, list) or not states or not all(isinstance(s, dict) for s in states):
        raise ValueError("expected a nonempty list of ITF state objects")
    paths = list(dict.fromkeys(args.select))
    if not paths:
        paths = ["/" + key.replace("~", "~0").replace("/", "~1")
                 for key in states[0] if key != "#meta"]
    previous = None
    result = []
    for step, state in enumerate(states):
        try:
            values = {path: pointer(state, path) for path in paths}
        except (KeyError, IndexError, ValueError) as error:
            raise ValueError(f"state {step}: {error}") from error
        changed = values if previous is None or not args.changes_only else {
            path: value for path, value in values.items() if not equal(value, previous[path])
        }
        if changed or previous is None or not args.changes_only:
            view = {"step": step, "values": changed}
            meta = state.get("#meta")
            if isinstance(meta, dict) and "index" in meta:
                view["nativeIndex"] = meta["index"]
            result.append(view)
        previous = values
except (OSError, ValueError, KeyError, TypeError) as error:
    parser.error(f"{args.itf}: {error}")
print(json.dumps({"source": str(args.itf), "stateCount": len(states), "selected": paths,
                  "changesOnly": args.changes_only, "states": result}, ensure_ascii=False, indent=2))
