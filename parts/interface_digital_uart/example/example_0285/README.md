<!-- atlas-category:start -->
# UART · Adafruit MEMENTO Camera Board

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0285 · 85c8a3

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_adafruit_adafruit_memento_pcb_adafruit_memento_camera_board_current/README.md) · [Board pattern](../../../board_pattern_camera_digital/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_memento_pcb_adafruit_memento_camera_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 63.5 × 63.5 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP2 | UART | 1 → TXD0, 2 → RXD0 | Signal names on the same connector | [B70](../../../functional_block_connector_header/example/example_0855/README.md) |
| U3 | ESP32-S3-MINI-1-N4R2 | 39 → TXD0, 40 → RXD0 | Signal names on the same device | [B9](../../../functional_block_controller_microcontroller_esp32/example/example_0015/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Adafruit MEMENTO Camera Board](summary.svg)](summary.svg)
<!-- atlas-category:end -->
