<!-- atlas-category:start -->
# SPI · Adafruit ESP8266 Feather

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0281 · a3a917

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_feather_esp8266_huzzah_pcb_adafruit_esp8266_feather_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_esp8266/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_feather_esp8266_huzzah_pcb_adafruit_esp8266_feather_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 50.8 × 22.86 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP1 | HEADER-1X16ROUND | 4 → GPIO12/MISO, 5 → GPIO13/MOSI, 6 → GPIO14/SCK | Signal names on the same connector | [B14](../../../functional_block_connector_header/example/example_0796/README.md) |
| JP3 | HEADER-1X12 | 4 → GPIO14/SCK, 5 → GPIO12/MISO, 6 → GPIO13/MOSI | Signal names on the same connector | [B13](../../../functional_block_connector_header/example/example_0795/README.md) |
| X2 | ESP-12 | 5 → GPIO14/SCK, 6 → GPIO12/MISO, 7 → GPIO13/MOSI | Signal names on the same connector | [B6](../../../functional_block_controller_microcontroller_esp8266/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit ESP8266 Feather](summary.svg)](summary.svg)
<!-- atlas-category:end -->
