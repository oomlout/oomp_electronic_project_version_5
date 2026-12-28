<!-- atlas-category:start -->
# SPI · Adafruit Py Gamer

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0197 · 6d7cd2

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_py_gamer_pcb_adafruit_py_gamer_current/README.md) · [Board pattern](../../../board_pattern_controller_game/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_py_gamer_pcb_adafruit_py_gamer_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 101.6 × 57.15 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| LCD1 | DISP_LCD_JDT1800 | 8 → TFT_MOSI, 9 → TFT_SCK | Signal names on the same device | [B9](../../../functional_block_display_panel/example/example_0022/README.md) |
| MS1 | FEATHERWING_SMTDUALNOHOLES | 11 → SCK, 12 → MOSI, 13 → MISO, 11B → SCK, 12B → MOSI, 13B → MISO | Signal names on the same connector | [B48](../../../functional_block_connector_header_feather/example/example_0009/README.md) |
| U$24 | ATSAMD51J19 | 23 → QSPI_SCK, 26 → TFT_SCK, 28 → TFT_MOSI, 36 → SCK, 49 → MISO, 50 → MOSI | Signal names on the same device | [B8](../../../functional_block_controller_microcontroller_atsamd51j19/example/example_0002/README.md) |
| X5 | MicroSD | 3 → MOSI, 5 → SCK, 7 → MISO | Signal names on the same connector | [B69](../../../functional_block_memory_removable/example/example_0026/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit Py Gamer](summary.svg)](summary.svg)
<!-- atlas-category:end -->
