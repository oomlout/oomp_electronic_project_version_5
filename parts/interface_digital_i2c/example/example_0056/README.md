<!-- atlas-category:start -->
# I²C · Pioneer Kit Shield

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0056 · 0cf8dd

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_pioneer_io_t_kit_shield_pioneer_kit_shield_current/README.md) · [Board pattern](../../../board_pattern_shield/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_pioneer_io_t_kit_shield_pioneer_kit_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 53.34 × 59.69 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J2 | QWIIC_CONNECTORJS-1MM | 3 → SDA_2, 4 → SCL_2 | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_qwiic/example/example_0017/README.md) |
| JP5 | M10" | 9 → SDA, 10 → SCL | Signal names on the same connector | [B11](../../../functional_block_connector_header/example/example_1391/README.md) |
| U2 | ARDUINO_UNO_R3_SHIELDUNO_R3_SHIELD_NOLABELS_LOCK | SCL → SCL, SDA → SDA | Signal names on the same connector | [B7](../../../functional_block_connector_arduino/example/example_0030/README.md) |
| U4 | PCA9306 | 2 → SCL_2, 3 → SDA_2, 5 → SDA, 6 → SCL | Signal names on the same device | [B1](../../../functional_block_level_translation_integrated_pca9306/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Pioneer Kit Shield](summary.svg)](summary.svg)
<!-- atlas-category:end -->
