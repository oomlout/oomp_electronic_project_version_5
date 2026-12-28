<!-- atlas-category:start -->
# SPI · Black Board Artemis

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0277 · 9ea8de

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_black_board_artemis_black_board_artemis_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout/example/example_0016/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_black_board_artemis_black_board_artemis_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 68.58 × 53.34 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP2 | M10SMD_COMBO | 5A → ~D13/SCK, 5B → ~D13/SCK, 6A → ~D12/MISO, 6B → ~D12/MISO, 7A → ~D11/MOSI, 7B → ~D11/MOSI | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_qwiic/example/example_0131/README.md) |
| U1 | ARTEMIS_MODULESMD | D7 → ~D11/MOSI, ~D5 → ~D13/SCK, ~D6 → ~D12/MISO | Signal names on the same device | [B8](../../../functional_block_controller_module_artemis/example/example_0008/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Black Board Artemis](summary.svg)](summary.svg)
<!-- atlas-category:end -->
