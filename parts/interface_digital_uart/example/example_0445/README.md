<!-- atlas-category:start -->
# UART · BC127 Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0445 · d7be83

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_bc127_breakout_board_bc127_breakout_current/README.md) · [Board pattern](../../../board_pattern_interface_bluetooth/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_bc127_breakout_board_bc127_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 63.5 × 33.02 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP1 | FTDI_BASICPTH | RXI → 5V_RX, TXO → 5V_TX | Signal names on the same connector | [B21](../../../functional_block_connector_header_uart/example/example_0007/README.md) |
| JP3 | M15 | 8 → RX, 9 → TX | Signal names on the same connector | [B19](../../../functional_block_connector_header/example/example_2737/README.md) |
| U1 | BC127 | 41 → TX, 42 → RX | Signal names on the same device | [B15](../../../functional_block_communication_radio_bluetooth_bc127/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on BC127 Breakout](summary.svg)](summary.svg)
<!-- atlas-category:end -->
