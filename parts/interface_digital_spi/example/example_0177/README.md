<!-- atlas-category:start -->
# SPI · Adafruit CLUE n RF52840 Express

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0177 · 60de65

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_clue_pcb_adafruit_clue_n_rf52840_express_current/README.md) · [Board pattern](../../../board_pattern_controller_multisensor/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_clue_pcb_adafruit_clue_n_rf52840_express_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 51.4 × 42 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| DISPLAY2 | DISP_LCD_ST7789_1.3IN | 9 → TFT_SCK, 12 → TFT_MOSI | Signal names on the same device | [B5](../../../functional_block_display_panel_st778913/example/example_0001/README.md) |
| MB1 | MICRO:BIT_EDGE | P13 → D13/SCK, P14 → D14/MISO, P15 → D15/MOSI | Signal names on the same connector | [B30](../../../functional_block_connector_card_edge_microbit/example/example_0001/README.md) |
| MDBT1 | MDBT50 | 19 → D15/MOSI, 22 → D14/MISO, 24 → D13/SCK, 36 → TFT_SCK, 39 → TFT_MOSI, 42 → QSPI_SCK | Signal names on the same device | [B4](../../../functional_block_controller_module_nrf52840/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit CLUE n RF52840 Express](summary.svg)](summary.svg)
<!-- atlas-category:end -->
