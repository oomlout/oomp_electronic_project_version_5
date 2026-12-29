<!-- pattern-examples:start -->
# ESP8266 Thing Dev 4 H · example_0006

[board_pattern_mcu_esp8266](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_esp8266_thing_dev_4_h_esp8266_thing_dev_4_h_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f32cdc)

[<img src="../../../oomp_project_github_sparkfun_esp8266_thing_dev_4_h_esp8266_thing_dev_4_h_current/oomp_normalized/presentation/module_square.svg" width="540" alt="f32cdc modules">](../../../oomp_project_github_sparkfun_esp8266_thing_dev_4_h_esp8266_thing_dev_4_h_current/README.md#inside-the-board)

Source · sparkfun · f32cdc · partial

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_esp8266_thing_dev_4_h_esp8266_thing_dev_4_h_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Boot control](../../../../navigation/functional_block/programming/boot_control/README.md) | Q1 · 600mA/40V | [B1](../../../functional_block_programming_boot_control/example/example_0005/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | BLUE · GREEN + 1 more | [B2](../../../functional_block_indicator_activity/example/example_0936/README.md), [B3](../../../functional_block_indicator_activity/example/example_0937/README.md), [B5](../../../functional_block_indicator_activity/example/example_0938/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D2 · RED | [B4](../../../functional_block_indicator_status_power/example/example_0350/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/esp8266/README.md) | U2 · ESP8266<br>Local bypass C2 | [B6](../../../functional_block_controller_microcontroller_esp8266/example/example_0006/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) | U1 · AP2112K-3.3V<br>Input bypass C5 · Output bypass C6 | [B7](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0151/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 2 × 47pF · 0.1uF + 2 more | [B8](../../../functional_block_analog_capacitor/example/example_1730/README.md), [B9](../../../functional_block_analog_capacitor/example/example_1734/README.md), [B10](../../../functional_block_analog_capacitor/example/example_1731/README.md), [B11](../../../functional_block_analog_capacitor/example/example_1732/README.md), [B12](../../../functional_block_analog_capacitor/example/example_1733/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D1 · 1A/23V/620mV | [B13](../../../functional_block_analog_diode/example/example_0595/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 4 × 10k · 12k | [B14](../../../functional_block_analog_rail_bias/example/example_2052/README.md), [B15](../../../functional_block_analog_rail_bias/example/example_2053/README.md), [B16](../../../functional_block_analog_rail_bias/example/example_2054/README.md), [B17](../../../functional_block_analog_rail_bias/example/example_2055/README.md), [B18](../../../functional_block_analog_rail_bias/example/example_2056/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | 2 × 1k · 2 × 27 + 1 more | [B19](../../../functional_block_analog_resistor/example/example_1305/README.md), [B20](../../../functional_block_analog_resistor/example/example_1306/README.md), [B21](../../../functional_block_analog_resistor/example/example_1307/README.md), [B22](../../../functional_block_analog_resistor/example/example_1308/README.md), [B23](../../../functional_block_analog_resistor/example/example_1309/README.md) |
| [Crystal](../../../../navigation/functional_block/clock/crystal/README.md) | Y1 · 26MHz | [B24](../../../functional_block_clock_crystal/example/example_0190/README.md) |
| [Load capacitor](../../../../navigation/functional_block/clock/load_capacitor/README.md) | 2 × 10pF | [B25](../../../functional_block_clock_load_capacitor/example/example_0027/README.md), [B26](../../../functional_block_clock_load_capacitor/example/example_0028/README.md) |
| [Usb uart](../../../../navigation/functional_block/communication/usb_uart/README.md) | U4 · FTS31XS-U<br>Local bypass C14 (inferred) | [B27](../../../functional_block_communication_usb_uart/example/example_0005/README.md), [B41](../../../functional_block_power_supply_bypass/example/example_1418/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | SLEEP-PTH · TRACE + 1 more | [B28](../../../functional_block_configuration_strap/example/example_1094/README.md), [B29](../../../functional_block_configuration_strap/example/example_1095/README.md), [B30](../../../functional_block_configuration_strap/example/example_1096/README.md) |
| [Antenna](../../../../navigation/functional_block/connector/antenna/README.md) | J1 · U.FL | [B31](../../../functional_block_connector_antenna/example/example_0023/README.md) |
| [Power header](../../../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | JP5 · 2 pads · 2.54 mm | [B32](../../../functional_block_connector_header/example/example_2909/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | 2 × 10 pads · 2.54 mm | [B33](../../../functional_block_connector_header/example/example_2910/README.md), [B34](../../../functional_block_connector_header/example/example_2911/README.md) |
| [Power · JST](../../../../navigation/functional_block/connector/power/jst/2_mm/README.md) | JP4 · 2 pads · 2 mm | [B35](../../../functional_block_connector_jst/example/example_0136/README.md) |
| [Terminal](../../../../navigation/functional_block/connector/terminal/README.md) | JP6 · CONN_023.5MM-NO_SILK | [B36](../../../functional_block_connector_terminal/example/example_0247/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | J2 · USB_MICROB_PLUGCONN-11752 | [B37](../../../functional_block_connector_usb/example/example_0378/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | S1 · SWITCH-SPDT-SMD-RIGHT-ANGLE | [B38](../../../functional_block_input_switch/example/example_0715/README.md) |
| [Flash](../../../../navigation/functional_block/memory/flash/README.md) | U3 · AT25SF041-SOIC8<br>Local bypass C10 (inferred) | [B39](../../../functional_block_memory_flash/example/example_0065/README.md), [B40](../../../functional_block_power_supply_bypass/example/example_1417/README.md) |
| [VUSB rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C8 · 0.1uF | [B42](../../../functional_block_power_supply_bypass/example/example_1419/README.md) |
| [VCC rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C1 · 10uF | [B43](../../../functional_block_power_supply_bypass/example/example_1420/README.md) |
| [Inductor](../../../../navigation/functional_block/power_supply/inductor/README.md) | 2 × DNP | [B44](../../../functional_block_power_supply_inductor/example/example_0093/README.md), [B45](../../../functional_block_power_supply_inductor/example/example_0094/README.md) |
| [Reset bias](../../../../navigation/functional_block/programming/reset_bias/README.md) | R5 · 10k | [B46](../../../functional_block_programming_reset_bias/example/example_0174/README.md) |
| [Overcurrent](../../../../navigation/functional_block/protection/overcurrent/README.md) | F1 · 500mA | [B47](../../../functional_block_protection_overcurrent/example/example_0083/README.md) |
| [Antenna](../../../../navigation/functional_block/rf/antenna/README.md) | E1 · ANTENNA-GROUNDEDTRACE-25.7MM | [B48](../../../functional_block_rf_antenna/example/example_0007/README.md) |
<!-- pattern-examples:end -->
