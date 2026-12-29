<!-- atlas-category:start -->
# SPI · Adafruit Bluefruit LE n RF8001

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0053 · 1d1e1d

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_bluefruit_le_n_rf8001_pcb_adafruit_bluefruit_le_n_rf8001_current/README.md) · [Board pattern](../../../board_pattern_radio_bluetooth/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_bluefruit_le_n_rf8001_pcb_adafruit_bluefruit_le_n_rf8001_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 27.94 × 29.21 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP1 | HEADER-1X1070MIL | 1 → SCK, 2 → MISO, 3 → MOSI | Signal names on the same connector | [B12](../../../functional_block_connector_header/example/example_0158/README.md) |
| U1 | nRF8001 | 11 → SCK_3V, 13 → MOSI_3V, 14 → MISO | Signal names on the same device | [B10](../../../functional_block_communication_radio_nrf8001/example/example_0001/README.md) |
| U3 | 74HC4050D | 2 → MOSI_3V, 3 → MOSI, 6 → SCK_3V, 7 → SCK | Signal names on the same device | [B13](../../../functional_block_level_translation_integrated_74hc4050/example/example_0006/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit Bluefruit LE n RF8001](summary.svg)](summary.svg)
<!-- atlas-category:end -->
