# Contributing to Open Musculation Dataset

Thank you for helping grow this open-source exercise dataset! To keep the dataset consistent and reliable, **every submission must follow the exact structure and schema below**. All Pull Requests are validated automatically and require maintainer approval before merging.

## 1. Folder & Naming Rules

- Place your exercise inside its **primary muscle group** folder: `exercises/<muscle-group>/<id>/` using **kebab-case**, e.g.:
  - `exercises/chest/incline-dumbbell-press/`
  - `exercises/back/barbell-bent-over-row/`
  - `exercises/biceps/incline-dumbbell-curl/`
- `<muscle-group>` **must** match the first `"group"` in `muscles.primary`.
- `<id>` **must** match the `"id"` field inside `exercise.json`.

## 2. Required Media Files

Inside `exercises/<muscle-group>/<id>/media/`, include:
1. `start.jpg` (or `.png` / `.webp`) — Starting position image.
2. `end.jpg` (or `.png` / `.webp`) — Ending / peak contraction position image.

**Visual Style Guidelines:**
- Use the **exact same anatomical character** across `start` and `end` images (see [`docs/character-reference.jpg`](docs/character-reference.jpg)).
- Clean, pure white (`#FFFFFF`) background.
- Target muscles clearly highlighted in orange-red while other muscles remain greyscale.
- Only submit media you created, own, or that is explicitly licensed for open-source redistribution.

## 3. Required `exercise.json` Template

Copy `exercises/chest/barbell-bench-press/exercise.json` as your starting template.

### Allowed Values
- **`exercise_type`**: `compound`, `isolation`, `isometric`, `plyometric`, `cardio`
- **`equipment`**: `barbell`, `dumbbell`, `kettlebell`, `cable`, `machine`, `smith-machine`, `bodyweight`, `resistance-band`, `ez-bar`, `other`
- **`difficulty`**: `beginner`, `intermediate`, `advanced`
- **`force`**: `push`, `pull`, `static`
- **`muscles.*.group`**: `chest`, `back`, `shoulders`, `biceps`, `triceps`, `forearms`, `abs`, `quadriceps`, `hamstrings`, `glutes`, `calves`, `adductors`, `abductors`, `traps`, `lower-back`
- **`muscles.*.part`**: Specific region/head (e.g., `"upper chest (clavicular head)"`, `"long head"`, `"brachialis"`).

## 4. Validate & Submit a Pull Request

1. Fork this repository and create a new branch: `git checkout -b add/<exercise-id>`
2. Add your `exercises/<muscle-group>/<id>/` folder and files.
3. Run the validator locally:
   ```bash
   pip install jsonschema
   python scripts/validate.py
   ```
4. Commit, push to your fork, and open a **Pull Request** against `main`.
5. Wait for the CI check to pass and for the maintainer to review and approve your PR.
