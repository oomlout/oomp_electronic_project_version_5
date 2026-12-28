<!-- atlas-category:start -->
# UART · Red Board

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0488 · ef4e7d

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_red_board_edge_red_board_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_avr/example/example_0031/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_red_board_edge_red_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 68.58 × 53.34 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP11 | IOL | 1A → RX-I, 1B → RX-I, 2A → TX-O, 2B → TX-O | Signal names on the same connector | [B20](../../../functional_block_connector_header/example/example_2895/README.md) |
| U1 | FT231XS | 4 → RXD, 20 → TXD | Signal names on the same device | [B18](../../../functional_block_communication_usb_uart_ft231/example/example_0013/README.md) |
| U4 | ATMEGA328P_TQFP | 30 → RX-I, 31 → TX-O | Signal names on the same device | [B9](../../../functional_block_controller_microcontroller_atmega328/example/example_0044/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Red Board](summary.svg)](summary.svg)
<!-- atlas-category:end -->
