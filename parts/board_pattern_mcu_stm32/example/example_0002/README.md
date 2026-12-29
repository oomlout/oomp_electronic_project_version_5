<!-- pattern-examples:start -->
# Spark Fun STM32 Thing Plus · example_0002

[board_pattern_mcu_stm32](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_stm32_thing_plus_spark_fun_stm32_thing_plus_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6411bb)

[<img src="../../../oomp_project_github_sparkfun_stm32_thing_plus_spark_fun_stm32_thing_plus_current/oomp_normalized/presentation/module_square.svg" width="540" alt="6411bb modules">](../../../oomp_project_github_sparkfun_stm32_thing_plus_spark_fun_stm32_thing_plus_current/README.md#inside-the-board)

Source · sparkfun · 6411bb · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_stm32_thing_plus_spark_fun_stm32_thing_plus_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [USB configuration](../../../../navigation/functional_block/connector/usb/README.md) | J1 · USB_C_2-LAYER_PADS | [B1](../../../functional_block_connector_usb/example/example_0264/README.md) |
| [Charger](../../../../navigation/functional_block/battery/charger/README.md) | U1 · MCP73831 | [B2](../../../functional_block_battery_charger/example/example_0042/README.md) |
| [Crystal](../../../../navigation/functional_block/clock/crystal/README.md) | 32.768kHz · 12MHz | [B3](../../../functional_block_clock_crystal/example/example_0117/README.md), [B4](../../../functional_block_clock_crystal/example/example_0118/README.md) |
| [I²C · JST](../../../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | J3 · 4 pads · 1 mm | [B5](../../../functional_block_connector_i2c_qwiic/example/example_0094/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | BLUE · Yellow | [B6](../../../functional_block_indicator_activity/example/example_0855/README.md), [B8](../../../functional_block_indicator_activity/example/example_0584/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D3 · RED | [B7](../../../functional_block_indicator_status_power/example/example_0239/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/stm32f405rgt6/README.md) | U4 · STM32F405RGT6<br>Local bypass C10 · Local bypass C11 (inferred) · Local bypass C12 (inferred) · Local bypass C14 (inferred) | [B9](../../../functional_block_controller_microcontroller_stm32f405rgt6/example/example_0001/README.md), [B30](../../../functional_block_power_supply_bypass/example/example_0970/README.md), [B31](../../../functional_block_power_supply_bypass/example/example_0970/README.md), [B33](../../../functional_block_power_supply_bypass/example/example_0970/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) | U2 · 3.3V<br>Input bypass C1 · Output bypass C2 | [B10](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0100/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 2 × 2.2uF · 2 × 4.7uF + 1 more | [B11](../../../functional_block_analog_capacitor/example/example_1635/README.md), [B12](../../../functional_block_analog_capacitor/example/example_1120/README.md), [B13](../../../functional_block_analog_capacitor/example/example_1121/README.md), [B14](../../../functional_block_analog_capacitor/example/example_0831/README.md), [B15](../../../functional_block_analog_capacitor/example/example_0828/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | 2 × 3A/10V/280mV | [B16](../../../functional_block_analog_diode/example/example_0345/README.md), [B17](../../../functional_block_analog_diode/example/example_0425/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2 × 100k · 10k | [B18](../../../functional_block_analog_rail_bias/example/example_1908/README.md), [B19](../../../functional_block_analog_rail_bias/example/example_1907/README.md), [B20](../../../functional_block_analog_rail_bias/example/example_1667/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | 2 × 22 | [B21](../../../functional_block_analog_resistor/example/example_0782/README.md), [B22](../../../functional_block_analog_resistor/example/example_0783/README.md) |
| [Power · JST](../../../../navigation/functional_block/connector/power/jst/2_mm/README.md) | J2 · 2 pads · 2 mm | [B23](../../../functional_block_connector_battery/example/example_0043/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | J5 · 16 pads · 2.54 mm | [B24](../../../functional_block_connector_header/example/example_1987/README.md) |
| [SWD header](../../../../navigation/functional_block/connector/swd/header/1_27_mm/dual_row/README.md) | J6 · 2 × 5 · 1.27 mm | [B25](../../../functional_block_connector_header_swd/example/example_0021/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | 2 × MOMENTARY-SWITCH-SPST-SMD-4.6X2.8MM | [B26](../../../functional_block_input_switch/example/example_0536/README.md), [B27](../../../functional_block_input_switch/example/example_0537/README.md) |
| [Flash](../../../../navigation/functional_block/memory/flash/README.md) | U3 · W25QXX128MBIT-6X5<br>Local bypass C20 (inferred) | [B28](../../../functional_block_memory_flash/example/example_0063/README.md), [B34](../../../functional_block_power_supply_bypass/example/example_0970/README.md) |
| [Removable](../../../../navigation/functional_block/memory/removable/README.md) | J7 · MICRO-SD | [B29](../../../functional_block_memory_removable/example/example_0077/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 2 × 0.1uF · 1.0uF | [B32](../../../functional_block_power_supply_bypass/example/example_0970/README.md), [B35](../../../functional_block_power_supply_bypass/example/example_0970/README.md), [B36](../../../functional_block_power_supply_bypass/example/example_1363/README.md) |
| [Reset bias](../../../../navigation/functional_block/programming/reset_bias/README.md) | R8 · 4.7k | [B37](../../../functional_block_programming_reset_bias/example/example_0115/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | 3 × TEST-POINT3 | [B38](../../../functional_block_test_contact/example/example_0867/README.md), [B39](../../../functional_block_test_contact/example/example_0741/README.md), [B40](../../../functional_block_test_contact/example/example_0742/README.md) |
<!-- pattern-examples:end -->
