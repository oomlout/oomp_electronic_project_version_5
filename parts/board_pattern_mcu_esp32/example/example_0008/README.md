<!-- pattern-examples:start -->
# Adafruit ESP32 Feather · example_0008

[board_pattern_mcu_esp32](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_esp32_feather_v2_pcb_adafruit_esp32_feather_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=27b301)

[<img src="../../../oomp_project_github_adafruit_adafruit_esp32_feather_v2_pcb_adafruit_esp32_feather_current/oomp_normalized/presentation/module_square.svg" width="540" alt="27b301 modules">](../../../oomp_project_github_adafruit_adafruit_esp32_feather_v2_pcb_adafruit_esp32_feather_current/README.md#inside-the-board)

Source · adafruit · 27b301 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_esp32_feather_v2_pcb_adafruit_esp32_feather_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Charger](../../../../navigation/functional_block/battery/charger/mcp73831/README.md) | U3 · MCP73831T-2ACI/OT | [B1](../../../functional_block_battery_charger_mcp73831/example/example_0005/README.md) |
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN1 · 4 pads · 1 mm | [B2](../../../functional_block_connector_i2c_stemma_qt/example/example_0038/README.md) |
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | 47K · 10K | [B3](../../../functional_block_configuration_resistor_network/example/example_0054/README.md), [B4](../../../functional_block_configuration_resistor_network/example/example_0055/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | ORANGE · RED | [B5](../../../functional_block_indicator_activity/example/example_0061/README.md), [B6](../../../functional_block_indicator_activity/example/example_0062/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/esp32/README.md) | X3 · ESP32-PICO-MINI-02MINI | [B7](../../../functional_block_controller_microcontroller_esp32/example/example_0005/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112/README.md) | U1 · AP2112-3.3 | [B8](../../../functional_block_power_supply_linear_regulator_ap2112/example/example_0005/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112/README.md) | U2 · AP2112-3.3<br>Output bypass C13 · Output bypass C8 | [B9](../../../functional_block_power_supply_linear_regulator_ap2112/example/example_0006/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 2 × 10µF · 2 × 1uF | [B10](../../../functional_block_analog_capacitor/example/example_0071/README.md), [B11](../../../functional_block_analog_capacitor/example/example_0072/README.md), [B12](../../../functional_block_analog_capacitor/example/example_0073/README.md), [B13](../../../functional_block_analog_capacitor/example/example_0074/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D4 · MBR540 | [B14](../../../functional_block_analog_diode/example/example_0069/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2 × 200K · 2 × 5.1K + 1 more | [B15](../../../functional_block_analog_rail_bias/example/example_0635/README.md), [B16](../../../functional_block_analog_rail_bias/example/example_0120/README.md), [B17](../../../functional_block_analog_rail_bias/example/example_0121/README.md), [B18](../../../functional_block_analog_rail_bias/example/example_0545/README.md), [B19](../../../functional_block_analog_rail_bias/example/example_0546/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | R7 · 100K | [B20](../../../functional_block_analog_resistor/example/example_0103/README.md) |
| [Transistor](../../../../navigation/functional_block/analog/transistor/README.md) | DMG3415U · DUAL NPN | [B21](../../../functional_block_analog_transistor/example/example_0014/README.md), [B22](../../../functional_block_analog_transistor/example/example_0015/README.md) |
| [Usb uart](../../../../navigation/functional_block/communication/usb_uart/cp2102/README.md) | IC3 · CP2102N-24<br>Local bypass C10 (inferred) | [B23](../../../functional_block_communication_usb_uart_cp2102/example/example_0001/README.md), [B35](../../../functional_block_power_supply_bypass/example/example_0231/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | JP1 · 16 pads · 2.54 mm | [B24](../../../functional_block_connector_header/example/example_0209/README.md) |
| [Power · JST PH](../../../../navigation/functional_block/connector/power/jst/ph/2_mm/README.md) | X1 · 2 pads · 2 mm | [B25](../../../functional_block_connector_jst/example/example_0009/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | X6 · USB Type C | [B26](../../../functional_block_connector_usb/example/example_0063/README.md) |
| [Status](../../../../navigation/functional_block/indicator/status/README.md) | LED1 · WS2812B3535 | [B27](../../../functional_block_indicator_status/example/example_0128/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | 2 × KMR2 | [B28](../../../functional_block_input_switch/example/example_0088/README.md), [B29](../../../functional_block_input_switch/example/example_0119/README.md) |
| [VBUS rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C11 · 0.1uF | [B30](../../../functional_block_power_supply_bypass/example/example_0049/README.md) |
| [3.45V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C12 · 0.1uF | [B31](../../../functional_block_power_supply_bypass/example/example_0230/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 2 × 10uF · 1uF | [B32](../../../functional_block_power_supply_bypass/example/example_0671/README.md), [B33](../../../functional_block_power_supply_bypass/example/example_0671/README.md), [B36](../../../functional_block_power_supply_bypass/example/example_0752/README.md) |
| [VBAT rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C3 · 10µF | [B34](../../../functional_block_power_supply_bypass/example/example_0578/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | 2 × TPB1,27 | [B37](../../../functional_block_test_contact/example/example_0071/README.md), [B38](../../../functional_block_test_contact/example/example_0072/README.md) |
<!-- pattern-examples:end -->
