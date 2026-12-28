<!-- atlas-category:start -->
# SPI · Adafruit Ultimate GPS Shield

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0245 · 89a165

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_ultimate_gps_adafruit_ultimate_gps_shield_current/README.md) · [Board pattern](../../../board_pattern_shield_gnss/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_ultimate_gps_adafruit_ultimate_gps_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 68.58 × 53.34 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| M1 | ARDUINO_R3_ICSP_NODIM | SCK → SCK, MISO → MISO, MOSI → MOSI | Signal names on the same connector | [B19](../../../functional_block_connector_header_arduino/example/example_0004/README.md) |
| U4 | 4050 | 3 → SCK, 5 → MOSI | Signal names on the same device | [B21](../../../functional_block_level_translation_integrated_74hc4050/example/example_0025/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit Ultimate GPS Shield](summary.svg)](summary.svg)
<!-- atlas-category:end -->
