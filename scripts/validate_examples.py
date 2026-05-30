#!/usr/bin/env python3
"""Validate that every example artifact in this repo is well-formed.

Parses each JSON and YAML file under ``examples/`` so the reference artifacts
can never silently drift into an unparseable state. Exits non-zero on the first
failure with a clear message.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
EXAMPLES = ROOT / "examples"


def validate() -> list[str]:
    errors: list[str] = []

    for path in sorted(EXAMPLES.rglob("*.json")):
        try:
            json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"{path.relative_to(ROOT)}: invalid JSON ({exc})")

    for path in sorted([*EXAMPLES.rglob("*.yaml"), *EXAMPLES.rglob("*.yml")]):
        try:
            yaml.safe_load(path.read_text(encoding="utf-8"))
        except yaml.YAMLError as exc:
            errors.append(f"{path.relative_to(ROOT)}: invalid YAML ({exc})")

    return errors


def main() -> int:
    errors = validate()
    if errors:
        print("Example validation failed:")
        for error in errors:
            print(f"  - {error}")
        return 1
    print("All example artifacts are well-formed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
