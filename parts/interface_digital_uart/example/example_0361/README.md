<!-- atlas-category:start -->
# UART · Adafruit CP2104 Friend

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0361 · aa615d

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_adafruit_adafruit_cp2104_friend_pcb_adafruit_cp2104_friend_current/README.md) · [Board pattern](../../../board_pattern_interface_usb_uart/example/example_0019/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_cp2104_friend_pcb_adafruit_cp2104_friend_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 17.78 × 28.575 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP1 | FTDI | 4 → TXD, 5 → RXD | Signal names on the same connector | [B6](../../../functional_block_connector_header/example/example_0857/README.md) |
| JP2 | Modem | 3 → RXD, 4 → TXD | Signal names on the same connector | [B7](../../../functional_block_connector_header/example/example_0858/README.md) |
| U1 | CP2104 | 20 → RXD, 21 → TXD | Signal names on the same device | [B4](../../../functional_block_communication_usb_uart_cp2104/example/example_0008/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Adafruit CP2104 Friend](summary.svg)](summary.svg)
<!-- atlas-category:end -->
