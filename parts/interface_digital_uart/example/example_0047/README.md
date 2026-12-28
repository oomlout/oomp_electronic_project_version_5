<!-- atlas-category:start -->
# UART · Dual H Bridge Block

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0047 · 168772

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_edison_h_bridge_block_dual_h_bridge_block_current/README.md) · [Board pattern](../../../board_pattern_driver_motor/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_edison_h_bridge_block_dual_h_bridge_block_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 30.48 × 44.45 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U2 | EDISON_CONNECTOR_FULLMOUNTING_HOLES | 22 → GP134_UART_2_RX, 27 → GP135_UART_2_TX, 46 → GP131_UART_1_TX, 50 → GP42_I2S_2_RXD, 56 → GP43_I2S_2_TXD, 57 → GP115_SPI_2_TXD, 59 → GP114_SPI_2_RXD, 61 → GP130_UART_1_RX | Signal names on the same connector | [B9](../../../functional_block_connector_host_edison/example/example_0002/README.md) |
| U3 | EDISON_CONNECTOR_FULLHEADER | 22 → GP134_UART_2_RX, 27 → GP135_UART_2_TX, 46 → GP131_UART_1_TX, 50 → GP42_I2S_2_RXD, 56 → GP43_I2S_2_TXD, 57 → GP115_SPI_2_TXD, 59 → GP114_SPI_2_RXD, 61 → GP130_UART_1_RX | Signal names on the same connector | [B8](../../../functional_block_connector_header_edison/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Dual H Bridge Block](summary.svg)](summary.svg)
<!-- atlas-category:end -->
