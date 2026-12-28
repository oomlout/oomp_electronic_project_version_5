<!-- atlas-category:start -->
# I²C bus pull-up resistor · Spark Fun Blynk Board ESP8266

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0216 · 73e883

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_blynk_board_esp8266_spark_fun_blynk_board_esp8266_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_wireless/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_blynk_board_esp8266_spark_fun_blynk_board_esp8266_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R15 | 4.7K | 1 → 2/SDA, 2 → Net-(R15-Pad2) | Optional via SJ4 to VCC. Jumper state unknown | [B3](../../../functional_block_communication_i2c_pullups/example/example_0214/README.md) |
| R16 | 4.7K | 1 → 14/SCL, 2 → Net-(R16-Pad2) | Optional via SJ4 to VCC. Jumper state unknown | [B3](../../../functional_block_communication_i2c_pullups/example/example_0214/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
