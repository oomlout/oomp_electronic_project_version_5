<!-- atlas-category:start -->
# UART · Adafruit CP2105 Friend

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0086 · 29f99e

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_adafruit_adafruit_cp2105_friend_pcb_adafruit_cp2105_friend_current/README.md) · [Board pattern](../../../board_pattern_interface_usb_uart/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_cp2105_friend_pcb_adafruit_cp2105_friend_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 17.78 × 27.94 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP1 | FTDI | 2 → RX1, 3 → TX1, 4 → RX2, 5 → TX2 | Signal names on the same connector | [B7](../../../functional_block_connector_header/example/example_0214/README.md) |
| JP2 | Modem | 5 → TX2, 6 → RX2 | Signal names on the same connector | [B8](../../../functional_block_connector_header/example/example_0215/README.md) |
| JP4 | Control | 5 → RX1, 6 → TX1 | Signal names on the same connector | [B6](../../../functional_block_connector_header/example/example_0213/README.md) |
| X1 | CP2105 | 12 → RX1, 13 → TX1, 20 → RX2, 21 → TX2 | Signal names on the same connector | [B5](../../../functional_block_communication_usb_uart_cp2105/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Adafruit CP2105 Friend](summary.svg)](summary.svg)
<!-- atlas-category:end -->
