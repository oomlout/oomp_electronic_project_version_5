<!-- atlas-category:start -->
# I²C · Spark Fun 9 Do F Sensor Stick

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0379 · 5be4aa

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_9_dof_sensor_stick_spark_fun_9_do_f_sensor_stick_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_imu_nine_axis/example/example_0008/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_9_dof_sensor_stick_spark_fun_9_do_f_sensor_stick_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 22.86 × 10.16 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J2 | M04NO_SILK_ALL_ROUND | 3 → SDA, 4 → SCL | Signal names on the same connector | [B7](../../../functional_block_connector_header/example/example_1935/README.md) |
| U1 | LSM9DS1 | 2 → SCL, 4 → SDA | Signal names on the same device | [B2](../../../functional_block_sensor_motion_lsm9ds1/example/example_0003/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Spark Fun 9 Do F Sensor Stick](summary.svg)](summary.svg)
<!-- atlas-category:end -->
