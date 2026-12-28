<!-- atlas-category:start -->
# SPI · Adafruit Feather STM32 F405 Express

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0250 · 8c696e

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_feather_stm32_f405_express_pcb_adafruit_feather_stm32_f405_express_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_feather/example/example_0014/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_feather_stm32_f405_express_pcb_adafruit_feather_stm32_f405_express_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 50.8 × 22.86 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP1 | HEADER-1X16ROUND | 4 → MISO, 5 → MOSI, 6 → SCK | Signal names on the same connector | [B26](../../../functional_block_connector_header/example/example_0699/README.md) |
| U$3 | STM32F405R | 34 → SCK, 35 → MISO, 36 → MOSI, 55 → FLASH_SCK, 56 → FLASH_MISO, 57 → FLASH_MOSI | Signal names on the same device | [B7](../../../functional_block_controller_microcontroller_stm32f405r/example/example_0001/README.md) |
| U1 | 25Q16 | 2 → FLASH_MISO, 5 → FLASH_MOSI, 6 → FLASH_SCK | Signal names on the same device | [B32](../../../functional_block_memory_flash_spi/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit Feather STM32 F405 Express](summary.svg)](summary.svg)
<!-- atlas-category:end -->
