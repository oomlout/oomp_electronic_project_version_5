<!-- atlas-category:start -->
# I²C · Adafruit Motor Shield

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0124 · 1af156

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_motor_shield_v2_pcb_adafruit_motor_shield_current/README.md) · [Board pattern](../../../board_pattern_driver_motor_shield/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_motor_shield_v2_pcb_adafruit_motor_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 68.58 × 53.34 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP3 | HEADER-1X1070MIL | 1 → AD5/SCL, 2 → AD4/SDA | Signal names on the same connector | [B19](../../../functional_block_connector_header/example/example_0144/README.md) |
| JP4 | HEADER-1X2ROUND | 1 → AD5/SCL, 2 → AD4/SDA | Signal names on the same connector | [B20](../../../functional_block_connector_header/example/example_0145/README.md) |
| U$1 | ARDUINO_R3_ICSP | A4 → AD4/SDA, A5 → AD5/SCL, SCL → AD5/SCL, SDA → AD4/SDA | Signal names on the same connector | [B25](../../../functional_block_connector_header_arduino/example/example_0002/README.md) |
| U2 | PCA9685 | 26 → AD5/SCL, 27 → AD4/SDA | Signal names on the same device | [B3](../../../functional_block_controller_pwm_pca9685/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit Motor Shield](summary.svg)](summary.svg)
<!-- atlas-category:end -->
