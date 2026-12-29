<!-- pattern-examples:start -->
# Adafruit 2.13in Tri Color e Ink Display · example_0004

[board_pattern_display_e_paper](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_e_paper_display_breakout_pcbs_adafruit_2_13in_tri_color_e_ink_display_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=184dd4)

[<img src="../../../oomp_project_github_adafruit_adafruit_e_paper_display_breakout_pcbs_adafruit_2_13in_tri_color_e_ink_display_current/oomp_normalized/presentation/module_square.svg" width="540" alt="184dd4 modules">](../../../oomp_project_github_adafruit_adafruit_e_paper_display_breakout_pcbs_adafruit_2_13in_tri_color_e_ink_display_current/README.md#inside-the-board)

Source · adafruit · 184dd4 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_e_paper_display_breakout_pcbs_adafruit_2_13in_tri_color_e_ink_display_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · spi

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [E paper](../../../../navigation/functional_block/display/e_paper/README.md) | EINK1 · EINK_EPD0231 | [B1](../../../functional_block_display_e_paper/example/example_0004/README.md) |
| [Display bias](../../../../navigation/functional_block/power_supply/display_bias/README.md) | Q5 · IRLML0100 | [B2](../../../functional_block_power_supply_display_bias/example/example_0003/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/mic5225/README.md) | U2 · MIC5225-3.3<br>Input bypass C20 · Output bypass C21 | [B3](../../../functional_block_power_supply_linear_regulator_mic5225/example/example_0003/README.md) |
| [Buffer](../../../../navigation/functional_block/communication/buffer/74hct245/README.md) | IC1 · 74HCT245DW | [B4](../../../functional_block_communication_buffer_74hct245/example/example_0002/README.md) |
| [Enable pullup](../../../../navigation/functional_block/configuration/enable_pullup/README.md) | R1 · 100K | [B5](../../../functional_block_configuration_enable_pullup/example/example_0001/README.md) |
| [Pullup](../../../../navigation/functional_block/configuration/pullup/README.md) | 3 × 100K | [B6](../../../functional_block_configuration_pullup/example/example_0003/README.md), [B7](../../../functional_block_configuration_pullup/example/example_0004/README.md), [B8](../../../functional_block_configuration_pullup/example/example_0005/README.md) |
| [SPI header](../../../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | JP2 · 13 pads · 2.54 mm | [B9](../../../functional_block_connector_header/example/example_0047/README.md) |
| [Removable](../../../../navigation/functional_block/memory/removable/README.md) | X1 · MICROSD | [B10](../../../functional_block_memory_removable/example/example_0002/README.md) |
| [Sram](../../../../navigation/functional_block/memory/sram/spi/README.md) | U4 · 23K640-I/SN<br>Local bypass C1 (inferred) | [B11](../../../functional_block_memory_sram_spi/example/example_0001/README.md), [B13](../../../functional_block_power_supply_bypass/example/example_0032/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C15 · 10uF/10V+ | [B12](../../../functional_block_power_supply_bypass/example/example_0031/README.md) |
| [Reset bias](../../../../navigation/functional_block/programming/reset_bias/README.md) | R6 · 100K | [B14](../../../functional_block_programming_reset_bias/example/example_0004/README.md) |
<!-- pattern-examples:end -->
