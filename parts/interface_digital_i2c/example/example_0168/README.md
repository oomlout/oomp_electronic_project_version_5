<!-- atlas-category:start -->
# I²C · Artemis Thing Plus

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0168 · 267692

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_artemis_thing_plus_artemis_thing_plus_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_artemis_thing_plus_artemis_thing_plus_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 22.86 × 58.42 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J3 | CONN_12SM_SQ_NO_SILK | 11 → ~{D17/SCL1}, 12 → ~{D16/SDA1} | Signal names on the same connector | [B23](../../../functional_block_connector_header/example/example_1580/README.md) |
| J6 | QWIIC_CONNECTORJS-1MM | 3 → D14/QWIIC_SDA, 4 → ~{D15/QWIIC_SCL} | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_qwiic/example/example_0040/README.md) |
| U3 | ARTEMIS_MODULESMD | D40 → D14/QWIIC_SDA, ~D39 → ~{D15/QWIIC_SCL}, ~D42 → ~{D17/SCL1}, ~D43 → ~{D16/SDA1} | Signal names on the same device | [B9](../../../functional_block_controller_module_artemis/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Artemis Thing Plus](summary.svg)](summary.svg)
<!-- atlas-category:end -->
