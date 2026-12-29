<!-- pattern-examples:start -->
# Adafruit 1.3in 128x64 OLED STEMMA QT · example_0025

[board_pattern_display_oled](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_1_3inch_128x64_mono_oled_pcb_adafruit_1_3in_128x64_oled_stemma_qt_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f2a7ab)

[<img src="../../../oomp_project_github_adafruit_adafruit_1_3inch_128x64_mono_oled_pcb_adafruit_1_3in_128x64_oled_stemma_qt_current/oomp_normalized/presentation/module_square.svg" width="540" alt="f2a7ab modules">](../../../oomp_project_github_adafruit_adafruit_1_3inch_128x64_mono_oled_pcb_adafruit_1_3in_128x64_oled_stemma_qt_current/README.md#inside-the-board)

Source · adafruit · f2a7ab · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_1_3inch_128x64_mono_oled_pcb_adafruit_1_3in_128x64_oled_stemma_qt_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c · spi

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Panel](../../../../navigation/functional_block/display/panel/oled/README.md) | U1 · UG-2864HSWEG01<br>Local bypass C14 | [B1](../../../functional_block_display_panel_oled/example/example_0018/README.md) |
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN1 · 4 pads · 1 mm | [B2](../../../functional_block_connector_i2c_stemma_qt/example/example_0100/README.md) |
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | 2 × 10K | [B3](../../../functional_block_configuration_resistor_network/example/example_0293/README.md), [B4](../../../functional_block_configuration_resistor_network/example/example_0145/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D1 · GREEN | [B5](../../../functional_block_indicator_status_power/example/example_0096/README.md) |
| [I²C level shift](../../../../navigation/functional_block/level_translation/mosfet/dual_i2c/README.md) | Q2 · BSS138 | [B6](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0026/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) | U2 · AP2112K-3.3<br>Input bypass C2 · Output bypass C1 · Output bypass C3 | [B7](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0027/README.md) |
| [Address](../../../../navigation/functional_block/configuration/address/README.md) | SJ3 · SOLDERJUMPER | [B8](../../../functional_block_configuration_address/example/example_0054/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | 2 × SOLDERJUMPERCLOSED | [B9](../../../functional_block_configuration_strap/example/example_0393/README.md), [B10](../../../functional_block_configuration_strap/example/example_0394/README.md) |
| [Diode](../../../../navigation/functional_block/level_translation/diode/README.md) | 3 × 1N4148 | [B11](../../../functional_block_level_translation_diode/example/example_0014/README.md), [B12](../../../functional_block_level_translation_diode/example/example_0015/README.md), [B13](../../../functional_block_level_translation_diode/example/example_0016/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 10uF · 1uF | [B14](../../../functional_block_power_supply_bypass/example/example_0748/README.md), [B15](../../../functional_block_power_supply_bypass/example/example_0770/README.md) |
| [Reset](../../../../navigation/functional_block/programming/reset/README.md) | IC5 · APX803 | [B16](../../../functional_block_programming_reset/example/example_0091/README.md) |
<!-- pattern-examples:end -->
