<!-- atlas-category:start -->
# SPI · Adafruit USB Host BFF

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0334 · bb6eef

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_usb_host_bff_pcb_adafruit_usb_host_bff_current/README.md) · [Board pattern](../../../board_pattern_interface_usb_host/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_usb_host_bff_pcb_adafruit_usb_host_bff_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 17.78 × 20.701 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP3 | HEADER-1X7_CASTEL | 2 → SCK, 3 → MISO, 4 → MOSI, 2C → SCK, 3C → MISO, 4C → MOSI | Signal names on the same connector | [B13](../../../functional_block_connector_header/example/example_1084/README.md) |
| U1 | MAX3421E | 13 → SCK, 15 → MISO, 16 → MOSI | Signal names on the same device | [B10](../../../functional_block_communication_usb_host_max3421e/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit USB Host BFF](summary.svg)](summary.svg)
<!-- atlas-category:end -->
