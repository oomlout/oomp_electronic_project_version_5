<!-- atlas-category:start -->
# SPI · Red Board Artemis

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0207 · 738ab1

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_red_board_artemis_red_board_artemis_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_arduino/example/example_0010/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_red_board_artemis_red_board_artemis_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 68.58 × 58.42 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP12 | M10NO_SILK | 5 → ~D13/SCK, 6 → ~D12/MISO, 7 → ~D11/MOSI | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0102/README.md) |
| JP2 | M10SMD_COMBO | 5A → ~D13/SCK, 5B → ~D13/SCK, 6A → ~D12/MISO, 6B → ~D12/MISO, 7A → ~D11/MOSI, 7B → ~D11/MOSI | Signal names on the same connector | [B44](../../../functional_block_connector_header_arduino/example/example_0016/README.md) |
| U1 | ARTEMIS_MODULESMD | D7 → ~D11/MOSI, ~D5 → ~D13/SCK, ~D6 → ~D12/MISO | Signal names on the same device | [B6](../../../functional_block_controller_module_artemis/example/example_0006/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Red Board Artemis](summary.svg)](summary.svg)
<!-- atlas-category:end -->
