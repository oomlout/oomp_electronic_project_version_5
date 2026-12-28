<!-- atlas-category:start -->
# JTAG · Micro Mod Sno Processor

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Programming and debug](../../../interface_programming/README.md) / [JTAG](../../README.md)

interface_programming_jtag · example_0002 · 278db7

Test clock and mode select control the serial test chain. Check the data paths as well.

[Board overview](../../../oomp_project_github_sparkfun_micro_mod_sno_processor_board_micro_mod_sno_processor_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_micromod/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_micro_mod_sno_processor_board_micro_mod_sno_processor_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 22 × 22 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J2 | CORTEX_JTAG_DEBUG_PTH_NS | 2 → TMS, 4 → TCK, 6 → TDO, 8 → TDI | Signal names on the same connector | [B17](../../../functional_block_connector_header/example/example_1583/README.md) |
| U1 | 10M08SA | F5 → TDI, F6 → TDO, G1 → TMS, G2 → TCK | Signal names on the same device | [B3](../../../functional_block_controller_fpga_10m08/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![JTAG on Micro Mod Sno Processor](summary.svg)](summary.svg)
<!-- atlas-category:end -->
