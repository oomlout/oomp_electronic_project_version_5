<!-- atlas-category:start -->
# Reset bias resistor · SparkFun IoT RedBoard - ESP32-P4 &amp; ESP32-C5 (WiFi/BLE)

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0011 · 087d07

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_io_t_red_board_esp32_p4_spark_fun_io_t_red_board_esp32_p4_wi_fi_ble_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_esp32/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_io_t_red_board_esp32_p4_spark_fun_io_t_red_board_esp32_p4_wi_fi_ble_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R14 | 100k | 1 → C5_~{RST}, 2 → 3.3V | Reset connected to 3.3V | [B28](../../../functional_block_analog_rail_bias/example/example_0844/README.md) |
| R26 | 100k | 1 → ~{RST}, 2 → 3.3V | Reset connected to 3.3V | [B29](../../../functional_block_analog_rail_bias/example/example_0845/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
