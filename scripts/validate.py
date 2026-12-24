#!/usr/bin/env python3
"""
Validate every exercise in exercises/<id>/ against schema/exercise.schema.json
and verify that all referenced media files (start, end, animation) exist.
"""

import json
import sys
from pathlib import Path

try:
    import jsonschema
except ImportError:
    print("Missing dependency: jsonschema. Install with: pip install jsonschema")
    sys.exit(1)

ROOT = Path(__file__).resolve().parent.parent
SCHEMA_PATH = ROOT / "schema" / "exercise.schema.json"
EXERCISES_DIR = ROOT / "exercises"


def main() -> int:
    if not SCHEMA_PATH.exists():
        print(f"Schema not found: {SCHEMA_PATH}")
        return 1

    with SCHEMA_PATH.open("r", encoding="utf-8") as f:
        schema = json.load(f)

    if not EXERCISES_DIR.exists():
        print(f"Exercises directory not found: {EXERCISES_DIR}")
        return 1

    exercise_dirs = sorted([p for p in EXERCISES_DIR.iterdir() if p.is_dir()])
    if not exercise_dirs:
        print("No exercise directories found in exercises/.")
        return 1

    errors = []
    seen_ids = set()

    for ex_dir in exercise_dirs:
        ex_json = ex_dir / "exercise.json"
        if not ex_json.exists():
            errors.append(f"[{ex_dir.name}] Missing exercise.json")
            continue

        try:
            with ex_json.open("r", encoding="utf-8") as f:
                data = json.load(f)
        except json.JSONDecodeError as exc:
            errors.append(f"[{ex_dir.name}] Invalid JSON: {exc}")
            continue

        try:
            jsonschema.validate(instance=data, schema=schema)
        except jsonschema.ValidationError as exc:
            errors.append(f"[{ex_dir.name}] Schema error at {list(exc.path)}: {exc.message}")
            continue

        ex_id = data["id"]
        if ex_id != ex_dir.name:
            errors.append(
                f"[{ex_dir.name}] 'id' ({ex_id}) must match folder name ({ex_dir.name})"
            )

        if ex_id in seen_ids:
            errors.append(f"[{ex_dir.name}] Duplicate exercise id: {ex_id}")
        seen_ids.add(ex_id)

        media = data["media"]
        for key in ("start_image", "end_image", "animation"):
            rel_path = media[key]
            file_path = ex_dir / rel_path
            if not file_path.is_file():
                errors.append(f"[{ex_dir.name}] Missing {key} file: {rel_path}")
            elif file_path.stat().st_size == 0:
                errors.append(f"[{ex_dir.name}] Empty {key} file: {rel_path}")

    if errors:
        print("Validation FAILED:")
        for err in errors:
            print(f"  - {err}")
        return 1

    print(f"Validation PASSED: {len(exercise_dirs)} exercise(s) verified.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
