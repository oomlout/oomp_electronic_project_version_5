<!-- atlas-category:start -->
# UART · ESP32 GPS Motion Shield

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0242 · 713a8d

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_esp32_motion_shield_esp32_gps_motion_shield_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_imu_nine_axis/example/example_0011/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_esp32_motion_shield_esp32_gps_motion_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 50.8 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| B1 | ESP32_THING_WO_ANT_KEEPOUT | 34 → GPS_RX, 35 → GPS_TX | Signal names on the same connector | [B18](../../../functional_block_connector_host_esp32/example/example_0003/README.md) |
| J3 | CONN_20NOSILK | 14 → GPS_RX, 15 → GPS_TX | Signal names on the same connector | [B17](../../../functional_block_connector_header/example/example_2071/README.md) |
| J4 | CONN_04 | 1 → GPS_RX, 2 → GPS_TX | Signal names on the same connector | [B15](../../../functional_block_connector_header/example/example_2069/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on ESP32 GPS Motion Shield](summary.svg)](summary.svg)
<!-- atlas-category:end -->
