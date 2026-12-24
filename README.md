# Open Musculation Dataset

An open-source, community-maintained dataset of bodybuilding and strength-training exercises with **start/end position images**, **animated GIFs**, **muscle & specific muscle-part targeting**, **exercise type**, **descriptions**, and **step-by-step instructions**.

## Dataset Structure

Exercises are organized by **primary muscle group** under `exercises/<muscle-group>/<exercise-id>/`:

```text
exercises/
├── chest/
│   └── barbell-bench-press/
│       ├── exercise.json
│       └── media/
│           ├── start.jpg       # Starting position image
│           ├── end.jpg         # Ending / peak position image
│           └── animation.gif   # Animated exercise loop
├── back/
├── shoulders/
└── ...
```

## Example Entry (`exercise.json`)

Every exercise strictly follows [`schema/exercise.schema.json`](schema/exercise.schema.json):

```json
{
  "id": "barbell-bench-press",
  "name": "Barbell Bench Press",
  "exercise_type": "compound",
  "equipment": "barbell",
  "difficulty": "beginner",
  "force": "push",
  "muscles": {
    "primary": [
      {
        "group": "chest",
        "part": "middle chest (pectoralis major - sternocostal head)"
      }
    ],
    "secondary": [
      {
        "group": "shoulders",
        "part": "anterior deltoid (front delt)"
      },
      {
        "group": "triceps",
        "part": "lateral and medial heads"
      }
    ]
  },
  "description": "A foundational compound upper-body pressing exercise...",
  "instructions": [
    "Lie flat on a bench with your eyes directly under the barbell...",
    "..."
  ],
  "tips": [
    "Keep your glutes and upper back glued to the bench throughout the lift."
  ],
  "media": {
    "start_image": "media/start.jpg",
    "end_image": "media/end.jpg",
    "animation": "media/animation.gif"
  }
}
```

## Validation & Building

Validate all exercises locally before opening a Pull Request:

```bash
pip install jsonschema
python scripts/validate.py
```

Build a single combined `dist/dataset.json` containing all exercises:

```bash
python scripts/build_dataset.py
```

## Contributing

Contributions are welcome! All Pull Requests are automatically checked by GitHub Actions (`validate.yml`) and **require maintainer approval** before merging.

See [CONTRIBUTING.md](CONTRIBUTING.md) for the full template, allowed values, and media guidelines.

## License

Licensed under the [MIT License](LICENSE).
