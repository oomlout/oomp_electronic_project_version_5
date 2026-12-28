<!-- atlas-category:start -->
# I²C · SHTC3 Breakout Bottom Jig

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_1013 · fc42ea

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_humidity_sensor_shtc3_shtc3_breakout_bottom_jig_current/README.md) · [Board pattern](../../../board_pattern_test_fixture/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_humidity_sensor_shtc3_shtc3_breakout_bottom_jig_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 125.73 × 109.22 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J3 | PTH | 3 → SDA, 4 → SCL | Signal names on the same connector | [B9](../../../functional_block_connector_header/example/example_3027/README.md) |
| U1 | FLYING_JALAPENO | 23 → JALAPENO_SDA, 53 → JALAPENO_SCL | Signal names on the same connector | [B10](../../../functional_block_connector_test_fixture/example/example_0002/README.md) |
| U2 | 74LVC4066 | 1 → JALAPENO_SDA, 2 → TARGET_SDA, 3 → TARGET_SCL, 4 → JALAPENO_SCL | Signal names on the same device | [B1](../../../functional_block_analog_switch_74lvc4066/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on SHTC3 Breakout Bottom Jig](summary.svg)](summary.svg)
<!-- atlas-category:end -->
