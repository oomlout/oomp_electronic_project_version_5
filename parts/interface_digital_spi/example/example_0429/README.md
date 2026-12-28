<!-- atlas-category:start -->
# SPI · Adafruit Itsy Bitsy M0

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0429 · f501be

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_itsy_bitsy_m0_pcb_adafruit_itsy_bitsy_m0_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_samd/example/example_0013/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_itsy_bitsy_m0_pcb_adafruit_itsy_bitsy_m0_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 35.56 × 17.78 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP4 | HEADER-1X14 | 2 → MISO, 3 → MOSI, 4 → SCK | Signal names on the same connector | [B10](../../../functional_block_connector_header/example/example_1224/README.md) |
| U$4 | ATSAMD21G18 | 19 → MOSI, 20 → SCK, 21 → MISO, 37 → FLASH_MOSI, 38 → FLASH_SCK, 48 → FLASH_MISO | Signal names on the same device | [B4](../../../functional_block_controller_microcontroller_atsamd21g18/example/example_0001/README.md) |
| U1 | flash | 2 → FLASH_MISO, 5 → FLASH_MOSI, 6 → FLASH_SCK | Signal names on the same device | [B2](../../../functional_block_memory_flash/example/example_0033/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit Itsy Bitsy M0](summary.svg)](summary.svg)
<!-- atlas-category:end -->
