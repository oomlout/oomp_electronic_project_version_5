<!-- atlas-category:start -->
# SPI · Ice Tube Clock

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0350 · c3db2e

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_ice_tube_clock_ice_tube_clock_current/README.md) · [Board pattern](../../../board_pattern_display_vfd/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_ice_tube_clock_ice_tube_clock_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 141.474 × 25.68 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC1 | ATMEGA168V | 17 → MOSI, 18 → MISO, 19 → SCK | Signal names on the same device | [B2](../../../functional_block_controller_microcontroller_atmega168/example/example_0005/README.md) |
| IC2 | MAX6921 | 15 → SCK, 27 → MOSI | Signal names on the same device | [B3](../../../functional_block_display_driver_max6921/example/example_0001/README.md) |
| ISP0 | ISP | 1 → MISO, 3 → SCK, 4 → MOSI | Signal names on the same connector | [B19](../../../functional_block_connector_header/example/example_1010/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Ice Tube Clock](summary.svg)](summary.svg)
<!-- atlas-category:end -->
