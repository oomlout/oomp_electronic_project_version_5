<!-- atlas-category:start -->
# UART · Adafruit SIM808 Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0095 · 2ed476

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_adafruit_adafruit_fona_808_breakout_pcb_adafruit_sim808_breakout_current/README.md) · [Board pattern](../../../board_pattern_communication_cellular/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_fona_808_breakout_pcb_adafruit_sim808_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 40.64 × 44.45 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP10 | HEADER-1X16ROUND | 6 → RXD_5V, 7 → TXD_5V | Signal names on the same connector | [B18](../../../functional_block_connector_header/example/example_0244/README.md) |
| U3 | SIM808 | P$14 → UART_TXD, P$15 → UART_RXD | Signal names on the same device | [B12](../../../functional_block_communication_cellular_sim808/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Adafruit SIM808 Breakout](summary.svg)](summary.svg)
<!-- atlas-category:end -->
