<!-- atlas-category:start -->
# JTAG · tsunami

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Programming and debug](../../../interface_programming/README.md) / [JTAG](../../README.md)

interface_programming_jtag · example_0006 · 66fd32

Test clock and mode select control the serial test chain. Check the data paths as well.

[Board overview](../../../oomp_project_github_sparkfun_tsunami_tsunami_current/README.md) · [Board pattern](../../../board_pattern_audio_player/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_tsunami_tsunami_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 74.93 × 73.66 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J5 | CORTEX_DEBUGPTH | 2 → SWDIO/TMS, 4 → SWCLK/TCK, 6 → TDO, 8 → TDI | Signal names on the same connector | [B107](../../../functional_block_connector_header_swd/example/example_0022/README.md) |
| U3 | ATSAMS70N20A-AN | 57 → SWDIO/TMS, 63 → SWCLK/TCK, 74 → TDI, 77 → TDO | Signal names on the same device | [B4](../../../functional_block_controller_microcontroller_atsams70n20aan/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![JTAG on tsunami](summary.svg)](summary.svg)
<!-- atlas-category:end -->
