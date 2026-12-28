<!-- atlas-category:start -->
# SPI · Adafruit 2.2in TFT HAT

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0384 · dc5d6d

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_pi_tft_2_2_inch_hat_pcb_adafruit_2_2in_tft_hat_current/README.md) · [Board pattern](../../../board_pattern_display_shield_spi/example/example_0010/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_pi_tft_2_2_inch_hat_pcb_adafruit_2_2in_tft_hat_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 65 × 56.5 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN1 | HEADER-1X25 | 13 → SPI_MOSI, 14 → SPI_MISO, 15 → SPI_SCLK | Signal names on the same connector | [B9](../../../functional_block_connector_header/example/example_1113/README.md) |
| RPI1 | RASPBERRYPI_BPLUS_HATNODIM | 19 → SPI_MOSI, 21 → SPI_MISO, 23 → SPI_SCLK | Signal names on the same connector | [B10](../../../functional_block_connector_host_raspberry_pi/example/example_0020/README.md) |
| U2 | 2.2TFT | 3 → SPI_SCLK, 6 → SPI_MOSI, 7 → SPI_MISO | Signal names on the same device | [B4](../../../functional_block_display_panel/example/example_0040/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit 2.2in TFT HAT](summary.svg)](summary.svg)
<!-- atlas-category:end -->
