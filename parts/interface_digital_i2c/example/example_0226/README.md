<!-- atlas-category:start -->
# I²C · Red Board Artemis Nano

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0226 · 3547f8

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_red_board_artemis_nano_red_board_artemis_nano_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout/example/example_0007/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_red_board_artemis_nano_red_board_artemis_nano_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 43.18 × 20.32 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J3 | QWIIC_CONNECTORJS-1MM | 3 → ~{D25/SDA2}, 4 → ~{D27/SCL2} | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_qwiic/example/example_0018/README.md) |
| U1 | ARTEMIS_MODULESMD | ~D25 → ~{D25/SDA2}, ~D27 → ~{D27/SCL2} | Signal names on the same device | [B8](../../../functional_block_controller_module_artemis/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Red Board Artemis Nano](summary.svg)](summary.svg)
<!-- atlas-category:end -->
