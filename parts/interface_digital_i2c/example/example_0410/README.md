<!-- atlas-category:start -->
# I²C · Spectacle Accelerometer Input Board

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0410 · 65bfe5

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_spectacle_accelerometer_input_board_spectacle_accelerometer_input_board_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_acceleration/example/example_0017/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spectacle_accelerometer_input_board_spectacle_accelerometer_input_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 55.88 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D4 | PESD1CAN | 1 → SCL, 2 → SDA | Signal names on the same device | [B24](../../../functional_block_protection_transient_suppression/example/example_0053/README.md) |
| J3 | AUDIO_JACK_TRRSSMD_RA | RING1 → SDA, RING2 → SCL | Signal names on the same connector | [B13](../../../functional_block_connector_contact/example/example_0187/README.md) |
| J4 | AUDIO_JACK_TRRSSMD_RA | RING1 → SDA_OUT, RING2 → SCL_OUT | Signal names on the same connector | [B14](../../../functional_block_connector_contact/example/example_0188/README.md) |
| U1 | CY8C4146LQI-S422 | 17 → SCL_INT, 18 → SDA_INT, 29 → SCL, 30 → SDA | Signal names on the same device | [B26](../../../functional_block_unresolved_device/example/example_0127/README.md) |
| U3 | ADXL345 | 13 → SDA_INT, 14 → SCL_INT | Signal names on the same device | [B6](../../../functional_block_sensor_motion_adxl345/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Spectacle Accelerometer Input Board](summary.svg)](summary.svg)
<!-- atlas-category:end -->
