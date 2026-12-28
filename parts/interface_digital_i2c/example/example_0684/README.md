<!-- atlas-category:start -->
# I²C · Spark Fun Tensor Flow Ambiq Apollo3

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0684 · ab76dc

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_edge_spark_fun_tensor_flow_ambiq_apollo3_current/README.md) · [Board pattern](../../../board_pattern_controller_machine_learning/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_edge_spark_fun_tensor_flow_ambiq_apollo3_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 40 × 40 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J4 | QWIIC_CONNECTORJS-1MM | 3 → QWIIC_SDA, 4 → QWIIC_SCL | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_qwiic/example/example_0138/README.md) |
| J7 | CAMERA-HIMAX | 21 → CAMERA_I2C_SCL, 22 → CAMERA_I2C_SDA | Signal names on the same connector | [B25](../../../functional_block_connector_camera/example/example_0005/README.md) |
| U2 | LIS2DH12 | 1 → ACCEL_I2C_SCL, 4 → ACCEL_I2C_SDA | Signal names on the same device | [B10](../../../functional_block_sensor_motion_lis2dh12/example/example_0002/README.md) |
| U5 | ARTEMIS_MODULESMD | D8 → CAMERA_I2C_SCL, D9 → CAMERA_I2C_SDA, D40 → QWIIC_SDA, ~D39 → QWIIC_SCL, ~D42 → ACCEL_I2C_SCL, ~D43 → ACCEL_I2C_SDA | Signal names on the same device | [B8](../../../functional_block_controller_module_artemis/example/example_0010/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Spark Fun Tensor Flow Ambiq Apollo3](summary.svg)](summary.svg)
<!-- atlas-category:end -->
