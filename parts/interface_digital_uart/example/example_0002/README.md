<!-- atlas-category:start -->
# UART · arduino block

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0002 · 0020e4

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_edison_arduino_block_arduino_block_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_edison_arduino_block_arduino_block_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 30.48 × 62.23 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP1 | FTDI Basic | 2 → ARD_TX, 3 → ARD_RX | Signal names on the same connector | [B10](../../../functional_block_connector_header/example/example_1319/README.md) |
| JP3 | M12NO_SILK | 1 → ARD_TX, 2 → ARD_RX | Signal names on the same connector | [B14](../../../functional_block_connector_header/example/example_1322/README.md) |
| U2 | EDISON_CONNECTOR_FULLMOUNTING_HOLES | 22 → GP134_UART_2_RX, 27 → GP135_UART_2_TX, 46 → GP131_UART_1_TX, 50 → GP42_I2S_2_RXD, 56 → GP43_I2S_2_TXD, 57 → GP115_SPI_2_TXD, 59 → GP114_SPI_2_RXD, 61 → GP130_UART_1_RX | Signal names on the same connector | [B16](../../../functional_block_connector_host_edison/example/example_0002/README.md) |
| U3 | EDISON_CONNECTOR_FULLHEADER | 22 → GP134_UART_2_RX, 27 → GP135_UART_2_TX, 46 → GP131_UART_1_TX, 50 → GP42_I2S_2_RXD, 56 → GP43_I2S_2_TXD, 57 → GP115_SPI_2_TXD, 59 → GP114_SPI_2_RXD, 61 → GP130_UART_1_RX | Signal names on the same connector | [B15](../../../functional_block_connector_header_edison/example/example_0001/README.md) |
| U4 | ATMEGA328 | 30 → ARD_RX, 31 → ARD_TX | Signal names on the same device | [B1](../../../functional_block_controller_microcontroller_atmega328/example/example_0009/README.md) |
| U5 | TXB0104PWRSOIC14 | 3 → ED_TX, 4 → ED_RX, 11 → ARD_TX, 12 → ARD_RX | Signal names on the same device | [B2](../../../functional_block_level_translation_integrated_txb0104/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on arduino block](summary.svg)](summary.svg)
<!-- atlas-category:end -->
