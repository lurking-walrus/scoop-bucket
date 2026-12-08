#!/usr/bin/env python3
"""Validates the Scoop manifests under bucket/.

Usage: check_manifests.py <path to Scoop's schema.json>

Each manifest must be strict JSON (no duplicate keys, no NaN or Infinity) and
must validate against Scoop's own manifest schema. Fails when bucket/ holds no
manifests at all, so a broken glob cannot pass silently.
"""

from __future__ import annotations

import json
import subprocess
import sys

from jsonschema import Draft7Validator


def reject_duplicates(pairs: list[tuple[str, object]]) -> dict[str, object]:
    result: dict[str, object] = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate key {key!r}")
        result[key] = value
    return result


def reject_constant(name: str) -> object:
    raise ValueError(f"{name} is not valid JSON")


def main() -> int:
    with open(sys.argv[1], encoding="utf-8") as handle:
        validator = Draft7Validator(json.load(handle))

    out = subprocess.run(
        ["git", "ls-files", "-z", "bucket/*.json"], check=True, capture_output=True
    ).stdout
    manifests = [path for path in out.decode("utf-8").split("\0") if path]
    problems: list[str] = []
    if not manifests:
        problems.append("bucket/: no manifests")

    for path in manifests:
        try:
            with open(path, encoding="utf-8") as handle:
                manifest = json.load(
                    handle,
                    object_pairs_hook=reject_duplicates,
                    parse_constant=reject_constant,
                )
        except (ValueError, UnicodeDecodeError) as error:
            problems.append(f"{path}: not valid JSON: {error}")
            continue
        for error in sorted(
            validator.iter_errors(manifest), key=lambda e: list(e.path)
        ):
            where = "/".join(str(part) for part in error.path) or "(root)"
            problems.append(f"{path}: {where}: {error.message}")

    for problem in problems:
        print(f"::error::{problem}")
    print(f"Checked {len(manifests)} manifest(s): {len(problems)} problem(s).")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
