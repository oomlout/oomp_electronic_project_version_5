<!-- atlas-category:start -->
# SPI · SPI Flash

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0254 · 8fbeec

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_spi_flash_breakout_pcb_spi_flash_current/README.md) · [Board pattern](../../../board_pattern_storage_flash/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_spi_flash_breakout_pcb_spi_flash_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 20.32 × 17.78 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP2 | HEADER-1X770MIL | 2 → MOSI, 3 → MISO_3.3V, 4 → SCK | Signal names on the same connector | [B3](../../../functional_block_connector_header/example/example_0711/README.md) |
| U1 | Generic SPI Flash | 2 → MISO_3.3V, 5 → MOSI_3.3V, 6 → SCK_3.3V | Signal names on the same device | [B5](../../../functional_block_memory_spi_flash/example/example_0001/README.md) |
| U3 | 74HC4050D | 2 → MOSI_3.3V, 3 → MOSI, 4 → SCK_3.3V, 5 → SCK | Signal names on the same device | [B4](../../../functional_block_level_translation_integrated_74hc4050/example/example_0023/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on SPI Flash](summary.svg)](summary.svg)
<!-- atlas-category:end -->
