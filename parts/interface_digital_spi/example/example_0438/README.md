<!-- atlas-category:start -->
# SPI · Adafruit Air Lift Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0438 · f923a1

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_air_lift_breakout_pcb_adafruit_air_lift_breakout_current/README.md) · [Board pattern](../../../board_pattern_radio_spi/example/example_0009/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_air_lift_breakout_pcb_adafruit_air_lift_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 31.75 × 33.02 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP1 | HEADER-1X12 | 4 → SCK, 5 → MISO, 6 → MOSI | Signal names on the same connector | [B6](../../../functional_block_connector_header/example/example_1247/README.md) |
| U2 | 74AHC4050 | 6 → MOSI_3V, 7 → MOSI, 11 → SCK, 12 → SCK_3V | Signal names on the same device | [B7](../../../functional_block_level_translation_integrated_74ahc4050/example/example_0001/README.md) |
| X1 | ESP32_WROOM32 | 13 → MOSI_3V, 30 → SCK_3V, 37 → ESP_MISO | Signal names on the same connector | [B3](../../../functional_block_controller_microcontroller_esp32/example/example_0033/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit Air Lift Breakout](summary.svg)](summary.svg)
<!-- atlas-category:end -->
