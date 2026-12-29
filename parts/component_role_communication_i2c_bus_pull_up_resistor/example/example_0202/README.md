<!-- atlas-category:start -->
# I²C bus pull-up resistor · Adafruit BNO055

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0202 · 6dc38a

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_adafruit_adafruit_bno055_breakout_pcb_adafruit_bno055_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_orientation/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_bno055_breakout_pcb_adafruit_bno055_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R6 | 10K | 1 → SDA_3V, 2 → 3.3V | Direct pull-up to 3.3V | [B1](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0028/README.md) |
| R7 | 10K | 1 → SCL_3V, 2 → 3.3V | Direct pull-up to 3.3V | [B2](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0029/README.md) |
| R8 | 10K | 1 → SDA_5V, 2 → 5.0V | Direct pull-up to 5.0V | [B1](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0028/README.md) |
| R9 | 10K | 1 → SCL_5V, 2 → 5.0V | Direct pull-up to 5.0V | [B2](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0029/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
