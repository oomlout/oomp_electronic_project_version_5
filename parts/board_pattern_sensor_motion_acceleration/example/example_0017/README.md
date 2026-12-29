<!-- pattern-examples:start -->
# Spectacle Accelerometer Input Board · example_0017

[board_pattern_sensor_motion_acceleration](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_spectacle_accelerometer_input_board_spectacle_accelerometer_input_board_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=65bfe5)

[<img src="../../../oomp_project_github_sparkfun_spectacle_accelerometer_input_board_spectacle_accelerometer_input_board_current/oomp_normalized/presentation/module_square.svg" width="540" alt="65bfe5 modules">](../../../oomp_project_github_sparkfun_spectacle_accelerometer_input_board_spectacle_accelerometer_input_board_current/README.md#inside-the-board)

Source · sparkfun · 65bfe5 · partial

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_spectacle_accelerometer_input_board_spectacle_accelerometer_input_board_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | 2 × 4.7K | [B1](../../../functional_block_communication_i2c_pullups/example/example_0199/README.md), [B4](../../../functional_block_communication_i2c_pullups/example/example_0200/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D2 · RED | [B2](../../../functional_block_indicator_status_power/example/example_0240/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | D3 · Yellow | [B3](../../../functional_block_indicator_activity/example/example_0585/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/mic520533/README.md) | U2 · 3.3V/150mA<br>Input bypass C5 · Input bypass C6 | [B5](../../../functional_block_power_supply_linear_regulator_mic520533/example/example_0006/README.md) |
| [Motion sensor](../../../../navigation/functional_block/sensor/motion/adxl345/README.md) | U3 · ADXL345<br>Local bypass C7 · Local bypass C8 | [B6](../../../functional_block_sensor_motion_adxl345/example/example_0002/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | C1 · 2.2uF | [B7](../../../functional_block_analog_capacitor/example/example_1123/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2 × 10K · 0.27 | [B8](../../../functional_block_analog_rail_bias/example/example_1326/README.md), [B9](../../../functional_block_analog_rail_bias/example/example_1328/README.md), [B10](../../../functional_block_analog_rail_bias/example/example_1327/README.md) |
| [Switch](../../../../navigation/functional_block/analog/switch/sn74lvc1g66/README.md) | 2 × SN74LVC1G66<br>Local bypass C9 (inferred) · Local bypass C10 (inferred) | [B11](../../../functional_block_analog_switch_sn74lvc1g66/example/example_0001/README.md), [B22](../../../functional_block_power_supply_bypass/example/example_1120/README.md), [B12](../../../functional_block_analog_switch_sn74lvc1g66/example/example_0002/README.md), [B19](../../../functional_block_power_supply_bypass/example/example_1117/README.md) |
| [Contact](../../../../navigation/functional_block/connector/contact/README.md) | 2 × AUDIO_JACK_TRRSSMD_RA | [B13](../../../functional_block_connector_contact/example/example_0187/README.md), [B14](../../../functional_block_connector_contact/example/example_0188/README.md) |
| [UART header](../../../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | J5 · 6 pads · 2.54 mm | [B15](../../../functional_block_connector_header/example/example_1992/README.md) |
| [SWD header](../../../../navigation/functional_block/connector/swd/header/2_54_mm/README.md) | J1 · 5 pads · 2.54 mm | [B16](../../../functional_block_connector_header/example/example_1993/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | 2 × SWITCH_SPST_4_PINRECT | [B17](../../../functional_block_input_switch/example/example_0538/README.md), [B18](../../../functional_block_input_switch/example/example_0539/README.md) |
| [Transient suppression](../../../../navigation/functional_block/protection/transient_suppression/README.md) | 2 × PESD1CAN | [B24](../../../functional_block_protection_transient_suppression/example/example_0053/README.md), [B25](../../../functional_block_protection_transient_suppression/example/example_0054/README.md) |
| [Device](../../../../navigation/functional_block/unresolved/device/README.md) | U1 · CY8C4146LQI-S422<br>Local bypass C2 (inferred) · Local bypass C3 (inferred) · Local bypass C4 (inferred) | [B26](../../../functional_block_unresolved_device/example/example_0127/README.md), [B23](../../../functional_block_power_supply_bypass/example/example_1121/README.md), [B20](../../../functional_block_power_supply_bypass/example/example_1118/README.md), [B21](../../../functional_block_power_supply_bypass/example/example_1119/README.md) |
<!-- pattern-examples:end -->
