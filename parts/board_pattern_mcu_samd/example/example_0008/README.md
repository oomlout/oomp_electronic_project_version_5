<!-- pattern-examples:start -->
# Red Board Turbo · example_0008

[board_pattern_mcu_samd](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_red_board_turbo_red_board_turbo_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=639bac)

[<img src="../../../oomp_project_github_sparkfun_red_board_turbo_red_board_turbo_current/oomp_normalized/presentation/module_square.svg" width="540" alt="639bac modules">](../../../oomp_project_github_sparkfun_red_board_turbo_red_board_turbo_current/README.md#inside-the-board)

Source · sparkfun · 639bac · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_red_board_turbo_red_board_turbo_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Qwiic · I²C](../../../../navigation/functional_block/connector/i2c/qwiic/README.md) | J2 · QWIIC_CONNECTORJS-1MM | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0093/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | 2 × Yellow · BLUE + 1 more | [B2](../../../functional_block_indicator_activity/example/example_0580/README.md), [B3](../../../functional_block_indicator_activity/example/example_0581/README.md), [B5](../../../functional_block_indicator_activity/example/example_0582/README.md), [B6](../../../functional_block_indicator_activity/example/example_0583/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D3 · RED | [B4](../../../functional_block_indicator_status_power/example/example_0238/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/atsamd21ga/README.md) | U4 · ATSAMD21G-A<br>Local bypass C11 · Local bypass C12 · Local bypass C8 | [B7](../../../functional_block_controller_microcontroller_atsamd21ga/example/example_0002/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) | U3 · 3.3V<br>Input bypass C3 · Output bypass C5 | [B8](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0099/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 2 × 0.1uF · 2 × 15pF | [B9](../../../functional_block_analog_capacitor/example/example_1114/README.md), [B10](../../../functional_block_analog_capacitor/example/example_1115/README.md), [B11](../../../functional_block_analog_capacitor/example/example_1116/README.md), [B12](../../../functional_block_analog_capacitor/example/example_1117/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D1 · BAT20J | [B13](../../../functional_block_analog_diode/example/example_0424/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2 × 100k · 3.9K + 2 more | [B14](../../../functional_block_analog_rail_bias/example/example_1320/README.md), [B15](../../../functional_block_analog_rail_bias/example/example_1321/README.md), [B16](../../../functional_block_analog_rail_bias/example/example_1322/README.md), [B17](../../../functional_block_analog_rail_bias/example/example_1323/README.md), [B18](../../../functional_block_analog_rail_bias/example/example_1324/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | R2 · 330 | [B19](../../../functional_block_analog_resistor/example/example_0777/README.md) |
| [Transistor](../../../../navigation/functional_block/analog/transistor/README.md) | 2.5A/30V · 2N7002PW | [B20](../../../functional_block_analog_transistor/example/example_0228/README.md), [B21](../../../functional_block_analog_transistor/example/example_0229/README.md) |
| [Charger](../../../../navigation/functional_block/battery/charger/README.md) | U1 · MCP73831<br>Local bypass C2 (inferred) | [B22](../../../functional_block_battery_charger/example/example_0041/README.md), [B36](../../../functional_block_power_supply_bypass/example/example_1017/README.md) |
| [Crystal](../../../../navigation/functional_block/clock/crystal/README.md) | Y1 · 32.768kHz | [B23](../../../functional_block_clock_crystal/example/example_0116/README.md) |
| [Arduino shield](../../../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/multi_bank/README.md) | JP7 · 38 pads · 2.54 mm | [B24](../../../functional_block_connector_arduino/example/example_0042/README.md) |
| [Contact](../../../../navigation/functional_block/connector/contact/README.md) | JP3 · POWER_JACKPTH | [B25](../../../functional_block_connector_contact/example/example_0186/README.md) |
| [SWD header](../../../../navigation/functional_block/connector/swd/header/1_27_mm/dual_row/README.md) | JP6 · 2 × 5 · 1.27 mm | [B26](../../../functional_block_connector_header/example/example_1985/README.md) |
| [Power · JST](../../../../navigation/functional_block/connector/power/jst/2_mm/README.md) | J1 · 2 pads · 2 mm | [B27](../../../functional_block_connector_jst/example/example_0100/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | J3 · USB_MICRO-B_HALF_PTH_MILL | [B28](../../../functional_block_connector_usb/example/example_0263/README.md) |
| [Status](../../../../navigation/functional_block/indicator/status/README.md) | D7 · WS2812B | [B29](../../../functional_block_indicator_status/example/example_0390/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | S1 · MOMENTARY-SWITCH-SPST-SMD-5.2-TALL-REDUNDANT | [B30](../../../functional_block_input_switch/example/example_0535/README.md) |
| [Buffer](../../../../navigation/functional_block/logic/buffer/README.md) | U2 · 74AHC1G125 | [B31](../../../functional_block_logic_buffer/example/example_0028/README.md) |
| [Flash](../../../../navigation/functional_block/memory/flash/README.md) | U5 · W25Q32FV<br>Local bypass C13 (inferred) | [B32](../../../functional_block_memory_flash/example/example_0060/README.md), [B33](../../../functional_block_power_supply_bypass/example/example_1169/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C14 · 0.1uF | [B34](../../../functional_block_power_supply_bypass/example/example_1169/README.md) |
| [VUSB rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C1 · 2.2UF | [B35](../../../functional_block_power_supply_bypass/example/example_1114/README.md) |
| [VIN rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C4 · 4.7uF | [B37](../../../functional_block_power_supply_bypass/example/example_1016/README.md) |
| [Inductor](../../../../navigation/functional_block/power_supply/inductor/README.md) | L1 · FB - 30Ohm | [B38](../../../functional_block_power_supply_inductor/example/example_0054/README.md) |
| [Reset bias](../../../../navigation/functional_block/programming/reset_bias/README.md) | R11 · 10K | [B39](../../../functional_block_programming_reset_bias/example/example_0103/README.md) |
| [Overcurrent](../../../../navigation/functional_block/protection/overcurrent/README.md) | F1 · 500mA | [B40](../../../functional_block_protection_overcurrent/example/example_0043/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | TP1 · TEST-POINTTP_15TH_THRU | [B41](../../../functional_block_test_contact/example/example_0740/README.md) |
<!-- pattern-examples:end -->
