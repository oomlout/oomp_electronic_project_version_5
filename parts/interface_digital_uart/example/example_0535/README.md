<!-- atlas-category:start -->
# UART · Dual RS-232 adapter 1 REV0

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0535 · 280b17

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_dangerous_prototypes_bus_pirate5_hardware_rs232_dual_adapter_current/README.md) · [Board pattern](../../../board_pattern_interface_rs232/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_dangerous_prototypes_bus_pirate5_hardware_rs232_dual_adapter_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 40 × 51 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | COM1 | 2 → /DTE_RXD, 3 → /DTE_TXD | Signal names on the same connector | [B4](../../../functional_block_connector_serial_de9/example/example_0001/README.md) |
| J2 | COM2 | 2 → /DCE_RXD, 3 → /DCE_TXD | Signal names on the same connector | [B5](../../../functional_block_connector_serial_de9/example/example_0002/README.md) |
| J3 | Conn_01x10 | 2 → UART1TX, 3 → UART1RX, 6 → UART0TX, 7 → UART0RX | Signal names on the same connector | [B1](../../../functional_block_connector_header_power_data/example/example_0001/README.md) |
| J4 | Conn_01x10 | 2 → UART1TX, 3 → UART1RX, 6 → UART0TX, 7 → UART0RX | Signal names on the same connector | [B1](../../../functional_block_connector_header_power_data/example/example_0001/README.md) |
| U1 | MAX3232 | 7 → /DTE_TXD, 8 → /DTE_RXD, 9 → UART1RX, 10 → UART1TX | Signal names on the same device | [B2](../../../functional_block_communication_rs232_max3232/example/example_0001/README.md) |
| U2 | MAX3232 | 7 → /DCE_RXD, 8 → /DCE_TXD, 9 → UART0RX, 10 → UART0TX | Signal names on the same device | [B3](../../../functional_block_communication_rs232_max3232/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Dual RS-232 adapter 1 REV0](summary.svg)](summary.svg)
<!-- atlas-category:end -->
