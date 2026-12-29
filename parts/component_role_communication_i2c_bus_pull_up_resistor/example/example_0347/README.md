<!-- atlas-category:start -->
# I²C bus pull-up resistor · Spark Fun AS3935 Lightning Detector

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0347 · b4b9cb

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_as3935_lightning_detector_spark_fun_as3935_lightning_detector_current/README.md) · [Board pattern](../../../board_pattern_sensor_environmental_lightning/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_as3935_lightning_detector_spark_fun_as3935_lightning_detector_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 10k | 1 → MOSI/SDA, 2 → Net-(JP4-Pad1) | Optional via JP4 to 3.3V. Jumper state unknown | [B1](../../../functional_block_communication_i2c_pullups/example/example_0277/README.md) |
| R2 | 10k | 1 → Net-(JP4-Pad3), 2 → SCLK/SCL | Optional via JP4 to 3.3V. Jumper state unknown | [B1](../../../functional_block_communication_i2c_pullups/example/example_0277/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
