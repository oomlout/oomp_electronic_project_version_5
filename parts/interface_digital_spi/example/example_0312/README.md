<!-- atlas-category:start -->
# SPI · Adafruit Fun House

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0312 · b0b20e

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_fun_house_pcb_adafruit_fun_house_current/README.md) · [Board pattern](../../../board_pattern_controller_multisensor/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_fun_house_pcb_adafruit_fun_house_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 55.88 × 85.1468 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| TFT1 | DISP_TFT_1.54IN_240X240_22P | 17 → SCK, 21 → MOSI | Signal names on the same device | [B8](../../../functional_block_display_panel/example/example_0032/README.md) |
| U3 | ESP32-S2-MODULE_WROVER | 29 → MOSI, 30 → SCK, 31 → MISO | Signal names on the same device | [B7](../../../functional_block_controller_microcontroller_esp32/example/example_0024/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit Fun House](summary.svg)](summary.svg)
<!-- atlas-category:end -->
