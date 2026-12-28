<!-- atlas-category:start -->
# I²C · Red Board Artemis

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0469 · 738ab1

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_red_board_artemis_red_board_artemis_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_arduino/example/example_0010/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_red_board_artemis_red_board_artemis_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 68.58 × 58.42 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J4 | QWIIC_CONNECTORJS-1MM | 3 → D14/SDA, 4 → ~D15/SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0102/README.md) |
| JP12 | M10NO_SILK | 1 → ~D15/SCL, 2 → D14/SDA | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0102/README.md) |
| JP2 | M10SMD_COMBO | 1A → ~D15/SCL, 1B → ~D15/SCL, 2A → D14/SDA, 2B → D14/SDA | Signal names on the same connector | [B44](../../../functional_block_connector_header_arduino/example/example_0016/README.md) |
| U1 | ARTEMIS_MODULESMD | D40 → D14/SDA, ~D39 → ~D15/SCL | Signal names on the same device | [B6](../../../functional_block_controller_module_artemis/example/example_0006/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Red Board Artemis](summary.svg)](summary.svg)
<!-- atlas-category:end -->
