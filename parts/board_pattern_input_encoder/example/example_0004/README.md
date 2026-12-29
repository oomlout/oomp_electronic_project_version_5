<!-- pattern-examples:start -->
# Adafruit I2 C QT Rotary Encoder · example_0004

[board_pattern_input_encoder](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_i2_c_qt_rotary_encoder_pcb_adafruit_i2_c_qt_rotary_encoder_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=640186)

[<img src="../../../oomp_project_github_adafruit_adafruit_i2_c_qt_rotary_encoder_pcb_adafruit_i2_c_qt_rotary_encoder_current/oomp_normalized/presentation/module_square.svg" width="540" alt="640186 modules">](../../../oomp_project_github_adafruit_adafruit_i2_c_qt_rotary_encoder_pcb_adafruit_i2_c_qt_rotary_encoder_current/README.md#inside-the-board)

Source · adafruit · 640186 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_i2_c_qt_rotary_encoder_pcb_adafruit_i2_c_qt_rotary_encoder_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) | U1 · AP2112K-3.3<br>Input bypass C2 · Output bypass C3 | [B1](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0040/README.md) |
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN3 · 4 pads · 1 mm | [B2](../../../functional_block_connector_i2c_stemma_qt/example/example_0148/README.md) |
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | R6 · 10K | [B3](../../../functional_block_configuration_resistor_network/example/example_0107/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D1 · GREEN | [B4](../../../functional_block_indicator_status_power/example/example_0072/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | D2 · red | [B5](../../../functional_block_indicator_activity/example/example_0141/README.md) |
| [I²C level shift](../../../../navigation/functional_block/level_translation/mosfet/dual_i2c/README.md) | Q2 · BSS138 | [B6](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0030/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/atsamd09d14amu/README.md) | IC1 · ATSAMD09D14A-MU<br>Local bypass C4 | [B7](../../../functional_block_controller_microcontroller_atsamd09d14amu/example/example_0004/README.md) |
| [Address](../../../../navigation/functional_block/configuration/address/README.md) | 3 × SOLDERJUMPER | [B8](../../../functional_block_configuration_address/example/example_0039/README.md), [B9](../../../functional_block_configuration_address/example/example_0124/README.md), [B10](../../../functional_block_configuration_address/example/example_0123/README.md) |
| [Addressable LED](../../../../navigation/functional_block/indicator/addressable_led/README.md) | LED1 · WS2812B_SK6812E | [B11](../../../functional_block_indicator_addressable_led/example/example_0084/README.md) |
| [Rotary encoder](../../../../navigation/functional_block/input/rotary_encoder/README.md) | SW1 · ENCODER_PLUS_SWITCH_PEC11_BOURNS | [B12](../../../functional_block_input_rotary_encoder/example/example_0005/README.md) |
| [Debug bias](../../../../navigation/functional_block/programming/debug_bias/README.md) | R1 · 10K | [B13](../../../functional_block_programming_debug_bias/example/example_0004/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | 3 × TPTP15R | [B14](../../../functional_block_test_contact/example/example_0259/README.md), [B15](../../../functional_block_test_contact/example/example_0403/README.md), [B16](../../../functional_block_test_contact/example/example_0404/README.md) |
<!-- pattern-examples:end -->
