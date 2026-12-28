<!-- atlas-category:start -->
# SPI · Black Board

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0390 · e175ef

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_black_board_black_board_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_arduino/example/example_0017/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_black_board_black_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 68.58 × 58.42 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J2 | ISP | 1 → MISO, 3 → SCK, 4 → MOSI | Signal names on the same connector | [B32](../../../functional_block_connector_header/example/example_2805/README.md) |
| JP12 | M10NO_SILK | 5 → SCK, 6 → MISO, 7 → MOSI | Signal names on the same connector | [B38](../../../functional_block_connector_header/example/example_2811/README.md) |
| JP2 | M10SMD_COMBO | 5A → SCK, 5B → SCK, 6A → MISO, 6B → MISO, 7A → MOSI, 7B → MOSI | Signal names on the same connector | [B39](../../../functional_block_connector_header_arduino/example/example_0033/README.md) |
| U4 | ATMEGA328P_TQFP | 15 → MOSI, 16 → MISO, 17 → SCK | Signal names on the same device | [B8](../../../functional_block_controller_microcontroller_atmega328/example/example_0040/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Black Board](summary.svg)](summary.svg)
<!-- atlas-category:end -->
