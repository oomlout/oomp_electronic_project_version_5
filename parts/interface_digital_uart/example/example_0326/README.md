<!-- atlas-category:start -->
# UART · Adafruit ESP32 S3 8 MB No PSRAM

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0326 · 9b9739

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_adafruit_adafruit_feather_esp32_s3_pcb_adafruit_esp32_s3_8_mb_no_psram_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_feather/example/example_0015/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_feather_esp32_s3_pcb_adafruit_esp32_s3_8_mb_no_psram_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 50.8 × 22.86 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP1 | HEADER-1X16ROUND | 1 → TXD0, 2 → TX, 3 → RX | Signal names on the same connector | [B22](../../../functional_block_connector_header/example/example_0750/README.md) |
| U1 | ESP32-S3-MINI-1 | 34 → RX, 35 → TX, 39 → TXD0 | Signal names on the same device | [B6](../../../functional_block_controller_microcontroller_esp32/example/example_0017/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Adafruit ESP32 S3 8 MB No PSRAM](summary.svg)](summary.svg)
<!-- atlas-category:end -->
