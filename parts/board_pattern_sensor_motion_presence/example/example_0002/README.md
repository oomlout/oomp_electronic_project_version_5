<!-- pattern-examples:start -->
# PIR Movement Sensor · example_0002

[board_pattern_sensor_motion_presence](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_soldered_electronics_pir_movement_sensor_board_hardware_design_sensor_pir_movement_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69b36d)

[<img src="../../../oomp_project_github_soldered_electronics_pir_movement_sensor_board_hardware_design_sensor_pir_movement_current/oomp_normalized/presentation/module_square.svg" width="540" alt="69b36d modules">](../../../oomp_project_github_soldered_electronics_pir_movement_sensor_board_hardware_design_sensor_pir_movement_current/README.md#inside-the-board)

Source · soldered_electronics · 69b36d · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_soldered_electronics_pir_movement_sensor_board_hardware_design_sensor_pir_movement_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/se5218/README.md) | U2 · SE5218<br>Input bypass C1 · Output bypass C2 | [B1](../../../functional_block_power_supply_linear_regulator_se5218/example/example_0001/README.md) |
| [Transistor](../../../../navigation/functional_block/analog/transistor/README.md) | Q1 · NMOS | [B2](../../../functional_block_analog_transistor/example/example_0126/README.md) |
| [Timer](../../../../navigation/functional_block/clock/timer/ne555/README.md) | U3 · NE555DR<br>Local bypass C3 | [B3](../../../functional_block_clock_timer_ne555/example/example_0001/README.md) |
| [Motion sensor](../../../../navigation/functional_block/sensor/motion/am312/README.md) | U1 · AM312 | [B4](../../../functional_block_sensor_motion_am312/example/example_0001/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | JP2 · SMD_JUMPER | [B5](../../../functional_block_configuration_strap/example/example_0414/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | K1 · 4 pads · 2.54 mm | [B6](../../../functional_block_connector_header/example/example_1309/README.md) |
<!-- pattern-examples:end -->
