<!-- pattern-examples:start -->
# RP2040 Mikro BUS · example_0015

[board_pattern_mcu_rp2040](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_rp2040_mikro_bus_dev_board_rp2040_mikro_bus_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a476ca)

[<img src="../../../oomp_project_github_sparkfun_rp2040_mikro_bus_dev_board_rp2040_mikro_bus_current/oomp_normalized/presentation/module_square.svg" width="540" alt="a476ca modules">](../../../oomp_project_github_sparkfun_rp2040_mikro_bus_dev_board_rp2040_mikro_bus_current/README.md#inside-the-board)

Source · sparkfun · a476ca · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_rp2040_mikro_bus_dev_board_rp2040_mikro_bus_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Charger](../../../../navigation/functional_block/battery/charger/mcp73831/README.md) | U3 · MCP73831 | [B1](../../../functional_block_battery_charger_mcp73831/example/example_0060/README.md) |
| [GPIO · JST](../../../../navigation/functional_block/connector/gpio/jst/1_mm/README.md) | J3 · 4 pads · 1 mm | [B2](../../../functional_block_connector_i2c_qwiic/example/example_0135/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R10 · 2.2k | [B3](../../../functional_block_communication_i2c_pullups/example/example_0258/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | BLUE · Yellow | [B4](../../../functional_block_indicator_activity/example/example_0765/README.md), [B6](../../../functional_block_indicator_activity/example/example_0766/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D3 · RED | [B5](../../../functional_block_indicator_status_power/example/example_0297/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/rp2040/README.md) | U5 · RP2040<br>Local bypass C17 · Local bypass C18 · Local bypass C20 · Local bypass C21 · Local bypass C22 (inferred) · Local bypass C23 (inferred) · Local bypass C27 (inferred) | [B7](../../../functional_block_controller_microcontroller_rp2040/example/example_0023/README.md), [B41](../../../functional_block_power_supply_bypass/example/example_1149/README.md), [B42](../../../functional_block_power_supply_bypass/example/example_1149/README.md), [B46](../../../functional_block_power_supply_bypass/example/example_1150/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) | U7 · 3.3V<br>Output bypass C9 | [B8](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0123/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 2 × 15pF · 2 × 4.7uF + 2 more | [B9](../../../functional_block_analog_capacitor/example/example_1429/README.md), [B10](../../../functional_block_analog_capacitor/example/example_1430/README.md), [B11](../../../functional_block_analog_capacitor/example/example_1431/README.md), [B12](../../../functional_block_analog_capacitor/example/example_1432/README.md), [B13](../../../functional_block_analog_capacitor/example/example_0828/README.md), [B14](../../../functional_block_analog_capacitor/example/example_0831/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D2 · 1A/23V/620mV | [B15](../../../functional_block_analog_diode/example/example_0504/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2 × 10k · 2 × 5.1k + 1 more | [B16](../../../functional_block_analog_rail_bias/example/example_0938/README.md), [B17](../../../functional_block_analog_rail_bias/example/example_1661/README.md), [B18](../../../functional_block_analog_rail_bias/example/example_1662/README.md), [B19](../../../functional_block_analog_rail_bias/example/example_1663/README.md), [B20](../../../functional_block_analog_rail_bias/example/example_1664/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | 2 × 1k · 2 × 27 + 1 more | [B21](../../../functional_block_analog_resistor/example/example_1000/README.md), [B22](../../../functional_block_analog_resistor/example/example_1001/README.md), [B23](../../../functional_block_analog_resistor/example/example_1002/README.md), [B24](../../../functional_block_analog_resistor/example/example_1003/README.md), [B25](../../../functional_block_analog_resistor/example/example_1004/README.md) |
| [Transistor](../../../../navigation/functional_block/analog/transistor/README.md) | Q1 · 20V/4.2A/52mΩ/1.4W | [B26](../../../functional_block_analog_transistor/example/example_0271/README.md) |
| [Fuel gauge](../../../../navigation/functional_block/battery/fuel_gauge/README.md) | U2 · MAX17048 | [B27](../../../functional_block_battery_fuel_gauge/example/example_0024/README.md) |
| [Crystal](../../../../navigation/functional_block/clock/crystal/README.md) | Y2 · 12MHz | [B28](../../../functional_block_clock_crystal/example/example_0159/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | J7 · 16 pads · 2.54 mm | [B29](../../../functional_block_connector_header/example/example_2461/README.md) |
| [SWD header](../../../../navigation/functional_block/connector/swd/header/1_27_mm/dual_row/README.md) | J1 · 2 × 5 · 1.27 mm | [B30](../../../functional_block_connector_header/example/example_2462/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | J8 · 12 pads · 2.54 mm | [B31](../../../functional_block_connector_header_thing_plus/example/example_0005/README.md) |
| [Power · JST](../../../../navigation/functional_block/connector/power/jst/2_mm/README.md) | J4 · 2 pads · 2 mm | [B32](../../../functional_block_connector_jst/example/example_0114/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/README.md) | J9 · 16 pads | [B33](../../../functional_block_connector_mikrobus/example/example_0002/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | J5 · USB C | [B34](../../../functional_block_connector_usb/example/example_0312/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | 2 × MOMENTARY-SWITCH-SPST-SMD-5.2MM-TALL | [B35](../../../functional_block_input_switch/example/example_0632/README.md), [B36](../../../functional_block_input_switch/example/example_0633/README.md) |
| [Addressable LED](../../../../navigation/functional_block/lighting/addressable_led/ws2812/README.md) | D5 · WS2812_2020 | [B37](../../../functional_block_lighting_addressable_led_ws2812/example/example_0101/README.md) |
| [Flash](../../../../navigation/functional_block/memory/flash/README.md) | U4 · W25QXX128MBIT<br>Local bypass C4 (inferred) | [B38](../../../functional_block_memory_flash/example/example_0053/README.md), [B47](../../../functional_block_power_supply_bypass/example/example_1150/README.md) |
| [Removable](../../../../navigation/functional_block/memory/removable/README.md) | J6 · microSD | [B39](../../../functional_block_memory_removable/example/example_0089/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 3 × 0.1uF | [B40](../../../functional_block_power_supply_bypass/example/example_1149/README.md), [B44](../../../functional_block_power_supply_bypass/example/example_1149/README.md), [B45](../../../functional_block_power_supply_bypass/example/example_1149/README.md) |
| [1.1V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C24 · 0.1uF | [B43](../../../functional_block_power_supply_bypass/example/example_1247/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | 3 × TEST-POINT3X4 | [B48](../../../functional_block_test_contact/example/example_0885/README.md), [B49](../../../functional_block_test_contact/example/example_0886/README.md), [B50](../../../functional_block_test_contact/example/example_0887/README.md) |
<!-- pattern-examples:end -->
