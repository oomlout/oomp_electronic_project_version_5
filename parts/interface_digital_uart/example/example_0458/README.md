<!-- atlas-category:start -->
# UART · Xbee shield

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0458 · dcfccf

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_xbee_shield_xbee_shield_current/README.md) · [Board pattern](../../../board_pattern_radio_shield_uart/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_xbee_shield_xbee_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 53.34 × 59.69 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP1 | M06SIP | 1 → D_RX, 2 → D_TX | Signal names on the same connector | [B14](../../../functional_block_connector_header/example/example_2793/README.md) |
| S2 | SWITCH-DPDTSMD | 1 → UART_RX, 4 → UART_TX | Signal names on the same device | [B19](../../../functional_block_input_switch/example/example_0696/README.md) |
| U1 | ARDUINO_SHIELD | D2 → D_RX, D3 → D_TX, RX → UART_RX, TX → UART_TX | Signal names on the same connector | [B13](../../../functional_block_connector_arduino/example/example_0058/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Xbee shield](summary.svg)](summary.svg)
<!-- atlas-category:end -->
