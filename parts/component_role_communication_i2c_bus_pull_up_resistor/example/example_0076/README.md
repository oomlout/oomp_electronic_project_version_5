<!-- atlas-category:start -->
# I²C bus pull-up resistor · Adafruit STMPE610

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0076 · 2a641e

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_adafruit_adafruit_stmpe610_breakout_pcb_adafruit_stmpe610_current/README.md) · [Board pattern](../../../board_pattern_input_touch/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_stmpe610_breakout_pcb_adafruit_stmpe610_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 10K | 1 → SCL_3V, 2 → +3V3 | Direct pull-up to +3V3 | [B2](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0007/README.md) |
| R2 | 10K | 1 → SCL_5V, 2 → +5V | Direct pull-up to +5V | [B2](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0007/README.md) |
| R3 | 10K | 1 → +5V, 2 → SDA_5V | Direct pull-up to +5V | [B3](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0008/README.md) |
| R4 | 10K | 1 → +3V3, 2 → SDA_3V | Direct pull-up to +3V3 | [B3](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0008/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
