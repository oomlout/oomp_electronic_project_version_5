<!-- atlas-category:start -->
# I²C · PWM Block

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0067 · 0fade8

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_edison_pwm_block_pwm_block_current/README.md) · [Board pattern](../../../board_pattern_driver_i2c/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_edison_pwm_block_pwm_block_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 30.48 × 53.34 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U1 | PCA9685 | 26 → HV_SCL, 27 → HV_SDA | Signal names on the same device | [B2](../../../functional_block_controller_pwm_pca9685/example/example_0006/README.md) |
| U2 | PCA9306 | 2 → GP19_I2C_1_SCL, 3 → GP20_I2C_1_SDA, 5 → HV_SDA, 6 → HV_SCL | Signal names on the same device | [B1](../../../functional_block_level_translation_integrated_pca9306/example/example_0002/README.md) |
| U3 | EDISON_CONNECTOR_FULLMOUNTING_HOLES | 41 → GP19_I2C_1_SCL, 43 → GP20_I2C_1_SDA, 45 → GP27_I2C_6_SCL, 47 → GP28_I2C_6_SDA | Signal names on the same connector | [B17](../../../functional_block_connector_host_edison/example/example_0002/README.md) |
| U4 | EDISON_CONNECTOR_FULLHEADER | 41 → GP19_I2C_1_SCL, 43 → GP20_I2C_1_SDA, 45 → GP27_I2C_6_SCL, 47 → GP28_I2C_6_SDA | Signal names on the same connector | [B16](../../../functional_block_connector_header_edison/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on PWM Block](summary.svg)](summary.svg)
<!-- atlas-category:end -->
