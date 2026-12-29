<!-- pattern-examples:start -->
# sparkfun samd21 pro breakout · example_0013

[board_pattern_mcu_samd](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_samd21_dev_breakout_sparkfun_samd21_pro_breakout_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=941068)

[<img src="../../../oomp_project_github_sparkfun_samd21_dev_breakout_sparkfun_samd21_pro_breakout_current/oomp_normalized/presentation/module_square.svg" width="540" alt="941068 modules">](../../../oomp_project_github_sparkfun_samd21_dev_breakout_sparkfun_samd21_pro_breakout_current/README.md#inside-the-board)

Source · sparkfun · 941068 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_samd21_dev_breakout_sparkfun_samd21_pro_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Charger](../../../../navigation/functional_block/battery/charger/README.md) | U1 · MCP73831<br>Local bypass C2 (inferred) | [B1](../../../functional_block_battery_charger/example/example_0049/README.md), [B32](../../../functional_block_power_supply_bypass/example/example_1017/README.md) |
| [Crystal](../../../../navigation/functional_block/clock/crystal/README.md) | Y1 · 32.768kHz | [B2](../../../functional_block_clock_crystal/example/example_0146/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | BLUE · GREEN + 2 more | [B3](../../../functional_block_indicator_activity/example/example_0580/README.md), [B4](../../../functional_block_indicator_activity/example/example_0581/README.md), [B5](../../../functional_block_indicator_activity/example/example_0719/README.md), [B7](../../../functional_block_indicator_activity/example/example_0611/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D3 · RED | [B6](../../../functional_block_indicator_status_power/example/example_0238/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/atsamd21ga/README.md) | U4 · ATSAMD21G-A<br>Local bypass C11 · Local bypass C12 · Local bypass C8 | [B8](../../../functional_block_controller_microcontroller_atsamd21ga/example/example_0006/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) | U3 · 3.3V<br>Input bypass C3 · Output bypass C5 | [B9](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0118/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 2 × 0.1uF | [B10](../../../functional_block_analog_capacitor/example/example_1114/README.md), [B11](../../../functional_block_analog_capacitor/example/example_1115/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D1 · BAT20J | [B12](../../../functional_block_analog_diode/example/example_0424/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2 × 100k · 3.9K + 1 more | [B13](../../../functional_block_analog_rail_bias/example/example_1320/README.md), [B14](../../../functional_block_analog_rail_bias/example/example_1321/README.md), [B15](../../../functional_block_analog_rail_bias/example/example_1604/README.md), [B16](../../../functional_block_analog_rail_bias/example/example_1323/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | R2 · 330 | [B17](../../../functional_block_analog_resistor/example/example_0777/README.md) |
| [Transistor](../../../../navigation/functional_block/analog/transistor/README.md) | 2.5A/30V · 2N7002PW | [B18](../../../functional_block_analog_transistor/example/example_0228/README.md), [B19](../../../functional_block_analog_transistor/example/example_0229/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | SJ1 · R-prog | [B20](../../../functional_block_configuration_strap/example/example_0828/README.md) |
| [Power · JST](../../../../navigation/functional_block/connector/power/jst/2_mm/README.md) | 2 × 2 pads · 2 mm | [B21](../../../functional_block_connector_battery/example/example_0049/README.md), [B22](../../../functional_block_connector_battery/example/example_0070/README.md) |
| [Contact](../../../../navigation/functional_block/connector/contact/README.md) | JP3 · POWER_JACKPTH | [B23](../../../functional_block_connector_contact/example/example_0186/README.md) |
| [Power header](../../../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | 2 × 2 pads · 2.54 mm | [B24](../../../functional_block_connector_header/example/example_2366/README.md), [B25](../../../functional_block_connector_header/example/example_2496/README.md) |
| [SWD header](../../../../navigation/functional_block/connector/swd/header/2_54_mm/README.md) | JP5 · 5 pads · 2.54 mm | [B26](../../../functional_block_connector_header/example/example_2367/README.md) |
| [Arduino shield](../../../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/multi_bank/README.md) | JP7 · 38 pads · 2.54 mm | [B27](../../../functional_block_connector_header_arduino/example/example_0027/README.md) |
| [SWD header](../../../../navigation/functional_block/connector/swd/header/1_27_mm/dual_row/README.md) | JP6 · 2 × 5 · 1.27 mm | [B28](../../../functional_block_connector_header_swd/example/example_0023/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | JP2 · USB-ABCONN-11794 | [B29](../../../functional_block_connector_usb/example/example_0302/README.md) |
| [Buffer](../../../../navigation/functional_block/logic/buffer/README.md) | U2 · 74AHC1G125 | [B30](../../../functional_block_logic_buffer/example/example_0028/README.md) |
| [VUSB rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C1 · 2.2UF | [B31](../../../functional_block_power_supply_bypass/example/example_1114/README.md) |
| [VIN rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C4 · 4.7uF | [B33](../../../functional_block_power_supply_bypass/example/example_1016/README.md) |
| [Inductor](../../../../navigation/functional_block/power_supply/inductor/README.md) | L1 · FB - 30Ohm | [B34](../../../functional_block_power_supply_inductor/example/example_0054/README.md) |
| [Reset](../../../../navigation/functional_block/programming/reset/README.md) | S1 · RESET | [B35](../../../functional_block_programming_reset/example/example_0178/README.md) |
| [Reset bias](../../../../navigation/functional_block/programming/reset_bias/README.md) | R11 · 10K | [B36](../../../functional_block_programming_reset_bias/example/example_0103/README.md) |
| [Overcurrent](../../../../navigation/functional_block/protection/overcurrent/README.md) | F1 · 500mA | [B37](../../../functional_block_protection_overcurrent/example/example_0059/README.md) |
<!-- pattern-examples:end -->
