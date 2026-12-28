<!-- atlas-category:start -->
# SPI · Adafruit Triple LED Matrix Bonnet

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0382 · dbeb55

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_triple_led_matrix_bonnet_pcb_adafruit_triple_led_matrix_bonnet_current/README.md) · [Board pattern](../../../board_pattern_display_shield_matrix/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_triple_led_matrix_bonnet_pcb_adafruit_triple_led_matrix_bonnet_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 65 × 30.7 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| RPI1 | RASPBERRYPI_BPLUS_2X20_THMSMT | 19 → SPI_MOSI, 21 → SPI_MISO, 23 → SPI_SCLK, S19 → SPI_MOSI, S21 → SPI_MISO, S23 → SPI_SCLK | Signal names on the same connector | [B6](../../../functional_block_connector_host_raspberry_pi/example/example_0019/README.md) |
| U5 | 74AHCT245 | 3 → SPI_MOSI, 4 → SPI_MISO, 6 → SPI_SCLK | Signal names on the same device | [B11](../../../functional_block_logic_bus_transceiver/example/example_0011/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit Triple LED Matrix Bonnet](summary.svg)](summary.svg)
<!-- atlas-category:end -->
