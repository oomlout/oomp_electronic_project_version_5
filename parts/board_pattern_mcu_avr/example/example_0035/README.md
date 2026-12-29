<!-- pattern-examples:start -->
# Arduino Fio · example_0035

[board_pattern_mcu_avr](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_fio_v3_arduino_fio_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=82f4ff)

[<img src="../../../oomp_project_github_sparkfun_fio_v3_arduino_fio_current/oomp_normalized/presentation/module_square.svg" width="540" alt="82f4ff modules">](../../../oomp_project_github_sparkfun_fio_v3_arduino_fio_current/README.md#inside-the-board)

Source · sparkfun · 82f4ff · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_fio_v3_arduino_fio_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Crystal](../../../../navigation/functional_block/clock/crystal/README.md) | Y2 · 8MHz | [B1](../../../functional_block_clock_crystal/example/example_0137/README.md) |
| [Charger](../../../../navigation/functional_block/battery/charger/mcp73831/README.md) | U1 · MCP73831<br>Local bypass C1 | [B2](../../../functional_block_battery_charger_mcp73831/example/example_0056/README.md) |
| [Divider](../../../../navigation/functional_block/analog/divider/README.md) | R14 · 1k | [B3](../../../functional_block_analog_divider/example/example_0001/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | 3 × Yellow · Blue + 2 more | [B4](../../../functional_block_indicator_activity/example/example_0672/README.md), [B5](../../../functional_block_indicator_activity/example/example_0674/README.md), [B6](../../../functional_block_indicator_activity/example/example_0675/README.md), [B8](../../../functional_block_indicator_activity/example/example_0676/README.md), [B9](../../../functional_block_indicator_activity/example/example_0677/README.md), [B10](../../../functional_block_indicator_activity/example/example_0673/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | LED1 · Red | [B7](../../../functional_block_indicator_status_power/example/example_0270/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/atmega32u4/README.md) | U5 · ATmega32U4 | [B11](../../../functional_block_controller_microcontroller_atmega32u4/example/example_0011/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/mic521933/README.md) | U6 · MIC5219-3.3<br>Output bypass C13 | [B12](../../../functional_block_power_supply_linear_regulator_mic521933/example/example_0003/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 3 × 1uF · 2 × 0.1uF | [B13](../../../functional_block_analog_capacitor/example/example_1271/README.md), [B14](../../../functional_block_analog_capacitor/example/example_1456/README.md), [B15](../../../functional_block_analog_capacitor/example/example_1272/README.md), [B16](../../../functional_block_analog_capacitor/example/example_1005/README.md), [B17](../../../functional_block_analog_capacitor/example/example_1273/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | R6 · 10K | [B18](../../../functional_block_analog_rail_bias/example/example_1506/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | 2 × 22 · 100 | [B19](../../../functional_block_analog_resistor/example/example_0898/README.md), [B20](../../../functional_block_analog_resistor/example/example_0899/README.md), [B21](../../../functional_block_analog_resistor/example/example_0900/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | SOLDERJUMPERNC · USB Power | [B22](../../../functional_block_configuration_strap/example/example_0791/README.md), [B23](../../../functional_block_configuration_strap/example/example_0792/README.md) |
| [Power · JST](../../../../navigation/functional_block/connector/power/jst/2_mm/README.md) | JP3 · 2 pads · 2 mm | [B24](../../../functional_block_connector_battery/example/example_0056/README.md) |
| [Power header](../../../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | 2 × 2 pads · 2.54 mm | [B25](../../../functional_block_connector_header/example/example_2202/README.md), [B26](../../../functional_block_connector_header/example/example_2203/README.md) |
| [External switch header](../../../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | JP7 · 2 pads · 2.54 mm | [B27](../../../functional_block_connector_header/example/example_2204/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/README.md) | 2 × 1 pads | [B28](../../../functional_block_connector_header/example/example_2008/README.md), [B29](../../../functional_block_connector_header/example/example_2009/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | 2 × 14 pads · 2.54 mm | [B30](../../../functional_block_connector_header/example/example_2205/README.md), [B31](../../../functional_block_connector_header/example/example_2206/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | X2 · USB_MICROB_PLUGCONN-11752 | [B32](../../../functional_block_connector_usb/example/example_0289/README.md) |
| [UART header](../../../../navigation/functional_block/connector/uart/header/README.md) | U4 · 20 pads | [B33](../../../functional_block_connector_xbee/example/example_0006/README.md) |
| [Switch](../../../../navigation/functional_block/power_supply/switch/README.md) | S2 · Power Switch | [B34](../../../functional_block_power_supply_switch/example/example_0007/README.md) |
| [Debug port](../../../../navigation/functional_block/programming/debug_port/README.md) | JP4 · AVR_SPI | [B35](../../../functional_block_programming_debug_port/example/example_0036/README.md) |
| [Reset](../../../../navigation/functional_block/programming/reset/README.md) | S3 · Reset | [B36](../../../functional_block_programming_reset/example/example_0130/README.md) |
| [Overcurrent](../../../../navigation/functional_block/protection/overcurrent/README.md) | F1 · PTCSMD | [B37](../../../functional_block_protection_overcurrent/example/example_0051/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | ON · RSSI | [B38](../../../functional_block_test_contact/example/example_0820/README.md), [B39](../../../functional_block_test_contact/example/example_0821/README.md) |
<!-- pattern-examples:end -->
