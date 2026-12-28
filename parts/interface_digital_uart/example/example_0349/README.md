<!-- atlas-category:start -->
# UART · Adafruit Matrix Portal M4

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0349 · a7e35e

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_adafruit_adafruit_matrix_portal_m4_pcb_adafruit_matrix_portal_m4_current/README.md) · [Board pattern](../../../board_pattern_lighting_controller/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_matrix_portal_m4_pcb_adafruit_matrix_portal_m4_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 63.5 × 44.45 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP1 | HEADER-1X11 | 7 → RXI, 8 → TXO | Signal names on the same connector | [B23](../../../functional_block_connector_header/example/example_0825/README.md) |
| U$1 | ATSAMD51J19 | 1 → TXO, 2 → RXI, 29 → ESP_RXD, 30 → ESP_TXD | Signal names on the same device | [B7](../../../functional_block_controller_microcontroller_atsamd51j19/example/example_0004/README.md) |
| X6 | ESP32_WROOM32 | 34 → ESP_TXD, 35 → ESP_RXD | Signal names on the same connector | [B20](../../../functional_block_communication_radio/example/example_0004/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Adafruit Matrix Portal M4](summary.svg)](summary.svg)
<!-- atlas-category:end -->
