<!-- atlas-category:start -->
# SPI · Arduino Fio

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0231 · 82f4ff

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_fio_v3_arduino_fio_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout/example/example_0015/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_fio_v3_arduino_fio_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 27.94 × 64.77 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP4 | AVR_SPI | 1 → MISO, 3 → SCK, 4 → MOSI | Signal names on the same connector | [B35](../../../functional_block_programming_debug_port/example/example_0036/README.md) |
| U5 | ATmega32U4 | 9 → SCK, 10 → MOSI, 11 → MISO | Signal names on the same device | [B11](../../../functional_block_controller_microcontroller_atmega32u4/example/example_0011/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Arduino Fio](summary.svg)](summary.svg)
<!-- atlas-category:end -->
