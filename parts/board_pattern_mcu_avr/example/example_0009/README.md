<!-- pattern-examples:start -->
# Red Board · example_0009

[board_pattern_mcu_avr](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_red_board_red_board_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=28b546)

[<img src="../../../oomp_project_github_sparkfun_red_board_red_board_current/oomp_normalized/presentation/module_square.svg" width="540" alt="28b546 modules">](../../../oomp_project_github_sparkfun_red_board_red_board_current/README.md#inside-the-board)

Source · sparkfun · 28b546 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_red_board_red_board_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | Blue · Red + 1 more | [B1](../../../functional_block_indicator_activity/example/example_0931/README.md), [B3](../../../functional_block_indicator_activity/example/example_0932/README.md), [B4](../../../functional_block_indicator_activity/example/example_0933/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | LED2 · Green | [B2](../../../functional_block_indicator_status_power/example/example_0348/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/atmega328/README.md) | U4 · ATMEGA328P_TQFP<br>Local bypass C2 | [B5](../../../functional_block_controller_microcontroller_atmega328/example/example_0012/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/README.md) | IC3 · LM1117 | [B6](../../../functional_block_power_supply_linear_regulator/example/example_0116/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/mic5205/README.md) | U2 · MIC5205<br>Input bypass C3 · Output bypass C6 · Output bypass C7 | [B7](../../../functional_block_power_supply_linear_regulator_mic5205/example/example_0018/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 3 × 0.1uF · 2 × 47pF + 1 more | [B8](../../../functional_block_analog_capacitor/example/example_1683/README.md), [B9](../../../functional_block_analog_capacitor/example/example_1684/README.md), [B10](../../../functional_block_analog_capacitor/example/example_0900/README.md), [B11](../../../functional_block_analog_capacitor/example/example_1687/README.md), [B12](../../../functional_block_analog_capacitor/example/example_0901/README.md), [B13](../../../functional_block_analog_capacitor/example/example_0902/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D1 · MBRA140 | [B14](../../../functional_block_analog_diode/example/example_0590/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 3 × 10k · 240 + 1 more | [B15](../../../functional_block_analog_rail_bias/example/example_1027/README.md), [B16](../../../functional_block_analog_rail_bias/example/example_1028/README.md), [B17](../../../functional_block_analog_rail_bias/example/example_2030/README.md), [B18](../../../functional_block_analog_rail_bias/example/example_1973/README.md), [B19](../../../functional_block_analog_rail_bias/example/example_1974/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | 2 × 1k · 2 × 27 | [B20](../../../functional_block_analog_resistor/example/example_1302/README.md), [B21](../../../functional_block_analog_resistor/example/example_1303/README.md), [B22](../../../functional_block_analog_resistor/example/example_0619/README.md), [B23](../../../functional_block_analog_resistor/example/example_0620/README.md) |
| [Transistor](../../../../navigation/functional_block/analog/transistor/README.md) | 1A/60V/500mΩ · 2N7002PW | [B24](../../../functional_block_analog_transistor/example/example_0343/README.md), [B25](../../../functional_block_analog_transistor/example/example_0183/README.md) |
| [Crystal](../../../../navigation/functional_block/clock/crystal/README.md) | Y1 · 16MHz | [B26](../../../functional_block_clock_crystal/example/example_0185/README.md) |
| [Usb uart](../../../../navigation/functional_block/communication/usb_uart/ft231/README.md) | U1 · FT231XS | [B27](../../../functional_block_communication_usb_uart_ft231/example/example_0003/README.md) |
| [I²C header](../../../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | JP13 · 6 pads · 2.54 mm | [B28](../../../functional_block_connector_header/example/example_2894/README.md) |
| [ISP header](../../../../navigation/functional_block/connector/isp/header/2_54_mm/dual_row/README.md) | J2 · 2 × 3 · 2.54 mm | [B29](../../../functional_block_connector_header/example/example_1586/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | 8 pads · 2.54 mm · 10 pads · 2.54 mm | [B30](../../../functional_block_connector_header/example/example_2895/README.md), [B32](../../../functional_block_connector_header_arduino/example/example_0013/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | JP10 · 8 pads · 2.54 mm | [B31](../../../functional_block_connector_header/example/example_2896/README.md) |
| [Barrel](../../../../navigation/functional_block/connector/power/barrel/README.md) | J3 · POWER_JACKSUPER_BOMB_DIGITY | [B33](../../../functional_block_connector_power_barrel/example/example_0013/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | JP12 · USB-MINIB-5PIN | [B34](../../../functional_block_connector_usb/example/example_0212/README.md) |
| [VUSB rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C10 · 0.1uF | [B35](../../../functional_block_power_supply_bypass/example/example_1402/README.md) |
| [3.3V_F rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C14 · 0.1uF | [B36](../../../functional_block_power_supply_bypass/example/example_1404/README.md) |
| [5V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C4 · 0.1uF | [B37](../../../functional_block_power_supply_bypass/example/example_1421/README.md) |
| [VIN rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C5 · 47uF | [B38](../../../functional_block_power_supply_bypass/example/example_1406/README.md) |
| [Reset](../../../../navigation/functional_block/programming/reset/README.md) | S1 · RESET | [B39](../../../functional_block_programming_reset/example/example_0120/README.md) |
| [Reset bias](../../../../navigation/functional_block/programming/reset_bias/README.md) | R3 · 10k | [B40](../../../functional_block_programming_reset_bias/example/example_0096/README.md) |
| [Overcurrent](../../../../navigation/functional_block/protection/overcurrent/README.md) | F1 · 6V/0.5A | [B41](../../../functional_block_protection_overcurrent/example/example_0082/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | 6 × TP-3x5 | [B42](../../../functional_block_test_contact/example/example_1133/README.md), [B43](../../../functional_block_test_contact/example/example_1134/README.md), [B44](../../../functional_block_test_contact/example/example_1135/README.md), [B45](../../../functional_block_test_contact/example/example_1136/README.md), [B46](../../../functional_block_test_contact/example/example_1137/README.md), [B47](../../../functional_block_test_contact/example/example_1138/README.md) |
<!-- pattern-examples:end -->
