<!-- atlas-category:start -->
# I²C · ESP32 GPS Motion Shield

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0456 · 713a8d

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_esp32_motion_shield_esp32_gps_motion_shield_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_imu_nine_axis/example/example_0011/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_esp32_motion_shield_esp32_gps_motion_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 50.8 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| B1 | ESP32_THING_WO_ANT_KEEPOUT | 22 → SDA, 25 → SCL | Signal names on the same connector | [B18](../../../functional_block_connector_host_esp32/example/example_0003/README.md) |
| J3 | CONN_20NOSILK | 2 → SDA, 5 → SCL | Signal names on the same connector | [B17](../../../functional_block_connector_header/example/example_2071/README.md) |
| U1 | LSM9DS1 | 2 → SCL, 4 → SDA | Signal names on the same device | [B3](../../../functional_block_sensor_motion_lsm9ds1/example/example_0004/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on ESP32 GPS Motion Shield](summary.svg)](summary.svg)
<!-- atlas-category:end -->
