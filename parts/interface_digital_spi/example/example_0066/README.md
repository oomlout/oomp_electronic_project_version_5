<!-- atlas-category:start -->
# SPI · SPI FRAM 2 and 4 Mbit

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0066 · 287d72

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_fram_breakout_pcb_spi_fram_2_and_4_mbit_current/README.md) · [Board pattern](../../../board_pattern_storage_fram/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_fram_breakout_pcb_spi_fram_2_and_4_mbit_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 17.78 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP1 | HEADER-1X970MIL | 4 → MOSI, 5 → MISO_3.3V, 6 → SCK | Signal names on the same connector | [B3](../../../functional_block_connector_header/example/example_0210/README.md) |
| U1 | Generic SPI Flash | 2 → MISO_3.3V, 5 → MOSI_3.3V, 6 → SCK_3.3V | Signal names on the same device | [B5](../../../functional_block_memory_spi/example/example_0001/README.md) |
| U2 | Generic SPI Flash | 2 → MISO_3.3V, 5 → MOSI_3.3V, 6 → SCK_3.3V | Signal names on the same device | [B6](../../../functional_block_memory_spi/example/example_0002/README.md) |
| U3 | 74HC4050D | 2 → MOSI_3.3V, 3 → MOSI, 4 → SCK_3.3V, 5 → SCK | Signal names on the same device | [B4](../../../functional_block_level_translation_integrated_74hc4050/example/example_0007/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on SPI FRAM 2 and 4 Mbit](summary.svg)](summary.svg)
<!-- atlas-category:end -->
