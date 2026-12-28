<!-- atlas-category:start -->
# SPI · Adafruit Capacitive Touch HAT

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0174 · 5f9cc6

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_capacitive_touch_hat_pcb_adafruit_capacitive_touch_hat_current/README.md) · [Board pattern](../../../board_pattern_touch_shield_i2c/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_capacitive_touch_hat_pcb_adafruit_capacitive_touch_hat_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 65 × 56.5 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN1 | HEADER-1X25 | 13 → SPI_MOSI, 14 → SPI_MISO, 15 → SPI_SCLK | Signal names on the same connector | [B34](../../../functional_block_connector_header/example/example_1200/README.md) |
| RPI1 | RASPBERRYPI_BPLUS_HATSLOTS | 19 → SPI_MOSI, 21 → SPI_MISO, 23 → SPI_SCLK | Signal names on the same connector | [B35](../../../functional_block_connector_host_raspberry_pi/example/example_0010/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit Capacitive Touch HAT](summary.svg)](summary.svg)
<!-- atlas-category:end -->
