<!-- atlas-category:start -->
# I²C · Machine Learning MM Carrier

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0813 · c7b93c

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_micro_mod_machine_learning_carrier_machine_learning_mm_carrier_current/README.md) · [Board pattern](../../../board_pattern_carrier_micromod/example/example_0010/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_micro_mod_machine_learning_carrier_machine_learning_mm_carrier_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 58.42 × 52.07 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J14 | I2C_STANDARD_NO_SILK | 3 → I2C_SDA, 4 → I2C_SCL | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_qwiic/example/example_0163/README.md) |
| J3 | QWIIC_RIGHT_ANGLE | 3 → I2C_SDA, 4 → I2C_SCL | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_qwiic/example/example_0163/README.md) |
| J4 | MICROMOD-2222-C | 12 → I2C_SDA, 14 → I2C_SCL | Signal names on the same connector | [B32](../../../functional_block_connector_socket_micromod/example/example_0010/README.md) |
| J7 | CAMERA-HIMAXFACEUP | 3 → I2C_SDA, 4 → I2C_SCL | Signal names on the same connector | [B24](../../../functional_block_connector_camera/example/example_0006/README.md) |
| U4 | LIS2DH12 | 1 → I2C_SCL, 4 → I2C_SDA | Signal names on the same device | [B8](../../../functional_block_sensor_motion_lis2dh12/example/example_0003/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Machine Learning MM Carrier](summary.svg)](summary.svg)
<!-- atlas-category:end -->
