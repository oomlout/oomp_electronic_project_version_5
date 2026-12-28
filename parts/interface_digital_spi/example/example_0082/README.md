<!-- atlas-category:start -->
# SPI · Arduino Pro

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0082 · 32d0db

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_arduino_pro_328_arduino_pro_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_avr/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_arduino_pro_328_arduino_pro_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 52.07 × 53.34 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J3 | M081X08 | 4 → MOSI, 5 → MISO, 6 → SCK | Signal names on the same connector | [B16](../../../functional_block_connector_header/example/example_1637/README.md) |
| JP3 | ISP | 1 → MISO, 3 → SCK, 4 → MOSI | Signal names on the same device | [B23](../../../functional_block_programming_isp/example/example_0011/README.md) |
| U1 | ATMEGA328 | 15 → MOSI, 16 → MISO, 17 → SCK | Signal names on the same device | [B4](../../../functional_block_controller_microcontroller_atmega328/example/example_0013/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Arduino Pro](summary.svg)](summary.svg)
<!-- atlas-category:end -->
