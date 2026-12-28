<!-- atlas-category:start -->
# UART · Adafruit CC3000 Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0243 · 7179e5

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_adafruit_adafruit_cc3000_breakout_pcb_adafruit_cc3000_breakout_current/README.md) · [Board pattern](../../../board_pattern_interface_wifi/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_cc3000_breakout_pcb_adafruit_cc3000_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 26 × 40 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP1 | HEADER-1X3ROUND | 2 → TXD_3V, 3 → RXD_3V | Signal names on the same connector | [B9](../../../functional_block_connector_header/example/example_0555/README.md) |
| U1 | CC3000MOD | 6 → TXD_3V, 8 → RXD_3V | Signal names on the same device | [B7](../../../functional_block_communication_radio_wifi_cc3000/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Adafruit CC3000 Breakout](summary.svg)](summary.svg)
<!-- atlas-category:end -->
