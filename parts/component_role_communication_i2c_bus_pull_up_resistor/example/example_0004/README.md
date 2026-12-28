<!-- atlas-category:start -->
# I²C bus pull-up resistor · Spark Fun Watershed Monitor

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0004 · 02bc7c

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_watershed_monitor_spark_fun_watershed_monitor_current/README.md) · [Board pattern](../../../board_pattern_data_logger_environment/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_watershed_monitor_spark_fun_watershed_monitor_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R11 | 2.2k | 1 → ESP_IO22/SCL, 2 → Net-(I2C0-Pad3) | Optional via I2C0 to 3.3V. Jumper state unknown | [B6](../../../functional_block_communication_i2c_pullups/example/example_0099/README.md) |
| R12 | 2.2k | 1 → ESP_IO21/SDA, 2 → Net-(I2C0-Pad1) | Optional via I2C0 to 3.3V. Jumper state unknown | [B6](../../../functional_block_communication_i2c_pullups/example/example_0099/README.md) |
| R15 | 2.2k | 1 → SDA_1V8, 2 → 1.8V | Direct pull-up to 1.8V | [B9](../../../functional_block_communication_i2c_pullups/example/example_0100/README.md) |
| R16 | 2.2k | 1 → SCL_1V8, 2 → 1.8V | Direct pull-up to 1.8V | [B9](../../../functional_block_communication_i2c_pullups/example/example_0100/README.md) |
| R29 | 2.2k | 1 → SDA_OUT, 2 → VOUT | Direct pull-up to VOUT | [B9](../../../functional_block_communication_i2c_pullups/example/example_0100/README.md) |
| R30 | 2.2k | 1 → SCL_OUT, 2 → VOUT | Direct pull-up to VOUT | [B9](../../../functional_block_communication_i2c_pullups/example/example_0100/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
