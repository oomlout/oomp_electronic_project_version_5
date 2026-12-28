# Board patterns and source examples

[Browse all patterns](../../../navigation/board_pattern/README.md) · [Compare I²C sensor boards](../../../parts/board_pattern_sensor_breakout_i2c/example/README.md) · [Example graphics](../../../report/functional_blocks/circuits/review.png)

A pattern groups boards by function and interface. The source company belongs in the example record. The Adafruit and SparkFun BME680 boards share `board_pattern_sensor_breakout_i2c`. Their numbers are [0276](../../../parts/board_pattern_sensor_breakout_i2c/example/example_0276/README.md) and [0208](../../../parts/board_pattern_sensor_breakout_i2c/example/example_0208/README.md). Each example links to its project, block designs and saved evidence.

The [registry](../../../config/functional_blocks/pattern_example_numbers.json) maps a technical pattern ID and board short ID to one folder. New examples take the next free number in their family. Keep existing reservations. An old vendor-specific pattern maps to a set of boards. Use the source pattern and board ID together to resolve the exact example. Keep the original harvest ledger, CAD and historic search IDs intact.

The four reviewed definition records in [board_patterns.yaml](../../../config/functional_blocks/board_patterns.yaml) include role requirements. The wider catalogue has observed membership. Frequency counts use one vote per board in the exact pattern. A bypass alone does not count as a supply circuit. A sample of one cannot establish a general rule. Check a board's review status and open questions before reusing it.

## Regenerate locally

Run from the project root after reconciling board data and registering the functional designs.

```powershell
python -m boards.functional_blocks.squares.working
python -m boards.functional_blocks.pattern_examples.working
python -m boards.functional_blocks.examples.working build
python -m boards.functional_blocks.examples.navigation build
python -m boards.functional_blocks.squares.readmes
python -m boards.functional_blocks.squares.check
python -m boards.functional_blocks.pattern_examples.working --check
python -m boards.functional_blocks.summary_preview.working
```

The last command builds the two comparison rows for visual review. Keep the source-specific function drawings in that preview until the design is approved. The [pilot assignments](../../../config/functional_blocks/pilot_pattern_assignments.yaml) cover five boards whose saved analysis predates classification. Proposed patterns remain distinct from the recorded pattern.
