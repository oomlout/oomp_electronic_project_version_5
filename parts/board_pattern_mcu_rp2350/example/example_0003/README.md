<!-- pattern-examples:start -->
# SparkFun Thing Plus - RP2350 (Ding and Dent) · example_0003

[board_pattern_mcu_rp2350](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_rp2350_spark_fun_thing_plus_rp2350_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b96645)

[<img src="../../../oomp_project_github_sparkfun_spark_fun_thing_plus_rp2350_spark_fun_thing_plus_rp2350_current/oomp_normalized/presentation/module_square.svg" width="540" alt="b96645 modules">](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_rp2350_spark_fun_thing_plus_rp2350_current/README.md#inside-the-board)

Source · sparkfun · b96645 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_rp2350_spark_fun_thing_plus_rp2350_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Radio](../../../../navigation/functional_block/communication/radio/rm2/README.md) | U2 · RM2 | [B1](../../../functional_block_communication_radio_rm2/example/example_0001/README.md) |
| [USB configuration](../../../../navigation/functional_block/connector/usb/README.md) | J4 · USB_C_4-LAYER_PADS | [B2](../../../functional_block_connector_usb/example/example_0332/README.md) |
| [Charger](../../../../navigation/functional_block/battery/charger/README.md) | U6 · MCP73831 | [B3](../../../functional_block_battery_charger/example/example_0052/README.md) |
| [Crystal](../../../../navigation/functional_block/clock/crystal/README.md) | Y1 · 12MHz | [B4](../../../functional_block_clock_crystal/example/example_0169/README.md) |
| [I²C · JST](../../../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | J3 · 4 pads · 1 mm | [B5](../../../functional_block_connector_i2c_qwiic/example/example_0152/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R5 · 2.2k | [B6](../../../functional_block_communication_i2c_pullups/example/example_0286/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | Blue · Yellow | [B7](../../../functional_block_indicator_activity/example/example_0815/README.md), [B9](../../../functional_block_indicator_activity/example/example_0816/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D2 · Red | [B8](../../../functional_block_indicator_status_power/example/example_0313/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/rp2350/README.md) | U1 · RP2350A<br>Local bypass C18 · Local bypass C19 · Local bypass C20 · Local bypass C7 | [B10](../../../functional_block_controller_microcontroller_rp2350/example/example_0005/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/rt9080/README.md) | U3 · RT9080-33GJ5<br>Input bypass C1 · Input bypass C13 · Output bypass C2 | [B11](../../../functional_block_power_supply_linear_regulator_rt9080/example/example_0024/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/rt9080/README.md) | U9 · RT9080-33GJ5<br>Output bypass C24 | [B12](../../../functional_block_power_supply_linear_regulator_rt9080/example/example_0025/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 3 × 2.2uF · 0.1uF | [B13](../../../functional_block_analog_capacitor/example/example_1429/README.md), [B14](../../../functional_block_analog_capacitor/example/example_1493/README.md), [B15](../../../functional_block_analog_capacitor/example/example_1494/README.md), [B16](../../../functional_block_analog_capacitor/example/example_1495/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 4 × 10k · 2 × 1M + 1 more | [B17](../../../functional_block_analog_rail_bias/example/example_1783/README.md), [B18](../../../functional_block_analog_rail_bias/example/example_1784/README.md), [B19](../../../functional_block_analog_rail_bias/example/example_1785/README.md), [B20](../../../functional_block_analog_rail_bias/example/example_1786/README.md), [B21](../../../functional_block_analog_rail_bias/example/example_1787/README.md), [B22](../../../functional_block_analog_rail_bias/example/example_1788/README.md), [B23](../../../functional_block_analog_rail_bias/example/example_1789/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | 2 × 1k · 2 × 27OHM + 1 more | [B24](../../../functional_block_analog_resistor/example/example_1090/README.md), [B25](../../../functional_block_analog_resistor/example/example_1091/README.md), [B26](../../../functional_block_analog_resistor/example/example_1092/README.md), [B27](../../../functional_block_analog_resistor/example/example_1093/README.md), [B28](../../../functional_block_analog_resistor/example/example_1094/README.md) |
| [Transistor](../../../../navigation/functional_block/analog/transistor/README.md) | Q1 · 100mA/20V/3.8Ω | [B29](../../../functional_block_analog_transistor/example/example_0298/README.md) |
| [Fuel gauge](../../../../navigation/functional_block/battery/fuel_gauge/README.md) | U8 · MAX17048 | [B30](../../../functional_block_battery_fuel_gauge/example/example_0025/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | 2 × JUMPER-SMT_2_NC_TRACE_SILK | [B31](../../../functional_block_configuration_strap/example/example_0915/README.md), [B32](../../../functional_block_configuration_strap/example/example_1046/README.md) |
| [Power · JST](../../../../navigation/functional_block/connector/power/jst/2_mm/README.md) | J2 · 2 pads · 2 mm | [B33](../../../functional_block_connector_battery/example/example_0043/README.md) |
| [SWD header](../../../../navigation/functional_block/connector/swd/header/2_54_mm/README.md) | J5 · 3 pads · 2.54 mm | [B34](../../../functional_block_connector_header_swd/example/example_0035/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/README.md) | J1 · 28 pads | [B35](../../../functional_block_connector_header_thing_plus/example/example_0007/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | 2 × MOMENTARY-SWITCH-SPST-SMD-4.6X2.8MM | [B36](../../../functional_block_input_switch/example/example_0665/README.md), [B37](../../../functional_block_input_switch/example/example_0666/README.md) |
| [Addressable LED](../../../../navigation/functional_block/lighting/addressable_led/ws2812/README.md) | U7 · WS2812_2020<br>Local bypass C25 (inferred) | [B38](../../../functional_block_lighting_addressable_led_ws2812/example/example_0093/README.md), [B45](../../../functional_block_power_supply_bypass/example/example_1289/README.md) |
| [Flash](../../../../navigation/functional_block/memory/flash/README.md) | U5 · W25QXX128MBIT<br>Local bypass C10 (inferred) · Local bypass C11 (inferred) | [B39](../../../functional_block_memory_flash/example/example_0056/README.md), [B48](../../../functional_block_power_supply_bypass/example/example_1150/README.md), [B42](../../../functional_block_power_supply_bypass/example/example_1149/README.md) |
| [Psram](../../../../navigation/functional_block/memory/psram/README.md) | U11 · APS6404L-3SQR-ZR<br>Local bypass C26 (inferred) | [B40](../../../functional_block_memory_psram/example/example_0001/README.md), [B46](../../../functional_block_power_supply_bypass/example/example_1149/README.md) |
| [Removable](../../../../navigation/functional_block/memory/removable/README.md) | J6 · MICRO-SD-ATOM | [B41](../../../functional_block_memory_removable/example/example_0092/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 2 × 0.1uF · 10uF | [B43](../../../functional_block_power_supply_bypass/example/example_1149/README.md), [B44](../../../functional_block_power_supply_bypass/example/example_1149/README.md), [B47](../../../functional_block_power_supply_bypass/example/example_0999/README.md) |
| [Ferrite](../../../../navigation/functional_block/power_supply/ferrite/README.md) | FB1 · 600Ω | [B49](../../../functional_block_power_supply_ferrite/example/example_0150/README.md) |
| [Inductor](../../../../navigation/functional_block/power_supply/inductor/README.md) | L1 · 4.7μH | [B50](../../../functional_block_power_supply_inductor/example/example_0076/README.md) |
| [Reset bias](../../../../navigation/functional_block/programming/reset_bias/README.md) | R12 · 10k | [B51](../../../functional_block_programming_reset_bias/example/example_0161/README.md) |
| [Polarity](../../../../navigation/functional_block/protection/polarity/README.md) | U4 · LM66200 | [B52](../../../functional_block_protection_polarity/example/example_0002/README.md) |
| [Transient suppression](../../../../navigation/functional_block/protection/transient_suppression/README.md) | U10 · ESD Diode | [B53](../../../functional_block_protection_transient_suppression/example/example_0087/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | TP1 · TEST-POINT3X5 | [B54](../../../functional_block_test_contact/example/example_1008/README.md) |
<!-- pattern-examples:end -->
