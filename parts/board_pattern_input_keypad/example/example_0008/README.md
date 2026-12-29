<!-- pattern-examples:start -->
# Adafruit Neo Key 1x4 QT I2 C · example_0008

[board_pattern_input_keypad](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_neo_key_1x4_pcb_adafruit_neo_key_1x4_qt_i2_c_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dd3878)

[<img src="../../../oomp_project_github_adafruit_adafruit_neo_key_1x4_pcb_adafruit_neo_key_1x4_qt_i2_c_current/oomp_normalized/presentation/module_square.svg" width="540" alt="dd3878 modules">](../../../oomp_project_github_adafruit_adafruit_neo_key_1x4_pcb_adafruit_neo_key_1x4_qt_i2_c_current/README.md#inside-the-board)

Source · adafruit · dd3878 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_neo_key_1x4_pcb_adafruit_neo_key_1x4_qt_i2_c_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Addressable LED](../../../../navigation/functional_block/indicator/addressable_led/README.md) | LED1 · WS2812B_SK6812E | [B1](../../../functional_block_indicator_addressable_led/example/example_0008/README.md) |
| [Buffer](../../../../navigation/functional_block/communication/buffer/README.md) | IC3 · 74AHCT1G125DBV<br>Local bypass C2 (inferred) | [B2](../../../functional_block_communication_buffer/example/example_0007/README.md), [B17](../../../functional_block_power_supply_bypass/example/example_0680/README.md) |
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN3 · 4 pads · 1 mm | [B3](../../../functional_block_connector_i2c_stemma_qt/example/example_0181/README.md) |
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | R3 · 10K | [B4](../../../functional_block_configuration_resistor_network/example/example_0172/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D2 · GREEN | [B5](../../../functional_block_indicator_status_power/example/example_0072/README.md) |
| [I²C level shift](../../../../navigation/functional_block/level_translation/mosfet/dual_i2c/README.md) | Q2 · BSS138 | [B6](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0030/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/atsamd09d14amu/README.md) | IC2 · ATSAMD09D14A-MU | [B7](../../../functional_block_controller_microcontroller_atsamd09d14amu/example/example_0006/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) | U2 · AP2112K-3.3<br>Output bypass C3 · Output bypass C4 | [B8](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0058/README.md) |
| [Address](../../../../navigation/functional_block/configuration/address/README.md) | 4 × SOLDERJUMPER | [B9](../../../functional_block_configuration_address/example/example_0124/README.md), [B10](../../../functional_block_configuration_address/example/example_0123/README.md), [B11](../../../functional_block_configuration_address/example/example_0039/README.md), [B12](../../../functional_block_configuration_address/example/example_0119/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | 4 × SWITCH_PUSHBUTTON_KAILH_SOCKET | [B13](../../../functional_block_input_switch/example/example_0370/README.md), [B14](../../../functional_block_input_switch/example/example_0371/README.md), [B15](../../../functional_block_input_switch/example/example_0372/README.md), [B16](../../../functional_block_input_switch/example/example_0373/README.md) |
| [VCC rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 4 × 1uF | [B18](../../../functional_block_power_supply_bypass/example/example_0734/README.md), [B19](../../../functional_block_power_supply_bypass/example/example_0734/README.md), [B20](../../../functional_block_power_supply_bypass/example/example_0734/README.md), [B21](../../../functional_block_power_supply_bypass/example/example_0734/README.md) |
| [Debug bias](../../../../navigation/functional_block/programming/debug_bias/README.md) | R7 · 10K | [B22](../../../functional_block_programming_debug_bias/example/example_0004/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | 3 × TESTPOINTROUND1.5MM | [B23](../../../functional_block_test_contact/example/example_0358/README.md), [B24](../../../functional_block_test_contact/example/example_0359/README.md), [B25](../../../functional_block_test_contact/example/example_0360/README.md) |
<!-- pattern-examples:end -->
