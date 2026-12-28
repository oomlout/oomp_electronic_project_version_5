<!-- atlas-category:start -->
# I²C · Red Board Artemis ATP

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0995 · f8ee81

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_red_board_artemis_atp_red_board_artemis_atp_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout/example/example_0021/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_red_board_artemis_atp_red_board_artemis_atp_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 101.6 × 58.42 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J4 | QWIIC_CONNECTORJS-1MM | 3 → D40/SDA, 4 → ~D39/SCL | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_qwiic/example/example_0196/README.md) |
| JP2 | CONN_10SMD_COMBO-FEMALE | 1A → ~D39/SCL, 1B → ~D39/SCL, 2A → D40/SDA, 2B → D40/SDA | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_qwiic/example/example_0196/README.md) |
| JP23 | M10NO_SILK | 1 → ~D39/SCL, 2 → D40/SDA | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_qwiic/example/example_0196/README.md) |
| U4 | ARTEMIS_MODULESMD | D40 → D40/SDA, ~D39 → ~D39/SCL | Signal names on the same device | [B8](../../../functional_block_controller_module_artemis/example/example_0011/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Red Board Artemis ATP](summary.svg)](summary.svg)
<!-- atlas-category:end -->
