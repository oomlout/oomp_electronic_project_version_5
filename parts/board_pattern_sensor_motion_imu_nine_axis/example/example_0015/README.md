<!-- pattern-examples:start -->
# LSM9DS1TR IMU · example_0015

[board_pattern_sensor_motion_imu_nine_axis](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_soldered_electronics_accelerometer_gyroscope_magnetometer_lsm9_ds1_tr_breakout_hardware_design_sensor_imu_lsm9ds1tr_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a7b7f4)

[<img src="../../../oomp_project_github_soldered_electronics_accelerometer_gyroscope_magnetometer_lsm9_ds1_tr_breakout_hardware_design_sensor_imu_lsm9ds1tr_current/oomp_normalized/presentation/module_square.svg" width="540" alt="a7b7f4 modules">](../../../oomp_project_github_soldered_electronics_accelerometer_gyroscope_magnetometer_lsm9_ds1_tr_breakout_hardware_design_sensor_imu_lsm9ds1tr_current/README.md#inside-the-board)

Source · soldered_electronics · a7b7f4 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_soldered_electronics_accelerometer_gyroscope_magnetometer_lsm9_ds1_tr_breakout_hardware_design_sensor_imu_lsm9ds1tr_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Easyc · I²C](../../../../navigation/functional_block/connector/i2c/easyc/README.md) | K2 · easyC-SMD | [B1](../../../functional_block_connector_i2c_easyc/example/example_0004/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | 2 × 10k | [B2](../../../functional_block_communication_i2c_pullups/example/example_0089/README.md), [B3](../../../functional_block_communication_i2c_pullups/example/example_0090/README.md) |
| [I²C level shift](../../../../navigation/functional_block/level_translation/mosfet/dual_i2c/README.md) | U1 · NMOS-DUAL | [B4](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0055/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/README.md) | U3 · SE5218<br>Output bypass C7 | [B5](../../../functional_block_power_supply_linear_regulator/example/example_0036/README.md) |
| [Motion sensor](../../../../navigation/functional_block/sensor/motion/lsm9ds1tr/README.md) | U2 · LSM9DS1TR<br>Local bypass C1 · Local bypass C3 · Local bypass C5 | [B6](../../../functional_block_sensor_motion_lsm9ds1tr/example/example_0001/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 100n · 10n + 1 more | [B7](../../../functional_block_analog_capacitor/example/example_0710/README.md), [B8](../../../functional_block_analog_capacitor/example/example_0711/README.md), [B9](../../../functional_block_analog_capacitor/example/example_0712/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | 4 × 10k | [B10](../../../functional_block_analog_resistor/example/example_0418/README.md), [B11](../../../functional_block_analog_resistor/example/example_0419/README.md), [B12](../../../functional_block_analog_resistor/example/example_0420/README.md), [B13](../../../functional_block_analog_resistor/example/example_0421/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | 2 × SMD_JUMPER_3_PAD_TRACE · SMD-JUMPER-CONNECTED_TRACE_SLODERMASK + 1 more | [B14](../../../functional_block_configuration_strap/example/example_0413/README.md), [B15](../../../functional_block_configuration_strap/example/example_0414/README.md), [B16](../../../functional_block_configuration_strap/example/example_0415/README.md), [B17](../../../functional_block_configuration_strap/example/example_0416/README.md) |
| [I²C header](../../../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | K3 · 4 pads · 2.54 mm | [B18](../../../functional_block_connector_header/example/example_1314/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | K1 · 9 pads · 2.54 mm | [B19](../../../functional_block_connector_header/example/example_1315/README.md) |
<!-- pattern-examples:end -->
