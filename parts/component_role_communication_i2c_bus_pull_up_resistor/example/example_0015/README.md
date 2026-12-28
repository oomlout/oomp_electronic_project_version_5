<!-- atlas-category:start -->
# I²C bus pull-up resistor · SparkFun IoT RedBoard - ESP32-P4 &amp; ESP32-C5 (WiFi/BLE)

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0015 · 087d07

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_io_t_red_board_esp32_p4_spark_fun_io_t_red_board_esp32_p4_wi_fi_ble_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_esp32/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_io_t_red_board_esp32_p4_spark_fun_io_t_red_board_esp32_p4_wi_fi_ble_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R39 | 2.2k | 1 → IO27/SCL, 2 → Net-(JP7-C) | Optional via JP7 to 3.3V_P. Jumper state unknown | [B8](../../../functional_block_communication_i2c_pullups/example/example_0107/README.md) |
| R40 | 2.2k | 1 → IO26/SDA, 2 → Net-(JP7-A) | Optional via JP7 to 3.3V_P. Jumper state unknown | [B8](../../../functional_block_communication_i2c_pullups/example/example_0107/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
