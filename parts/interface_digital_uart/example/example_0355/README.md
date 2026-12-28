<!-- atlas-category:start -->
# UART · Adafruit FONA 800 Shield

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0355 · a8b1af

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_adafruit_adafruit_fona_800_shield_pcb_adafruit_fona_800_shield_current/README.md) · [Board pattern](../../../board_pattern_shield_cellular/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_fona_800_shield_pcb_adafruit_fona_800_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 68.58 × 53.34 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP10 | HEADER-1X876MIL | 1 → RXD_5V, 2 → TXD_5V | Signal names on the same connector | [B41](../../../functional_block_connector_header/example/example_0840/README.md) |
| U1 | SIM800H/L | 31 → UART_RXD, 32 → UART_TXD | Signal names on the same device | [B26](../../../functional_block_communication_cellular/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Adafruit FONA 800 Shield](summary.svg)](summary.svg)
<!-- atlas-category:end -->
