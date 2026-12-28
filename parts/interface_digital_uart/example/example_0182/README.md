<!-- atlas-category:start -->
# UART · RS485 Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0182 · 542366

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_rs_485_breakout_rs485_breakout_current/README.md) · [Board pattern](../../../board_pattern_interface_rs485/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_rs_485_breakout_rs485_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 22.86 × 27.94 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP9 | M05PTH | 2 → RX-I, 3 → TX-O | Signal names on the same connector | [B6](../../../functional_block_connector_header/example/example_1852/README.md) |
| U2 | RS485SOIC | 1 → TX-O, 4 → RX-I | Signal names on the same device | [B3](../../../functional_block_communication_rs485_transceiver/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on RS485 Breakout](summary.svg)](summary.svg)
<!-- atlas-category:end -->
