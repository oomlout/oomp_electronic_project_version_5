<!-- pattern-examples:start -->
# Spark Fun ESP8266 Wi Fi Shield · example_0003

[board_pattern_radio](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_esp8266_wi_fi_shield_spark_fun_esp8266_wi_fi_shield_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14ee5a)

[<img src="../../../oomp_project_github_sparkfun_esp8266_wi_fi_shield_spark_fun_esp8266_wi_fi_shield_current/oomp_normalized/presentation/module_square.svg" width="540" alt="14ee5a modules">](../../../oomp_project_github_sparkfun_esp8266_wi_fi_shield_spark_fun_esp8266_wi_fi_shield_current/README.md#inside-the-board)

Source · sparkfun · 14ee5a · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_esp8266_wi_fi_shield_spark_fun_esp8266_wi_fi_shield_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · shield · uart

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Crystal](../../../../navigation/functional_block/clock/crystal/README.md) | Y1 · 26MHz | [B1](../../../functional_block_clock_crystal/example/example_0086/README.md) |
| [Bus channel](../../../../navigation/functional_block/level_translation/bus_channel/README.md) | 2 × BSS138 | [B2](../../../functional_block_level_translation_bus_channel/example/example_0003/README.md), [B3](../../../functional_block_level_translation_bus_channel/example/example_0004/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | D2 · BLUE | [B4](../../../functional_block_indicator_activity/example/example_0389/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D1 · RED | [B5](../../../functional_block_indicator_status_power/example/example_0170/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) | U1 · AP2112K-3.3V<br>Input bypass C2 · Output bypass C6 | [B6](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0080/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 1.0uF · 5.6pF | [B7](../../../functional_block_analog_capacitor/example/example_0825/README.md), [B8](../../../functional_block_analog_capacitor/example/example_0826/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D3 · BAS16 | [B9](../../../functional_block_analog_diode/example/example_0349/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2 × 10K · 12k + 1 more | [B10](../../../functional_block_analog_rail_bias/example/example_0926/README.md), [B11](../../../functional_block_analog_rail_bias/example/example_0927/README.md), [B12](../../../functional_block_analog_rail_bias/example/example_0928/README.md), [B13](../../../functional_block_analog_rail_bias/example/example_0929/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | 0 · 200 + 1 more | [B14](../../../functional_block_analog_resistor/example/example_0549/README.md), [B15](../../../functional_block_analog_resistor/example/example_0550/README.md), [B16](../../../functional_block_analog_resistor/example/example_0551/README.md) |
| [Radio](../../../../navigation/functional_block/communication/radio/esp8266/README.md) | U2 · ESP8266 | [B17](../../../functional_block_communication_radio_esp8266/example/example_0001/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | JUMPER-PAD-2-NC_BY_TRACE · JUMPER-PAD-2-NO + 2 more | [B18](../../../functional_block_configuration_strap/example/example_0503/README.md), [B19](../../../functional_block_configuration_strap/example/example_0504/README.md), [B20](../../../functional_block_configuration_strap/example/example_0505/README.md), [B21](../../../functional_block_configuration_strap/example/example_0506/README.md) |
| [Antenna](../../../../navigation/functional_block/connector/antenna/README.md) | E1 · ANTENNATRACE | [B22](../../../functional_block_connector_antenna/example/example_0014/README.md) |
| [Arduino shield](../../../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/multi_bank/README.md) | JP3 · 32 pads · 2.54 mm | [B23](../../../functional_block_connector_arduino/example/example_0031/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | JP1 · 11 pads · 2.54 mm | [B24](../../../functional_block_connector_header/example/example_1452/README.md) |
| [U fl](../../../../navigation/functional_block/connector/rf/u_fl/README.md) | JP4 · U.FL | [B25](../../../functional_block_connector_rf_u_fl/example/example_0007/README.md) |
| [UART header](../../../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | JP2 · 6 pads · 2.54 mm | [B26](../../../functional_block_connector_uart/example/example_0008/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | S1 · DPDT | [B27](../../../functional_block_input_switch/example/example_0457/README.md) |
| [Flash](../../../../navigation/functional_block/memory/flash/README.md) | U3 · AT25SF041-SOIC8<br>Local bypass C9 (inferred) | [B28](../../../functional_block_memory_flash/example/example_0043/README.md), [B30](../../../functional_block_power_supply_bypass/example/example_0982/README.md) |
| [VCC rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 0.1uF · 10uF | [B29](../../../functional_block_power_supply_bypass/example/example_0982/README.md), [B31](../../../functional_block_power_supply_bypass/example/example_0968/README.md) |
| [Inductor](../../../../navigation/functional_block/power_supply/inductor/README.md) | 2 × DNP | [B32](../../../functional_block_power_supply_inductor/example/example_0040/README.md), [B33](../../../functional_block_power_supply_inductor/example/example_0041/README.md) |
| [Reset](../../../../navigation/functional_block/programming/reset/README.md) | S2 · Reset | [B34](../../../functional_block_programming_reset/example/example_0110/README.md) |
| [Reset bias](../../../../navigation/functional_block/programming/reset_bias/README.md) | R5 · 10K | [B35](../../../functional_block_programming_reset_bias/example/example_0084/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | 7 × TEST-POINT3X5 | [B36](../../../functional_block_test_contact/example/example_0554/README.md), [B37](../../../functional_block_test_contact/example/example_0555/README.md), [B38](../../../functional_block_test_contact/example/example_0556/README.md), [B39](../../../functional_block_test_contact/example/example_0557/README.md), [B40](../../../functional_block_test_contact/example/example_0558/README.md), [B41](../../../functional_block_test_contact/example/example_0559/README.md), [B42](../../../functional_block_test_contact/example/example_0736/README.md) |
<!-- pattern-examples:end -->
