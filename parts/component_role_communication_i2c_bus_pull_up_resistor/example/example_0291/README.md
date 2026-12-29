<!-- atlas-category:start -->
# I²C bus pull-up resistor · Adafruit BME280

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0291 · 9a9482

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_adafruit_adafruit_bme280_breakout_pcb_adafruit_bme280_current/README.md) · [Board pattern](../../../board_pattern_sensor_environmental_multi_parameter/example/example_0007/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_bme280_breakout_pcb_adafruit_bme280_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R7 | 10K | 1 → SCK/SCL_5V, 2 → 5.0V | Direct pull-up to 5.0V | [B2](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0040/README.md) |
| R8 | 10K | 1 → SDI/SDA_5V, 2 → 5.0V | Direct pull-up to 5.0V | [B2](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0040/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
