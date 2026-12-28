<!-- atlas-category:start -->
# UART · Adafruit FONA SIM5320 3 G Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0222 · 6963e5

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_adafruit_adafruit_fona_simcom_3_g_breakout_pcb_adafruit_fona_sim5320_3_g_breakout_current/README.md) · [Board pattern](../../../board_pattern_interface_cellular/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_fona_simcom_3_g_breakout_pcb_adafruit_fona_sim5320_3_g_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 45.72 × 49.53 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP1 | HEADER-1X18 | 6 → RXD_5V, 7 → TXD_5V | Signal names on the same connector | [B29](../../../functional_block_connector_header/example/example_0530/README.md) |
| U1 | SIM5320 | 68 → UART_RXD, 71 → UART_TXD | Signal names on the same device | [B1](../../../functional_block_communication_cellular_sim5320/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Adafruit FONA SIM5320 3 G Breakout](summary.svg)](summary.svg)
<!-- atlas-category:end -->
