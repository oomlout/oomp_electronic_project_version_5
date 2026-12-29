<!-- pattern-examples:start -->
# sparkfun samd21 mini breakout · example_0010

[board_pattern_mcu_samd](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_samd21_mini_breakout_sparkfun_samd21_mini_breakout_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=70557d)

[<img src="../../../oomp_project_github_sparkfun_samd21_mini_breakout_sparkfun_samd21_mini_breakout_current/oomp_normalized/presentation/module_square.svg" width="540" alt="70557d modules">](../../../oomp_project_github_sparkfun_samd21_mini_breakout_sparkfun_samd21_mini_breakout_current/README.md#inside-the-board)

Source · sparkfun · 70557d · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_samd21_mini_breakout_sparkfun_samd21_mini_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Crystal](../../../../navigation/functional_block/clock/crystal/README.md) | Y1 · 32.768kHz | [B1](../../../functional_block_clock_crystal/example/example_0124/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | BLUE · GREEN + 1 more | [B2](../../../functional_block_indicator_activity/example/example_0610/README.md), [B3](../../../functional_block_indicator_activity/example/example_0581/README.md), [B5](../../../functional_block_indicator_activity/example/example_0611/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D2 · RED | [B4](../../../functional_block_indicator_status_power/example/example_0238/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/atsamd21ga/README.md) | U1 · ATSAMD21G-A<br>Local bypass C4 | [B6](../../../functional_block_controller_microcontroller_atsamd21ga/example/example_0003/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) | U2 · 3.3V<br>Input bypass C7 · Output bypass C1 · Output bypass C8 | [B7](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0102/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 2 × 0.1uF | [B8](../../../functional_block_analog_capacitor/example/example_1191/README.md), [B9](../../../functional_block_analog_capacitor/example/example_1192/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 100k · 47K | [B10](../../../functional_block_analog_rail_bias/example/example_1410/README.md), [B11](../../../functional_block_analog_rail_bias/example/example_1411/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | R5 · 330 | [B12](../../../functional_block_analog_resistor/example/example_0843/README.md) |
| [Transistor](../../../../navigation/functional_block/analog/transistor/README.md) | 2.5A/30V · 2N7002PW | [B13](../../../functional_block_analog_transistor/example/example_0233/README.md), [B14](../../../functional_block_analog_transistor/example/example_0234/README.md) |
| [I²C header](../../../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | JP4 · 2 pads · 2.54 mm | [B15](../../../functional_block_connector_header/example/example_2518/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | JP1 · 12 pads · 2.54 mm | [B16](../../../functional_block_connector_header/example/example_2067/README.md) |
| [SPI header](../../../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | JP2 · 12 pads · 2.54 mm | [B17](../../../functional_block_connector_header/example/example_2068/README.md) |
| [SWD header](../../../../navigation/functional_block/connector/swd/header/1_27_mm/dual_row/README.md) | JP5 · 2 × 5 · 1.27 mm | [B18](../../../functional_block_connector_header_swd/example/example_0023/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | JP3 · USB-ABCONN-11794 | [B19](../../../functional_block_connector_usb/example/example_0273/README.md) |
| [Buffer](../../../../navigation/functional_block/logic/buffer/README.md) | U3 · 74AHC1G125 | [B20](../../../functional_block_logic_buffer/example/example_0030/README.md) |
| [Inductor](../../../../navigation/functional_block/power_supply/inductor/README.md) | L1 · FB - 30Ohm | [B21](../../../functional_block_power_supply_inductor/example/example_0054/README.md) |
| [Reset](../../../../navigation/functional_block/programming/reset/README.md) | S1 · RESET | [B22](../../../functional_block_programming_reset/example/example_0156/README.md) |
| [Reset bias](../../../../navigation/functional_block/programming/reset_bias/README.md) | R1 · 10K | [B23](../../../functional_block_programming_reset_bias/example/example_0103/README.md) |
| [Overcurrent](../../../../navigation/functional_block/protection/overcurrent/README.md) | F1 · 500mA | [B24](../../../functional_block_protection_overcurrent/example/example_0046/README.md) |
<!-- pattern-examples:end -->
