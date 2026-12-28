<!-- atlas-category:start -->
# JTAG · Spark Fun Free So C2

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Programming and debug](../../../interface_programming/README.md) / [JTAG](../../README.md)

interface_programming_jtag · example_0011 · c8cbe4

Test clock and mode select control the serial test chain. Check the data paths as well.

[Board overview](../../../oomp_project_github_sparkfun_free_soc2_spark_fun_free_so_c2_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_psoc5/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_free_soc2_spark_fun_free_so_c2_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 116.84 × 53.34 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP14 | DNP | 2 → DEBUG_SWDIO_TMS, 4 → DEBUG_SWDCK_TCK, 6 → DEBUG_SWV_TDO, 8 → DEBUG_TDI | Signal names on the same connector | [B68](../../../functional_block_connector_header_swd/example/example_0039/README.md) |
| U7 | CY8C5868LTI-LP039 | 11 → DEBUG_SWDIO_TMS, 12 → DEBUG_SWDCK_TCK, 14 → DEBUG_SWV_TDO, 15 → DEBUG_TDI | Signal names on the same device | [B89](../../../functional_block_programming_debug_controller/example/example_0004/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![JTAG on Spark Fun Free So C2](summary.svg)](summary.svg)
<!-- atlas-category:end -->
