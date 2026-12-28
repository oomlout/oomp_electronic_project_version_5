<!-- atlas-category:start -->
# SPI · 32 U4 Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0255 · 90c707

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_32_u4_breakout_board_32_u4_breakout_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_avr/example/example_0018/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_32_u4_breakout_board_32_u4_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 39.37 × 25.4 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | AVR_SPI_PRG | 1 → MISO, 3 → SCK, 4 → MOSI | Signal names on the same connector | [B19](../../../functional_block_programming_isp/example/example_0022/README.md) |
| U1 | ATMEGA32U4 | 9 → SCK, 10 → MOSI, 11 → MISO | Signal names on the same device | [B4](../../../functional_block_controller_microcontroller_atmega32/example/example_0007/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on 32 U4 Breakout](summary.svg)](summary.svg)
<!-- atlas-category:end -->
