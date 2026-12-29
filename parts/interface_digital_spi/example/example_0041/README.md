<!-- atlas-category:start -->
# SPI · Servo Bonnet

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0041 · 171381

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_servo_hat_bonnet_pcb_servo_bonnet_current/README.md) · [Board pattern](../../../board_pattern_drive_servo/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_servo_hat_bonnet_pcb_servo_bonnet_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 65 × 30.6604 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN1 | HEADER-1X25 | 13 → SPI_MOSI, 14 → SPI_MISO, 15 → SPI_SCLK | Signal names on the same connector | [B8](../../../functional_block_connector_header/example/example_1200/README.md) |
| RPI1 | RASPBERRYPI_BPLUS_BONNET_THMSMT | 19 → SPI_MOSI, 21 → SPI_MISO, 23 → SPI_SCLK, S19 → SPI_MOSI, S21 → SPI_MISO, S23 → SPI_SCLK | Signal names on the same connector | [B14](../../../functional_block_connector_host_raspberry_pi/example/example_0004/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Servo Bonnet](summary.svg)](summary.svg)
<!-- atlas-category:end -->
