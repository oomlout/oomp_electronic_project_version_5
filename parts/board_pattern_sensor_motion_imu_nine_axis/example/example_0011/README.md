<!-- pattern-examples:start -->
# ESP32 GPS Motion Shield · example_0011

[board_pattern_sensor_motion_imu_nine_axis](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_esp32_motion_shield_esp32_gps_motion_shield_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=713a8d)

[<img src="../../../oomp_project_github_sparkfun_esp32_motion_shield_esp32_gps_motion_shield_current/oomp_normalized/presentation/module_square.svg" width="540" alt="713a8d modules">](../../../oomp_project_github_sparkfun_esp32_motion_shield_esp32_gps_motion_shield_current/README.md#inside-the-board)

Source · sparkfun · 713a8d · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_esp32_motion_shield_esp32_gps_motion_shield_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · i2c · shield

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | D1 · BLUE | [B1](../../../functional_block_indicator_activity/example/example_0613/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R13 · 4.7k | [B2](../../../functional_block_communication_i2c_pullups/example/example_0210/README.md) |
| [Motion sensor](../../../../navigation/functional_block/sensor/motion/lsm9ds1/README.md) | U1 · LSM9DS1<br>Local bypass C4 · Local bypass C5 · Local bypass C8 | [B3](../../../functional_block_sensor_motion_lsm9ds1/example/example_0004/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 0.1uF · 10nF | [B4](../../../functional_block_analog_capacitor/example/example_1193/README.md), [B5](../../../functional_block_analog_capacitor/example/example_1194/README.md) |
| [Address bias](../../../../navigation/functional_block/configuration/address_bias/README.md) | 2 × 100K | [B6](../../../functional_block_configuration_address_bias/example/example_0064/README.md), [B7](../../../functional_block_configuration_address_bias/example/example_0065/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 7 × 10k | [B8](../../../functional_block_analog_rail_bias/example/example_1412/README.md), [B9](../../../functional_block_analog_rail_bias/example/example_1418/README.md), [B10](../../../functional_block_analog_rail_bias/example/example_1413/README.md), [B11](../../../functional_block_analog_rail_bias/example/example_1414/README.md), [B12](../../../functional_block_analog_rail_bias/example/example_1415/README.md), [B13](../../../functional_block_analog_rail_bias/example/example_1416/README.md), [B14](../../../functional_block_analog_rail_bias/example/example_1417/README.md) |
| [UART header](../../../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | J4 · 4 pads · 2.54 mm | [B15](../../../functional_block_connector_header/example/example_2069/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | 2 × 20 pads · 2.54 mm | [B16](../../../functional_block_connector_header/example/example_2070/README.md), [B17](../../../functional_block_connector_header/example/example_2071/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/README.md) | B1 · 40 pads | [B18](../../../functional_block_connector_host_esp32/example/example_0003/README.md) |
| [Power and data · JST](../../../../navigation/functional_block/connector/power_and_data/jst/2_mm/README.md) | J6 · 3 pads · 2 mm | [B19](../../../functional_block_connector_jst/example/example_0101/README.md) |
| [Removable](../../../../navigation/functional_block/memory/removable/README.md) | J2 · MICRO-SD_CARD_SOCKET | [B20](../../../functional_block_memory_removable/example/example_0081/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | 5 × TEST-POINT3 | [B21](../../../functional_block_test_contact/example/example_0759/README.md), [B22](../../../functional_block_test_contact/example/example_0760/README.md), [B23](../../../functional_block_test_contact/example/example_0761/README.md), [B24](../../../functional_block_test_contact/example/example_0762/README.md), [B25](../../../functional_block_test_contact/example/example_0763/README.md) |
<!-- pattern-examples:end -->
