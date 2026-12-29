<!-- atlas-category:start -->
# SWD · cardspansion-rpi

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Programming and debug](../../../interface_programming/README.md) / [SWD](../../README.md)

interface_programming_swd · example_0162 · 9a3451

A debug clock and bidirectional data line connect to the target.

[Board overview](../../../oomp_project_github_xyrus_b2010_cardspansion_cardspansion_rpi_current/README.md) · [Board pattern](../../../board_pattern_mcu_rp2350/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_xyrus_b2010_cardspansion_cardspansion_rpi_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 22 × 30 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | M2-E 2230 | 38 → /SWDIO, 40 → /SWCLK | Signal names on the same connector | [B2](../../../functional_block_connector_card_edge/example/example_0009/README.md) |
| U1 | RP2350-Tiny | 33 → /SWCLK, 35 → /SWDIO | Signal names on the same device | [B1](../../../functional_block_controller_rp2350/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SWD on cardspansion-rpi](summary.svg)](summary.svg)
<!-- atlas-category:end -->
