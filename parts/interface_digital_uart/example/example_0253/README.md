<!-- atlas-category:start -->
# UART · Red Board Plus

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0253 · 789ec8

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_red_board_plus_red_board_plus_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_arduino/example/example_0011/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_red_board_plus_red_board_plus_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 68.58 × 58.42 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP11 | JP11 | 1 → RX-I, 2 → TX-O | Signal names on the same connector | [B43](../../../functional_block_connector_header_arduino/example/example_0025/README.md) |
| JP19 | DNP | 1 → RX-I, 2 → TX-O | Signal names on the same connector | [B42](../../../functional_block_connector_header_arduino/example/example_0024/README.md) |
| U1 | CH340G | 2 → RX-I, 3 → TX-O | Signal names on the same device | [B29](../../../functional_block_communication_usb_uart_ch340/example/example_0022/README.md) |
| U4 | ATMEGA328P_TQFP | 30 → RX-I, 31 → TX-O | Signal names on the same device | [B8](../../../functional_block_controller_microcontroller_atmega328/example/example_0029/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Red Board Plus](summary.svg)](summary.svg)
<!-- atlas-category:end -->
