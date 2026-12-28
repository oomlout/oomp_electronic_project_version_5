<!-- atlas-category:start -->
# I²C bus pull-up resistor · Adafruit BNO055 and BMP280 BFF

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0450 · f03a49

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_adafruit_adafruit_bno055_bmp280_bff_pcb_adafruit_bno055_and_bmp280_bff_current/README.md) · [Board pattern](../../../board_pattern_sensor_breakout_i2c/example/example_0308/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_bno055_bmp280_bff_pcb_adafruit_bno055_and_bmp280_bff_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 2.2K | 1 → SDA, 2 → 3.3V | Direct pull-up to 3.3V | [B1](../../../functional_block_communication_i2c_pullups/example/example_0079/README.md) |
| R2 | 4.7K | 1 → SCL, 2 → 3.3V | Direct pull-up to 3.3V | [B1](../../../functional_block_communication_i2c_pullups/example/example_0079/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
