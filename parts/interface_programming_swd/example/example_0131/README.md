<!-- atlas-category:start -->
# SWD · Micro Mod STM32 Processor

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Programming and debug](../../../interface_programming/README.md) / [SWD](../../README.md)

interface_programming_swd · example_0131 · d861a8

A debug clock and bidirectional data line connect to the target.

[Board overview](../../../oomp_project_github_sparkfun_micro_mod_stm32_processor_micro_mod_stm32_processor_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_micromod/example/example_0008/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_micro_mod_stm32_processor_micro_mod_stm32_processor_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 22 × 22 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | MICROMOD-2222 | 21 → SWCLK, 23 → SWDIO | Signal names on the same connector | [B18](../../../functional_block_connector_card_edge/example/example_0007/README.md) |
| U1 | STM32F405RGT6 | 46 → SWDIO, 49 → SWCLK | Signal names on the same device | [B2](../../../functional_block_controller_microcontroller_stm32f405rgt6/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SWD on Micro Mod STM32 Processor](summary.svg)](summary.svg)
<!-- atlas-category:end -->
