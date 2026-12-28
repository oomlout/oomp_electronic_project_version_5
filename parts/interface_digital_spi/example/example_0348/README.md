<!-- atlas-category:start -->
# SPI · adafruit flora mainboard

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0348 · c3475d

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_flora_mainboard_adafruit_flora_mainboard_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_wearable/example/example_0007/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_flora_mainboard_adafruit_flora_mainboard_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 44.45 × 44.45 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC1 | ATMEGA32U4-AU | 9 → SCK, 10 → MOSI, 11 → MISO | Signal names on the same device | [B9](../../../functional_block_controller_microcontroller_atmega32/example/example_0002/README.md) |
| JP1 | ICSP | 1 → MISO, 3 → SCK, 4 → MOSI | Signal names on the same connector | [B19](../../../functional_block_programming_isp/example/example_0006/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on adafruit flora mainboard](summary.svg)](summary.svg)
<!-- atlas-category:end -->
