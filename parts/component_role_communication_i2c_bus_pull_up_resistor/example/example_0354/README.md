<!-- atlas-category:start -->
# I²C bus pull-up resistor · Spark Fun ESP8266 Thinga

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0354 · b75af0

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_esp8266_thing_spark_fun_esp8266_thinga_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_esp8266/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_esp8266_thing_spark_fun_esp8266_thinga_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R11 | 2.2k | 1 → GPIO2/SDA, 2 → Net-(R11-Pad2) | Optional via SJ2 to VCC. Jumper state unknown | [B3](../../../functional_block_communication_i2c_pullups/example/example_0282/README.md) |
| R13 | 2.2k | 1 → GPIO14/SCL, 2 → Net-(R13-Pad2) | Optional via SJ2 to VCC. Jumper state unknown | [B3](../../../functional_block_communication_i2c_pullups/example/example_0282/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
