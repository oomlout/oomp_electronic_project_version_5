<!-- atlas-category:start -->
# SPI · Adafruit MEMENTO Camera Board

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0238 · 85c8a3

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_memento_pcb_adafruit_memento_camera_board_current/README.md) · [Board pattern](../../../board_pattern_camera_digital/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_memento_pcb_adafruit_memento_camera_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 63.5 × 63.5 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| TFT1 | DISP_TFT_1.54IN_240X240_22P | 17 → SCK, 21 → MOSI | Signal names on the same device | [B10](../../../functional_block_display_panel/example/example_0025/README.md) |
| U3 | ESP32-S3-MINI-1-N4R2 | 31 → MOSI, 32 → SCK, 33 → MISO | Signal names on the same device | [B9](../../../functional_block_controller_microcontroller_esp32/example/example_0015/README.md) |
| X3 | MicroSD | 3 → MOSI, 5 → SCK, 7 → MISO | Signal names on the same connector | [B84](../../../functional_block_memory_removable/example/example_0029/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit MEMENTO Camera Board](summary.svg)](summary.svg)
<!-- atlas-category:end -->
