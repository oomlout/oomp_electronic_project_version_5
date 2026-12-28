<!-- atlas-category:start -->
# SPI · Adafruit Bluefruit LE Shield

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0214 · 7705ad

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_bluefruit_le_shield_pcb_adafruit_bluefruit_le_shield_current/README.md) · [Board pattern](../../../board_pattern_radio_shield_spi/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_bluefruit_le_shield_pcb_adafruit_bluefruit_le_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 68.58 × 53.34 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC1 | 74LVC2G34DBVR | 1 → SCK, 3 → MOSI, 4 → MOSI_3V, 6 → SCK_3V | Signal names on the same device | [B31](../../../functional_block_level_translation_integrated_74lvc2g34/example/example_0001/README.md) |
| M1 | ARDUINO_R3_ICSP_NODIM | SCK → SCK_ICSP, MISO → MISO_ICSP, MOSI → MOSI_ICSP | Signal names on the same connector | [B17](../../../functional_block_connector_arduino/example/example_0014/README.md) |
| U1 | MBT40 | 4 → SCK_3V, 5 → MISO, 6 → MOSI_3V | Signal names on the same device | [B7](../../../functional_block_communication_radio_nrf51822/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit Bluefruit LE Shield](summary.svg)](summary.svg)
<!-- atlas-category:end -->
