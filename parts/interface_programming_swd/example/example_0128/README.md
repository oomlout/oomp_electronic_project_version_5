<!-- atlas-category:start -->
# SWD · STM32F103 Bluepill

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Programming and debug](../../../interface_programming/README.md) / [SWD](../../README.md)

interface_programming_swd · example_0128 · d245e1

A debug clock and bidirectional data line connect to the target.

[Board overview](../../../oomp_project_github_hanqaqa_easyduino_stm32f103_bluepill_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_stm32/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_hanqaqa_easyduino_stm32f103_bluepill_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 23 × 53 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J4 | Conn_01x04 | 2 → /SWDIO, 3 → /SWCLK | Signal names on the same connector | [B14](../../../functional_block_connector_header_swd/example/example_0012/README.md) |
| U2 | STM32F103C8Tx | 34 → /SWDIO, 37 → /SWCLK | Signal names on the same device | [B6](../../../functional_block_controller_microcontroller_stm32f103c8tx/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SWD on STM32F103 Bluepill](summary.svg)](summary.svg)
<!-- atlas-category:end -->
