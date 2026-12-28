<!-- atlas-category:start -->
# UART · Adafruit Bluefruit LE UART Friend

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0081 · 27a5af

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_adafruit_adafruit_bluefruit_le_uart_friend_pcb_adafruit_bluefruit_le_uart_friend_current/README.md) · [Board pattern](../../../board_pattern_radio_bluetooth_uart/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_bluefruit_le_uart_friend_pcb_adafruit_bluefruit_le_uart_friend_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 21.336 × 31.75 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP1 | HEADER-1X876MIL | 5 → RXD_5V, 6 → TX_O | Signal names on the same connector | [B13](../../../functional_block_connector_header/example/example_0208/README.md) |
| U1 | NRF51822_MODULE_MDBT40 | 27 → TX_O, 29 → RXD_3V | Signal names on the same device | [B11](../../../functional_block_communication_radio_mdbt40/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Adafruit Bluefruit LE UART Friend](summary.svg)](summary.svg)
<!-- atlas-category:end -->
