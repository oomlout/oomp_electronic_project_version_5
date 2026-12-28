<!-- atlas-category:start -->
# I²C · n RF9160 Thing Plus

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0799 · c3fda1

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_n_rf9160_thing_plus_n_rf9160_thing_plus_current/README.md) · [Board pattern](../../../board_pattern_radio_cellular/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_n_rf9160_thing_plus_n_rf9160_thing_plus_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 22.86 × 58.42 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J10 | QWIIC_RIGHT_ANGLE | 3 → P0.26/SDA, 4 → P0.27/SCL | Signal names on the same connector | [B5](../../../functional_block_connector_i2c_qwiic/example/example_0157/README.md) |
| J2 | CON-HEADER-1X12-MALE-PIN | 11 → P0.27/SCL, 12 → P0.26/SDA | Signal names on the same connector | [B5](../../../functional_block_connector_i2c_qwiic/example/example_0157/README.md) |
| U1 | MOD-NRF9160-SICA-R | 83 → P0.26/SDA, 84 → P0.27/SCL | Signal names on the same device | [B48](../../../functional_block_communication_cellular/example/example_0006/README.md) |
| U12 | IC-LIS2DH12TR | 1 → P0.27/SCL, 4 → P0.26/SDA | Signal names on the same device | [B10](../../../functional_block_sensor_motion_lis2dh12tr/example/example_0001/README.md) |
| U8 | IC-PCF85063ATL/1 | 6 → P0.26/SDA, 7 → P0.27/SCL | Signal names on the same device | [B9](../../../functional_block_clock_realtime_pcf85063/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on n RF9160 Thing Plus](summary.svg)](summary.svg)
<!-- atlas-category:end -->
