<!-- atlas-category:start -->
# I²C · Spark Fun Differential I2 C Breakout PCA9615 Qwiic

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0040 · 090baa

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_differential_i2_c_breakout_pca9615_qwiic_spark_fun_differential_i2_c_breakout_pca9615_qwiic_current/README.md) · [Board pattern](../../../board_pattern_interface_differential_i2c/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_differential_i2_c_breakout_pca9615_qwiic_spark_fun_differential_i2_c_breakout_pca9615_qwiic_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 44.45 × 25.4 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | QWIIC_CONNECTORJS-1MM | 3 → SDA, 4 → SCL | Signal names on the same connector | [B4](../../../functional_block_connector_i2c_qwiic/example/example_0012/README.md) |
| J2 | QWIIC_CONNECTORJS-1MM | 3 → SDA, 4 → SCL | Signal names on the same connector | [B4](../../../functional_block_connector_i2c_qwiic/example/example_0012/README.md) |
| J6 | I2C_STANDARD_NO_SILK | 3 → SDA, 4 → SCL | Signal names on the same connector | [B4](../../../functional_block_connector_i2c_qwiic/example/example_0012/README.md) |
| U1 | PCA9615 | 2 → SDA, 4 → SCL | Signal names on the same device | [B1](../../../functional_block_communication_i2c_buffer_pca9615/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Spark Fun Differential I2 C Breakout PCA9615 Qwiic](summary.svg)](summary.svg)
<!-- atlas-category:end -->
