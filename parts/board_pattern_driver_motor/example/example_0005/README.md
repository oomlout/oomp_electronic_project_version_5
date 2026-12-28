<!-- pattern-examples:start -->
# Serial Controlled Motor Driver · example_0005

[board_pattern_driver_motor](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_serial_controlled_motor_driver_serial_controlled_motor_driver_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0ff5d)

[<img src="../../../oomp_project_github_sparkfun_serial_controlled_motor_driver_serial_controlled_motor_driver_current/oomp_normalized/presentation/module_square.svg" width="540" alt="c0ff5d modules">](../../../oomp_project_github_sparkfun_serial_controlled_motor_driver_serial_controlled_motor_driver_current/README.md#inside-the-board)

Source · sparkfun · c0ff5d · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_serial_controlled_motor_driver_serial_controlled_motor_driver_current/oomp_normalized/analysis/functional_blocks.yaml)

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/spx3819/README.md) | U$3 · SPX3819M5_3_3 | [B1](../../../functional_block_power_supply_linear_regulator_spx3819/example/example_0004/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | 2 × 4.7k | [B2](../../../functional_block_communication_i2c_pullups/example/example_0293/README.md), [B3](../../../functional_block_communication_i2c_pullups/example/example_0294/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | D1 · RED | [B4](../../../functional_block_indicator_activity/example/example_0829/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/cy8c4245/README.md) | U1 · CY8C4245LQI-483 | [B5](../../../functional_block_controller_microcontroller_cy8c4245/example/example_0002/README.md) |
| [Motor](../../../../navigation/functional_block/drive/motor/drv8835/README.md) | U2 · DRV8835 | [B6](../../../functional_block_drive_motor_drv8835/example/example_0004/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 4 × 1.0uF · 2 × 0.1uF | [B7](../../../functional_block_analog_capacitor/example/example_1511/README.md), [B8](../../../functional_block_analog_capacitor/example/example_1515/README.md), [B9](../../../functional_block_analog_capacitor/example/example_1516/README.md), [B10](../../../functional_block_analog_capacitor/example/example_1512/README.md), [B11](../../../functional_block_analog_capacitor/example/example_1513/README.md), [B12](../../../functional_block_analog_capacitor/example/example_1514/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2 × 1 · 4.7k | [B13](../../../functional_block_analog_rail_bias/example/example_1810/README.md), [B14](../../../functional_block_analog_rail_bias/example/example_1811/README.md), [B15](../../../functional_block_analog_rail_bias/example/example_1812/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | 4 × JUMPER-PAD-2 | [B16](../../../functional_block_configuration_strap/example/example_0932/README.md), [B17](../../../functional_block_configuration_strap/example/example_0933/README.md), [B18](../../../functional_block_configuration_strap/example/example_0934/README.md), [B19](../../../functional_block_configuration_strap/example/example_0935/README.md) |
| [Bridge A outputs header](../../../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | 2 × 2 pads · 2.54 mm | [B20](../../../functional_block_connector_header/example/example_2619/README.md), [B22](../../../functional_block_connector_header/example/example_2621/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | J2 · 5 pads · 2.54 mm | [B21](../../../functional_block_connector_header/example/example_2620/README.md) |
| [I²C header](../../../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | J4 · 5 pads · 2.54 mm | [B23](../../../functional_block_connector_header/example/example_2622/README.md) |
| [Power header](../../../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | J5 · 2 pads · 2.54 mm | [B24](../../../functional_block_connector_header/example/example_2623/README.md) |
| [Return only header](../../../../navigation/functional_block/connector/ground/header/2_54_mm/README.md) | J6 · 2 pads · 2.54 mm | [B25](../../../functional_block_connector_header/example/example_2624/README.md) |
| [Power header](../../../../navigation/functional_block/connector/power/header/README.md) | J7 · 1 pads | [B26](../../../functional_block_connector_header/example/example_2625/README.md) |
| [VIN rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 2 × 10uF · 1.0uF | [B27](../../../functional_block_power_supply_bypass/example/example_1301/README.md), [B28](../../../functional_block_power_supply_bypass/example/example_1302/README.md), [B29](../../../functional_block_power_supply_bypass/example/example_1302/README.md) |
| [Debug port](../../../../navigation/functional_block/programming/debug_port/README.md) | J8 · CORTEX_DEBUGPTH | [B30](../../../functional_block_programming_debug_port/example/example_0049/README.md) |
| [Reset](../../../../navigation/functional_block/programming/reset/README.md) | C7 · 0.1uF | [B31](../../../functional_block_programming_reset/example/example_0195/README.md) |
<!-- pattern-examples:end -->
