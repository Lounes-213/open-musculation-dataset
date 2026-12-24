## Exercise Submission Checklist

Thank you for contributing to **Open Musculation Dataset**! All submissions are reviewed by the maintainer before merging.

### Exercise Details
- **Exercise ID (folder name)**: `e.g. barbell-bench-press`
- **Exercise Type**: `compound | isolation | isometric | plyometric | cardio`
- **Primary Muscle & Part**: `e.g. chest (middle-chest / sternocostal head)`

### Requirements (must all be checked)
- [ ] Folder created under `exercises/<muscle-group>/<id>/` using `kebab-case`, matching `muscles.primary[0].group`.
- [ ] `exercise.json` follows `schema/exercise.schema.json` strictly.
- [ ] `media/start.<ext>` (start position image) is included and matches the visual style (clean background, highlighted target muscles).
- [ ] `media/end.<ext>` (end/peak contraction position image) is included and matches the visual style.
- [ ] `media/animation.gif` (or `.webp`) animated loop of the exercise is included.
- [ ] Media files are original, royalty-free, or properly licensed for open-source distribution.
- [ ] I understand that the repository owner must review and approve this PR before it is merged.
