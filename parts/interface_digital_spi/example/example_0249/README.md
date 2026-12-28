<!-- atlas-category:start -->
# SPI · Adafruit Brain Craft HAT

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0249 · 8bab97

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_brain_craft_hat_pcb_adafruit_brain_craft_hat_current/README.md) · [Board pattern](../../../board_pattern_shield_audio_display/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_brain_craft_hat_pcb_adafruit_brain_craft_hat_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 65 × 56.5 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN1 | HEADER-1X25 | 13 → TFT_MOSI, 14 → SPI_MISO, 15 → TFT_SCLK | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_stemma_qt/example/example_0108/README.md) |
| RPI1 | RASPBERRYPI_BPLUS_HAT_SMTTHM_SLOTS | 19 → TFT_MOSI, 21 → SPI_MISO, 23 → TFT_SCLK, S19 → TFT_MOSI, S21 → SPI_MISO, S23 → TFT_SCLK | Signal names on the same connector | [B48](../../../functional_block_connector_header_raspberry_pi/example/example_0011/README.md) |
| TFT2 | DISP_TFT_1.54IN_240X240_22P | 17 → TFT_SCLK, 21 → TFT_MOSI | Signal names on the same device | [B1](../../../functional_block_display_panel/example/example_0026/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit Brain Craft HAT](summary.svg)](summary.svg)
<!-- atlas-category:end -->
