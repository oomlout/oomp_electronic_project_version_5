<!-- pattern-examples:start -->
# Black Board · example_0054

[board_pattern_mcu_avr](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_black_board_black_board_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e175ef)

[<img src="../../../oomp_project_github_sparkfun_black_board_black_board_current/oomp_normalized/presentation/module_square.svg" width="540" alt="e175ef modules">](../../../oomp_project_github_sparkfun_black_board_black_board_current/README.md#inside-the-board)

Source · sparkfun · e175ef · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_black_board_black_board_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [I²C · JST](../../../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | J4 · 4 pads · 1 mm | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0177/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | Blue · GREEN + 1 more | [B2](../../../functional_block_indicator_activity/example/example_0906/README.md), [B3](../../../functional_block_indicator_activity/example/example_0907/README.md), [B5](../../../functional_block_indicator_activity/example/example_0908/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | LED2 · GREEN | [B4](../../../functional_block_indicator_status_power/example/example_0341/README.md) |
| [Bus channel](../../../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) | 2 × 310mA/60V/1.6Ω | [B6](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0103/README.md), [B7](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0104/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/atmega328/README.md) | U4 · ATMEGA328P_TQFP<br>Local bypass C2 | [B8](../../../functional_block_controller_microcontroller_atmega328/example/example_0040/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/README.md) | IC3 · LM1117 | [B9](../../../functional_block_power_supply_linear_regulator/example/example_0116/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112/README.md) | U3 · AP2112-3.3V<br>Input bypass C3 · Output bypass C16 · Output bypass C6 | [B10](../../../functional_block_power_supply_linear_regulator_ap2112/example/example_0052/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 3 × 0.1uF · 10nF + 1 more | [B11](../../../functional_block_analog_capacitor/example/example_1683/README.md), [B12](../../../functional_block_analog_capacitor/example/example_1684/README.md), [B13](../../../functional_block_analog_capacitor/example/example_1685/README.md), [B14](../../../functional_block_analog_capacitor/example/example_1686/README.md), [B15](../../../functional_block_analog_capacitor/example/example_1687/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D1 · 1A/40V/500mV | [B16](../../../functional_block_analog_diode/example/example_0584/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2 × 2.2k · 2 × 5.1k + 3 more | [B17](../../../functional_block_analog_rail_bias/example/example_2030/README.md), [B18](../../../functional_block_analog_rail_bias/example/example_1971/README.md), [B19](../../../functional_block_analog_rail_bias/example/example_1972/README.md), [B20](../../../functional_block_analog_rail_bias/example/example_1973/README.md), [B21](../../../functional_block_analog_rail_bias/example/example_1553/README.md), [B22](../../../functional_block_analog_rail_bias/example/example_1554/README.md), [B23](../../../functional_block_analog_rail_bias/example/example_1974/README.md) |
| [Transistor](../../../../navigation/functional_block/analog/transistor/README.md) | Q1 · 1.1A/60V/600mΩ | [B24](../../../functional_block_analog_transistor/example/example_0333/README.md) |
| [Crystal](../../../../navigation/functional_block/clock/crystal/README.md) | Y1 · 16MHz | [B25](../../../functional_block_clock_crystal/example/example_0185/README.md) |
| [Usb uart](../../../../navigation/functional_block/communication/usb_uart/ch340/README.md) | U5 · CH340C<br>Local bypass C18 (inferred) | [B26](../../../functional_block_communication_usb_uart_ch340/example/example_0030/README.md), [B45](../../../functional_block_power_supply_bypass/example/example_1213/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | 2 × JUMPER-SMT_2_NC_TRACE_SILK · JUMPER-SMT_2_NO_SILK | [B27](../../../functional_block_configuration_strap/example/example_1026/README.md), [B28](../../../functional_block_configuration_strap/example/example_1027/README.md), [B29](../../../functional_block_configuration_strap/example/example_1028/README.md) |
| [Contact](../../../../navigation/functional_block/connector/contact/README.md) | JP14 · USB_SOLDER_PADS | [B30](../../../functional_block_connector_contact/example/example_0434/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | 2 × 8 pads · 2.54 mm · 2 × 10 pads · 2.54 mm | [B31](../../../functional_block_connector_header/example/example_2804/README.md), [B33](../../../functional_block_connector_header/example/example_2806/README.md), [B38](../../../functional_block_connector_header/example/example_2811/README.md), [B39](../../../functional_block_connector_header_arduino/example/example_0033/README.md) |
| [ISP header](../../../../navigation/functional_block/connector/isp/header/2_54_mm/dual_row/README.md) | J2 · 2 × 3 · 2.54 mm | [B32](../../../functional_block_connector_header/example/example_2805/README.md) |
| [I²C header](../../../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | 2 × 6 pads · 2.54 mm | [B34](../../../functional_block_connector_header/example/example_2807/README.md), [B35](../../../functional_block_connector_header/example/example_2808/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | 2 × 8 pads · 2.54 mm | [B36](../../../functional_block_connector_header/example/example_2809/README.md), [B37](../../../functional_block_connector_header/example/example_2810/README.md) |
| [Barrel](../../../../navigation/functional_block/connector/power/barrel/README.md) | J3 · POWER_JACKSUPER_BOMB_DIGITY | [B40](../../../functional_block_connector_power_barrel/example/example_0013/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | J5 · USB C | [B41](../../../functional_block_connector_usb/example/example_0368/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | SWITCH-DPDT-SMD-AYZ0202 · Tall Switch | [B42](../../../functional_block_input_switch/example/example_0698/README.md), [B43](../../../functional_block_input_switch/example/example_0699/README.md) |
| [VUSB rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C10 · 0.1uF | [B44](../../../functional_block_power_supply_bypass/example/example_1402/README.md) |
| [5V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C4 · 0.1uF | [B46](../../../functional_block_power_supply_bypass/example/example_1421/README.md) |
| [VIN rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C5 · 47uF | [B47](../../../functional_block_power_supply_bypass/example/example_1406/README.md) |
| [Reset bias](../../../../navigation/functional_block/programming/reset_bias/README.md) | R3 · 10k | [B48](../../../functional_block_programming_reset_bias/example/example_0167/README.md) |
| [Overcurrent](../../../../navigation/functional_block/protection/overcurrent/README.md) | F2 · 6V/2A | [B49](../../../functional_block_protection_overcurrent/example/example_0078/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | 6 × TP-3x5 | [B50](../../../functional_block_test_contact/example/example_1119/README.md), [B51](../../../functional_block_test_contact/example/example_1134/README.md), [B52](../../../functional_block_test_contact/example/example_1135/README.md), [B53](../../../functional_block_test_contact/example/example_1136/README.md), [B54](../../../functional_block_test_contact/example/example_1137/README.md), [B55](../../../functional_block_test_contact/example/example_1120/README.md) |
<!-- pattern-examples:end -->
