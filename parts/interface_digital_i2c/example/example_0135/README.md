<!-- atlas-category:start -->
# I²C · Adafruit Motor Bonnet

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0135 · 1d5247

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_dc_stepper_motor_hat_pcb_adafruit_motor_bonnet_current/README.md) · [Board pattern](../../../board_pattern_motor_shield_i2c/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_dc_stepper_motor_hat_pcb_adafruit_motor_bonnet_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 65 × 30.7 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN1 | HEADER-1X25 | 1 → SDA, 2 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0030/README.md) |
| CONN2 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0030/README.md) |
| RPI1 | RASPBERRYPI_BPLUS_BONNET_THMSMT | 3 → SDA, 5 → SCL, S3 → SDA, S5 → SCL | Signal names on the same connector | [B14](../../../functional_block_connector_host_raspberry_pi/example/example_0005/README.md) |
| U2 | PCA9685 | 26 → SCL, 27 → SDA | Signal names on the same device | [B6](../../../functional_block_drive_pwm_pca9685/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit Motor Bonnet](summary.svg)](summary.svg)
<!-- atlas-category:end -->
