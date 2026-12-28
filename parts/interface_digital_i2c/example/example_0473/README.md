<!-- atlas-category:start -->
# I²C · Adafruit PCA9685

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0473 · 741595

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_16_channel_pwm_servo_driver_pcb_adafruit_pca9685_current/README.md) · [Board pattern](../../../board_pattern_driver_pwm/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_16_channel_pwm_servo_driver_pcb_adafruit_pca9685_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 62.23 × 25.4 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP3 | PINHD-1X6CB | 3 → SDA, 4 → SCL | Signal names on the same connector | [B31](../../../functional_block_connector_header/example/example_0569/README.md) |
| JP4 | PINHD-1X6CB | 3 → SDA, 4 → SCL | Signal names on the same connector | [B32](../../../functional_block_connector_header/example/example_0569/README.md) |
| U1 | PCA9685 | 26 → SCL, 27 → SDA | Signal names on the same device | [B9](../../../functional_block_drive_pwm_pca9685/example/example_0003/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit PCA9685](summary.svg)](summary.svg)
<!-- atlas-category:end -->
