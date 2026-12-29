<!-- atlas-category:start -->
# SWD · stm32_board

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Programming and debug](../../../interface_programming/README.md) / [SWD](../../README.md)

interface_programming_swd · example_0158 · 7ba59d

A debug clock and bidirectional data line connect to the target.

[Board overview](../../../oomp_project_github_devnithw_stm32_devboard_stm32_board_current/README.md) · [Board pattern](../../../board_pattern_mcu_stm32/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_devnithw_stm32_devboard_stm32_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 37 × 32.8 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J3 | Conn_01x04_Pin | 2 → /SWDIO, 3 → /SWCLK | Signal names on the same connector | [B5](../../../functional_block_programming_debugger/example/example_0006/README.md) |
| U2 | STM32F103C8Tx | 34 → /SWDIO, 37 → /SWCLK | Signal names on the same device | [B1](../../../functional_block_controller_microcontroller_stm32/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SWD on stm32_board](summary.svg)](summary.svg)
<!-- atlas-category:end -->
