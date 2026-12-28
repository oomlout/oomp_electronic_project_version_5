<!-- atlas-category:start -->
# SPI · Adafruit WICED Wi Fi Feather

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0211 · 761f00

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_wiced_wi_fi_feather_pcb_adafruit_wiced_wi_fi_feather_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_wifi/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_wiced_wi_fi_feather_pcb_adafruit_wiced_wi_fi_feather_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 50.8 × 22.86 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP1 | HEADER-1X16ROUND | 1 → DFU/SCK3, 4 → A6/MISO1, 5 → A7/MOSI1, 6 → A5/SCK1 | Signal names on the same connector | [B13](../../../functional_block_connector_header/example/example_0579/README.md) |
| U1 | USI_WM-N-BM-09 | 3 → B5/MOSI3, 23 → A7/MOSI1, 24 → A5/SCK1, 25 → A6/MISO1, 41 → DFU/SCK3, 42 → B4/MISO3 | Signal names on the same device | [B6](../../../functional_block_controller_module_wiced/example/example_0001/README.md) |
| U4 | S25FL216K | 2 → B4/MISO3, 5 → B5/MOSI3, 6 → DFU/SCK3 | Signal names on the same device | [B2](../../../functional_block_memory_flash/example/example_0021/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit WICED Wi Fi Feather](summary.svg)](summary.svg)
<!-- atlas-category:end -->
