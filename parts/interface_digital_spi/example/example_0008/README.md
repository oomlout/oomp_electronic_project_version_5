<!-- atlas-category:start -->
# SPI · Pico Board

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0008 · 05fc76

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_pico_board_pico_board_current/README.md) · [Board pattern](../../../board_pattern_sensor_interface_usb/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_pico_board_pico_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 110.499 × 59.055 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | AVR Prog. | 1 → MISO, 3 → SCK, 4 → MOSI | Signal names on the same connector | [B21](../../../functional_block_programming_isp/example/example_0009/README.md) |
| U2 | ATMEGA328 | 15 → MOSI, 16 → MISO, 17 → SCK | Signal names on the same device | [B9](../../../functional_block_controller_microcontroller_atmega328/example/example_0010/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Pico Board](summary.svg)](summary.svg)
<!-- atlas-category:end -->
