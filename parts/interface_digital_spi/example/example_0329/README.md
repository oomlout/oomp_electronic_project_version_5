<!-- atlas-category:start -->
# SPI · Tiny Programmer

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0329 · b8852d

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_tiny_avr_programmer_tiny_programmer_current/README.md) · [Board pattern](../../../board_pattern_programming_avr/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_tiny_avr_programmer_tiny_programmer_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 59.69 × 15.24 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP12 | M06SIP | 2 → MOSI, 3 → MISO, 5 → SCK | Signal names on the same connector | [B13](../../../functional_block_programming_debug_port/example/example_0048/README.md) |
| JP2 | M04PTH | 1 → MOSI, 2 → MISO, 3 → SCK | Signal names on the same connector | [B8](../../../functional_block_connector_header/example/example_2585/README.md) |
| JP4 | M04SMD_STRAIGHT_COMBO | 1 → MOSI, 2 → MISO, 3 → SCK | Signal names on the same connector | [B10](../../../functional_block_connector_header/example/example_2584/README.md) |
| JP9 | AVR_SPI_PRG_6PTH | 1 → MISO, 3 → SCK, 4 → MOSI | Signal names on the same device | [B12](../../../functional_block_programming_debug_port/example/example_0047/README.md) |
| U1 | ATTINY84 | 7 → MOSI, 8 → MISO, 9 → SCK | Signal names on the same device | [B4](../../../functional_block_controller_microcontroller_attiny84/example/example_0008/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Tiny Programmer](summary.svg)](summary.svg)
<!-- atlas-category:end -->
