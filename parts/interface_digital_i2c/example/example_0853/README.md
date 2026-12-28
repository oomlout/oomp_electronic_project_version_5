<!-- atlas-category:start -->
# I²C · Adafruit DC+Stepper Wing

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0853 · d6f34a

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_dc_stepper_motor_feather_wing_pcb_adafruit_dc_stepper_wing_current/README.md) · [Board pattern](../../../board_pattern_motor_shield_i2c/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_dc_stepper_motor_feather_wing_pcb_adafruit_dc_stepper_wing_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 50.8 × 22.86 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP1 | HEADER-1X12 | 11 → SCL, 12 → SDA | Signal names on the same connector | [B13](../../../functional_block_connector_header/example/example_1095/README.md) |
| MS1 | FEATHERWING | 17 → SDA, 18 → SCL | Signal names on the same connector | [B12](../../../functional_block_connector_feather/example/example_0028/README.md) |
| R10 | 10K | 1 → SDA, 2 → SCL | Signal names on the same device | [B2](../../../functional_block_configuration_resistor_network/example/example_0266/README.md) |
| U2 | PCA9685 | 26 → SCL, 27 → SDA | Signal names on the same device | [B6](../../../functional_block_drive_pwm_pca9685/example/example_0005/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit DC+Stepper Wing](summary.svg)](summary.svg)
<!-- atlas-category:end -->
