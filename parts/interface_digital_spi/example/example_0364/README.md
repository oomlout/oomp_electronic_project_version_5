<!-- atlas-category:start -->
# SPI · Adafruit Metro ESP32 S3

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0364 · cd4e92

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_metro_esp32_s3_pcb_adafruit_metro_esp32_s3_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_arduino/example/example_0015/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_metro_esp32_s3_pcb_adafruit_metro_esp32_s3_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 53.34 × 68.58 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| ICSP0 | 3x2 M | 1 → MISO, 3 → SCK, 4 → MOSI | Signal names on the same connector | [B30](../../../functional_block_connector_header/example/example_0853/README.md) |
| U5 | ESP32-S3-WROOM | 23 → MISO, 32 → SCK, 35 → MOSI | Signal names on the same device | [B7](../../../functional_block_controller_microcontroller_esp32/example/example_0028/README.md) |
| X2 | 2x5 0.05in | 2 → MOSI, 4 → SCK | Signal names on the same connector | [B29](../../../functional_block_connector_header/example/example_1043/README.md) |
| X6 | MicroSD | 3 → MOSI, 5 → SCK, 7 → MISO | Signal names on the same connector | [B39](../../../functional_block_memory_removable/example/example_0045/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit Metro ESP32 S3](summary.svg)](summary.svg)
<!-- atlas-category:end -->
