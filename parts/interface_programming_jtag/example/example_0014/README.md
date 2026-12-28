<!-- atlas-category:start -->
# JTAG · Red Five

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Programming and debug](../../../interface_programming/README.md) / [JTAG](../../README.md)

interface_programming_jtag · example_0014 · f86e88

Test clock and mode select control the serial test chain. Check the data paths as well.

[Board overview](../../../oomp_project_github_sparkfun_red_v_red_five_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout/example/example_0020/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_red_v_red_five_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 68.58 × 53.34 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J5 | CORTEX_JTAG_DEBUG_PTH_NS | 2 → TMS, 4 → TCK, 6 → TDO, 8 → TDI | Signal names on the same connector | [B30](../../../functional_block_connector_header/example/example_2967/README.md) |
| U4 | FE310 | 13 → TCK, 14 → TDO, 15 → TMS, 16 → TDI | Signal names on the same device | [B11](../../../functional_block_controller_microcontroller_fe310/example/example_0002/README.md) |
| U6 | MK22FN128VLH10 | 2 → TDO, 59 → TDI, 62 → TCK, 63 → TMS | Signal names on the same device | [B2](../../../functional_block_programming_debug_controller/example/example_0003/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![JTAG on Red Five](summary.svg)](summary.svg)
<!-- atlas-category:end -->
