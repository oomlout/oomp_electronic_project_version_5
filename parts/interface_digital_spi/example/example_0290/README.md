<!-- atlas-category:start -->
# SPI · SAMD51 Thing Plus

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0290 · a8012a

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_samd51_thing_plus_samd51_thing_plus_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_thing_plus/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_samd51_thing_plus_samd51_thing_plus_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 22.86 × 58.42 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J2 | CONN_161X16_SM_SQ_NOSILK | 11 → SCK, 12 → MOSI, 13 → MISO | Signal names on the same connector | [B20](../../../functional_block_connector_header/example/example_2477/README.md) |
| U2 | ATSAMD51J20A-A | 17 → FLASH_MOSI, 18 → FLASH_SCK, 20 → FLASH_MISO, 24 → MISO, 25 → MOSI, 26 → SCK | Signal names on the same device | [B6](../../../functional_block_controller_microcontroller_atsamd51j20aa/example/example_0001/README.md) |
| U4 | 4Mb Flash | 2 → FLASH_MISO, 5 → FLASH_MOSI, 6 → FLASH_SCK | Signal names on the same device | [B24](../../../functional_block_memory_flash_spi/example/example_0007/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on SAMD51 Thing Plus](summary.svg)](summary.svg)
<!-- atlas-category:end -->
