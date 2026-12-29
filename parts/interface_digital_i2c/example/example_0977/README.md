<!-- atlas-category:start -->
# I²C · AK9753 Human Movement Sensor

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0977 · f4dc2d

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_qwiic_human_presence_sensor_breakout_ak9753_ak9753_human_movement_sensor_current/README.md) · [Board pattern](../../../board_pattern_sensor_optical_infrared_presence/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_qwiic_human_presence_sensor_breakout_ak9753_ak9753_human_movement_sensor_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 25.4 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J2 | QWIIC_CONNECTORJS-1MM | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0192/README.md) |
| J3 | PTH | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0192/README.md) |
| J4 | QWIIC_CONNECTORJS-1MM | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0192/README.md) |
| U2 | AK9753 | 4 → SCL, 5 → SDA | Signal names on the same device | [B3](../../../functional_block_sensor_optical_ak9753/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on AK9753 Human Movement Sensor](summary.svg)](summary.svg)
<!-- atlas-category:end -->
