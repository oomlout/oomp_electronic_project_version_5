<!-- atlas-category:start -->
# SPI · Microtouch

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0403 · ea755f

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_microtouch_microtouch_current/README.md) · [Board pattern](../../../board_pattern_controller_touchscreen/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_microtouch_microtouch_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 50 × 45 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| ACCELEROMERTER0 | MMA7455 | 12 → MISO, 13 → MOSI, 14 → SCLK | Signal names on the same device | [B7](../../../functional_block_sensor_motion_mma7455/example/example_0001/README.md) |
| ISP0 | ISP | 1 → MISO, 3 → SCLK, 4 → MOSI | Signal names on the same connector | [B25](../../../functional_block_connector_header_isp/example/example_0001/README.md) |
| U$1 | ATMEGA32U4 | 9 → SCLK, 10 → MOSI, 11 → MISO | Signal names on the same device | [B4](../../../functional_block_controller_microcontroller_atmega32u4/example/example_0009/README.md) |
| U$2 | LCD37 | 2 → SCLK, 3 → MOSI, 4 → MISO | Signal names on the same device | [B5](../../../functional_block_display_panel/example/example_0046/README.md) |
| U1 | MICROSD | 3 → MOSI, 5 → SCLK, 7 → MISO | Signal names on the same device | [B29](../../../functional_block_memory_removable/example/example_0052/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Microtouch](summary.svg)](summary.svg)
<!-- atlas-category:end -->
