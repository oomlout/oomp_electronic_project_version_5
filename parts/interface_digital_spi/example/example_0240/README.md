<!-- atlas-category:start -->
# SPI · Adafruit Ethernet Feather Wing

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0240 · 866b8d

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_ethernet_feather_wing_pcb_adafruit_ethernet_feather_wing_current/README.md) · [Board pattern](../../../board_pattern_interface_shield_ethernet/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_ethernet_feather_wing_pcb_adafruit_ethernet_feather_wing_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 55.88 × 22.86 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP2 | HEADER-1X13 | 1 → MISO_MCU, 2 → MOSI, 3 → SCK | Signal names on the same connector | [B19](../../../functional_block_connector_header/example/example_0667/README.md) |
| MS1 | FEATHERWING_NODIM | 11 → SCK, 12 → MOSI, 13 → MISO_MCU | Signal names on the same connector | [B18](../../../functional_block_connector_feather/example/example_0014/README.md) |
| U$1 | W5500 | 33 → SCK, 34 → MISO, 35 → MOSI | Signal names on the same device | [B13](../../../functional_block_communication_ethernet/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit Ethernet Feather Wing](summary.svg)](summary.svg)
<!-- atlas-category:end -->
