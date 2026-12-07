#!/usr/bin/env python3
"""Report animation metadata in a BBModel-like JSON file; does not validate runtime playback."""
import argparse
import json
import sys
from pathlib import Path

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("model", type=Path)
    args = p.parse_args()
    try:
        data = json.loads(args.model.read_text(encoding="utf-8"))
    except Exception as exc:
        print(f"FAIL: Cannot parse JSON: {exc}", file=sys.stderr)
        return 1
    animations = data.get("animations", [])
    if not isinstance(animations, list):
        print("FAIL: 'animations' is not an array", file=sys.stderr)
        return 1
    print(f"Found {len(animations)} animation entr(y/ies).")
    for index, animation in enumerate(animations):
        if not isinstance(animation, dict):
            print(f"WARNING: animations[{index}] is not an object")
            continue
        name = animation.get("name", f"<unnamed-{index}>")
        length = animation.get("length", "<unspecified>")
        loop = animation.get("loop", "<unspecified>")
        print(f"- {name}: length={length}, loop={loop}")
    print("NOTE: This reports metadata only; keyframe semantics and runtime playback are NOT validated.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
