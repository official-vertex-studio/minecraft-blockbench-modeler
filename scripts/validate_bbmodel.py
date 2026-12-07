#!/usr/bin/env python3
"""Basic JSON and structural sanity checks for a Blockbench project."""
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
    if not isinstance(data, dict):
        print("FAIL: Top-level JSON value must be an object", file=sys.stderr)
        return 1
    issues = []
    for key in ("elements", "outliner", "textures"):
        if key in data and not isinstance(data[key], list):
            issues.append(f"'{key}' exists but is not an array")
    if "elements" not in data:
        issues.append("Missing 'elements' array (may not be a complete Blockbench project)")
    if issues:
        for issue in issues:
            print(f"WARNING: {issue}")
        print("NOTE: This is a conservative structural check, not a complete BBModel schema validator.")
        return 2
    print(f"PASS: JSON parsed; elements={len(data.get('elements', []))}, textures={len(data.get('textures', []))}")
    print("NOTE: Blockbench compatibility, UV correctness, and runtime export are NOT tested.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
