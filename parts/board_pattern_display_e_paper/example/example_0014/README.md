<!-- pattern-examples:start -->
# Adafruit e Ink Breakout Friend · example_0014

[board_pattern_display_e_paper](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_e_paper_display_breakout_pcbs_adafruit_e_ink_breakout_friend_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b95aa8)

[<img src="../../../oomp_project_github_adafruit_adafruit_e_paper_display_breakout_pcbs_adafruit_e_ink_breakout_friend_current/oomp_normalized/presentation/module_square.svg" width="540" alt="b95aa8 modules">](../../../oomp_project_github_adafruit_adafruit_e_paper_display_breakout_pcbs_adafruit_e_ink_breakout_friend_current/README.md#inside-the-board)

Source · adafruit · b95aa8 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_e_paper_display_breakout_pcbs_adafruit_e_ink_breakout_friend_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · spi

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [E paper](../../../../navigation/functional_block/display/e_paper/README.md) | EINK2 · EINK_24PIN_CONNECTOR | [B1](../../../functional_block_display_e_paper/example/example_0014/README.md) |
| [Display bias](../../../../navigation/functional_block/power_supply/display_bias/README.md) | Q5 · IRLML0100 | [B2](../../../functional_block_power_supply_display_bias/example/example_0011/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) | U2 · AP2112K-3.3<br>Input bypass C20 · Output bypass C1 · Output bypass C21 | [B3](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0051/README.md) |
| [Buffer](../../../../navigation/functional_block/communication/buffer/74lcx245/README.md) | U1 · 74LCX245 | [B4](../../../functional_block_communication_buffer_74lcx245/example/example_0001/README.md) |
| [Enable pullup](../../../../navigation/functional_block/configuration/enable_pullup/README.md) | R1 · 100K | [B5](../../../functional_block_configuration_enable_pullup/example/example_0003/README.md) |
| [Pullup](../../../../navigation/functional_block/configuration/pullup/README.md) | 2 × 100K | [B6](../../../functional_block_configuration_pullup/example/example_0017/README.md), [B7](../../../functional_block_configuration_pullup/example/example_0018/README.md) |
| [SPI header](../../../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | JP1 · 12 pads · 2.54 mm | [B8](../../../functional_block_connector_header/example/example_0960/README.md) |
| [Sram](../../../../navigation/functional_block/memory/sram/spi/README.md) | U4 · 23K256-I/SN | [B9](../../../functional_block_memory_sram_spi/example/example_0004/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C15 · 10uF | [B10](../../../functional_block_power_supply_bypass/example/example_0748/README.md) |
| [Reset bias](../../../../navigation/functional_block/programming/reset_bias/README.md) | R6 · 100K | [B11](../../../functional_block_programming_reset_bias/example/example_0034/README.md) |
<!-- pattern-examples:end -->
