<!-- atlas-category:start -->
# I²C · Spark Fun open Scale

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0252 · 3bf145

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_open_scale_spark_fun_open_scale_current/README.md) · [Board pattern](../../../board_pattern_sensor_breakout_load_cell/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_open_scale_spark_fun_open_scale_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 55.88 × 46.99 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U3 | TMP102 | 1 → LV_SCL, 6 → LV_SDA | Signal names on the same device | [B8](../../../functional_block_sensor_environmental_tmp102/example/example_0001/README.md) |
| U4 | ATMEGA328P_TQFP | 27 → SDA, 28 → SCL | Signal names on the same device | [B7](../../../functional_block_controller_microcontroller_atmega328/example/example_0014/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Spark Fun open Scale](summary.svg)](summary.svg)
<!-- atlas-category:end -->
