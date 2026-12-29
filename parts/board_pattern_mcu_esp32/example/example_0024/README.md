<!-- pattern-examples:start -->
# Adafruit ESP32 S3 8 MB No PSRAM · example_0024

[board_pattern_mcu_esp32](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_feather_esp32_s3_pcb_adafruit_esp32_s3_8_mb_no_psram_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9b9739)

[<img src="../../../oomp_project_github_adafruit_adafruit_feather_esp32_s3_pcb_adafruit_esp32_s3_8_mb_no_psram_current/oomp_normalized/presentation/module_square.svg" width="540" alt="9b9739 modules">](../../../oomp_project_github_adafruit_adafruit_feather_esp32_s3_pcb_adafruit_esp32_s3_8_mb_no_psram_current/README.md#inside-the-board)

Source · adafruit · 9b9739 · partial

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_feather_esp32_s3_pcb_adafruit_esp32_s3_8_mb_no_psram_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Charger](../../../../navigation/functional_block/battery/charger/mcp73831/README.md) | U3 · MCP73831T-2ACI/OT<br>Local bypass C3 (inferred) | [B1](../../../functional_block_battery_charger_mcp73831/example/example_0020/README.md), [B30](../../../functional_block_power_supply_bypass/example/example_0550/README.md) |
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN1 · 4 pads · 1 mm | [B2](../../../functional_block_connector_i2c_stemma_qt/example/example_0124/README.md) |
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | R3 · 10K | [B3](../../../functional_block_configuration_resistor_network/example/example_0185/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | ORANGE · RED | [B4](../../../functional_block_indicator_activity/example/example_0220/README.md), [B5](../../../functional_block_indicator_activity/example/example_0221/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/esp32/README.md) | U1 · ESP32-S3-MINI-1 | [B6](../../../functional_block_controller_microcontroller_esp32/example/example_0017/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/README.md) | U2 · AP2112/RT9080-3.3<br>Output bypass C1 · Output bypass C2 · Output bypass C8 | [B7](../../../functional_block_power_supply_linear_regulator/example/example_0013/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/README.md) | U5 · AP2112/RT9080-3.3 | [B8](../../../functional_block_power_supply_linear_regulator/example/example_0014/README.md) |
| [Environmental sensor](../../../../navigation/functional_block/sensor/environmental/bme280/README.md) | U4 · BME280 | [B9](../../../functional_block_sensor_environmental_bme280/example/example_0005/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 2 × 1uF · 10uF + 1 more | [B10](../../../functional_block_analog_capacitor/example/example_0348/README.md), [B11](../../../functional_block_analog_capacitor/example/example_0349/README.md), [B12](../../../functional_block_analog_capacitor/example/example_0350/README.md), [B13](../../../functional_block_analog_capacitor/example/example_0351/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D4 · MBR540 | [B14](../../../functional_block_analog_diode/example/example_0200/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2 × 5.1K · 100K + 1 more | [B15](../../../functional_block_analog_rail_bias/example/example_0438/README.md), [B16](../../../functional_block_analog_rail_bias/example/example_0439/README.md), [B17](../../../functional_block_analog_rail_bias/example/example_0440/README.md), [B18](../../../functional_block_analog_rail_bias/example/example_0441/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | R7 · 100K | [B19](../../../functional_block_analog_resistor/example/example_0224/README.md) |
| [Transistor](../../../../navigation/functional_block/analog/transistor/README.md) | Q3 · DMG3415U | [B20](../../../functional_block_analog_transistor/example/example_0051/README.md) |
| [Fuel gauge](../../../../navigation/functional_block/battery/fuel_gauge/README.md) | IC1 · LC709203F/MH | [B21](../../../functional_block_battery_fuel_gauge/example/example_0004/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | JP1 · 16 pads · 2.54 mm | [B22](../../../functional_block_connector_header/example/example_0750/README.md) |
| [Power · JST PH](../../../../navigation/functional_block/connector/power/jst/ph/2_mm/README.md) | X1 · 2 pads · 2 mm | [B23](../../../functional_block_connector_jst/example/example_0043/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | X3 · USB C | [B24](../../../functional_block_connector_usb/example/example_0109/README.md) |
| [Status](../../../../navigation/functional_block/indicator/status/README.md) | LED1 · WS2812B_SK6805_1515 | [B25](../../../functional_block_indicator_status/example/example_0169/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | 2 × KMR2 | [B26](../../../functional_block_input_switch/example/example_0250/README.md), [B27](../../../functional_block_input_switch/example/example_0251/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 2 × 10uF · 1uF | [B28](../../../functional_block_power_supply_bypass/example/example_0548/README.md), [B29](../../../functional_block_power_supply_bypass/example/example_0549/README.md), [B31](../../../functional_block_power_supply_bypass/example/example_0551/README.md) |
| [Reset bias](../../../../navigation/functional_block/programming/reset_bias/README.md) | R1 · 5.1K | [B32](../../../functional_block_programming_reset_bias/example/example_0043/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | TP1 · TESTPOINTROUND1.5MMNO | [B33](../../../functional_block_test_contact/example/example_0266/README.md) |
<!-- pattern-examples:end -->
