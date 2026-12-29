# Board patterns and source examples

[Browse all patterns](../../../navigation/board_pattern/README.md) · [Compare environmental sensor boards](../../../parts/board_pattern_sensor_environmental/example/README.md) · [Example graphics](../../../report/functional_blocks/circuits/review.png)

A board has one primary purpose. The Adafruit and SparkFun BME680 boards share `board_pattern_sensor_environmental_multi_parameter`. Their numbers are [0013](../../../parts/board_pattern_sensor_environmental_multi_parameter/example/example_0013/README.md) and [0008](../../../parts/board_pattern_sensor_environmental_multi_parameter/example/example_0008/README.md). The [combined sensor list](../../../parts/board_pattern_sensor/boards.md) includes shields, adapters, evaluation boards and breakouts. Its format and bus labels describe the original classifications.

The [registry](../../../config/functional_blocks/pattern_example_numbers.json) maps a technical pattern ID and board short ID to one folder. New examples take the next free number in their family. Keep existing reservations. An old vendor-specific pattern maps to a set of boards. Use the source pattern and board ID together to resolve the exact example. Keep the original harvest ledger, CAD and historic search IDs intact.

Edit [pattern membership](../../../config/functional_blocks/pattern_membership.yaml) to move a short ID between purposes. Use the parent when a subtype lacks support. Use the review list if even the purpose is uncertain. Those projects have an example on the root and appear under [Awaiting classification](../../../parts/board_pattern/example/README.md). Check the [previous example addresses](../../../report/functional_blocks/pattern_moves.csv) when following an older reference. The registry retains both reservations.

[Board definitions](../../../config/functional_blocks/board_patterns.yaml) hold reviewed examples and role requirements. The wider catalogue has observed membership. A graphic counts each project once across the entire branch. The example table covers direct assignments. A bypass alone does not count as a power supply. No frequency proves that a module is required.

## Regenerate locally

Run from the project root after reconciling board data and registering the functional designs.

```powershell
python -m boards.functional_blocks.squares.working
python -m boards.functional_blocks.pattern_examples.working
python -m boards.functional_blocks.examples.working build
python -m boards.functional_blocks.examples.navigation build
python -m boards.functional_blocks.patterns.archive.working
python -m boards.functional_blocks.squares.readmes
python -m boards.functional_blocks.squares.check
python -m boards.functional_blocks.pattern_examples.working --check
python -m boards.functional_blocks.summary_preview.working
```

The last command builds the two comparison rows for visual review. Keep the source-specific function drawings in that preview until the design is approved. The [pilot assignments](../../../config/functional_blocks/pilot_pattern_assignments.yaml) cover five boards whose saved analysis predates classification. Proposed patterns remain distinct from the recorded pattern.
