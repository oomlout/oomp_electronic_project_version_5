<!-- atlas-category:start -->
# UART · Black Board

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0461 · e175ef

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_black_board_black_board_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_arduino/example/example_0017/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_black_board_black_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 68.58 × 58.42 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP11 | JP11 | 1A → RX-I, 1B → RX-I, 2A → TX-O, 2B → TX-O | Signal names on the same connector | [B33](../../../functional_block_connector_header/example/example_2806/README.md) |
| JP19 | CONN_08NO_SILK_FEMALE_PTH | 1 → RX-I, 2 → TX-O | Signal names on the same connector | [B31](../../../functional_block_connector_header/example/example_2804/README.md) |
| U4 | ATMEGA328P_TQFP | 30 → RX-I, 31 → TX-O | Signal names on the same device | [B8](../../../functional_block_controller_microcontroller_atmega328/example/example_0040/README.md) |
| U5 | CH340C | 2 → RX-I, 3 → TX-O | Signal names on the same device | [B26](../../../functional_block_communication_usb_uart_ch340/example/example_0030/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Black Board](summary.svg)](summary.svg)
<!-- atlas-category:end -->
