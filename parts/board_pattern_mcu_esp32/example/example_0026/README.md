<!-- pattern-examples:start -->
# Adafruit Feather ESP32 S2rse TFT · example_0026

[board_pattern_mcu_esp32](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_esp32_s2_reverse_tft_feather_pcb_adafruit_feather_esp32_s2rse_tft_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a2d62c)

[<img src="../../../oomp_project_github_adafruit_adafruit_esp32_s2_reverse_tft_feather_pcb_adafruit_feather_esp32_s2rse_tft_current/oomp_normalized/presentation/module_square.svg" width="540" alt="a2d62c modules">](../../../oomp_project_github_adafruit_adafruit_esp32_s2_reverse_tft_feather_pcb_adafruit_feather_esp32_s2rse_tft_current/README.md#inside-the-board)

Source · adafruit · a2d62c · partial

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_esp32_s2_reverse_tft_feather_pcb_adafruit_feather_esp32_s2rse_tft_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Charger](../../../../navigation/functional_block/battery/charger/mcp73831/README.md) | U3 · MCP73831T-2ACI/OT<br>Local bypass C3 (inferred) | [B1](../../../functional_block_battery_charger_mcp73831/example/example_0021/README.md), [B34](../../../functional_block_power_supply_bypass/example/example_0571/README.md) |
| [Backlight](../../../../navigation/functional_block/display/backlight/README.md) | Q1 · BSS138 | [B2](../../../functional_block_display_backlight/example/example_0009/README.md) |
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN1 · 4 pads · 1 mm | [B3](../../../functional_block_connector_i2c_stemma_qt/example/example_0128/README.md) |
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | R13 · 10K Pack | [B4](../../../functional_block_configuration_resistor_network/example/example_0197/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | ORANGE · RED | [B5](../../../functional_block_indicator_activity/example/example_0225/README.md), [B6](../../../functional_block_indicator_activity/example/example_0226/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/esp32/README.md) | U1 · ESP32-S2-MODULE_MINI | [B7](../../../functional_block_controller_microcontroller_esp32/example/example_0020/README.md) |
| [Panel](../../../../navigation/functional_block/display/panel/README.md) | DISP1 · DISP_LCD_GENERIC_SPI_1.14IN_240X135_WRAPUNDER | [B8](../../../functional_block_display_panel/example/example_0030/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/README.md) | U2 · RT9080/AP2112-3.3<br>Output bypass C1 · Output bypass C2 · Output bypass C8 | [B9](../../../functional_block_power_supply_linear_regulator/example/example_0015/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/README.md) | U5 · RT9080/AP2112-3.3 | [B10](../../../functional_block_power_supply_linear_regulator/example/example_0016/README.md) |
| [Environmental sensor](../../../../navigation/functional_block/sensor/environmental/bme280/README.md) | U4 · BME280 | [B11](../../../functional_block_sensor_environmental_bme280/example/example_0006/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 3 × 1uF · 2 × 10uF | [B12](../../../functional_block_analog_capacitor/example/example_0358/README.md), [B13](../../../functional_block_analog_capacitor/example/example_0359/README.md), [B14](../../../functional_block_analog_capacitor/example/example_0360/README.md), [B15](../../../functional_block_analog_capacitor/example/example_0361/README.md), [B16](../../../functional_block_analog_capacitor/example/example_0362/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D4 · MBR540 | [B17](../../../functional_block_analog_diode/example/example_0205/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2 × 5.1K · 100K + 1 more | [B18](../../../functional_block_analog_rail_bias/example/example_0453/README.md), [B19](../../../functional_block_analog_rail_bias/example/example_0454/README.md), [B20](../../../functional_block_analog_rail_bias/example/example_0455/README.md), [B21](../../../functional_block_analog_rail_bias/example/example_0456/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | R7 · 100K | [B22](../../../functional_block_analog_resistor/example/example_0234/README.md) |
| [Transistor](../../../../navigation/functional_block/analog/transistor/README.md) | Q3 · DMG3415U | [B23](../../../functional_block_analog_transistor/example/example_0053/README.md) |
| [Fuel gauge](../../../../navigation/functional_block/battery/fuel_gauge/README.md) | X2 · MAX17048/T | [B24](../../../functional_block_battery_fuel_gauge/example/example_0005/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | JP1 · 16 pads · 2.54 mm | [B25](../../../functional_block_connector_header/example/example_0792/README.md) |
| [Power · JST PH](../../../../navigation/functional_block/connector/power/jst/ph/2_mm/README.md) | X1 · 2 pads · 2 mm | [B26](../../../functional_block_connector_jst/example/example_0048/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | X3 · USB C | [B27](../../../functional_block_connector_usb/example/example_0114/README.md) |
| [Status](../../../../navigation/functional_block/indicator/status/README.md) | LED1 · WS2812B_SK6805_1515 | [B28](../../../functional_block_indicator_status/example/example_0171/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | 5 × KMR2 | [B29](../../../functional_block_input_switch/example/example_0258/README.md), [B30](../../../functional_block_input_switch/example/example_0259/README.md), [B31](../../../functional_block_input_switch/example/example_0260/README.md), [B32](../../../functional_block_input_switch/example/example_0261/README.md), [B33](../../../functional_block_input_switch/example/example_0262/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 2 × 10uF · 1uF | [B35](../../../functional_block_power_supply_bypass/example/example_0572/README.md), [B36](../../../functional_block_power_supply_bypass/example/example_0573/README.md), [B37](../../../functional_block_power_supply_bypass/example/example_0574/README.md) |
| [Reset bias](../../../../navigation/functional_block/programming/reset_bias/README.md) | R1 · 10K | [B38](../../../functional_block_programming_reset_bias/example/example_0047/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | TP1 · TESTPOINTROUND1.5MMNO | [B39](../../../functional_block_test_contact/example/example_0273/README.md) |
<!-- pattern-examples:end -->
