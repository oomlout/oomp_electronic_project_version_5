<!-- pattern-examples:start -->
# Adafruit Feather ESP32 C6 · example_0036

[board_pattern_mcu_esp32](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_esp32_c6_feather_pcb_adafruit_feather_esp32_c6_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f454df)

[<img src="../../../oomp_project_github_adafruit_adafruit_esp32_c6_feather_pcb_adafruit_feather_esp32_c6_current/oomp_normalized/presentation/module_square.svg" width="540" alt="f454df modules">](../../../oomp_project_github_adafruit_adafruit_esp32_c6_feather_pcb_adafruit_feather_esp32_c6_current/README.md#inside-the-board)

Source · adafruit · f454df · partial

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_esp32_c6_feather_pcb_adafruit_feather_esp32_c6_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Charger](../../../../navigation/functional_block/battery/charger/mcp73831/README.md) | U3 · MCP73831T-2ACI/OT<br>Local bypass C12 (inferred) | [B1](../../../functional_block_battery_charger_mcp73831/example/example_0033/README.md), [B28](../../../functional_block_power_supply_bypass/example/example_0771/README.md) |
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN1 · 4 pads · 1 mm | [B2](../../../functional_block_connector_i2c_stemma_qt/example/example_0196/README.md) |
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | R3 · 10K | [B3](../../../functional_block_configuration_resistor_network/example/example_0294/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | ORANGE · RED | [B4](../../../functional_block_indicator_activity/example/example_0335/README.md), [B5](../../../functional_block_indicator_activity/example/example_0336/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/esp32/README.md) | U1 · ESP32-C6-MINI_MINI | [B6](../../../functional_block_controller_microcontroller_esp32/example/example_0032/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/README.md) | U2 · AP2112/RT9080-3.3<br>Output bypass C1 · Output bypass C2 · Output bypass C8 | [B7](../../../functional_block_power_supply_linear_regulator/example/example_0026/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/README.md) | U5 · AP2112/RT9080-3.3 | [B8](../../../functional_block_power_supply_linear_regulator/example/example_0027/README.md) |
| [Environmental sensor](../../../../navigation/functional_block/sensor/environmental/aht20/README.md) | U4 · AHT20-F | [B9](../../../functional_block_sensor_environmental_aht20/example/example_0003/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 2 × 10uF · 1uF | [B10](../../../functional_block_analog_capacitor/example/example_0563/README.md), [B11](../../../functional_block_analog_capacitor/example/example_0564/README.md), [B12](../../../functional_block_analog_capacitor/example/example_0565/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D4 · MBR540 | [B13](../../../functional_block_analog_diode/example/example_0289/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2 × 100K · 2 × 5.1K | [B14](../../../functional_block_analog_rail_bias/example/example_0682/README.md), [B15](../../../functional_block_analog_rail_bias/example/example_0683/README.md), [B16](../../../functional_block_analog_rail_bias/example/example_0684/README.md), [B17](../../../functional_block_analog_rail_bias/example/example_0685/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | R7 · 100K | [B18](../../../functional_block_analog_resistor/example/example_0333/README.md) |
| [Transistor](../../../../navigation/functional_block/analog/transistor/README.md) | Q3 · DMG3415U | [B19](../../../functional_block_analog_transistor/example/example_0087/README.md) |
| [Fuel gauge](../../../../navigation/functional_block/battery/fuel_gauge/README.md) | X2 · MAX17048/T | [B20](../../../functional_block_battery_fuel_gauge/example/example_0009/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | SJ1 · SOLDERJUMPERCLOSED | [B21](../../../functional_block_configuration_strap/example/example_0396/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | JP1 · 16 pads · 2.54 mm | [B22](../../../functional_block_connector_header/example/example_1220/README.md) |
| [Power · JST PH](../../../../navigation/functional_block/connector/power/jst/ph/2_mm/README.md) | X1 · 2 pads · 2 mm | [B23](../../../functional_block_connector_jst/example/example_0077/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | X3 · USB C | [B24](../../../functional_block_connector_usb/example/example_0161/README.md) |
| [Status](../../../../navigation/functional_block/indicator/status/README.md) | LED1 · WS2812B_3535FULL | [B25](../../../functional_block_indicator_status/example/example_0351/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | 2 × KMR2 | [B26](../../../functional_block_input_switch/example/example_0403/README.md), [B27](../../../functional_block_input_switch/example/example_0404/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 2 × 10uF | [B29](../../../functional_block_power_supply_bypass/example/example_0772/README.md), [B30](../../../functional_block_power_supply_bypass/example/example_0773/README.md) |
| [Reset bias](../../../../navigation/functional_block/programming/reset_bias/README.md) | R1 · 5.1K | [B31](../../../functional_block_programming_reset_bias/example/example_0073/README.md) |
<!-- pattern-examples:end -->
