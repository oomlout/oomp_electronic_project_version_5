<!-- atlas-category:start -->
# SPI · Red Board Edge

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0224 · 80114c

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_red_board_edge_red_board_edge_current/README.md) · [Board pattern](../../../board_pattern_unclassified_pcb_only/example/example_0018/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_red_board_edge_red_board_edge_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 101.6 × 38.1 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J2 | CONN_03X2SMT | 1 → /MISO, 3 → /SCK, 4 → /MOSI | Signal names on the same connector | [B35](../../../functional_block_connector_contact/example/example_0280/README.md) |
| SPI1 | CONN_04 | 1 → /SCK, 2 → /MISO, 3 → /MOSI | Signal names on the same connector | [B56](../../../functional_block_connector_header/example/example_2192/README.md) |
| U4 | ATMEGA328 | 15 → /MOSI, 16 → /MISO, 17 → /SCK | Signal names on the same device | [B60](../../../functional_block_controller_microcontroller/example/example_0004/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Red Board Edge](summary.svg)](summary.svg)
<!-- atlas-category:end -->
