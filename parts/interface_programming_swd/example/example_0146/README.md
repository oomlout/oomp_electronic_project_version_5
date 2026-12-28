<!-- atlas-category:start -->
# SWD · Tapestry

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Programming and debug](../../../interface_programming/README.md) / [SWD](../../README.md)

interface_programming_swd · example_0146 · f1cf7e

A debug clock and bidirectional data line connect to the target.

[Board overview](../../../oomp_project_github_sparkfun_tsunami_tapestry_current/README.md) · [Board pattern](../../../board_pattern_audio/example/example_0049/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_tsunami_tapestry_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 76.2 × 73.66 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | CORTEX_DEBUGPTH | 2 → SWDIO/TMS, 4 → SWCLK/TCK | Signal names on the same connector | [B75](../../../functional_block_programming_debug_port/example/example_0058/README.md) |
| U1 | ATSAMS70NXXA-AN | 57 → SWDIO/TMS, 63 → SWCLK/TCK | Signal names on the same device | [B7](../../../functional_block_controller_microcontroller_atsams70nxxaan/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SWD on Tapestry](summary.svg)](summary.svg)
<!-- atlas-category:end -->
