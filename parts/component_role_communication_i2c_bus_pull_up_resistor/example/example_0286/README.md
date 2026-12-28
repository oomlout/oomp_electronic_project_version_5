<!-- atlas-category:start -->
# I²C bus pull-up resistor · MPR121 Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0286 · 967bab

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_mpr121_capacitive_touch_breakout_mpr121_breakout_current/README.md) · [Board pattern](../../../board_pattern_touch_input/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_mpr121_capacitive_touch_breakout_mpr121_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R2 | 10k | 1 → SDA_PU, 2 → 3.3V | Direct pull-up to 3.3V | [B1](../../../functional_block_communication_i2c_pullups/example/example_0248/README.md) |
| R3 | 10k | 1 → SCL_PU, 2 → 3.3V | Direct pull-up to 3.3V | [B1](../../../functional_block_communication_i2c_pullups/example/example_0248/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
