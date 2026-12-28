<!-- atlas-category:start -->
# I²C bus pull-up resistor · Qwiic Pocket Dev ESP32 C6

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0097 · 341865

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_qwiic_pocket_dev_board_esp32_c6_qwiic_pocket_dev_esp32_c6_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_wifi/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_qwiic_pocket_dev_board_esp32_c6_qwiic_pocket_dev_esp32_c6_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R3 | 2.2k | 1 → IO6/SDA, 2 → Net-(I2C0-Pad3) | Optional via I2C0 to 3.3V. Jumper state unknown | [B9](../../../functional_block_communication_i2c_pullups/example/example_0148/README.md) |
| R4 | 2.2k | 1 → Net-(I2C0-Pad1), 2 → IO7/SCL | Optional via I2C0 to 3.3V. Jumper state unknown | [B9](../../../functional_block_communication_i2c_pullups/example/example_0148/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
