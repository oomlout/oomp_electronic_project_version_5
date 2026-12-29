<!-- atlas-category:start -->
# I²C · Servo Bonnet

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0107 · 171381

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_servo_hat_bonnet_pcb_servo_bonnet_current/README.md) · [Board pattern](../../../board_pattern_drive_servo/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_servo_hat_bonnet_pcb_servo_bonnet_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 65 × 30.6604 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN1 | HEADER-1X25 | 1 → SDA, 2 → SCL | Signal names on the same connector | [B8](../../../functional_block_connector_header/example/example_1200/README.md) |
| RPI1 | RASPBERRYPI_BPLUS_BONNET_THMSMT | 3 → SDA, 5 → SCL, S3 → SDA, S5 → SCL | Signal names on the same connector | [B14](../../../functional_block_connector_host_raspberry_pi/example/example_0004/README.md) |
| U2 | PCA9685 | 26 → SCL, 27 → SDA | Signal names on the same device | [B1](../../../functional_block_controller_pwm_pca9685/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Servo Bonnet](summary.svg)](summary.svg)
<!-- atlas-category:end -->
