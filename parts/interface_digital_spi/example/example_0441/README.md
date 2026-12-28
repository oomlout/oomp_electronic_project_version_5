<!-- atlas-category:start -->
# SPI · Adafruit USB Host Feather Wing

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0441 · fa5936

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_usb_host_feather_wing_pcb_adafruit_usb_host_feather_wing_current/README.md) · [Board pattern](../../../board_pattern_interface_usb_host/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_usb_host_feather_wing_pcb_adafruit_usb_host_feather_wing_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 50.8 × 22.86 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP2 | HEADER-1X1276MIL | 4 → MISO, 5 → MOSI, 6 → SCK | Signal names on the same connector | [B9](../../../functional_block_connector_header/example/example_1255/README.md) |
| MS1 | FEATHERWING_NODIM | 11 → SCK, 12 → MOSI, 13 → MISO | Signal names on the same connector | [B7](../../../functional_block_connector_feather/example/example_0034/README.md) |
| U1 | MAX3421E | 13 → SCK, 15 → MISO, 16 → MOSI | Signal names on the same device | [B1](../../../functional_block_communication_usb_host_max3421e/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit USB Host Feather Wing](summary.svg)](summary.svg)
<!-- atlas-category:end -->
