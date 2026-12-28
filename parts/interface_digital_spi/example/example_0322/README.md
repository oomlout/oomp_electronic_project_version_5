<!-- atlas-category:start -->
# SPI · fabfm

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0322 · b5deec

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_fab_fm_kit_fabfm_current/README.md) · [Board pattern](../../../board_pattern_radio_fm/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_fab_fm_kit_fabfm_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 76 × 76 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC2 | ATMEGA328P_PDIP_EZ_PB0 | 17 → MOSI, 18 → MISO, 19 → SCK | Signal names on the same device | [B4](../../../functional_block_controller_microcontroller_atmega328/example/example_0034/README.md) |
| J2 | AVR_SPI_PRG_6PTH | 1 → MISO, 3 → SCK, 4 → MOSI | Signal names on the same connector | [B18](../../../functional_block_programming_debug_port/example/example_0044/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on fabfm](summary.svg)](summary.svg)
<!-- atlas-category:end -->
