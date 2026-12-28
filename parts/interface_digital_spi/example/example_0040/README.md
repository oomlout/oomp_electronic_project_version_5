<!-- atlas-category:start -->
# SPI · Adafruit WINC1500 Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0040 · 16be4b

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_atwinc1500_wi_fi_breakout_pcb_adafruit_winc1500_breakout_current/README.md) · [Board pattern](../../../board_pattern_interface_wifi/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_atwinc1500_wi_fi_breakout_pcb_adafruit_winc1500_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 33.02 × 27.94 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP2 | HEADER-1X13 | 3 → SCK_5V, 4 → MISO, 5 → MOSI_5V | Signal names on the same connector | [B8](../../../functional_block_connector_header/example/example_0124/README.md) |
| U$1 | ATWINC1500_MR210PB | J15 → MOSI_3V, J17 → MISO, J18 → SCK_3V | Signal names on the same device | [B7](../../../functional_block_communication_radio_wifi_winc1500/example/example_0001/README.md) |
| U1 | 74LVC245 | 4 → MOSI_5V, 8 → SCK_5V, 12 → SCK_3V, 16 → MOSI_3V | Signal names on the same device | [B12](../../../functional_block_level_translation_integrated_74lvc245/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit WINC1500 Breakout](summary.svg)](summary.svg)
<!-- atlas-category:end -->
