<!-- atlas-category:start -->
# I²C bus pull-up resistor · Adafruit HMC5883 L Compass

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0356 · b879c5

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_adafruit_adafruit_hmc5883_mag_compass_sensor_pcb_adafruit_hmc5883_l_compass_current/README.md) · [Board pattern](../../../board_pattern_sensor_magnetic_field/example/example_0007/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_hmc5883_mag_compass_sensor_pcb_adafruit_hmc5883_l_compass_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 10K | 1 → SDA_3.3V, 2 → 3.3V | Direct pull-up to 3.3V | [B1](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0047/README.md) |
| R2 | 10K | 1 → SCL_3.3V, 2 → 3.3V | Direct pull-up to 3.3V | [B2](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0048/README.md) |
| R3 | 10K | 1 → SDA_5.0V, 2 → VIN | Direct pull-up to VIN | [B1](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0047/README.md) |
| R4 | 10K | 1 → SCL_5.0V, 2 → VIN | Direct pull-up to VIN | [B2](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0048/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
