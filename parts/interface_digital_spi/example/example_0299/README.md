<!-- atlas-category:start -->
# SPI · Metro Mini

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0299 · ab207e

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_metro_328_pcb_metro_mini_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_avr/example/example_0023/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_metro_328_pcb_metro_mini_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 43.18 × 17.78 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| AD1 | 20609 | 4 → MOSI, 5 → MISO, 6 → SCK | Signal names on the same connector | [B13](../../../functional_block_connector_header/example/example_0860/README.md) |
| U2 | ATMEGA328P | 15 → MOSI, 16 → MISO, 17 → SCK | Signal names on the same device | [B3](../../../functional_block_controller_microcontroller_atmega328/example/example_0005/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Metro Mini](summary.svg)](summary.svg)
<!-- atlas-category:end -->
