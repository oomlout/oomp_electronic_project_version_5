<!-- atlas-category:start -->
# SPI · Adafruit Lo Ra Radio Bonnet with OLED

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0415 · f00edd

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_radio_bonnet_pcb_adafruit_lo_ra_radio_bonnet_with_oled_current/README.md) · [Board pattern](../../../board_pattern_radio_shield_spi/example/example_0007/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_radio_bonnet_pcb_adafruit_lo_ra_radio_bonnet_with_oled_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 65 × 30.6604 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN1 | HEADER-1X25 | 13 → SPI_MOSI, 14 → SPI_MISO, 15 → SPI_SCLK | Signal names on the same connector | [B15](../../../functional_block_connector_header/example/example_1200/README.md) |
| JP1 | HEADER-1X570MIL | 3 → RFM_SCK, 4 → RFM_MOSI, 5 → RFM_MISO | Signal names on the same connector | [B17](../../../functional_block_connector_header/example/example_1202/README.md) |
| RPI1 | RASPBERRYPI_BPLUS_BONNET_THMSMT | 19 → SPI_MOSI, 21 → SPI_MISO, 23 → SPI_SCLK, S19 → SPI_MOSI, S21 → SPI_MISO, S23 → SPI_SCLK | Signal names on the same connector | [B19](../../../functional_block_connector_host_raspberry_pi/example/example_0021/README.md) |
| U4 | RFM69/9x | 10P → RFM_MISO, 11P → RFM_MOSI, 12P → RFM_SCK | Signal names on the same device | [B4](../../../functional_block_communication_radio/example/example_0008/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit Lo Ra Radio Bonnet with OLED](summary.svg)](summary.svg)
<!-- atlas-category:end -->
