<!-- atlas-category:start -->
# SPI · Adafruit GPS Logger Shield

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0286 · a605ed

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_gps_logger_shield_pcb_adafruit_gps_logger_shield_current/README.md) · [Board pattern](../../../board_pattern_data_logger_gps/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_gps_logger_shield_pcb_adafruit_gps_logger_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 68.58 × 53.34 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U$9 | PINHD-1X10 | 5 → SCK, 6 → MISO, 7 → MOSI | Signal names on the same connector | [B12](../../../functional_block_connector_header/example/example_0812/README.md) |
| U3 | ARDUINOR3-DIMENSION | D11 → MOSI, D12 → MISO, D13 → SCK | Signal names on the same connector | [B9](../../../functional_block_connector_arduino/example/example_0018/README.md) |
| U4 | 4050 | 3 → SCK, 5 → MOSI | Signal names on the same device | [B17](../../../functional_block_level_translation_integrated_74hc4050/example/example_0025/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit GPS Logger Shield](summary.svg)](summary.svg)
<!-- atlas-category:end -->
