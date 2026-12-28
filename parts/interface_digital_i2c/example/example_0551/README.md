<!-- atlas-category:start -->
# I²C · Touch Shield

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0551 · 897d5d

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_touch_shield_touch_shield_current/README.md) · [Board pattern](../../../board_pattern_touch_shield_i2c/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_touch_shield_touch_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 53.34 × 59.69 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC1 | MPR121 | 2 → SCL_L, 3 → SDA_L | Signal names on the same device | [B9](../../../functional_block_input_touch_mpr121/example/example_0006/README.md) |
| U1 | ARDUINO_R3_SHIELD | A4 → SDA_H, A5 → SCL_H, SCL → SCL_H, SDA → SDA_H | Signal names on the same connector | [B7](../../../functional_block_connector_arduino/example/example_0048/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Touch Shield](summary.svg)](summary.svg)
<!-- atlas-category:end -->
