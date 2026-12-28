<!-- atlas-category:start -->
# SPI · Adafruit Air Lift Shield

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0343 · c14ced

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_airlift_shield_pcb_adafruit_air_lift_shield_current/README.md) · [Board pattern](../../../board_pattern_shield_wifi/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_airlift_shield_pcb_adafruit_air_lift_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 68.58 × 53.34 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| M1 | ARDUINO_R3_ICSP_NODIM | SCK → SCK_ICSP, MISO → MISO_ICSP, MOSI → MOSI_ICSP | Signal names on the same connector | [B37](../../../functional_block_connector_header_arduino/example/example_0007/README.md) |
| U2 | 74HC4050 | 6 → MOSI_3V, 7 → MOSI, 9 → SCK, 10 → SCK_3V | Signal names on the same device | [B40](../../../functional_block_level_translation_integrated_74hc4050/example/example_0029/README.md) |
| X1 | microSd | 3 → MOSI_3V, 5 → SCK_3V, 7 → MISO | Signal names on the same connector | [B42](../../../functional_block_memory_removable/example/example_0044/README.md) |
| X2 | ESP32_WROOM32 | 13 → MOSI_3V, 30 → SCK_3V, 37 → ESP_MISO | Signal names on the same connector | [B9](../../../functional_block_communication_radio/example/example_0005/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit Air Lift Shield](summary.svg)](summary.svg)
<!-- atlas-category:end -->
