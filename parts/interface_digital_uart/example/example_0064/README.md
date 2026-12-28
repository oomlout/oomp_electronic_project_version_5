<!-- atlas-category:start -->
# UART · Purpletooth Jamboree

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0064 · 1ea811

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_purpletooth_jamboree_purpletooth_jamboree_current/README.md) · [Board pattern](../../../board_pattern_audio_bluetooth/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_purpletooth_jamboree_purpletooth_jamboree_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 101.726 × 52.07 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP1 | FTDI_BASICPTH | RXI → 5V_RX, TXO → 5V_TX | Signal names on the same connector | [B78](../../../functional_block_connector_header_uart/example/example_0002/README.md) |
| JP19 | FTDI_DEVICE | P$2 → 5V_TX, P$3 → 5V_RX | Signal names on the same connector | [B79](../../../functional_block_connector_header_uart/example/example_0003/README.md) |
| U1 | BC127EXTRA_PASTE | 41 → TX, 42 → RX | Signal names on the same device | [B58](../../../functional_block_communication_bluetooth/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Purpletooth Jamboree](summary.svg)](summary.svg)
<!-- atlas-category:end -->
