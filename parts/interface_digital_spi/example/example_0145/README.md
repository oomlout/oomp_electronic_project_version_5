<!-- atlas-category:start -->
# SPI · adalogger featherwing

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0145 · 4f0b62

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_adalogger_feather_wing_pcb_adalogger_featherwing_current/README.md) · [Board pattern](../../../board_pattern_data_logger_rtc/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_adalogger_feather_wing_pcb_adalogger_featherwing_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 50.8 × 22.86 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP2 | HEADER-1X16ROUND | 4 → MISO, 5 → MOSI, 6 → SCK | Signal names on the same connector | [B7](../../../functional_block_connector_header/example/example_0425/README.md) |
| MS1 | FEATHERWING_NODIM | 11 → SCK, 12 → MOSI, 13 → MISO | Signal names on the same connector | [B11](../../../functional_block_connector_header_feather/example/example_0008/README.md) |
| X4 | microsd | 3 → MOSI, 5 → SCK, 7 → MISO | Signal names on the same connector | [B12](../../../functional_block_memory_removable_microsd_spi/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on adalogger featherwing](summary.svg)](summary.svg)
<!-- atlas-category:end -->
