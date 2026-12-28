<!-- atlas-category:start -->
# I²C · PWMServo Featherwing

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0774 · bdef94

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_pwm_servo_feather_wing_pcb_pwmservo_featherwing_current/README.md) · [Board pattern](../../../board_pattern_servo_shield_i2c/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_pwm_servo_feather_wing_pcb_pwmservo_featherwing_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 50.8 × 22.86 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP4 | HEADER-1X12 | 11 → SCL, 12 → SDA | Signal names on the same connector | [B15](../../../functional_block_connector_header/example/example_0976/README.md) |
| MS1 | FEATHERWING | 17 → SDA, 18 → SCL | Signal names on the same connector | [B14](../../../functional_block_connector_feather/example/example_0024/README.md) |
| R2 | 10K | 3 → SDA, 4 → SCL | Signal names on the same device | [B4](../../../functional_block_configuration_resistor_network/example/example_0248/README.md) |
| U1 | PCA9685 | 26 → SCL, 27 → SDA | Signal names on the same device | [B6](../../../functional_block_drive_pwm_pca9685/example/example_0004/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on PWMServo Featherwing](summary.svg)](summary.svg)
<!-- atlas-category:end -->
