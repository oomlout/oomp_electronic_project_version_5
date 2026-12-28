<!-- pattern-examples:start -->
# Adafruit Matrix Portal S3 · example_0001

[board_pattern_lighting_controller](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_matrix_portal_s3_pcb_adafruit_matrix_portal_s3_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0bf51b)

[<img src="../../../oomp_project_github_adafruit_adafruit_matrix_portal_s3_pcb_adafruit_matrix_portal_s3_current/oomp_normalized/presentation/module_square.svg" width="540" alt="0bf51b modules">](../../../oomp_project_github_adafruit_adafruit_matrix_portal_s3_pcb_adafruit_matrix_portal_s3_current/README.md#inside-the-board)

Source · adafruit · 0bf51b · partial

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_matrix_portal_s3_pcb_adafruit_matrix_portal_s3_current/oomp_normalized/analysis/functional_blocks.yaml)

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN1 · 4 pads · 1 mm | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0014/README.md) |
| [Sew tabs](../../../../navigation/functional_block/connector/sew_tab/README.md) | TP1 · SEWTAP_SMTNUTM3 | [B2](../../../functional_block_connector_sew_tab/example/example_0002/README.md) |
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | R10 · 5.1K Pack | [B3](../../../functional_block_configuration_resistor_network/example/example_0014/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | 2 × GREEN | [B4](../../../functional_block_indicator_status_power/example/example_0004/README.md), [B5](../../../functional_block_indicator_status_power/example/example_0005/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | L0 · RED | [B6](../../../functional_block_indicator_activity/example/example_0014/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/esp32/README.md) | U3 · ESP32-S3-WROOM | [B7](../../../functional_block_controller_microcontroller_esp32/example/example_0001/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/README.md) | U2 · AP2112K-3.3<br>Input bypass C2 · Output bypass C11 · Output bypass C3 | [B8](../../../functional_block_power_supply_linear_regulator/example/example_0001/README.md) |
| [Motion sensor](../../../../navigation/functional_block/sensor/motion/lis3dhtr/README.md) | U4 · LIS3DHTR<br>Local bypass C24 | [B9](../../../functional_block_sensor_motion_lis3dhtr/example/example_0001/README.md) |
| [Optical sensor](../../../../navigation/functional_block/sensor/optical/phototransistor/README.md) | U6 · ALS-PT19 | [B10](../../../functional_block_sensor_optical_phototransistor/example/example_0001/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 2 × 1uF | [B11](../../../functional_block_analog_capacitor/example/example_0020/README.md), [B12](../../../functional_block_analog_capacitor/example/example_0021/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D2 · 3.6V | [B13](../../../functional_block_analog_diode/example/example_0012/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2 × 10K · 1Meg | [B14](../../../functional_block_analog_rail_bias/example/example_0023/README.md), [B15](../../../functional_block_analog_rail_bias/example/example_0024/README.md), [B16](../../../functional_block_analog_rail_bias/example/example_0025/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | R9 · 1K | [B17](../../../functional_block_analog_resistor/example/example_0053/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | 2 × SOLDERJUMPER_2WAY | [B18](../../../functional_block_configuration_strap/example/example_0008/README.md), [B19](../../../functional_block_configuration_strap/example/example_0009/README.md) |
| [UART header](../../../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | JP1 · 11 pads · 2.54 mm | [B20](../../../functional_block_connector_header/example/example_0060/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/README.md) | 20 pads · 16 pads | [B21](../../../functional_block_connector_header_matrix/example/example_0001/README.md), [B22](../../../functional_block_connector_header_matrix/example/example_0002/README.md) |
| [Power and data · JST PH](../../../../navigation/functional_block/connector/power_and_data/jst/ph/2_mm/README.md) | SENSE0 · 3 pads · 2 mm | [B23](../../../functional_block_connector_jst/example/example_0002/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | X5 · USB TYPE C | [B24](../../../functional_block_connector_usb/example/example_0007/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | 3 × TL3330AF260QG · KMR2 | [B25](../../../functional_block_input_switch/example/example_0013/README.md), [B26](../../../functional_block_input_switch/example/example_0014/README.md), [B27](../../../functional_block_input_switch/example/example_0015/README.md), [B28](../../../functional_block_input_switch/example/example_0016/README.md) |
| [Integrated](../../../../navigation/functional_block/level_translation/integrated/README.md) | 2 × 74AHCT245 | [B29](../../../functional_block_level_translation_integrated/example/example_0001/README.md), [B30](../../../functional_block_level_translation_integrated/example/example_0002/README.md) |
| [Addressable LED](../../../../navigation/functional_block/lighting/addressable_led/ws2812/README.md) | LED1 · WS2812B_3535FULL | [B31](../../../functional_block_lighting_addressable_led_ws2812/example/example_0001/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 5 × 10uF · 3 × 0.1uF | [B32](../../../functional_block_power_supply_bypass/example/example_0033/README.md), [B33](../../../functional_block_power_supply_bypass/example/example_0034/README.md), [B34](../../../functional_block_power_supply_bypass/example/example_0035/README.md), [B36](../../../functional_block_power_supply_bypass/example/example_0037/README.md), [B37](../../../functional_block_power_supply_bypass/example/example_0038/README.md), [B38](../../../functional_block_power_supply_bypass/example/example_0039/README.md), [B39](../../../functional_block_power_supply_bypass/example/example_0040/README.md), [B40](../../../functional_block_power_supply_bypass/example/example_0041/README.md) |
| [+5V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 0.1uF · 10uF | [B35](../../../functional_block_power_supply_bypass/example/example_0036/README.md), [B42](../../../functional_block_power_supply_bypass/example/example_0043/README.md) |
| [VCC rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C4 · 10uF | [B41](../../../functional_block_power_supply_bypass/example/example_0042/README.md) |
| [Reset bias](../../../../navigation/functional_block/programming/reset_bias/README.md) | R16 · 10K | [B43](../../../functional_block_programming_reset_bias/example/example_0005/README.md) |
<!-- pattern-examples:end -->
