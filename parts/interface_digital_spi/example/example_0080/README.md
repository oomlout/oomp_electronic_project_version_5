<!-- atlas-category:start -->
# SPI · Monochron Ratt

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0080 · 31474c

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_monochron_monochron_ratt_current/README.md) · [Board pattern](../../../board_pattern_display_parallel/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_monochron_monochron_ratt_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 93.218 × 70.612 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC1 | ATMEGA168-20P | 17 → MOSI, 18 → MISO, 19 → SCK | Signal names on the same device | [B4](../../../functional_block_controller_microcontroller_atmega168/example/example_0002/README.md) |
| ISP0 | ISP | 1 → MISO, 3 → SCK, 4 → MOSI | Signal names on the same connector | [B25](../../../functional_block_connector_header/example/example_0288/README.md) |
| JP2 | BRK2 | 3 → MOSI, 4 → MISO, 5 → SCK | Signal names on the same connector | [B23](../../../functional_block_connector_header/example/example_0286/README.md) |
| U$1 | TS12864A | 5 → SCK, 6 → MISO | Signal names on the same device | [B6](../../../functional_block_display_lcd/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Monochron Ratt](summary.svg)](summary.svg)
<!-- atlas-category:end -->
