<!-- atlas-category:start -->
# SPI · Adafruit SPI Flash SD Card

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0321 · b5d94d

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_spi_flash_sd_card_pcb_adafruit_spi_flash_sd_card_current/README.md) · [Board pattern](../../../board_pattern_storage_sd_card/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_spi_flash_sd_card_pcb_adafruit_spi_flash_sd_card_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 21.59 × 17.78 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP2 | HEADER-1X770MIL | 4 → SCK, 5 → MISO_3.3V, 6 → MOSI | Signal names on the same connector | [B3](../../../functional_block_connector_header/example/example_0922/README.md) |
| U3 | 74HC4050D | 2 → MOSI_3.3V, 3 → MOSI, 4 → SCK_3.3V, 5 → SCK | Signal names on the same device | [B4](../../../functional_block_level_translation_integrated_74hc4050/example/example_0028/README.md) |
| U5 | XTSD | 3 → SCK_3.3V, 5 → MOSI_3.3V, 6 → MISO_3.3V | Signal names on the same device | [B5](../../../functional_block_memory_embedded_sd/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit SPI Flash SD Card](summary.svg)](summary.svg)
<!-- atlas-category:end -->
