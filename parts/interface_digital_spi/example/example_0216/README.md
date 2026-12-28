<!-- atlas-category:start -->
# SPI · Red Board Plus

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0216 · 789ec8

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_red_board_plus_red_board_plus_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_arduino/example/example_0011/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_red_board_plus_red_board_plus_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 68.58 × 58.42 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J2 | ISP | 1 → CIPO, 3 → SCK, 4 → COPI | Signal names on the same connector | [B34](../../../functional_block_connector_header/example/example_2151/README.md) |
| JP12 | DNP | 5 → SCK, 6 → CIPO, 7 → COPI | Signal names on the same connector | [B39](../../../functional_block_connector_header_arduino/example/example_0021/README.md) |
| JP2 | CONN_10SMD_COMBO-FEMALE | 5A → SCK, 5B → SCK, 6A → CIPO, 6B → CIPO, 7A → COPI, 7B → COPI | Signal names on the same connector | [B37](../../../functional_block_connector_header_arduino/example/example_0019/README.md) |
| U4 | ATMEGA328P_TQFP | 15 → COPI, 16 → CIPO, 17 → SCK | Signal names on the same device | [B8](../../../functional_block_controller_microcontroller_atmega328/example/example_0029/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Red Board Plus](summary.svg)](summary.svg)
<!-- atlas-category:end -->
