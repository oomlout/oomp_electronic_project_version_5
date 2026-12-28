<!-- atlas-category:start -->
# SPI · Adafruit Hallowing M4

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0044 · 1823f8

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_hallowing_m4_pcb_adafruit_hallowing_m4_current/README.md) · [Board pattern](../../../board_pattern_controller_wearable/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_hallowing_m4_pcb_adafruit_hallowing_m4_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 50.8001 × 60.0968 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| MS2 | FEATHERWING_SMTDUALNOHOLES | 11 → SCK, 12 → MOSI, 13 → MISO, 11B → SCK, 12B → MOSI, 13B → MISO | Signal names on the same connector | [B42](../../../functional_block_connector_header_feather/example/example_0004/README.md) |
| TFT1 | DISP_LCD_GENERIC_SPITFT_VDDIO_1.54_240X240_HANDSOLDER | 18 → TFT_SCK, 19 → TFT_MOSI | Signal names on the same device | [B1](../../../functional_block_display_panel/example/example_0006/README.md) |
| U$63 | ATSAMD51J19 | 1 → TFT_MOSI, 2 → TFT_SCK, 23 → QSPI_SCK, 43 → SCK, 49 → MISO, 50 → MOSI | Signal names on the same device | [B8](../../../functional_block_controller_microcontroller_atsamd51j19/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit Hallowing M4](summary.svg)](summary.svg)
<!-- atlas-category:end -->
