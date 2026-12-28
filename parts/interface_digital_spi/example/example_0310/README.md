<!-- atlas-category:start -->
# SPI · Adafruit Feather ESP32 S2

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0310 · afcd33

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_feather_esp32_s2_pcb_adafruit_feather_esp32_s2_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_feather/example/example_0018/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_feather_esp32_s2_pcb_adafruit_feather_esp32_s2_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 50.8 × 22.86 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP1 | HEADER-1X16ROUND | 4 → MISO, 5 → MOSI, 6 → SCK | Signal names on the same connector | [B23](../../../functional_block_connector_header/example/example_0900/README.md) |
| U1 | ESP32-S2-MODULE_MINI | 31 → MOSI, 32 → SCK, 33 → MISO | Signal names on the same device | [B6](../../../functional_block_controller_microcontroller_esp32/example/example_0023/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit Feather ESP32 S2](summary.svg)](summary.svg)
<!-- atlas-category:end -->
