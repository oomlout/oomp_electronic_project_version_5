<!-- atlas-category:start -->
# I²C · Adafruit PWM Servo Shield

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0289 · 46993b

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_16_channel_pwm_servo_shield_adafruit_pwm_servo_shield_current/README.md) · [Board pattern](../../../board_pattern_servo_shield_i2c/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_16_channel_pwm_servo_shield_adafruit_pwm_servo_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 68.58 × 53.34 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP7 | HEADER-1X1070MIL | 1 → SCL, 2 → SDA | Signal names on the same connector | [B20](../../../functional_block_connector_header/example/example_0395/README.md) |
| JP8 | PINHD-1X6CB | 1 → SCL, 2 → SDA | Signal names on the same connector | [B25](../../../functional_block_connector_header/example/example_0400/README.md) |
| U$44 | ARDUINO_R3_ICSP | A4 → SDA, A5 → SCL, SCL → SCL, SDA → SDA | Signal names on the same connector | [B19](../../../functional_block_connector_arduino/example/example_0008/README.md) |
| U1 | PCA9685 | 26 → SCL, 27 → SDA | Signal names on the same device | [B10](../../../functional_block_drive_pwm_pca9685/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit PWM Servo Shield](summary.svg)](summary.svg)
<!-- atlas-category:end -->
