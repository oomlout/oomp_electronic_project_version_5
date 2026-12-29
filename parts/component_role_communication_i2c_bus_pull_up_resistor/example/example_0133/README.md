<!-- atlas-category:start -->
# I²C bus pull-up resistor · Spark Fun 9 Do F ISM330 DHCX MMC5983 MA

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0133 · 4955df

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_qwiic_9_do_f_ism330_dhcx_mmc5983_ma_spark_fun_9_do_f_ism330_dhcx_mmc5983_ma_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_imu_nine_axis/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_qwiic_9_do_f_ism330_dhcx_mmc5983_ma_spark_fun_9_do_f_ism330_dhcx_mmc5983_ma_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 2.2k | 1 → SCL/SCK, 2 → Net-(I2C_PU0-Pad1) | Optional via I2C_PU0 to 3.3V. Jumper state unknown | [B4](../../../functional_block_communication_i2c_pullups/example/example_0174/README.md) |
| R2 | 2.2k | 1 → SDA/PICO, 2 → Net-(I2C_PU0-Pad3) | Optional via I2C_PU0 to 3.3V. Jumper state unknown | [B4](../../../functional_block_communication_i2c_pullups/example/example_0174/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
