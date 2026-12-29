<!-- atlas-category:start -->
# SPI · Adafruit GPIO Expander Bonnet

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0285 · a60268

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_gpio_expander_bonnet_pcbs_adafruit_gpio_expander_bonnet_current/README.md) · [Board pattern](../../../board_pattern_interface_io_expander/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_gpio_expander_bonnet_pcbs_adafruit_gpio_expander_bonnet_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 65.024 × 30.6705 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| PIN1 | HEADER-1X21 | 11 → SPI_MOSI, 12 → SPI_MISO, 13 → SPI_SCLK | Signal names on the same connector | [B18](../../../functional_block_connector_header/example/example_0805/README.md) |
| RPI1 | RASPBERRYPI_BPLUS_BONNET_THMSMT | 19 → SPI_MOSI, 21 → SPI_MISO, 23 → SPI_SCLK, S19 → SPI_MOSI, S21 → SPI_MISO, S23 → SPI_SCLK | Signal names on the same connector | [B26](../../../functional_block_connector_host_raspberry_pi/example/example_0015/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit GPIO Expander Bonnet](summary.svg)](summary.svg)
<!-- atlas-category:end -->
