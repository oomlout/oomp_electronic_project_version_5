<!-- atlas-category:start -->
# SPI · Red Board Turbo

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0181 · 639bac

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_red_board_turbo_red_board_turbo_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_arduino/example/example_0008/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_red_board_turbo_red_board_turbo_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 58.42 × 53.34 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP7 | ARDUINO_UNO_R3LOCK_HOLES | SCK → SPI_SCK, MISO → SPI_MISO, MOSI → SPI_MOSI | Signal names on the same connector | [B24](../../../functional_block_connector_arduino/example/example_0042/README.md) |
| U4 | ATSAMD21G-A | 19 → SPI_MOSI, 20 → SPI_SCK, 21 → SPI_MISO, 37 → FLASH_MOSI, 38 → FLASH_SCK, 48 → FLASH_MISO | Signal names on the same device | [B7](../../../functional_block_controller_microcontroller_atsamd21ga/example/example_0002/README.md) |
| U5 | W25Q32FV | 2 → FLASH_MISO, 5 → FLASH_MOSI, 6 → FLASH_SCK | Signal names on the same device | [B32](../../../functional_block_memory_flash/example/example_0060/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Red Board Turbo](summary.svg)](summary.svg)
<!-- atlas-category:end -->
