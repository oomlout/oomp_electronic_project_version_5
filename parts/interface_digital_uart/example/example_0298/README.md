<!-- atlas-category:start -->
# UART · Adafruit Feather 32u4 FONA

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0298 · 8b2f51

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_adafruit_adafruit_feather_32u4_fona_pcb_adafruit_feather_32u4_fona_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_feather/example/example_0013/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_feather_32u4_fona_pcb_adafruit_feather_32u4_fona_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 60.325 × 22.86 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC1 | ATMEGA32U4-MU | 28 → 8_UART_TXD, 29 → 9_UART_RXD | Signal names on the same device | [B6](../../../functional_block_controller_microcontroller_atmega32u4/example/example_0006/README.md) |
| U1 | SIM800H/L | 31 → UART_RXD, 32 → 8_UART_TXD | Signal names on the same device | [B22](../../../functional_block_communication_cellular_sim800/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Adafruit Feather 32u4 FONA](summary.svg)](summary.svg)
<!-- atlas-category:end -->
