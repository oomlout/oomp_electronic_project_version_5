<!-- pattern-examples:start -->
# Red Board Artemis Nano · example_0008

[board_pattern_mcu](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_red_board_artemis_nano_red_board_artemis_nano_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3547f8)

[<img src="../../../oomp_project_github_sparkfun_red_board_artemis_nano_red_board_artemis_nano_current/oomp_normalized/presentation/module_square.svg" width="540" alt="3547f8 modules">](../../../oomp_project_github_sparkfun_red_board_artemis_nano_red_board_artemis_nano_current/README.md#inside-the-board)

Source · sparkfun · 3547f8 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_red_board_artemis_nano_red_board_artemis_nano_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Crystal](../../../../navigation/functional_block/clock/crystal/README.md) | Y2 · 32.768kHz | [B1](../../../functional_block_clock_crystal/example/example_0081/README.md) |
| [I²C · JST](../../../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | J3 · 4 pads · 1 mm | [B2](../../../functional_block_connector_i2c_qwiic/example/example_0018/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | 2 × Yellow · BLUE + 1 more | [B3](../../../functional_block_indicator_activity/example/example_0371/README.md), [B4](../../../functional_block_indicator_activity/example/example_0372/README.md), [B6](../../../functional_block_indicator_activity/example/example_0373/README.md), [B7](../../../functional_block_indicator_activity/example/example_0374/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D6 · RED | [B5](../../../functional_block_indicator_status_power/example/example_0300/README.md) |
| [Module](../../../../navigation/functional_block/controller/module/artemis/README.md) | U1 · ARTEMIS_MODULESMD | [B8](../../../functional_block_controller_module_artemis/example/example_0001/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) | U3 · 3.3V<br>Input bypass C8 · Output bypass C9 | [B9](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0074/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 2 × 0.1uF · 2 × 4.7uF + 1 more | [B10](../../../functional_block_analog_capacitor/example/example_0800/README.md), [B11](../../../functional_block_analog_capacitor/example/example_0801/README.md), [B12](../../../functional_block_analog_capacitor/example/example_0802/README.md), [B13](../../../functional_block_analog_capacitor/example/example_1404/README.md), [B14](../../../functional_block_analog_capacitor/example/example_1437/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | 2 × 1A/23V/620mV | [B15](../../../functional_block_analog_diode/example/example_0352/README.md), [B16](../../../functional_block_analog_diode/example/example_0586/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2 × 5.1k · 10k + 3 more | [B17](../../../functional_block_analog_rail_bias/example/example_0886/README.md), [B18](../../../functional_block_analog_rail_bias/example/example_0887/README.md), [B19](../../../functional_block_analog_rail_bias/example/example_1424/README.md), [B20](../../../functional_block_analog_rail_bias/example/example_1553/README.md), [B21](../../../functional_block_analog_rail_bias/example/example_1554/README.md), [B22](../../../functional_block_analog_rail_bias/example/example_1091/README.md) |
| [Microphone](../../../../navigation/functional_block/audio/microphone/README.md) | E1 · SPH0641LM4H | [B23](../../../functional_block_audio_microphone/example/example_0019/README.md) |
| [Charger](../../../../navigation/functional_block/battery/charger/README.md) | U2 · MCP73831 | [B24](../../../functional_block_battery_charger/example/example_0029/README.md) |
| [Usb uart](../../../../navigation/functional_block/communication/usb_uart/ch340/README.md) | U6 · CH340E_MSOP10<br>Local bypass C17 (inferred) | [B25](../../../functional_block_communication_usb_uart_ch340/example/example_0008/README.md), [B39](../../../functional_block_power_supply_bypass/example/example_1191/README.md) |
| [Power · JST](../../../../navigation/functional_block/connector/power/jst/2_mm/README.md) | J1 · 2 pads · 2 mm | [B26](../../../functional_block_connector_battery/example/example_0043/README.md) |
| [Power header](../../../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | J12 · 2 pads · 2.54 mm | [B27](../../../functional_block_connector_header/example/example_2144/README.md) |
| [Return only header](../../../../navigation/functional_block/connector/ground/header/2_54_mm/README.md) | 2 pads · 2.54 mm · 7 pads · 2.54 mm + 1 more | [B28](../../../functional_block_connector_header/example/example_2145/README.md), [B32](../../../functional_block_connector_header/example/example_2148/README.md), [B33](../../../functional_block_connector_header/example/example_2149/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | J4 · 2 pads · 2.54 mm | [B29](../../../functional_block_connector_header/example/example_1663/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | J5 · 2 pads · 2.54 mm | [B30](../../../functional_block_connector_header/example/example_1402/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | 7 pads · 2.54 mm · 12 pads · 2.54 mm | [B31](../../../functional_block_connector_header/example/example_1403/README.md), [B34](../../../functional_block_connector_header/example/example_1404/README.md) |
| [SWD header](../../../../navigation/functional_block/connector/swd/header/1_27_mm/dual_row/README.md) | J11 · 2 × 5 · 1.27 mm | [B35](../../../functional_block_connector_header_swd/example/example_0017/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | J10 · USB Female Type C Connector | [B36](../../../functional_block_connector_usb/example/example_0222/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 2 × 0.1uF | [B37](../../../functional_block_power_supply_bypass/example/example_1223/README.md), [B38](../../../functional_block_power_supply_bypass/example/example_1051/README.md) |
| [Reset](../../../../navigation/functional_block/programming/reset/README.md) | S1 · RESET | [B40](../../../functional_block_programming_reset/example/example_0107/README.md) |
| [Reset bias](../../../../navigation/functional_block/programming/reset_bias/README.md) | R14 · 100k | [B41](../../../functional_block_programming_reset_bias/example/example_0082/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | 6 × TEST-POINT3X5 | [B42](../../../functional_block_test_contact/example/example_0766/README.md), [B43](../../../functional_block_test_contact/example/example_0771/README.md), [B44](../../../functional_block_test_contact/example/example_0649/README.md), [B45](../../../functional_block_test_contact/example/example_0650/README.md), [B46](../../../functional_block_test_contact/example/example_0773/README.md), [B47](../../../functional_block_test_contact/example/example_0774/README.md) |
<!-- pattern-examples:end -->
