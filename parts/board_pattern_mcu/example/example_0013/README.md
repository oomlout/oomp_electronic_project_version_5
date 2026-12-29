<!-- pattern-examples:start -->
# Red Board Artemis · example_0013

[board_pattern_mcu](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_red_board_artemis_red_board_artemis_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=738ab1)

[<img src="../../../oomp_project_github_sparkfun_red_board_artemis_red_board_artemis_current/oomp_normalized/presentation/module_square.svg" width="540" alt="738ab1 modules">](../../../oomp_project_github_sparkfun_red_board_artemis_red_board_artemis_current/README.md#inside-the-board)

Source · sparkfun · 738ab1 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_red_board_artemis_red_board_artemis_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [I²C · JST](../../../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | J4 · 4 pads · 1 mm | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0102/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | BLUE · GREEN + 1 more | [B2](../../../functional_block_indicator_activity/example/example_0615/README.md), [B3](../../../functional_block_indicator_activity/example/example_0616/README.md), [B5](../../../functional_block_indicator_activity/example/example_0617/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | LED2 · GREEN | [B4](../../../functional_block_indicator_status_power/example/example_0250/README.md) |
| [Module](../../../../navigation/functional_block/controller/module/artemis/README.md) | U1 · ARTEMIS_MODULESMD | [B6](../../../functional_block_controller_module_artemis/example/example_0006/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/README.md) | IC3 · LM1117 | [B7](../../../functional_block_power_supply_linear_regulator/example/example_0116/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112/README.md) | U3 · AP2112-3.3V<br>Input bypass C3 · Output bypass C16 · Output bypass C6 | [B8](../../../functional_block_power_supply_linear_regulator_ap2112/example/example_0052/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 3 × 0.1uF · 2 × 15pF + 3 more | [B9](../../../functional_block_analog_capacitor/example/example_1198/README.md), [B10](../../../functional_block_analog_capacitor/example/example_1684/README.md), [B11](../../../functional_block_analog_capacitor/example/example_1199/README.md), [B12](../../../functional_block_analog_capacitor/example/example_1686/README.md), [B13](../../../functional_block_analog_capacitor/example/example_1687/README.md), [B14](../../../functional_block_analog_capacitor/example/example_1200/README.md), [B15](../../../functional_block_analog_capacitor/example/example_1201/README.md), [B16](../../../functional_block_analog_capacitor/example/example_1202/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | 1A/40V/500mV · 3A/10V/280mV | [B17](../../../functional_block_analog_diode/example/example_0584/README.md), [B18](../../../functional_block_analog_diode/example/example_0433/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2 × 5.1k ·   + 4 more | [B19](../../../functional_block_analog_rail_bias/example/example_1423/README.md), [B20](../../../functional_block_analog_rail_bias/example/example_2030/README.md), [B21](../../../functional_block_analog_rail_bias/example/example_1424/README.md), [B22](../../../functional_block_analog_rail_bias/example/example_1973/README.md), [B23](../../../functional_block_analog_rail_bias/example/example_1553/README.md), [B24](../../../functional_block_analog_rail_bias/example/example_1554/README.md), [B25](../../../functional_block_analog_rail_bias/example/example_1974/README.md) |
| [Transistor](../../../../navigation/functional_block/analog/transistor/README.md) | Q1 · 2.5A/30V/105mΩ | [B26](../../../functional_block_analog_transistor/example/example_0235/README.md) |
| [Microphone](../../../../navigation/functional_block/audio/microphone/README.md) | E1 · SPH0641LM4H-1 | [B27](../../../functional_block_audio_microphone/example/example_0022/README.md) |
| [Coin cell](../../../../navigation/functional_block/battery/coin_cell/README.md) | BT1 · CR2032 | [B28](../../../functional_block_battery_coin_cell/example/example_0027/README.md) |
| [Crystal](../../../../navigation/functional_block/clock/crystal/README.md) | Y1 · 32.768kHz | [B29](../../../functional_block_clock_crystal/example/example_0126/README.md) |
| [Usb uart](../../../../navigation/functional_block/communication/usb_uart/ch340/README.md) | U5 · CH340C<br>Local bypass C18 (inferred) | [B30](../../../functional_block_communication_usb_uart_ch340/example/example_0021/README.md), [B49](../../../functional_block_power_supply_bypass/example/example_1051/README.md) |
| [Ground link](../../../../navigation/functional_block/configuration/ground_link/README.md) | JP16 · JUMPER-SMT_2_NC_TRACE_SILK | [B31](../../../functional_block_configuration_ground_link/example/example_0004/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | JUMPER-SMT_2_NO_SILK · MEAS | [B32](../../../functional_block_configuration_strap/example/example_1028/README.md), [B33](../../../functional_block_configuration_strap/example/example_0739/README.md) |
| [Contact](../../../../navigation/functional_block/connector/contact/README.md) | JP14 · USB_SOLDER_PADS | [B34](../../../functional_block_connector_contact/example/example_0434/README.md) |
| [Power header](../../../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | J1 · 2 pads · 2.54 mm | [B35](../../../functional_block_connector_header/example/example_2082/README.md) |
| [UART header](../../../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | J7 · 2 pads · 2.54 mm | [B36](../../../functional_block_connector_header/example/example_2083/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | 8 pads · 2.54 mm · 10 pads · 2.54 mm | [B37](../../../functional_block_connector_header/example/example_2084/README.md), [B44](../../../functional_block_connector_header_arduino/example/example_0016/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/README.md) | JP10 · 16 pads | [B38](../../../functional_block_connector_header/example/example_2085/README.md) |
| [SWD header](../../../../navigation/functional_block/connector/swd/header/1_27_mm/dual_row/README.md) | J2 · 2 × 5 · 1.27 mm | [B39](../../../functional_block_connector_header/example/example_2086/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/README.md) | JP11 · 16 pads | [B40](../../../functional_block_connector_header/example/example_2087/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | 2 × 6 pads · 2.54 mm | [B41](../../../functional_block_connector_header/example/example_2088/README.md), [B42](../../../functional_block_connector_header/example/example_2089/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | JP15 · 8 pads · 2.54 mm | [B43](../../../functional_block_connector_header/example/example_2090/README.md) |
| [Barrel](../../../../navigation/functional_block/connector/power/barrel/README.md) | J3 · POWER_JACKTOE | [B45](../../../functional_block_connector_power_barrel/example/example_0011/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | J5 · USB-C | [B46](../../../functional_block_connector_usb/example/example_0276/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | S1 · MOMENTARY-SWITCH-SPST-SMD-5.2-TALL-REDUNDANT | [B47](../../../functional_block_input_switch/example/example_0555/README.md) |
| [VUSB rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C10 · 0.1uF | [B48](../../../functional_block_power_supply_bypass/example/example_1402/README.md) |
| [VDD rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 2 × 0.1uF · 1.0uF + 1 more | [B50](../../../functional_block_power_supply_bypass/example/example_1151/README.md), [B51](../../../functional_block_power_supply_bypass/example/example_1152/README.md), [B53](../../../functional_block_power_supply_bypass/example/example_1160/README.md), [B54](../../../functional_block_power_supply_bypass/example/example_1153/README.md) |
| [5V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C4 · 0.1uF | [B52](../../../functional_block_power_supply_bypass/example/example_1421/README.md) |
| [VIN rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C5 · 47uF | [B55](../../../functional_block_power_supply_bypass/example/example_1406/README.md) |
| [Reset bias](../../../../navigation/functional_block/programming/reset_bias/README.md) | R3 · 100k | [B56](../../../functional_block_programming_reset_bias/example/example_0122/README.md) |
| [Overcurrent](../../../../navigation/functional_block/protection/overcurrent/README.md) | F2 · 6V/2A | [B57](../../../functional_block_protection_overcurrent/example/example_0078/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | 11 × TEST-POINT3X5 | [B58](../../../functional_block_test_contact/example/example_0766/README.md), [B59](../../../functional_block_test_contact/example/example_0767/README.md), [B60](../../../functional_block_test_contact/example/example_0768/README.md), [B61](../../../functional_block_test_contact/example/example_0769/README.md), [B62](../../../functional_block_test_contact/example/example_0770/README.md), [B63](../../../functional_block_test_contact/example/example_0771/README.md), [B64](../../../functional_block_test_contact/example/example_0772/README.md), [B65](../../../functional_block_test_contact/example/example_0773/README.md), [B66](../../../functional_block_test_contact/example/example_0774/README.md), [B67](../../../functional_block_test_contact/example/example_0775/README.md), [B68](../../../functional_block_test_contact/example/example_0776/README.md) |
<!-- pattern-examples:end -->
