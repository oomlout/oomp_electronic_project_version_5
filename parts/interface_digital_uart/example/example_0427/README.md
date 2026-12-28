<!-- atlas-category:start -->
# UART · Adafruit Metro ESP32 S3

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0427 · cd4e92

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_adafruit_adafruit_metro_esp32_s3_pcb_adafruit_metro_esp32_s3_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_arduino/example/example_0015/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_metro_esp32_s3_pcb_adafruit_metro_esp32_s3_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 53.34 × 68.58 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IOL0 | 1x8 F | 7 → TDI_RX, 8 → TDO_TX | Signal names on the same connector | [B27](../../../functional_block_connector_header/example/example_1041/README.md) |
| JP2 | UART | 1 → TXD0, 2 → RXD0 | Signal names on the same connector | [B31](../../../functional_block_connector_header/example/example_0855/README.md) |
| U5 | ESP32-S3-WROOM | 33 → TDO_TX, 34 → TDI_RX, 36 → RXD0, 37 → TXD0 | Signal names on the same device | [B7](../../../functional_block_controller_microcontroller_esp32/example/example_0028/README.md) |
| X2 | 2x5 0.05in | 6 → TDO_TX, 8 → TDI_RX | Signal names on the same connector | [B29](../../../functional_block_connector_header/example/example_1043/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Adafruit Metro ESP32 S3](summary.svg)](summary.svg)
<!-- atlas-category:end -->
