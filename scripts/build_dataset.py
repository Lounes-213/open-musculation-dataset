#!/usr/bin/env python3
"""
Build a single combined dist/dataset.json from all exercises in
exercises/<muscle-group>/<id>/.
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXERCISES_DIR = ROOT / "exercises"
DIST_DIR = ROOT / "dist"


def main() -> None:
    exercises = []
    by_muscle = {}

    for muscle_dir in sorted([p for p in EXERCISES_DIR.iterdir() if p.is_dir()]):
        muscle_name = muscle_dir.name
        for ex_dir in sorted([p for p in muscle_dir.iterdir() if p.is_dir()]):
            ex_json = ex_dir / "exercise.json"
            if not ex_json.exists():
                continue
            with ex_json.open("r", encoding="utf-8") as f:
                data = json.load(f)
            data["media"] = {
                k: f"exercises/{muscle_name}/{ex_dir.name}/{v}"
                for k, v in data["media"].items()
            }
            exercises.append(data)
            by_muscle.setdefault(muscle_name, []).append(data)

    DIST_DIR.mkdir(exist_ok=True)
    out_path = DIST_DIR / "dataset.json"
    with out_path.open("w", encoding="utf-8") as f:
        json.dump(
            {
                "count": len(exercises),
                "muscles": sorted(by_muscle.keys()),
                "exercises": exercises,
            },
            f,
            indent=2,
        )

    print(
        f"Built {out_path} with {len(exercises)} exercise(s) across {len(by_muscle)} muscle group(s)."
    )


if __name__ == "__main__":
    main()
