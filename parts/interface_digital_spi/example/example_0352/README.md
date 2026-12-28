<!-- atlas-category:start -->
# SPI · Adafruit 1.8 TFTshield

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0352 · c4e37d

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_1_8_tft_shield_pcb_adafruit_1_8_tftshield_current/README.md) · [Board pattern](../../../board_pattern_display_shield_spi/example/example_0009/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_1_8_tft_shield_pcb_adafruit_1_8_tftshield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 68.58 × 53.34 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| DIGITALS2 | PINHD-1X8CLEANBIG | 3 → SCK_5V, 4 → MISO, 5 → MOSI_5V | Signal names on the same connector | [B11](../../../functional_block_connector_header/example/example_1021/README.md) |
| IC1 | 4050D | 2 → SCK, 3 → SCK_5V, 4 → MOSI, 5 → MOSI_5V | Signal names on the same device | [B13](../../../functional_block_level_translation_integrated_4050/example/example_0001/README.md) |
| U$1 | JD-T1800 | 8 → MOSI, 9 → SCK | Signal names on the same device | [B3](../../../functional_block_display_panel_tft/example/example_0006/README.md) |
| U$2 | ARDUINOUNO | D11 → MOSI_5V, D12 → MISO, D13 → SCK_5V | Signal names on the same connector | [B5](../../../functional_block_connector_arduino/example/example_0022/README.md) |
| U$3 | MICROSD | 3 → MOSI, 5 → SCK, 7 → MISO | Signal names on the same device | [B14](../../../functional_block_memory_removable/example/example_0054/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit 1.8 TFTshield](summary.svg)](summary.svg)
<!-- atlas-category:end -->
