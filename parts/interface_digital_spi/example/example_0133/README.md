<!-- atlas-category:start -->
# SPI · Black Board Artemis ATP

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0133 · 4be990

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_black_board_artemis_atp_black_board_artemis_atp_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout/example/example_0009/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_black_board_artemis_atp_black_board_artemis_atp_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 101.6 × 53.34 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP2 | M10SMD_COMBO | 5A → ~D5/SCK, 5B → ~D5/SCK, 6A → ~D6/MISO, 6B → ~D6/MISO, 7A → ~D7/MOSI, 7B → ~D7/MOSI | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_qwiic/example/example_0079/README.md) |
| U4 | ARTEMIS_MODULESMD | D7 → ~D7/MOSI, ~D5 → ~D5/SCK, ~D6 → ~D6/MISO | Signal names on the same device | [B8](../../../functional_block_controller_module_artemis/example/example_0005/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Black Board Artemis ATP](summary.svg)](summary.svg)
<!-- atlas-category:end -->
