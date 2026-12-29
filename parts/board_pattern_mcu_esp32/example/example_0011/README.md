<!-- pattern-examples:start -->
# Adafruit QT Py ESP32 S3 · example_0011

[board_pattern_mcu_esp32](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_qt_py_esp32_s3_pcb_adafruit_qt_py_esp32_s3_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3a8b43)

[<img src="../../../oomp_project_github_adafruit_adafruit_qt_py_esp32_s3_pcb_adafruit_qt_py_esp32_s3_current/oomp_normalized/presentation/module_square.svg" width="540" alt="3a8b43 modules">](../../../oomp_project_github_adafruit_adafruit_qt_py_esp32_s3_pcb_adafruit_qt_py_esp32_s3_current/README.md#inside-the-board)

Source · adafruit · 3a8b43 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_qt_py_esp32_s3_pcb_adafruit_qt_py_esp32_s3_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · usb

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN1 · 4 pads · 1 mm | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0084/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/esp32/README.md) | X2 · ESP32-S3QFN54 | [B2](../../../functional_block_controller_microcontroller_esp32/example/example_0007/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) | U1 · AP2112K-3.3<br>Input bypass C1 · Output bypass C6 (inferred) | [B3](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0052/README.md), [B30](../../../functional_block_power_supply_bypass/example/example_0673/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 2 × 1uF · 0.1uF + 2 more | [B4](../../../functional_block_analog_capacitor/example/example_0109/README.md), [B5](../../../functional_block_analog_capacitor/example/example_0432/README.md), [B6](../../../functional_block_analog_capacitor/example/example_0203/README.md), [B7](../../../functional_block_analog_capacitor/example/example_0433/README.md), [B8](../../../functional_block_analog_capacitor/example/example_0110/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | 2 ×   NSR0320 | [B9](../../../functional_block_analog_diode/example/example_0053/README.md), [B10](../../../functional_block_analog_diode/example/example_0100/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2 × 5.1K · 1Meg | [B11](../../../functional_block_analog_rail_bias/example/example_0293/README.md), [B12](../../../functional_block_analog_rail_bias/example/example_0244/README.md), [B13](../../../functional_block_analog_rail_bias/example/example_0245/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | R3 · 0 | [B14](../../../functional_block_analog_resistor/example/example_0121/README.md) |
| [Crystal](../../../../navigation/functional_block/clock/crystal/README.md) | Y1 · 40MHz | [B15](../../../functional_block_clock_crystal/example/example_0022/README.md) |
| [Load capacitor](../../../../navigation/functional_block/clock/load_capacitor/README.md) | C17 · 16pF | [B16](../../../functional_block_clock_load_capacitor/example/example_0003/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | JP1 · 7 pads · 2.54 mm | [B17](../../../functional_block_connector_header_qt_py/example/example_0001/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | JP3 · 7 pads · 2.54 mm | [B18](../../../functional_block_connector_header_qt_py/example/example_0002/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | X6 · USB TYPE C | [B19](../../../functional_block_connector_usb/example/example_0133/README.md) |
| [Status](../../../../navigation/functional_block/indicator/status/README.md) | LED1 · WS2812B_SK6805_1515 | [B20](../../../functional_block_indicator_status/example/example_0140/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | Q1 · BOOT0 | [B21](../../../functional_block_input_switch/example/example_0166/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 4 × 0.1uF · 4 × 1uF | [B22](../../../functional_block_power_supply_bypass/example/example_0674/README.md), [B23](../../../functional_block_power_supply_bypass/example/example_0674/README.md), [B24](../../../functional_block_power_supply_bypass/example/example_0674/README.md), [B25](../../../functional_block_power_supply_bypass/example/example_0674/README.md), [B26](../../../functional_block_power_supply_bypass/example/example_0104/README.md), [B27](../../../functional_block_power_supply_bypass/example/example_0104/README.md), [B28](../../../functional_block_power_supply_bypass/example/example_0104/README.md), [B29](../../../functional_block_power_supply_bypass/example/example_0104/README.md) |
| [Inductor](../../../../navigation/functional_block/power_supply/inductor/README.md) | L1 · 2nH | [B31](../../../functional_block_power_supply_inductor/example/example_0008/README.md) |
| [Reset](../../../../navigation/functional_block/programming/reset/README.md) | Q2 · reset | [B32](../../../functional_block_programming_reset/example/example_0054/README.md) |
| [Reset bias](../../../../navigation/functional_block/programming/reset_bias/README.md) | R1 · 10K | [B33](../../../functional_block_programming_reset_bias/example/example_0025/README.md) |
| [Antenna](../../../../navigation/functional_block/rf/antenna/README.md) | X1 · 2.4 GHz Antenna | [B34](../../../functional_block_rf_antenna/example/example_0001/README.md) |
| [Matching capacitor](../../../../navigation/functional_block/rf/matching_capacitor/README.md) | C9 · TBD | [B35](../../../functional_block_rf_matching_capacitor/example/example_0002/README.md) |
| [Matching link](../../../../navigation/functional_block/rf/matching_link/README.md) | L2 · 0 ohm | [B36](../../../functional_block_rf_matching_link/example/example_0002/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | 2 × TPB1,27 · TESTPOINT_MINUS + 1 more | [B37](../../../functional_block_test_contact/example/example_0165/README.md), [B38](../../../functional_block_test_contact/example/example_0145/README.md), [B39](../../../functional_block_test_contact/example/example_0167/README.md), [B40](../../../functional_block_test_contact/example/example_0149/README.md) |
<!-- pattern-examples:end -->
