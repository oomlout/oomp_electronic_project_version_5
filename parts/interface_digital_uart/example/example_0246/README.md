<!-- atlas-category:start -->
# UART · UART Block

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0246 · 754d32

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_edison_uart_block_uart_block_current/README.md) · [Board pattern](../../../board_pattern_interface_uart/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_edison_uart_block_uart_block_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 30.48 × 44.45 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| E1 | EDISON_CONNECTOR_FULLMOUNTING_HOLES | 22 → GP134_UART_2_RX, 27 → GP135_UART_2_TX, 46 → GP131_UART_1_TX, 50 → GP42_I2S_2_RXD, 56 → GP43_I2S_2_TXD, 57 → GP115_SPI_2_TXD, 59 → GP114_SPI_2_RXD, 61 → GP130_UART_1_RX | Signal names on the same connector | [B8](../../../functional_block_connector_host_edison/example/example_0002/README.md) |
| JP2 | M06SMD | 2 → TXO, 3 → RXI | Signal names on the same connector | [B6](../../../functional_block_connector_header/example/example_2109/README.md) |
| S2 | DPDT | 1 → UART2TX, 2 → TXO, 3 → UART1TX, 4 → UART2RX, 5 → RXI, 6 → UART1RX | Signal names on the same device | [B9](../../../functional_block_input_switch/example/example_0558/README.md) |
| U$3 | EDISON_CONNECTOR_FULLHEADER | 22 → GP134_UART_2_RX, 27 → GP135_UART_2_TX, 46 → GP131_UART_1_TX, 50 → GP42_I2S_2_RXD, 56 → GP43_I2S_2_TXD, 57 → GP115_SPI_2_TXD, 59 → GP114_SPI_2_RXD, 61 → GP130_UART_1_RX | Signal names on the same connector | [B7](../../../functional_block_connector_header_edison/example/example_0001/README.md) |
| U1 | TXB0104PWRSOIC14 | 2 → GP135_UART_2_TX, 3 → GP134_UART_2_RX, 4 → GP131_UART_1_TX, 5 → GP130_UART_1_RX, 10 → UART1RX, 11 → UART1TX, 12 → UART2RX, 13 → UART2TX | Signal names on the same device | [B4](../../../functional_block_level_translation_integrated_txb0104/example/example_0005/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on UART Block](summary.svg)](summary.svg)
<!-- atlas-category:end -->
