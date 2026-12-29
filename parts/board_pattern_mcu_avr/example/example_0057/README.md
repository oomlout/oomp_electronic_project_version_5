<!-- pattern-examples:start -->
# Red Board · example_0057

[board_pattern_mcu_avr](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_red_board_edge_red_board_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d)

[<img src="../../../oomp_project_github_sparkfun_red_board_edge_red_board_current/oomp_normalized/presentation/module_square.svg" width="540" alt="ef4e7d modules">](../../../oomp_project_github_sparkfun_red_board_edge_red_board_current/README.md#inside-the-board)

Source · sparkfun · ef4e7d · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_red_board_edge_red_board_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/lm1117/README.md) | IC3 · LM1117 | [B1](../../../functional_block_power_supply_linear_regulator_lm1117/example/example_0001/README.md) |
| [MOSFET](../../../../navigation/functional_block/level_translation/mosfet/README.md) | Q2 · 2N7002PW | [B2](../../../functional_block_level_translation_mosfet/example/example_0006/README.md) |
| [Usb filter](../../../../navigation/functional_block/communication/usb_filter/README.md) | JP12 · USB-MINIB-5PIN | [B3](../../../functional_block_communication_usb_filter/example/example_0017/README.md) |
| [Reset](../../../../navigation/functional_block/programming/reset/README.md) | S1 · RESET | [B4](../../../functional_block_programming_reset/example/example_0214/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | Blue · Red + 1 more | [B5](../../../functional_block_indicator_activity/example/example_0931/README.md), [B7](../../../functional_block_indicator_activity/example/example_0932/README.md), [B8](../../../functional_block_indicator_activity/example/example_0933/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | LED2 · Green | [B6](../../../functional_block_indicator_status_power/example/example_0348/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/atmega328/README.md) | U4 · ATMEGA328P_TQFP<br>Local bypass C2 | [B9](../../../functional_block_controller_microcontroller_atmega328/example/example_0044/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/mic5205/README.md) | U2 · MIC5205<br>Input bypass C3 · Output bypass C6 · Output bypass C7 | [B10](../../../functional_block_power_supply_linear_regulator_mic5205/example/example_0018/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D1 · MBRA140 | [B11](../../../functional_block_analog_diode/example/example_0590/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | R4 · 10k | [B12](../../../functional_block_analog_rail_bias/example/example_2030/README.md) |
| [Reference filter](../../../../navigation/functional_block/analog/reference_filter/README.md) | C1 · 0.1uF | [B13](../../../functional_block_analog_reference_filter/example/example_0025/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | 2 × 1k | [B14](../../../functional_block_analog_resistor/example/example_1302/README.md), [B15](../../../functional_block_analog_resistor/example/example_1303/README.md) |
| [Transistor](../../../../navigation/functional_block/analog/transistor/README.md) | Q1 · 1A/60V/500mΩ | [B16](../../../functional_block_analog_transistor/example/example_0343/README.md) |
| [Resonator](../../../../navigation/functional_block/clock/resonator/README.md) | Y1 · 16MHz | [B17](../../../functional_block_clock_resonator/example/example_0040/README.md) |
| [Usb uart](../../../../navigation/functional_block/communication/usb_uart/ft231/README.md) | U1 · FT231XS<br>Local bypass C12 (inferred) | [B18](../../../functional_block_communication_usb_uart_ft231/example/example_0013/README.md), [B25](../../../functional_block_power_supply_bypass/example/example_1403/README.md) |
| [I²C header](../../../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | JP13 · 6 pads · 2.54 mm | [B19](../../../functional_block_connector_header/example/example_2894/README.md) |
| [UART header](../../../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | JP11 · 8 pads · 2.54 mm | [B20](../../../functional_block_connector_header/example/example_2895/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | JP10 · 8 pads · 2.54 mm | [B21](../../../functional_block_connector_header/example/example_2896/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | JP2 · 10 pads · 2.54 mm | [B22](../../../functional_block_connector_header/example/example_2897/README.md) |
| [Power](../../../../navigation/functional_block/connector/power/README.md) | J3 · POWER_JACKSUPER_BOMB_DIGITY | [B23](../../../functional_block_connector_power/example/example_0036/README.md) |
| [VUSB rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C10 · 0.1uF | [B24](../../../functional_block_power_supply_bypass/example/example_1402/README.md) |
| [3.3V_F rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C14 · 0.1uF | [B26](../../../functional_block_power_supply_bypass/example/example_1404/README.md) |
| [5V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C4 · 0.1uF | [B27](../../../functional_block_power_supply_bypass/example/example_1421/README.md) |
| [USBVCC rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C15 · 10uF | [B28](../../../functional_block_power_supply_bypass/example/example_1405/README.md) |
| [VIN rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C5 · 47uF | [B29](../../../functional_block_power_supply_bypass/example/example_1406/README.md) |
| [Isp](../../../../navigation/functional_block/programming/isp/README.md) | J2 · ICSP | [B30](../../../functional_block_programming_isp/example/example_0029/README.md) |
| [Overcurrent](../../../../navigation/functional_block/protection/overcurrent/README.md) | F1 · 6V/0.5A | [B31](../../../functional_block_protection_overcurrent/example/example_0082/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | 23 × VPDEV0 · 6 × TP-3x5 | [B32](../../../functional_block_test_contact/example/example_1133/README.md), [B33](../../../functional_block_test_contact/example/example_1134/README.md), [B34](../../../functional_block_test_contact/example/example_1135/README.md), [B35](../../../functional_block_test_contact/example/example_1136/README.md), [B36](../../../functional_block_test_contact/example/example_1137/README.md), [B37](../../../functional_block_test_contact/example/example_1138/README.md), [B38](../../../functional_block_test_contact/example/example_1139/README.md), [B39](../../../functional_block_test_contact/example/example_1139/README.md), [B40](../../../functional_block_test_contact/example/example_1140/README.md), [B41](../../../functional_block_test_contact/example/example_1140/README.md), [B42](../../../functional_block_test_contact/example/example_1140/README.md), [B43](../../../functional_block_test_contact/example/example_1140/README.md), [B44](../../../functional_block_test_contact/example/example_1140/README.md), [B45](../../../functional_block_test_contact/example/example_1140/README.md), [B46](../../../functional_block_test_contact/example/example_1140/README.md), [B47](../../../functional_block_test_contact/example/example_1140/README.md), [B48](../../../functional_block_test_contact/example/example_1140/README.md), [B49](../../../functional_block_test_contact/example/example_1140/README.md), [B50](../../../functional_block_test_contact/example/example_1139/README.md), [B51](../../../functional_block_test_contact/example/example_1140/README.md), [B52](../../../functional_block_test_contact/example/example_1140/README.md), [B53](../../../functional_block_test_contact/example/example_1140/README.md), [B54](../../../functional_block_test_contact/example/example_1139/README.md), [B55](../../../functional_block_test_contact/example/example_1140/README.md), [B56](../../../functional_block_test_contact/example/example_1140/README.md), [B57](../../../functional_block_test_contact/example/example_1140/README.md), [B58](../../../functional_block_test_contact/example/example_1140/README.md), [B59](../../../functional_block_test_contact/example/example_1140/README.md), [B60](../../../functional_block_test_contact/example/example_1140/README.md) |
<!-- pattern-examples:end -->
