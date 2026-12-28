<!-- atlas-category:start -->
# UART · Red Board Edge

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0268 · 80114c

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_red_board_edge_red_board_edge_current/README.md) · [Board pattern](../../../board_pattern_unclassified_pcb_only/example/example_0018/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_red_board_edge_red_board_edge_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 101.6 × 38.1 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U1 | CH340GSMD | 2 → /RXI, 3 → /TXO | Signal names on the same device | [B57](../../../functional_block_communication_usb_uart/example/example_0003/README.md) |
| U4 | ATMEGA328 | 30 → /RXI, 31 → /TXO | Signal names on the same device | [B60](../../../functional_block_controller_microcontroller/example/example_0004/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Red Board Edge](summary.svg)](summary.svg)
<!-- atlas-category:end -->
