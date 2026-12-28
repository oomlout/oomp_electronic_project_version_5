<!-- atlas-category:start -->
# SPI · GPS Shield

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0327 · b7e900

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_gps_shield_gps_shield_current/README.md) · [Board pattern](../../../board_pattern_gps_shield_uart/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_gps_shield_gps_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 59.69 × 53.34 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | ARDUINO_R3_SHIELD | SCK → ICSP_SCK, MISO → ICSP_MISO, MOSI → ICSP_MOSI | Signal names on the same connector | [B18](../../../functional_block_connector_arduino/example/example_0053/README.md) |
| J2 | USD_CONNECTOR | DI → SD_MOSI, DO → SD_MISO, SCLK → SD_SCK | Signal names on the same connector | [B39](../../../functional_block_memory_removable/example/example_0091/README.md) |
| U3 | TXB0108 | 1 → SD_MISO, 2 → SD_SCK, 3 → SD_MOSI, 18 → HV_MOSI, 19 → HV_SCK, 20 → HV_MISO | Signal names on the same device | [B38](../../../functional_block_level_translation_integrated_txb0108/example/example_0010/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on GPS Shield](summary.svg)](summary.svg)
<!-- atlas-category:end -->
