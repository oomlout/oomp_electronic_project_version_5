<!-- atlas-category:start -->
# SPI · Adafruit Winc1500 Shield

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0087 · 3449bf

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_winc1500_shield_pcb_adafruit_winc1500_shield_current/README.md) · [Board pattern](../../../board_pattern_shield_wifi/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_winc1500_shield_pcb_adafruit_winc1500_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 68.58 × 53.34 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| M1 | ARDUINO_R3_ICSP_NODIM | SCK → SCK_ICSP, MISO → MISO_ICSP, MOSI → MOSI_ICSP | Signal names on the same connector | [B32](../../../functional_block_connector_header_arduino/example/example_0003/README.md) |
| U$1 | ATWINC1500_MR210PB | J15 → MOSI_3V, J17 → MISO, J18 → SCK_3V | Signal names on the same device | [B9](../../../functional_block_communication_radio/example/example_0001/README.md) |
| U2 | 74HC4050 | 2 → SCK_3V, 3 → SCK, 6 → MOSI_3V, 7 → MOSI | Signal names on the same device | [B34](../../../functional_block_level_translation_integrated_74hc4050/example/example_0009/README.md) |
| X1 | microSd | 3 → MOSI_3V, 5 → SCK_3V, 7 → MISO | Signal names on the same connector | [B35](../../../functional_block_memory_removable/example/example_0014/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit Winc1500 Shield](summary.svg)](summary.svg)
<!-- atlas-category:end -->
