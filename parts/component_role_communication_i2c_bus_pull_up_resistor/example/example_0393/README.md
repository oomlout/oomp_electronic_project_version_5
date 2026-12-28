<!-- atlas-category:start -->
# I²C bus pull-up resistor · Adafuit 10 DOF

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0393 · cc8a6e

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_adafruit_adafruit_9_dof_and_10_dof_pcbs_adafuit_10_dof_current/README.md) · [Board pattern](../../../board_pattern_sensor_breakout_i2c/example/example_0272/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_9_dof_and_10_dof_pcbs_adafuit_10_dof_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R4 | 10K | 1 → SCL_3V, 2 → 3.3V | Direct pull-up to 3.3V | [B2](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0056/README.md) |
| R5 | 10K | 1 → SDA_3V, 2 → 3.3V | Direct pull-up to 3.3V | [B1](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0055/README.md) |
| R6 | 10K | 1 → SDA_5V, 2 → VIN | Direct pull-up to VIN | [B1](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0055/README.md) |
| R7 | 10K | 1 → SCL_5V, 2 → VIN | Direct pull-up to VIN | [B2](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0056/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
