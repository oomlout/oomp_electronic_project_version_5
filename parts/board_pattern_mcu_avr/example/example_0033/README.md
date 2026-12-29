<!-- pattern-examples:start -->
# Red Board Plus · example_0033

[board_pattern_mcu_avr](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_red_board_plus_red_board_plus_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=789ec8)

[<img src="../../../oomp_project_github_sparkfun_red_board_plus_red_board_plus_current/oomp_normalized/presentation/module_square.svg" width="540" alt="789ec8 modules">](../../../oomp_project_github_sparkfun_red_board_plus_red_board_plus_current/README.md#inside-the-board)

Source · sparkfun · 789ec8 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_red_board_plus_red_board_plus_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [I²C · JST](../../../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | J4 · 4 pads · 1 mm | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0177/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | Blue · GREEN + 1 more | [B2](../../../functional_block_indicator_activity/example/example_0639/README.md), [B3](../../../functional_block_indicator_activity/example/example_0640/README.md), [B5](../../../functional_block_indicator_activity/example/example_0641/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | LED2 · GREEN | [B4](../../../functional_block_indicator_status_power/example/example_0260/README.md) |
| [Bus channel](../../../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) | 2 × 310mA/60V/1.6Ω | [B6](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0089/README.md), [B7](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0090/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/atmega328/README.md) | U4 · ATMEGA328P_TQFP<br>Local bypass C2 | [B8](../../../functional_block_controller_microcontroller_atmega328/example/example_0029/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/README.md) | IC3 · LM1117 | [B9](../../../functional_block_power_supply_linear_regulator/example/example_0082/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) | U3 · 3.3V<br>Input bypass C3 · Output bypass C16 · Output bypass C6 | [B10](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0105/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 3 × 0.1uF · 2 × 10pF + 2 more | [B11](../../../functional_block_analog_capacitor/example/example_1683/README.md), [B12](../../../functional_block_analog_capacitor/example/example_1684/README.md), [B13](../../../functional_block_analog_capacitor/example/example_1227/README.md), [B14](../../../functional_block_analog_capacitor/example/example_1228/README.md), [B15](../../../functional_block_analog_capacitor/example/example_1229/README.md), [B16](../../../functional_block_analog_capacitor/example/example_1230/README.md), [B17](../../../functional_block_analog_capacitor/example/example_1687/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D1 · 1A/40V/500mV | [B18](../../../functional_block_analog_diode/example/example_0584/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2 × 2.2k · 2 × 5.1k + 3 more | [B19](../../../functional_block_analog_rail_bias/example/example_2030/README.md), [B20](../../../functional_block_analog_rail_bias/example/example_1455/README.md), [B21](../../../functional_block_analog_rail_bias/example/example_1456/README.md), [B22](../../../functional_block_analog_rail_bias/example/example_1457/README.md), [B23](../../../functional_block_analog_rail_bias/example/example_1553/README.md), [B24](../../../functional_block_analog_rail_bias/example/example_1554/README.md), [B25](../../../functional_block_analog_rail_bias/example/example_1458/README.md) |
| [Transistor](../../../../navigation/functional_block/analog/transistor/README.md) | Q1 · 20V/4.2A/52mΩ/1.4W | [B26](../../../functional_block_analog_transistor/example/example_0248/README.md) |
| [Crystal](../../../../navigation/functional_block/clock/crystal/README.md) | 12MHz · 16MHz | [B27](../../../functional_block_clock_crystal/example/example_0129/README.md), [B28](../../../functional_block_clock_crystal/example/example_0130/README.md) |
| [Usb uart](../../../../navigation/functional_block/communication/usb_uart/ch340/README.md) | U1 · CH340G | [B29](../../../functional_block_communication_usb_uart_ch340/example/example_0022/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | 2 × JUMPER-SMT_2_NC_TRACE_SILK · JUMPER-SMT_2_NO_SILK | [B30](../../../functional_block_configuration_strap/example/example_0757/README.md), [B31](../../../functional_block_configuration_strap/example/example_0758/README.md), [B32](../../../functional_block_configuration_strap/example/example_1028/README.md) |
| [Contact](../../../../navigation/functional_block/connector/contact/README.md) | JP14 · USB_SOLDER_PADS | [B33](../../../functional_block_connector_contact/example/example_0434/README.md) |
| [ISP header](../../../../navigation/functional_block/connector/isp/header/2_54_mm/dual_row/README.md) | J2 · 2 × 3 · 2.54 mm | [B34](../../../functional_block_connector_header/example/example_2151/README.md) |
| [I²C header](../../../../navigation/functional_block/connector/i2c/header/README.md) | JP13 · 6 pads | [B35](../../../functional_block_connector_header_arduino/example/example_0017/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | 2 × 8 pads · 2.54 mm | [B36](../../../functional_block_connector_header_arduino/example/example_0018/README.md), [B40](../../../functional_block_connector_header_arduino/example/example_0022/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | 2 × 10 pads · 2.54 mm · 2 × 8 pads · 2.54 mm | [B37](../../../functional_block_connector_header_arduino/example/example_0019/README.md), [B39](../../../functional_block_connector_header_arduino/example/example_0021/README.md), [B42](../../../functional_block_connector_header_arduino/example/example_0024/README.md), [B43](../../../functional_block_connector_header_arduino/example/example_0025/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | J1 · 2 pads · 2.54 mm | [B38](../../../functional_block_connector_header_arduino/example/example_0020/README.md) |
| [I²C header](../../../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | JP18 · 6 pads · 2.54 mm | [B41](../../../functional_block_connector_header_arduino/example/example_0023/README.md) |
| [Barrel](../../../../navigation/functional_block/connector/power/barrel/README.md) | J3 · 5.5x2.1mm Barrel | [B44](../../../functional_block_connector_power_barrel/example/example_0012/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | J5 · USB Female Type C Connector | [B45](../../../functional_block_connector_usb/example/example_0280/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | SWITCH-DPDT-SMD-AYZ0202 · Tall Switch | [B46](../../../functional_block_input_switch/example/example_0698/README.md), [B47](../../../functional_block_input_switch/example/example_0571/README.md) |
| [VUSB rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C10 · 0.1uF | [B48](../../../functional_block_power_supply_bypass/example/example_1402/README.md) |
| [VCC rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C18 · 0.1uF | [B49](../../../functional_block_power_supply_bypass/example/example_1213/README.md) |
| [5V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C4 · 0.1uF | [B50](../../../functional_block_power_supply_bypass/example/example_1421/README.md) |
| [VIN rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C5 · 47uF | [B51](../../../functional_block_power_supply_bypass/example/example_1406/README.md) |
| [Reset bias](../../../../navigation/functional_block/programming/reset_bias/README.md) | R3 · 10k | [B52](../../../functional_block_programming_reset_bias/example/example_0123/README.md) |
| [Overcurrent](../../../../navigation/functional_block/protection/overcurrent/README.md) | F2 · 6V/2A | [B53](../../../functional_block_protection_overcurrent/example/example_0078/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | 6 × TP-3x5 | [B54](../../../functional_block_test_contact/example/example_1119/README.md), [B55](../../../functional_block_test_contact/example/example_0777/README.md), [B56](../../../functional_block_test_contact/example/example_1135/README.md), [B57](../../../functional_block_test_contact/example/example_0778/README.md), [B58](../../../functional_block_test_contact/example/example_0779/README.md), [B59](../../../functional_block_test_contact/example/example_0780/README.md) |
<!-- pattern-examples:end -->
