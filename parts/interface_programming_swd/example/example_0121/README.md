<!-- atlas-category:start -->
# SWD · Thing Plus MGM240 P

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Programming and debug](../../../interface_programming/README.md) / [SWD](../../README.md)

interface_programming_swd · example_0121 · c84430

A debug clock and bidirectional data line connect to the target.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_mgm240_p_thing_plus_mgm240_p_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_mgm240p/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_mgm240_p_thing_plus_mgm240_p_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 22.86 × 58.42 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J7 | CONN_05X20.05_IN_PTH_SILK | 7 → SWDIO/PA02, 8 → SWCLK/PA01 | Signal names on the same connector | [B48](../../../functional_block_connector_header/example/example_2668/README.md) |
| U1 | MGM240P | 8 → SWCLK/PA01, 9 → SWDIO/PA02 | Signal names on the same device | [B9](../../../functional_block_controller_module_mgm240p/example/example_0001/README.md) |
| U3 | EFM32GG12B410F1024GL120 | A9 → DBG_SWDIO, C1 → SWCLK/PA01, C2 → SWDIO/PA02, D3 → SWDIO/PA02, B10 → DBG_SWDIO, C10 → DBG_SWCLK | Signal names on the same device | [B8](../../../functional_block_controller_microcontroller_efm32/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SWD on Thing Plus MGM240 P](summary.svg)](summary.svg)
<!-- atlas-category:end -->
