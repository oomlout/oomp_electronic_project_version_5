<!-- atlas-category:start -->
# SPI · Metro M4 Express Air Lift

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0345 · c2218f

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_metro_m4_express_air_lift_pcb_metro_m4_express_air_lift_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_arduino/example/example_0014/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_metro_m4_express_air_lift_pcb_metro_m4_express_air_lift_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 68.6054 × 53.34 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| ICSP0 | 3x2 M | 1 → MISO, 3 → SCK, 4 → MOSI | Signal names on the same connector | [B28](../../../functional_block_connector_header/example/example_1049/README.md) |
| U$1 | ATSAMD51J19 | 23 → FLASH_SCK, 29 → MOSI, 30 → SCK, 31 → MISO | Signal names on the same device | [B4](../../../functional_block_controller_microcontroller_atsamd51j19/example/example_0005/README.md) |
| X6 | ESP32_WROOM32 | 13 → MOSI, 30 → SCK, 37 → ESP_MISO | Signal names on the same connector | [B5](../../../functional_block_controller_microcontroller_esp32/example/example_0027/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Metro M4 Express Air Lift](summary.svg)](summary.svg)
<!-- atlas-category:end -->
