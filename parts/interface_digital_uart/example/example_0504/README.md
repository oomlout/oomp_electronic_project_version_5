<!-- atlas-category:start -->
# UART · OBD II UART

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0504 · f478e0

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_obd_ii_uart_obd_ii_uart_current/README.md) · [Board pattern](../../../board_pattern_interface_obd/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_obd_ii_uart_obd_ii_uart_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 68.58 × 43.18 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC1 | SCANTOOL | 1 → ~{VPW_RX}, 2 → PWM_RX, 3 → J1850BUS+_TX, 4 → J1850BUS-_TX, 8 → ~{ISO_RX}, 11 → CAN_RX, 12 → CAN_TX, 13 → RX-I, 14 → TX-O, 19 → ~{OBD_RX_STATUS}/PGC, 22 → ~{ISO_K_TX}, 23 → ~{ISO_L_TX} | Signal names on the same device | [B56](../../../functional_block_communication_obd/example/example_0001/README.md) |
| IC4 | MCP2551 | 1 → CAN_TX, 4 → CAN_RX | Signal names on the same device | [B55](../../../functional_block_communication_can_bus/example/example_0001/README.md) |
| JP8 | DNP | RXI → TX-O, TXO → RX-I | Signal names on the same connector | [B60](../../../functional_block_connector_header_uart/example/example_0009/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on OBD II UART](summary.svg)](summary.svg)
<!-- atlas-category:end -->
