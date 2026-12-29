<!-- atlas-category:start -->
# I²C bus pull-up resistor · AMG8833

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0116 · 3e8013

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_adafruit_adafruit_amg8833_breakout_pcb_amg8833_current/README.md) · [Board pattern](../../../board_pattern_sensor_temperature_thermal_array/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_amg8833_breakout_pcb_amg8833_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R3 | 10K | 1 → SDA_3V, 2 → 3.3V | Direct pull-up to 3.3V | [B3](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0012/README.md) |
| R4 | 10K | 1 → SCL_3V, 2 → 3.3V | Direct pull-up to 3.3V | [B2](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0011/README.md) |
| R6 | 10K | 1 → SDA, 2 → VIN | Direct pull-up to VIN | [B3](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0012/README.md) |
| R7 | 10K | 1 → SCL, 2 → VIN | Direct pull-up to VIN | [B2](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0011/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
