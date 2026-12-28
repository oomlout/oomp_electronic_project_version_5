<!-- atlas-category:start -->
# UART · Adafruit FONA 800 GSM Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0369 · ae0c58

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_adafruit_adafruit_fona_800_gsm_breakout_pcb_adafruit_fona_800_gsm_breakout_current/README.md) · [Board pattern](../../../board_pattern_interface_cellular/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_fona_800_gsm_breakout_pcb_adafruit_fona_800_gsm_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 31.75 × 44.45 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP1 | PINHD-1X12-CB | 3 → RXD_5V, 4 → TXD_5V | Signal names on the same connector | [B27](../../../functional_block_connector_header/example/example_0886/README.md) |
| U1 | SIM800H/L | 31 → UART_RXD, 32 → UART_TXD | Signal names on the same device | [B1](../../../functional_block_communication_cellular_sim800/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Adafruit FONA 800 GSM Breakout](summary.svg)](summary.svg)
<!-- atlas-category:end -->
