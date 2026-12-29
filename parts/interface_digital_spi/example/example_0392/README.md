<!-- atlas-category:start -->
# SPI · Adafruit Wiz5500 Ethernet Co Processor Breakout Board

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0392 · e20dae

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_wiz5500_ethernet_co_processor_breakout_board_pcb_adafruit_wiz5500_ethernet_co_processor_breakout_board_current/README.md) · [Board pattern](../../../board_pattern_interface_ethernet/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_wiz5500_ethernet_co_processor_breakout_board_pcb_adafruit_wiz5500_ethernet_co_processor_breakout_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 26.67 × 42.037 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP1 | HEADER-1X970MIL | 4 → SCK, 5 → MISO_MCU, 6 → MOSI | Signal names on the same connector | [B22](../../../functional_block_connector_header/example/example_1126/README.md) |
| U$1 | W5500 | 33 → SCK_3V, 34 → MISO, 35 → MOSI_3V | Signal names on the same device | [B17](../../../functional_block_communication_ethernet/example/example_0003/README.md) |
| U1 | 74HC4050PWR | 2 → MOSI_3V, 3 → MOSI, 4 → SCK_3V, 5 → SCK | Signal names on the same device | [B23](../../../functional_block_level_translation_integrated_74hc4050/example/example_0031/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit Wiz5500 Ethernet Co Processor Breakout Board](summary.svg)](summary.svg)
<!-- atlas-category:end -->
