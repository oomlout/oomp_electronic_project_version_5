<!-- atlas-category:start -->
# I²C bus pull-up resistor · Spark Fun IMU Breakout ICM 20948

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0289 · 97405e

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_qwiic_9_do_f_imu_breakout_spark_fun_imu_breakout_icm_20948_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_imu_nine_axis/example/example_0014/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_qwiic_9_do_f_imu_breakout_spark_fun_imu_breakout_icm_20948_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R14 | 2.2k | 1 → SCL/SCLK, 2 → 1.8V | Direct pull-up to 1.8V | [B3](../../../functional_block_level_translation_mosfet_dual_channel/example/example_0001/README.md) |
| R15 | 2.2k | 1 → SCL/SCLK_VIN, 2 → Net-(JP4-Pad3) | Optional via JP4 to VIN. Jumper state unknown | [B8](../../../functional_block_communication_i2c_pullups/example/example_0252/README.md) |
| R16 | 2.2k | 1 → SDA/SDI, 2 → 1.8V | Direct pull-up to 1.8V | [B3](../../../functional_block_level_translation_mosfet_dual_channel/example/example_0001/README.md) |
| R17 | 2.2k | 1 → SDA/SDI_VIN, 2 → Net-(JP4-Pad1) | Optional via JP4 to VIN. Jumper state unknown | [B8](../../../functional_block_communication_i2c_pullups/example/example_0252/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
