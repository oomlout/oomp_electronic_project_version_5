<!-- atlas-category:start -->
# SPI · Adafruit Grand Central M4 Express

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0432 · f63960

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_grand_central_pcb_adafruit_grand_central_m4_express_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout/example/example_0019/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_grand_central_pcb_adafruit_grand_central_m4_express_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 101.6 × 53.34 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| ICSP0 | 3x2 M | 1 → MISO, 3 → SCK, 4 → MOSI | Signal names on the same connector | [B24](../../../functional_block_connector_header/example/example_1049/README.md) |
| JP2 | PINHD-2X18_THICKWAV | 31 → MISO, 32 → MOSI, 33 → SCK | Signal names on the same connector | [B26](../../../functional_block_connector_header/example/example_1236/README.md) |
| U$1 | SAMD51PXXA | 39 → FLASH_SCK, 47 → MOSI, 48 → SCK, 50 → MISO, 102 → SD_MOSI, 103 → SD_SCK, 105 → SD_MISO | Signal names on the same device | [B6](../../../functional_block_controller_microcontroller_samd51/example/example_0001/README.md) |
| X1 | microsd | 3 → SD_MOSI, 5 → SD_SCK, 7 → SD_MISO | Signal names on the same connector | [B31](../../../functional_block_memory_removable/example/example_0056/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit Grand Central M4 Express](summary.svg)](summary.svg)
<!-- atlas-category:end -->
