<!-- atlas-category:start -->
# SPI · Metro THM+LDO CP2104

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0121 · 472399

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_metro_328_pcb_metro_thm_ldo_cp2104_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_arduino/example/example_0007/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_metro_328_pcb_metro_thm_ldo_cp2104_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 68.58 × 53.34 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| ICSP0 | 3x2 M | 1 → MISO, 3 → SCK, 4 → MOSI | Signal names on the same connector | [B35](../../../functional_block_connector_header/example/example_0328/README.md) |
| IOH0 | 20611 | 5 → SCK, 6 → MISO, 7 → MOSI | Signal names on the same connector | [B34](../../../functional_block_connector_header/example/example_0327/README.md) |
| ZU4 | ATMEGA328P-AU | 15 → MOSI, 16 → MISO, 17 → SCK | Signal names on the same device | [B5](../../../functional_block_controller_microcontroller_atmega328/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Metro THM+LDO CP2104](summary.svg)](summary.svg)
<!-- atlas-category:end -->
