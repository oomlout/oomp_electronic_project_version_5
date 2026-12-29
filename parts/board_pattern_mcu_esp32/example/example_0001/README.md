<!-- pattern-examples:start -->
# Thing Plus ESP32 C6 · example_0001

[board_pattern_mcu_esp32](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_esp32_c6_thing_plus_esp32_c6_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=073941)

[<img src="../../../oomp_project_github_sparkfun_spark_fun_thing_plus_esp32_c6_thing_plus_esp32_c6_current/oomp_normalized/presentation/module_square.svg" width="540" alt="073941 modules">](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_esp32_c6_thing_plus_esp32_c6_current/README.md#inside-the-board)

Source · sparkfun · 073941 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_esp32_c6_thing_plus_esp32_c6_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [USB configuration](../../../../navigation/functional_block/connector/usb/README.md) | J2 · USB_C_4-LAYER_PADS | [B1](../../../functional_block_connector_usb/example/example_0187/README.md) |
| [Charger](../../../../navigation/functional_block/battery/charger/README.md) | U3 · MCP73831 | [B2](../../../functional_block_battery_charger/example/example_0026/README.md) |
| [I²C · JST](../../../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | J4 · 4 pads · 1 mm | [B3](../../../functional_block_connector_i2c_qwiic/example/example_0052/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R12 · 2.2k | [B4](../../../functional_block_communication_i2c_pullups/example/example_0105/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D1 · LED-RED_0603-KB | [B5](../../../functional_block_indicator_status_power/example/example_0159/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/esp32/README.md) | U1 · ESP32-C6-WROOM-1-NARROW | [B6](../../../functional_block_controller_microcontroller_esp32/example/example_0038/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/rt9080/README.md) | U2 · RT9080-33GJ5<br>Output bypass C2 | [B7](../../../functional_block_power_supply_linear_regulator_rt9080/example/example_0010/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 3 × 2.2uF · 2 × 0.1uF + 1 more | [B8](../../../functional_block_analog_capacitor/example/example_0771/README.md), [B9](../../../functional_block_analog_capacitor/example/example_0776/README.md), [B10](../../../functional_block_analog_capacitor/example/example_0772/README.md), [B11](../../../functional_block_analog_capacitor/example/example_0773/README.md), [B12](../../../functional_block_analog_capacitor/example/example_0774/README.md), [B13](../../../functional_block_analog_capacitor/example/example_0775/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D3 · 1A/23V/620mV | [B14](../../../functional_block_analog_diode/example/example_0608/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 6 × 100k | [B15](../../../functional_block_analog_rail_bias/example/example_0834/README.md), [B16](../../../functional_block_analog_rail_bias/example/example_0835/README.md), [B17](../../../functional_block_analog_rail_bias/example/example_0836/README.md), [B18](../../../functional_block_analog_rail_bias/example/example_0837/README.md), [B19](../../../functional_block_analog_rail_bias/example/example_0838/README.md), [B20](../../../functional_block_analog_rail_bias/example/example_0839/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | 100k · 4.7k | [B21](../../../functional_block_analog_resistor/example/example_0462/README.md), [B22](../../../functional_block_analog_resistor/example/example_0463/README.md) |
| [Transistor](../../../../navigation/functional_block/analog/transistor/README.md) | 2 × 20V/4.2A/52mΩ/1.4W | [B23](../../../functional_block_analog_transistor/example/example_0145/README.md), [B24](../../../functional_block_analog_transistor/example/example_0146/README.md) |
| [Fuel gauge](../../../../navigation/functional_block/battery/fuel_gauge/README.md) | U4 · MAX17048 | [B25](../../../functional_block_battery_fuel_gauge/example/example_0010/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | 4 × JUMPER-SMT_2_NC_TRACE_SILK · JUMPER-COMBO_2_NC_TRACE + 2 more | [B26](../../../functional_block_configuration_strap/example/example_0462/README.md), [B27](../../../functional_block_configuration_strap/example/example_0463/README.md), [B28](../../../functional_block_configuration_strap/example/example_0464/README.md), [B29](../../../functional_block_configuration_strap/example/example_0465/README.md), [B30](../../../functional_block_configuration_strap/example/example_0575/README.md), [B31](../../../functional_block_configuration_strap/example/example_0466/README.md), [B32](../../../functional_block_configuration_strap/example/example_0467/README.md) |
| [Power · JST](../../../../navigation/functional_block/connector/power/jst/2_mm/README.md) | J3 · 2 pads · 2 mm | [B33](../../../functional_block_connector_battery/example/example_0043/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/README.md) | J1 · 28 pads | [B34](../../../functional_block_connector_header_thing_plus/example/example_0001/README.md) |
| [Status](../../../../navigation/functional_block/indicator/status/README.md) | D4 · Yellow | [B35](../../../functional_block_indicator_status/example/example_0362/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | 2 × MOMENTARY-SWITCH-SPST-SMD-4.6X2.8MM | [B36](../../../functional_block_input_switch/example/example_0446/README.md), [B37](../../../functional_block_input_switch/example/example_0447/README.md) |
| [Addressable LED](../../../../navigation/functional_block/lighting/addressable_led/ws2812/README.md) | D5 · WS2812_2020 | [B38](../../../functional_block_lighting_addressable_led_ws2812/example/example_0079/README.md) |
| [Removable](../../../../navigation/functional_block/memory/removable/README.md) | J5 · MICRO-SDFRICTION | [B39](../../../functional_block_memory_removable/example/example_0058/README.md) |
| [VOUT rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 0.1uF · 10uF | [B40](../../../functional_block_power_supply_bypass/example/example_0933/README.md), [B41](../../../functional_block_power_supply_bypass/example/example_0934/README.md) |
<!-- pattern-examples:end -->
