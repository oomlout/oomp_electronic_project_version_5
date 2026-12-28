<!-- atlas-category:start -->
# SPI · Adafruit Metro M0 Express

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0365 · cd5469

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_metro_m0_express_pcb_adafruit_metro_m0_express_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_arduino/example/example_0016/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_metro_m0_express_pcb_adafruit_metro_m0_express_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 68.58 × 53.34 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| ICSP0 | 3x2 M | 1 → MISO, 3 → SCK, 4 → MOSI | Signal names on the same connector | [B26](../../../functional_block_connector_header/example/example_1049/README.md) |
| U$1 | ATSAMD21G18_QFN | 19 → MOSI, 20 → SCK, 21 → MISO, 37 → FLASH_MOSI, 38 → FLASH_SCK, 48 → FLASH_MISO | Signal names on the same device | [B3](../../../functional_block_controller_microcontroller_atsamd21g18qfn/example/example_0006/README.md) |
| U3 | SPI Flash | 2 → FLASH_MISO, 5 → FLASH_MOSI, 6 → FLASH_SCK | Signal names on the same device | [B37](../../../functional_block_memory_flash_spi/example/example_0004/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit Metro M0 Express](summary.svg)](summary.svg)
<!-- atlas-category:end -->
