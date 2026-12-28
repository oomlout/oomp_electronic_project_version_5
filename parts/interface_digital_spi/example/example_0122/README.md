<!-- atlas-category:start -->
# SPI · Adafruit Bluefruit LE Micro

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0122 · 47254b

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_bluefruit_le_micro_pcb_adafruit_bluefruit_le_micro_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_bluetooth/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_bluefruit_le_micro_pcb_adafruit_bluefruit_le_micro_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 50.8 × 22.86 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC1 | ATMEGA32U4-AU | 9 → SCK, 10 → MOSI, 11 → MISO | Signal names on the same device | [B7](../../../functional_block_controller_microcontroller_atmega32u4/example/example_0001/README.md) |
| JP1 | HEADER-1X16ROUND | 4 → MISO, 5 → MOSI, 6 → SCK | Signal names on the same connector | [B13](../../../functional_block_connector_header/example/example_0405/README.md) |
| U1 | MBT40 | 4 → SCK, 5 → MISO, 6 → MOSI | Signal names on the same device | [B11](../../../functional_block_communication_radio_bluetooth/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit Bluefruit LE Micro](summary.svg)](summary.svg)
<!-- atlas-category:end -->
