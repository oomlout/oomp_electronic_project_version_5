<!-- atlas-category:start -->
# SPI · Adafruit Qualia S3 RGB666

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0273 · 9d26c0

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_qualia_s3_rgb666_pcb_adafruit_qualia_s3_rgb666_current/README.md) · [Board pattern](../../../board_pattern_display_parallel/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_qualia_s3_rgb666_pcb_adafruit_qualia_s3_rgb666_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 57.15 × 44.45 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC1 | PCA9554PW | 4 → TFT_SCK, 12 → TFT_MOSI | Signal names on the same device | [B39](../../../functional_block_interface_io_expander_pca9554/example/example_0001/README.md) |
| J1 | 40P_FPC_BOTCON | 9 → TFT_MOSI, 10 → TFT_SCK | Signal names on the same connector | [B30](../../../functional_block_connector_flex/example/example_0007/README.md) |
| JP1 | HEADER-1X11 | 6 → MOSI, 7 → MISO, 8 → SCK | Signal names on the same connector | [B31](../../../functional_block_connector_header/example/example_0763/README.md) |
| U3 | ESP32-S3-WROOM | 5 → SCK, 6 → MISO, 7 → MOSI | Signal names on the same device | [B4](../../../functional_block_controller_microcontroller_esp32/example/example_0018/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit Qualia S3 RGB666](summary.svg)](summary.svg)
<!-- atlas-category:end -->
