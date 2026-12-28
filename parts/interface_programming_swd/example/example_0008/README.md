<!-- atlas-category:start -->
# SWD · picodvi

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Programming and debug](../../../interface_programming/README.md) / [SWD](../../README.md)

interface_programming_swd · example_0008 · 0d6455

A debug clock and bidirectional data line connect to the target.

[Board overview](../../../oomp_project_github_adafruit_pico_dvi_picodvi_current/README.md) · [Board pattern](../../../board_pattern_unclassified_pcb_only/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_pico_dvi_picodvi_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 50 × 30 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J2 | Conn_01x05 | 3 → /SWDIO, 4 → /SWCLK | Signal names on the same connector | [B11](../../../functional_block_connector_header/example/example_0064/README.md) |
| U1 | RP2040 | 24 → /SWCLK, 25 → /SWDIO | Signal names on the same device | [B37](../../../functional_block_controller_microcontroller/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SWD on picodvi](summary.svg)](summary.svg)
<!-- atlas-category:end -->
