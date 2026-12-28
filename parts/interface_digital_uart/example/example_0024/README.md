<!-- atlas-category:start -->
# UART · Adafruit Matrix Portal S3

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0024 · 0bf51b

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_adafruit_adafruit_matrix_portal_s3_pcb_adafruit_matrix_portal_s3_current/README.md) · [Board pattern](../../../board_pattern_lighting_controller/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_matrix_portal_s3_pcb_adafruit_matrix_portal_s3_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 63.5 × 44.45 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP1 | HEADER-1X11 | 7 → RXI, 8 → TXO, 9 → TXD0 | Signal names on the same connector | [B20](../../../functional_block_connector_header/example/example_0060/README.md) |
| U3 | ESP32-S3-WROOM | 11 → TXO, 12 → RXI, 37 → TXD0 | Signal names on the same device | [B7](../../../functional_block_controller_microcontroller_esp32/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Adafruit Matrix Portal S3](summary.svg)](summary.svg)
<!-- atlas-category:end -->
