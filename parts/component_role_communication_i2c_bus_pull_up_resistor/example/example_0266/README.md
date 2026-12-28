<!-- atlas-category:start -->
# I²C bus pull-up resistor · Adafruit Mini Sparkle Motion

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0266 · 8f8b04

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_adafruit_adafruit_mini_sparkle_motion_pcb_adafruit_mini_sparkle_motion_current/README.md) · [Board pattern](../../../board_pattern_lighting_controller/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_mini_sparkle_motion_pcb_adafruit_mini_sparkle_motion_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 10K | 1 → SCL, 2 → 3.3V | Direct pull-up to 3.3V | [B6](../../../functional_block_communication_i2c_pullups/example/example_0050/README.md) |
| R10 | 10K | 1 → SDA, 2 → 3.3V | Direct pull-up to 3.3V | [B6](../../../functional_block_communication_i2c_pullups/example/example_0050/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
