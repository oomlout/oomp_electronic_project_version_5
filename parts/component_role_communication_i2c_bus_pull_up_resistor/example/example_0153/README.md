<!-- atlas-category:start -->
# I²C bus pull-up resistor · Spark Fun BMP180 Breakout

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0153 · 522cc1

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_bmp180_breakout_spark_fun_bmp180_breakout_current/README.md) · [Board pattern](../../../board_pattern_sensor_environmental_atmospheric_pressure/example/example_0010/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_bmp180_breakout_spark_fun_bmp180_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 4.7K | 1 → SDA, 2 → Net-(R1-Pad2) | Optional via SJ1 to VDDIO. Jumper state unknown | [B6](../../../functional_block_communication_i2c_pullups/example/example_0183/README.md) |
| R2 | 4.7K | 1 → SCL, 2 → Net-(R2-Pad2) | Optional via SJ1 to VDDIO. Jumper state unknown | [B6](../../../functional_block_communication_i2c_pullups/example/example_0183/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
