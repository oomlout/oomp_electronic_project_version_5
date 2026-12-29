<!-- pattern-examples:start -->
# mini-motor-controller · example_0011

[board_pattern_drive_stepper](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_jana_marie_mini_motor_controller_mini_motor_controller_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8e0110)

[<img src="../../../oomp_project_github_jana_marie_mini_motor_controller_mini_motor_controller_current/oomp_normalized/presentation/module_square.svg" width="540" alt="8e0110 modules">](../../../oomp_project_github_jana_marie_mini_motor_controller_mini_motor_controller_current/README.md#inside-the-board)

Source · jana · 8e0110 · proposed

[Record](working.yaml) · [Analysis](../../../oomp_project_github_jana_marie_mini_motor_controller_mini_motor_controller_current/oomp_normalized/analysis/functional_blocks.yaml)

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [STM32F030 control](../../../../navigation/functional_block/controller/microcontroller/stm32/README.md) | U2 · STM32F030F4Px<br>Local bypass C5 | [B1](../../../functional_block_controller_microcontroller_stm32/example/example_0004/README.md) |
| [STSPIN220 power stage](../../../../navigation/functional_block/drive/stepper/README.md) | U3 · STSPIN220 | [B2](../../../functional_block_drive_stepper/example/example_0001/README.md) |
| [Power and I2C input](../../../../navigation/functional_block/connector/i2c/header/README.md) | J1 · IN | [B3](../../../functional_block_connector_i2c_header/example/example_0014/README.md) |
| [AP2204 regulator](../../../../navigation/functional_block/power_supply/regulator/README.md) | U1 · AP2204R-3.3 | [B4](../../../functional_block_power_supply_regulator/example/example_0016/README.md) |
| [Motor connections](../../../../navigation/functional_block/connector/header/power_data/README.md) | J3 · 4 pads · 1 mm | [B5](../../../functional_block_connector_header_power_data/example/example_0015/README.md) |
| [ADC and supply measurement](../../../../navigation/functional_block/analog/input/README.md) | J2 · ADC | [B6](../../../functional_block_analog_input/example/example_0001/README.md) |
| [SWD access](../../../../navigation/functional_block/programming/debugger/README.md) | P1 · TC2030 | [B7](../../../functional_block_programming_debugger/example/example_0009/README.md) |
| [Red and green indicators](../../../../navigation/functional_block/indicator/status/README.md) | D1 · RED | [B8](../../../functional_block_indicator_status/example/example_0440/README.md) |
<!-- pattern-examples:end -->
