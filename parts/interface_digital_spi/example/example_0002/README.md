<!-- atlas-category:start -->
# SPI · arduino block

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0002 · 0020e4

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_edison_arduino_block_arduino_block_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_edison_arduino_block_arduino_block_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 30.48 × 62.23 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP2 | M12NO_SILK | 9 → SCK, 10 → MISO, 11 → MOSI | Signal names on the same connector | [B13](../../../functional_block_connector_header/example/example_1321/README.md) |
| U4 | ATMEGA328 | 15 → MOSI, 16 → MISO, 17 → SCK | Signal names on the same device | [B1](../../../functional_block_controller_microcontroller_atmega328/example/example_0009/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on arduino block](summary.svg)](summary.svg)
<!-- atlas-category:end -->
