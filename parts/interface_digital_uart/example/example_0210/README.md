<!-- atlas-category:start -->
# UART · Pi Block

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0210 · 63581b

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_edison_pi_block_pi_block_current/README.md) · [Board pattern](../../../board_pattern_adapter/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_edison_pi_block_pi_block_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 30.48 × 93.98 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP1 | RASPBERRYPI-GPIOPTH | 8 → PI_TXO, 10 → PI_RXI | Signal names on the same connector | [B14](../../../functional_block_connector_host_raspberry_pi/example/example_0025/README.md) |
| U2 | EDISON_CONNECTOR_FULLMOUNTING_HOLES | 22 → GP134_UART_2_RX, 27 → GP135_UART_2_TX, 46 → GP131_UART_1_TX, 50 → GP42_I2S_2_RXD, 56 → GP43_I2S_2_TXD, 57 → GP115_SPI_2_TXD, 59 → GP114_SPI_2_RXD, 61 → GP130_UART_1_RX | Signal names on the same connector | [B13](../../../functional_block_connector_host_edison/example/example_0002/README.md) |
| U3 | EDISON_CONNECTOR_FULLHEADER | 22 → GP134_UART_2_RX, 27 → GP135_UART_2_TX, 46 → GP131_UART_1_TX, 50 → GP42_I2S_2_RXD, 56 → GP43_I2S_2_TXD, 57 → GP115_SPI_2_TXD, 59 → GP114_SPI_2_RXD, 61 → GP130_UART_1_RX | Signal names on the same connector | [B12](../../../functional_block_connector_header_edison/example/example_0001/README.md) |
| U7 | TXB0108 | 1 → GP131_UART_1_TX, 2 → GP130_UART_1_RX, 4 → GP114_SPI_2_RXD, 7 → GP115_SPI_2_TXD, 19 → PI_RXI, 20 → PI_TXO | Signal names on the same device | [B18](../../../functional_block_level_translation_integrated_txb0108/example/example_0007/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Pi Block](summary.svg)](summary.svg)
<!-- atlas-category:end -->
