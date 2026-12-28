<!-- atlas-category:start -->
# SPI · Adafruit Eyes Bonnet

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0048 · 19b828

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_animated_eyes_bonnet_pcb_adafruit_eyes_bonnet_current/README.md) · [Board pattern](../../../board_pattern_display_breakout_spi/example/example_0010/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_animated_eyes_bonnet_pcb_adafruit_eyes_bonnet_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 65 × 30 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN1 | HEADER-1X25 | 12 → SPI0_MOSI, 13 → SPI0_MISO, 14 → SPI0_SCLK, 21 → SPI1_MISO, 22 → SPI1_MOSI, 23 → SPI1_SCLK | Signal names on the same connector | [B6](../../../functional_block_connector_header/example/example_0138/README.md) |
| JP1 | HEADER-1X11 | 1 → SPI0_MOSI, 2 → SPI0_SCLK, 7 → SPI0_MISO | Signal names on the same connector | [B2](../../../functional_block_connector_header/example/example_0131/README.md) |
| JP2 | HEADER-1X11 | 1 → SPI1_MOSI, 2 → SPI1_SCLK, 7 → SPI1_MISO | Signal names on the same connector | [B3](../../../functional_block_connector_header/example/example_0135/README.md) |
| JP3 | HEADER-1X11 | 6 → SPI0_MOSI, 7 → SPI0_MISO, 8 → SPI0_SCLK | Signal names on the same connector | [B4](../../../functional_block_connector_header/example/example_0136/README.md) |
| JP4 | HEADER-1X11 | 6 → SPI1_MOSI, 7 → SPI1_MISO, 8 → SPI1_SCLK | Signal names on the same connector | [B5](../../../functional_block_connector_header/example/example_0137/README.md) |
| RPI1 | RASPBERRYPI_BPLUS_PHAT | 19 → SPI0_MOSI, 21 → SPI0_MISO, 23 → SPI0_SCLK, 35 → SPI1_MISO, 38 → SPI1_MOSI, 40 → SPI1_SCLK | Signal names on the same connector | [B13](../../../functional_block_connector_header_raspberry_pi/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit Eyes Bonnet](summary.svg)](summary.svg)
<!-- atlas-category:end -->
