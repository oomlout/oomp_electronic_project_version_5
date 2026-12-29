<!-- atlas-category:start -->
# I²C · RFD77402 To F Sensor

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0608 · 95e860

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_qwiic_distance_rfd77402_rfd77402_to_f_sensor_current/README.md) · [Board pattern](../../../board_pattern_sensor_optical_distance_time_of_flight/example/example_0014/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_qwiic_distance_rfd77402_rfd77402_to_f_sensor_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 25.4 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | QWIIC_CONNECTORJS-1MM | 3 → SDA, 4 → SCL | Signal names on the same connector | [B4](../../../functional_block_connector_i2c_qwiic/example/example_0127/README.md) |
| J2 | QWIIC_CONNECTORJS-1MM | 3 → SDA, 4 → SCL | Signal names on the same connector | [B4](../../../functional_block_connector_i2c_qwiic/example/example_0127/README.md) |
| J4 | I2C_STANDARD | 3 → SDA, 4 → SCL | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_header/example/example_0002/README.md) |
| U1 | RFD77402 | 5 → SCL, 6 → SDA | Signal names on the same device | [B1](../../../functional_block_sensor_optical_rfd77402/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on RFD77402 To F Sensor](summary.svg)](summary.svg)
<!-- atlas-category:end -->
