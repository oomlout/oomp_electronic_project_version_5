<!-- pattern-examples:start -->
# Adafruit Matrix Portal M4 · example_0004

[board_pattern_lighting_controller](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_matrix_portal_m4_pcb_adafruit_matrix_portal_m4_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a7e35e)

[<img src="../../../oomp_project_github_adafruit_adafruit_matrix_portal_m4_pcb_adafruit_matrix_portal_m4_current/oomp_normalized/presentation/module_square.svg" width="540" alt="a7e35e modules">](../../../oomp_project_github_adafruit_adafruit_matrix_portal_m4_pcb_adafruit_matrix_portal_m4_current/README.md#inside-the-board)

Source · adafruit · a7e35e · partial

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_matrix_portal_m4_pcb_adafruit_matrix_portal_m4_current/oomp_normalized/analysis/functional_blocks.yaml)

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN1 · 4 pads · 1 mm | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0133/README.md) |
| [Sew tabs](../../../../navigation/functional_block/connector/sew_tab/README.md) | TP1 · SEWTAP_SMTNUTM3 | [B2](../../../functional_block_connector_sew_tab/example/example_0014/README.md) |
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | R10 · 5.1K | [B3](../../../functional_block_configuration_resistor_network/example/example_0207/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | 2 × GREEN | [B4](../../../functional_block_indicator_status_power/example/example_0083/README.md), [B5](../../../functional_block_indicator_status_power/example/example_0084/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | L0 · RED | [B6](../../../functional_block_indicator_activity/example/example_0235/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/atsamd51j19/README.md) | U$1 · ATSAMD51J19 | [B7](../../../functional_block_controller_microcontroller_atsamd51j19/example/example_0004/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/README.md) | U2 · AP2112K-3.3<br>Input bypass C2 · Output bypass C11 · Output bypass C3 | [B8](../../../functional_block_power_supply_linear_regulator/example/example_0017/README.md) |
| [Motion sensor](../../../../navigation/functional_block/sensor/motion/lis3dhtr/README.md) | U4 · LIS3DHTR | [B9](../../../functional_block_sensor_motion_lis3dhtr/example/example_0004/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | .1u · 0.1uF + 2 more | [B10](../../../functional_block_analog_capacitor/example/example_0368/README.md), [B11](../../../functional_block_analog_capacitor/example/example_0369/README.md), [B12](../../../functional_block_analog_capacitor/example/example_0370/README.md), [B13](../../../functional_block_analog_capacitor/example/example_0371/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D2 · 3.6V | [B14](../../../functional_block_analog_diode/example/example_0210/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 3 × 10K · 1K | [B15](../../../functional_block_analog_rail_bias/example/example_0473/README.md), [B16](../../../functional_block_analog_rail_bias/example/example_0474/README.md), [B17](../../../functional_block_analog_rail_bias/example/example_0475/README.md), [B18](../../../functional_block_analog_rail_bias/example/example_0476/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | R9 · 1K | [B19](../../../functional_block_analog_resistor/example/example_0238/README.md) |
| [Radio](../../../../navigation/functional_block/communication/radio/README.md) | X6 · ESP32_WROOM32 | [B20](../../../functional_block_communication_radio/example/example_0004/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | 2 × SOLDERJUMPER_2WAY | [B21](../../../functional_block_configuration_strap/example/example_0262/README.md), [B22](../../../functional_block_configuration_strap/example/example_0263/README.md) |
| [SWD header](../../../../navigation/functional_block/connector/swd/header/2_54_mm/README.md) | JP1 · 11 pads · 2.54 mm | [B23](../../../functional_block_connector_header/example/example_0825/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/README.md) | X1 · 36 pads | [B24](../../../functional_block_connector_header_matrix/example/example_0003/README.md) |
| [Power and data · JST PH](../../../../navigation/functional_block/connector/power_and_data/jst/ph/2_mm/README.md) | SENSE0 · 3 pads · 2 mm | [B25](../../../functional_block_connector_jst/example/example_0051/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | X5 · USB TYPE C | [B26](../../../functional_block_connector_usb/example/example_0118/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | 3 × TL3330AF260QG | [B27](../../../functional_block_input_switch/example/example_0275/README.md), [B28](../../../functional_block_input_switch/example/example_0276/README.md), [B29](../../../functional_block_input_switch/example/example_0277/README.md) |
| [Integrated](../../../../navigation/functional_block/level_translation/integrated/README.md) | 2 × 74AHCT245<br>Local bypass C5 (inferred) | [B30](../../../functional_block_level_translation_integrated/example/example_0003/README.md), [B31](../../../functional_block_level_translation_integrated/example/example_0004/README.md), [B40](../../../functional_block_power_supply_bypass/example/example_0591/README.md) |
| [Addressable LED](../../../../navigation/functional_block/lighting/addressable_led/ws2812/README.md) | LED1 · WS2812B3535 | [B32](../../../functional_block_lighting_addressable_led_ws2812/example/example_0070/README.md) |
| [Flash](../../../../navigation/functional_block/memory/flash/README.md) | U3 · GD25Q16<br>Local bypass C10 (inferred) | [B33](../../../functional_block_memory_flash/example/example_0025/README.md), [B34](../../../functional_block_power_supply_bypass/example/example_0585/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 4 × .1u · 3 × 10uF + 1 more | [B35](../../../functional_block_power_supply_bypass/example/example_0586/README.md), [B36](../../../functional_block_power_supply_bypass/example/example_0587/README.md), [B37](../../../functional_block_power_supply_bypass/example/example_0588/README.md), [B38](../../../functional_block_power_supply_bypass/example/example_0589/README.md), [B39](../../../functional_block_power_supply_bypass/example/example_0590/README.md), [B41](../../../functional_block_power_supply_bypass/example/example_0592/README.md), [B42](../../../functional_block_power_supply_bypass/example/example_0593/README.md), [B43](../../../functional_block_power_supply_bypass/example/example_0594/README.md) |
| [VCC rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C4 · 10uF | [B44](../../../functional_block_power_supply_bypass/example/example_0595/README.md) |
| [+5V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C7 · 10uF | [B45](../../../functional_block_power_supply_bypass/example/example_0596/README.md) |
| [Reset bias](../../../../navigation/functional_block/programming/reset_bias/README.md) | 10K · 5.1K | [B46](../../../functional_block_programming_reset_bias/example/example_0050/README.md), [B47](../../../functional_block_programming_reset_bias/example/example_0051/README.md) |
<!-- pattern-examples:end -->
