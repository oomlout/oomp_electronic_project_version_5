<!-- atlas-category:start -->
# SPI · Adafruit Feather 32u4 Bluefruit LE

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0369 · cfb632

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_feather_32u4_bluefruit_le_pcb_adafruit_feather_32u4_bluefruit_le_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_avr/example/example_0027/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_feather_32u4_bluefruit_le_pcb_adafruit_feather_32u4_bluefruit_le_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 50.8 × 22.86 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC1 | ATMEGA32U4-MU | 9 → SCK, 10 → MOSI, 11 → MISO | Signal names on the same device | [B8](../../../functional_block_controller_microcontroller_atmega32u4/example/example_0007/README.md) |
| JP1 | HEADER-1X16ROUND | 4 → MISO, 5 → MOSI, 6 → SCK | Signal names on the same connector | [B16](../../../functional_block_connector_header/example/example_0405/README.md) |
| U1 | MBT40 | 4 → SCK, 5 → MISO, 6 → MOSI | Signal names on the same device | [B13](../../../functional_block_communication_radio_bluetooth/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit Feather 32u4 Bluefruit LE](summary.svg)](summary.svg)
<!-- atlas-category:end -->
