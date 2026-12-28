<!-- atlas-category:start -->
# UART · Adafruit SIM808 Shield

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0032 · 10b229

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_adafruit_adafruit_fona808_shield_pcb_adafruit_sim808_shield_current/README.md) · [Board pattern](../../../board_pattern_shield_cellular/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_fona808_shield_pcb_adafruit_sim808_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 68.58 × 53.34 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP10 | HEADER-1X870MIL | 1 → RXD_5V, 2 → TXD_5V | Signal names on the same connector | [B40](../../../functional_block_connector_header/example/example_0093/README.md) |
| U3 | SIM808 | P$14 → UART_TXD, P$15 → UART_RXD | Signal names on the same device | [B23](../../../functional_block_communication_cellular/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Adafruit SIM808 Shield](summary.svg)](summary.svg)
<!-- atlas-category:end -->
