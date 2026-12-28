<!-- atlas-category:start -->
# SPI · Micro Mod SAMD51

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0361 · c9570e

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_micro_mod_processor_board_samd51_micro_mod_samd51_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_micromod/example/example_0007/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_micro_mod_processor_board_samd51_micro_mod_samd51_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 22 × 22 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J2 | MICROMOD-2222 | 57 → SCK, 59 → COPI, 61 → CIPO | Signal names on the same connector | [B11](../../../functional_block_connector_card_edge/example/example_0006/README.md) |
| U1 | W25QXX128MBIT-6X5-NO_CENTER | 2 → CIPO1, 5 → COPI1, 6 → SCK1 | Signal names on the same device | [B12](../../../functional_block_memory_flash/example/example_0062/README.md) |
| U2 | ATSAMD51J20A-A | 13 → COPI, 14 → SCK, 15 → CIPO, 17 → SCK1, 18 → COPI1, 19 → CIPO1 | Signal names on the same device | [B2](../../../functional_block_controller_microcontroller_atsamd51j20aa/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Micro Mod SAMD51](summary.svg)](summary.svg)
<!-- atlas-category:end -->
