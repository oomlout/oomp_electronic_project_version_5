<!-- pattern-examples:start -->
# Arduino Fio · example_0028

[board_pattern_mcu_avr](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_arduino_fio_arduino_fio_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=683280)

[<img src="../../../oomp_project_github_sparkfun_arduino_fio_arduino_fio_current/oomp_normalized/presentation/module_square.svg" width="540" alt="683280 modules">](../../../oomp_project_github_sparkfun_arduino_fio_arduino_fio_current/README.md#inside-the-board)

Source · sparkfun · 683280 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_arduino_fio_arduino_fio_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Charger](../../../../navigation/functional_block/battery/charger/mcp73831/README.md) | U1 · MCP73831 | [B1](../../../functional_block_battery_charger_mcp73831/example/example_0049/README.md) |
| [Reset](../../../../navigation/functional_block/programming/reset/README.md) | S1 · TAC_SWITCHSMD | [B2](../../../functional_block_programming_reset/example/example_0154/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | 2 × Red · Green + 1 more | [B3](../../../functional_block_indicator_activity/example/example_0589/README.md), [B4](../../../functional_block_indicator_activity/example/example_0590/README.md), [B5](../../../functional_block_indicator_activity/example/example_0591/README.md), [B6](../../../functional_block_indicator_activity/example/example_0592/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/atmega328/README.md) | U3 · ATMEGA328<br>Local bypass C2 | [B7](../../../functional_block_controller_microcontroller_atmega328/example/example_0024/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/README.md) | U2 · 3.3V | [B8](../../../functional_block_power_supply_linear_regulator/example/example_0076/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | C10 · 4.7uF | [B9](../../../functional_block_analog_capacitor/example/example_1155/README.md) |
| [Reference filter](../../../../navigation/functional_block/analog/reference_filter/README.md) | C6 · 0.1uF | [B10](../../../functional_block_analog_reference_filter/example/example_0014/README.md) |
| [Series resistor](../../../../navigation/functional_block/analog/series_resistor/README.md) | R8 · 100 | [B11](../../../functional_block_analog_series_resistor/example/example_0040/README.md) |
| [Resonator](../../../../navigation/functional_block/clock/resonator/README.md) | Y1 · 8MHz | [B12](../../../functional_block_clock_resonator/example/example_0029/README.md) |
| [Radio](../../../../navigation/functional_block/communication/radio/README.md) | U4 · XBEE-1B3 | [B13](../../../functional_block_communication_radio/example/example_0015/README.md) |
| [Power · JST](../../../../navigation/functional_block/connector/power/jst/2_mm/README.md) | JP3 · 2 pads · 2 mm | [B14](../../../functional_block_connector_battery/example/example_0056/README.md) |
| [Power header](../../../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | 2 × 2 pads · 2.54 mm | [B15](../../../functional_block_connector_battery/example/example_0057/README.md), [B18](../../../functional_block_connector_header/example/example_2010/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/README.md) | 2 × 1 pads | [B16](../../../functional_block_connector_header/example/example_2008/README.md), [B17](../../../functional_block_connector_header/example/example_2009/README.md) |
| [Power switch contacts header](../../../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | JP7 · 2 pads · 2.54 mm | [B19](../../../functional_block_connector_header/example/example_2011/README.md) |
| [SPI header](../../../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | JP1 · 14 pads · 2.54 mm | [B20](../../../functional_block_connector_header/example/example_2012/README.md) |
| [UART header](../../../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | JP5 · 14 pads · 2.54 mm | [B21](../../../functional_block_connector_header/example/example_2013/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | X1 · USBSMD | [B22](../../../functional_block_connector_usb/example/example_0267/README.md) |
| [VCC rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C1 · 10uF | [B23](../../../functional_block_power_supply_bypass/example/example_1123/README.md) |
| [USB_VIN rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C9 · 4.7uF | [B24](../../../functional_block_power_supply_bypass/example/example_1125/README.md) |
| [Input switch](../../../../navigation/functional_block/power_supply/input_switch/README.md) | S2 · SWITCH-SPSTSMD | [B25](../../../functional_block_power_supply_input_switch/example/example_0027/README.md) |
| [Isp](../../../../navigation/functional_block/programming/isp/README.md) | JP4 · AVR_SPI | [B26](../../../functional_block_programming_isp/example/example_0018/README.md) |
| [Overcurrent](../../../../navigation/functional_block/protection/overcurrent/README.md) | F1 · PTCSMD | [B27](../../../functional_block_protection_overcurrent/example/example_0045/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | ON · RSSI | [B28](../../../functional_block_test_contact/example/example_0752/README.md), [B29](../../../functional_block_test_contact/example/example_0753/README.md) |
<!-- pattern-examples:end -->
