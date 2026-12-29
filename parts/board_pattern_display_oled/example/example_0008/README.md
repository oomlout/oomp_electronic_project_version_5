<!-- pattern-examples:start -->
# Adafruit Grayscale 1.5 inch 128x128 OLED · example_0008

[board_pattern_display_oled](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_grayscale_1_5_inch_128x128_oled_pcb_adafruit_grayscale_1_5_inch_128x128_oled_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=480c7c)

[<img src="../../../oomp_project_github_adafruit_adafruit_grayscale_1_5_inch_128x128_oled_pcb_adafruit_grayscale_1_5_inch_128x128_oled_current/oomp_normalized/presentation/module_square.svg" width="540" alt="480c7c modules">](../../../oomp_project_github_adafruit_adafruit_grayscale_1_5_inch_128x128_oled_pcb_adafruit_grayscale_1_5_inch_128x128_oled_current/README.md#inside-the-board)

Source · adafruit · 480c7c · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_grayscale_1_5_inch_128x128_oled_pcb_adafruit_grayscale_1_5_inch_128x128_oled_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c · spi

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Panel](../../../../navigation/functional_block/display/panel/oled/README.md) | X1 · OLED_1.5_128X128_MONO | [B1](../../../functional_block_display_panel_oled/example/example_0007/README.md) |
| [Switching converter](../../../../navigation/functional_block/power_supply/switching_converter/boost/README.md) | U3 · FAN5331SX<br>Input bypass C7 (inferred) | [B2](../../../functional_block_power_supply_switching_converter_boost/example/example_0003/README.md), [B16](../../../functional_block_power_supply_bypass/example/example_0680/README.md) |
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN1 · 4 pads · 1 mm | [B3](../../../functional_block_connector_i2c_stemma_qt/example/example_0100/README.md) |
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | 2 × 10K | [B4](../../../functional_block_configuration_resistor_network/example/example_0092/README.md), [B5](../../../functional_block_configuration_resistor_network/example/example_0145/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D1 · GREEN | [B6](../../../functional_block_indicator_status_power/example/example_0096/README.md) |
| [I²C level shift](../../../../navigation/functional_block/level_translation/mosfet/dual_i2c/README.md) | Q2 · BSS138 | [B7](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0026/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) | U2 · AP2112K-3.3<br>Input bypass C2 · Output bypass C1 · Output bypass C3 | [B8](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0027/README.md) |
| [Address](../../../../navigation/functional_block/configuration/address/README.md) | SJ3 · SOLDERJUMPER | [B9](../../../functional_block_configuration_address/example/example_0054/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | 2 × SOLDERJUMPERCLOSED | [B10](../../../functional_block_configuration_strap/example/example_0110/README.md), [B11](../../../functional_block_configuration_strap/example/example_0111/README.md) |
| [Diode](../../../../navigation/functional_block/level_translation/diode/README.md) | 3 × 1N4148 | [B12](../../../functional_block_level_translation_diode/example/example_0014/README.md), [B13](../../../functional_block_level_translation_diode/example/example_0015/README.md), [B14](../../../functional_block_level_translation_diode/example/example_0016/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 10uF · 1uF | [B15](../../../functional_block_power_supply_bypass/example/example_0748/README.md), [B17](../../../functional_block_power_supply_bypass/example/example_0770/README.md) |
| [Reset](../../../../navigation/functional_block/programming/reset/README.md) | IC5 · APX803 | [B18](../../../functional_block_programming_reset/example/example_0091/README.md) |
<!-- pattern-examples:end -->
