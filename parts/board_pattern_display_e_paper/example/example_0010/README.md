<!-- pattern-examples:start -->
# Adafruit 1.54in e Ink Breakout with EYESPI · example_0010

[board_pattern_display_e_paper](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_e_paper_display_breakout_pcbs_adafruit_1_54in_e_ink_breakout_with_eyespi_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4b0ba4)

[<img src="../../../oomp_project_github_adafruit_adafruit_e_paper_display_breakout_pcbs_adafruit_1_54in_e_ink_breakout_with_eyespi_current/oomp_normalized/presentation/module_square.svg" width="540" alt="4b0ba4 modules">](../../../oomp_project_github_adafruit_adafruit_e_paper_display_breakout_pcbs_adafruit_1_54in_e_ink_breakout_with_eyespi_current/README.md#inside-the-board)

Source · adafruit · 4b0ba4 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_e_paper_display_breakout_pcbs_adafruit_1_54in_e_ink_breakout_with_eyespi_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · spi

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [E paper](../../../../navigation/functional_block/display/e_paper/README.md) | EINK1 · EINK_24PIN_154IN | [B1](../../../functional_block_display_e_paper/example/example_0010/README.md) |
| [Display bias](../../../../navigation/functional_block/power_supply/display_bias/README.md) | Q5 · IRLML0100 | [B2](../../../functional_block_power_supply_display_bias/example/example_0007/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2127/README.md) | U2 · AP2127K-3.3<br>Input bypass C20 · Output bypass C21 | [B3](../../../functional_block_power_supply_linear_regulator_ap2127/example/example_0008/README.md) |
| [Enable pullup](../../../../navigation/functional_block/configuration/enable_pullup/README.md) | R1 · 100K | [B4](../../../functional_block_configuration_enable_pullup/example/example_0001/README.md) |
| [Pullup](../../../../navigation/functional_block/configuration/pullup/README.md) | 3 × 100K | [B5](../../../functional_block_configuration_pullup/example/example_0003/README.md), [B6](../../../functional_block_configuration_pullup/example/example_0004/README.md), [B7](../../../functional_block_configuration_pullup/example/example_0005/README.md) |
| [Eyespi](../../../../navigation/functional_block/connector/fpc/eyespi/README.md) | X1 · EYE_SPI_DISPLAY_FLIP | [B8](../../../functional_block_connector_fpc_eyespi/example/example_0003/README.md) |
| [SPI header](../../../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | JP2 · 13 pads · 2.54 mm | [B9](../../../functional_block_connector_header/example/example_0047/README.md) |
| [74lvc245](../../../../navigation/functional_block/level_translation/integrated/74lvc245/README.md) | U1 · 74LVC245 | [B10](../../../functional_block_level_translation_integrated_74lvc245/example/example_0007/README.md) |
| [Removable](../../../../navigation/functional_block/memory/removable/README.md) | X2 · MICROSD | [B11](../../../functional_block_memory_removable/example/example_0020/README.md) |
| [Sram](../../../../navigation/functional_block/memory/sram/spi/README.md) | U4 · 23K640-I/SN<br>Local bypass C1 (inferred) | [B12](../../../functional_block_memory_sram_spi/example/example_0001/README.md), [B14](../../../functional_block_power_supply_bypass/example/example_0229/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 2 × 1uF · 10uF | [B13](../../../functional_block_power_supply_bypass/example/example_0748/README.md), [B15](../../../functional_block_power_supply_bypass/example/example_0229/README.md), [B16](../../../functional_block_power_supply_bypass/example/example_0229/README.md) |
| [Reset bias](../../../../navigation/functional_block/programming/reset_bias/README.md) | R6 · 100K | [B17](../../../functional_block_programming_reset_bias/example/example_0004/README.md) |
<!-- pattern-examples:end -->
