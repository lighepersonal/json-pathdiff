"""Standalone CLI for json-pathdiff."""

import argparse
from pathlib import Path
import json


def pointer(path, key):
    return f"{path}/{str(key).replace('~', '~0').replace('/', '~1')}"


def changes(before, after, path=""):
    if isinstance(before, dict) and isinstance(after, dict):
        old, new = before, after
    elif isinstance(before, list) and isinstance(after, list):
        old, new = dict(enumerate(before)), dict(enumerate(after))
    else:
        if type(before) is not type(after) or before != after:
            yield {"op": "replace", "path": path, "before": before, "after": after}
        return
    for key in sorted(old.keys() | new.keys()):
        child = pointer(path, key)
        if key not in old:
            yield {"op": "add", "path": child, "after": new[key]}
        elif key not in new:
            yield {"op": "remove", "path": child, "before": old[key]}
        else:
            yield from changes(old[key], new[key], child)


def run(args) -> int:
    before = json.loads(args.before.read_text(encoding="utf-8"))
    after = json.loads(args.after.read_text(encoding="utf-8"))
    for change in changes(before, after):
        print(json.dumps(change, ensure_ascii=False))
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description='Report changed JSON values with JSON Pointer paths.')
    parser.add_argument("before", type=Path)
    parser.add_argument("after", type=Path)
    args = parser.parse_args()
    try:
        return run(args)
    except (OSError, ValueError) as exc:
        parser.exit(2, f"{parser.prog}: {exc}\n")


if __name__ == "__main__":
    raise SystemExit(main())
