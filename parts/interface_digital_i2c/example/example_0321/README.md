<!-- atlas-category:start -->
# I²C · Adafruit Hallowing M0 Express

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0321 · 4d8396

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_hallowing_m0_pcb_adafruit_hallowing_m0_express_current/README.md) · [Board pattern](../../../board_pattern_controller_wearable/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_hallowing_m0_pcb_adafruit_hallowing_m0_express_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 50.8001 × 60.0968 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| I2C0 | JST PH 4 | 3 → SDA, 4 → SCL | Signal names on the same connector | [B39](../../../functional_block_connector_i2c/example/example_0003/README.md) |
| IC4 | LIS3DH | 4 → SCL, 6 → SDA | Signal names on the same device | [B10](../../../functional_block_sensor_motion_lis3dh/example/example_0001/README.md) |
| MS1 | FEATHERWING_SMTDUALNOHOLES | 17 → SDA, 18 → SCL, 17' → SDA, 18' → SCL | Signal names on the same connector | [B38](../../../functional_block_connector_header_feather/example/example_0007/README.md) |
| R4 | 10K | 1 → SDA, 4 → SCL | Signal names on the same device | [B4](../../../functional_block_configuration_resistor_network/example/example_0096/README.md) |
| U$4 | ATSAMD21G18_QFN | 25 → SDA, 26 → SCL | Signal names on the same device | [B7](../../../functional_block_controller_microcontroller_atsamd21g18qfn/example/example_0003/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit Hallowing M0 Express](summary.svg)](summary.svg)
<!-- atlas-category:end -->
