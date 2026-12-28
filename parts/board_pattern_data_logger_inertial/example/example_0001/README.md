<!-- pattern-examples:start -->
# sparkfun 9dof razor imu · example_0001

[board_pattern_data_logger_inertial](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_9_dof_razor_imu_sparkfun_9dof_razor_imu_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e43454)

[<img src="../../../oomp_project_github_sparkfun_9_dof_razor_imu_sparkfun_9dof_razor_imu_current/oomp_normalized/presentation/module_square.svg" width="540" alt="e43454 modules">](../../../oomp_project_github_sparkfun_9_dof_razor_imu_sparkfun_9dof_razor_imu_current/README.md#inside-the-board)

Source · sparkfun · e43454 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_9_dof_razor_imu_sparkfun_9dof_razor_imu_current/oomp_normalized/analysis/functional_blocks.yaml)

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Charger](../../../../navigation/functional_block/battery/charger/README.md) | U2 · MCP73831 | [B1](../../../functional_block_battery_charger/example/example_0062/README.md) |
| [Crystal](../../../../navigation/functional_block/clock/crystal/README.md) | Y1 · 32.768kHz | [B2](../../../functional_block_clock_crystal/example/example_0186/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | BLUE · Yellow | [B3](../../../functional_block_indicator_activity/example/example_0911/README.md), [B5](../../../functional_block_indicator_activity/example/example_0912/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D3 · RED | [B4](../../../functional_block_indicator_status_power/example/example_0342/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R1 · 4.7k | [B6](../../../functional_block_communication_i2c_pullups/example/example_0210/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/atsamd21ga/README.md) | U4 · ATSAMD21G-A<br>Local bypass C11 · Local bypass C7 (inferred) | [B7](../../../functional_block_controller_microcontroller_atsamd21ga/example/example_0010/README.md), [B26](../../../functional_block_power_supply_bypass/example/example_1051/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) | U1 · 3.3V<br>Input bypass C1 · Output bypass C2 | [B8](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0145/README.md) |
| [Motion sensor](../../../../navigation/functional_block/sensor/motion/mpu9250/README.md) | U3 · MPU-9250<br>Local bypass C5 | [B9](../../../functional_block_sensor_motion_mpu9250/example/example_0003/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 2 × 0.1uF · 4.7uF | [B10](../../../functional_block_analog_capacitor/example/example_1693/README.md), [B11](../../../functional_block_analog_capacitor/example/example_1446/README.md), [B12](../../../functional_block_analog_capacitor/example/example_1545/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D1 · 1A/23V/620mV | [B13](../../../functional_block_analog_diode/example/example_0586/README.md) |
| [Address bias](../../../../navigation/functional_block/configuration/address_bias/README.md) | 2 × 100k | [B14](../../../functional_block_configuration_address_bias/example/example_0099/README.md), [B15](../../../functional_block_configuration_address_bias/example/example_0100/README.md) |
| [Power · JST](../../../../navigation/functional_block/connector/power/jst/2_mm/README.md) | J1 · 2 pads · 2 mm | [B16](../../../functional_block_connector_battery/example/example_0079/README.md) |
| [Power header](../../../../navigation/functional_block/connector/power/header/README.md) | J8 · 1 pads | [B17](../../../functional_block_connector_header/example/example_2818/README.md) |
| [Power header](../../../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | J6 · 2 pads · 2.54 mm | [B18](../../../functional_block_connector_header/example/example_2819/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | 7 pads · 2.54 mm · 8 pads · 2.54 mm | [B19](../../../functional_block_connector_header/example/example_2820/README.md), [B20](../../../functional_block_connector_header/example/example_2821/README.md) |
| [I²C header](../../../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | J7 · 4 pads · 2.54 mm | [B21](../../../functional_block_connector_header/example/example_1517/README.md) |
| [SWD header](../../../../navigation/functional_block/connector/swd/header/1_27_mm/dual_row/README.md) | JP3 · 2 × 5 · 1.27 mm | [B22](../../../functional_block_connector_header_swd/example/example_0023/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | J2 · USB_MICROB_PLUGCONN-11752 | [B23](../../../functional_block_connector_usb/example/example_0370/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | S1 · SWITCH-SPST-SMD-A | [B24](../../../functional_block_input_switch/example/example_0703/README.md) |
| [Removable](../../../../navigation/functional_block/memory/removable/README.md) | J3 · USD_CONNECTOR | [B25](../../../functional_block_memory_removable/example/example_0100/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C8 · 0.1uF | [B27](../../../functional_block_power_supply_bypass/example/example_1051/README.md) |
| [VIN rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C3 · 4.7uF | [B28](../../../functional_block_power_supply_bypass/example/example_1378/README.md) |
| [Reset bias](../../../../navigation/functional_block/programming/reset_bias/README.md) | R8 · 10k | [B29](../../../functional_block_programming_reset_bias/example/example_0158/README.md) |
| [Overcurrent](../../../../navigation/functional_block/protection/overcurrent/README.md) | F1 · 6V/0.5A | [B30](../../../functional_block_protection_overcurrent/example/example_0079/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | 2 × TEST-POINT3 | [B31](../../../functional_block_test_contact/example/example_0741/README.md), [B32](../../../functional_block_test_contact/example/example_0867/README.md) |
<!-- pattern-examples:end -->
