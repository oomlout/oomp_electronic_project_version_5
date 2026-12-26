# Publish the combined KiCad curriculum

The publication folder is `E:\kicad_training\huggingface\oomp-kicad-curriculum`. [The upload guide](UPLOAD_CURRICULUM.md) describes the private upload option. The course next to the generator batch and the original design publication remain separate.

The edition is pinned to the combined manifest `fbc15af61e63`. The existing, unchanged local design publication belongs at `data_not_in_git\huggingface\oomp-kicad-design`. Use the generator's Python 3.12 environment at the project root.

- On a fresh checkout with that original publication present, stage and build using `python -B -m boards.huggingface.curriculum.working --course E:\kicad_training\course-20261223-203337`. This reads the sibling practice release. It writes the package locally and never uploads anything.
- With the local materials already staged, run `python -B -m boards.huggingface.curriculum.working` to repeat the audit and refresh the documentation. The audit compares every shard with the course manifest, checks IDs, split placement and tool menus, and records exact overlap in split order.
- Run `python -B data_not_in_git\huggingface\upload_curriculum_private.py` to check the inventory and SHA-256 values. Omit `--upload` for all offline work.

Copy the verified curriculum folder plus its three sibling files (`UPLOAD_CURRICULUM.md`, `upload_curriculum_private.bat` and `upload_curriculum_private.py`) to the distribution location together. Keep the uploader outside the dataset. The launcher for the original design-only release points to a different folder.
