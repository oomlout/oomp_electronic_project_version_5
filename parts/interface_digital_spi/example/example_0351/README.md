<!-- atlas-category:start -->
# SPI · n RF9160 Thing Plus

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0351 · c3fda1

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_n_rf9160_thing_plus_n_rf9160_thing_plus_current/README.md) · [Board pattern](../../../board_pattern_radio_cellular/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_n_rf9160_thing_plus_n_rf9160_thing_plus_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 22.86 × 58.42 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J3 | CON-HEADER-1X16-MALE-PIN | 11 → P0.19/SCK, 12 → P0.21/COPI, 13 → P0.22/CIPO | Signal names on the same connector | [B53](../../../functional_block_connector_header/example/example_2638/README.md) |
| U1 | MOD-NRF9160-SICA-R | 19 → FLASH_SCK, 30 → P0.19/SCK, 37 → P0.21/COPI, 38 → P0.22/CIPO | Signal names on the same device | [B48](../../../functional_block_communication_cellular/example/example_0006/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on n RF9160 Thing Plus](summary.svg)](summary.svg)
<!-- atlas-category:end -->
