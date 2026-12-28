<!-- atlas-category:start -->
# UART · Bluetooth Mate

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0141 · 426b34

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_bluetooth_mate_bluetooth_mate_current/README.md) · [Board pattern](../../../board_pattern_radio_bluetooth_uart/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_bluetooth_mate_bluetooth_mate_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 44.45 × 16.51 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP3 | ARDUINO_SERIAL_PROGRAMPTH | 2 → RX_5V, 3 → TX_5V | Signal names on the same connector | [B12](../../../functional_block_connector_header/example/example_1731/README.md) |
| U1 | BLUETOOTH-RN41 | 13 → RX, 14 → TX | Signal names on the same device | [B10](../../../functional_block_communication_radio_rn41/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Bluetooth Mate](summary.svg)](summary.svg)
<!-- atlas-category:end -->
