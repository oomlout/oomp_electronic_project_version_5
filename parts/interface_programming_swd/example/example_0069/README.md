<!-- atlas-category:start -->
# SWD · nrf52840 breakout mdbt50q

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Programming and debug](../../../interface_programming/README.md) / [SWD](../../README.md)

interface_programming_swd · example_0069 · 788d4a

A debug clock and bidirectional data line connect to the target.

[Board overview](../../../oomp_project_github_sparkfun_n_rf52840_breakout_mdbt50_q_nrf52840_breakout_mdbt50q_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_bluetooth/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_n_rf52840_breakout_mdbt50_q_nrf52840_breakout_mdbt50q_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 46.99 × 22.86 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J4 | CONN_021X02_NO_SILK | 1 → SWDIO, 2 → SWDCLK | Signal names on the same connector | [B32](../../../functional_block_programming_debug_port/example/example_0032/README.md) |
| J8 | CORTEX_DEBUG_PTH | 2 → SWDIO, 4 → SWDCLK | Signal names on the same connector | [B33](../../../functional_block_programming_debug_port/example/example_0033/README.md) |
| U1 | MDBT50Q | 51 → SWDIO, 53 → SWDCLK | Signal names on the same device | [B10](../../../functional_block_controller_module_mdbt50q/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SWD on nrf52840 breakout mdbt50q](summary.svg)](summary.svg)
<!-- atlas-category:end -->
