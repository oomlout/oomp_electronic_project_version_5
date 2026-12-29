<!-- atlas-category:start -->
# I²C bus pull-up resistor · Adafruit BMP180

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0387 · c88f3e

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_adafruit_adafruit_bmp180_pcb_adafruit_bmp180_current/README.md) · [Board pattern](../../../board_pattern_sensor_environmental_atmospheric_pressure/example/example_0022/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_bmp180_pcb_adafruit_bmp180_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 10K | 1 → SCL_3.3V, 2 → +3V3 | Direct pull-up to +3V3 | [B1](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0053/README.md) |
| R2 | 10K | 1 → SCL_5.0V, 2 → +5V | Direct pull-up to +5V | [B1](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0053/README.md) |
| R3 | 10K | 1 → +5V, 2 → SDA_5.0V | Direct pull-up to +5V | [B2](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0054/README.md) |
| R4 | 10K | 1 → +3V3, 2 → SDA_3.3V | Direct pull-up to +3V3 | [B2](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0054/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
