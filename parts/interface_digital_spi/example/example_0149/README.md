<!-- atlas-category:start -->
# SPI · Geiger Counter

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0149 · 510018

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_geiger_counter_geiger_counter_current/README.md) · [Board pattern](../../../board_pattern_radiation_counter/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_geiger_counter_geiger_counter_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 107.95 × 45.72 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U17 | AVR_SPI_PRG_6PTH | 1 → MISO, 3 → SCK, 4 → MOSI | Signal names on the same device | [B16](../../../functional_block_programming_isp/example/example_0014/README.md) |
| U8 | ATMEGA328_SMT | 15 → MOSI, 16 → MISO, 17 → SCK | Signal names on the same device | [B7](../../../functional_block_controller_microcontroller_atmega328/example/example_0017/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Geiger Counter](summary.svg)](summary.svg)
<!-- atlas-category:end -->
