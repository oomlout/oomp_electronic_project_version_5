<!-- atlas-category:start -->
# I²C · Spark Fun 9 Do F ISM330 DHCX MMC5983 MA

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0301 · 4955df

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_qwiic_9_do_f_ism330_dhcx_mmc5983_ma_spark_fun_9_do_f_ism330_dhcx_mmc5983_ma_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_imu_nine_axis/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_qwiic_9_do_f_ism330_dhcx_mmc5983_ma_spark_fun_9_do_f_ism330_dhcx_mmc5983_ma_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 25.4 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | QWIIC_RIGHT_ANGLE | 3 → SDA/PICO, 4 → SCL/SCK | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_qwiic/example/example_0076/README.md) |
| J2 | QWIIC_RIGHT_ANGLE | 3 → SDA/PICO, 4 → SCL/SCK | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_qwiic/example/example_0076/README.md) |
| JP1 | IO | 3 → SCL/SCK, 4 → SDA/PICO | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_qwiic/example/example_0076/README.md) |
| U1 | ISM330DHCX | P13 → SCL/SCK, P14 → SDA/PICO | Signal names on the same device | [B1](../../../functional_block_sensor_motion_ism330dhcx/example/example_0001/README.md) |
| U2 | MMC5983MA_QFN16 | 1 → SCL/SCK, 16 → SDA/PICO | Signal names on the same device | [B2](../../../functional_block_sensor_magnetic_mmc5983/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Spark Fun 9 Do F ISM330 DHCX MMC5983 MA](summary.svg)](summary.svg)
<!-- atlas-category:end -->
