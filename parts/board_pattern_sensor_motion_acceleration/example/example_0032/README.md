<!-- pattern-examples:start -->
# ADXL362 Wake On Shake · example_0032

[board_pattern_sensor_motion_acceleration](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_wake_on_shake_adxl362_wake_on_shake_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd0a22)

[<img src="../../../oomp_project_github_sparkfun_wake_on_shake_adxl362_wake_on_shake_current/oomp_normalized/presentation/module_square.svg" width="540" alt="fd0a22 modules">](../../../oomp_project_github_sparkfun_wake_on_shake_adxl362_wake_on_shake_current/README.md#inside-the-board)

Source · sparkfun · fd0a22 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_wake_on_shake_adxl362_wake_on_shake_current/oomp_normalized/analysis/functional_blocks.yaml)

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Load switch](../../../../navigation/functional_block/power_supply/load_switch/README.md) | Q1 · IRF7509 | [B1](../../../functional_block_power_supply_load_switch/example/example_0029/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/attiny2313/README.md) | U2 · ATTINY2313A | [B2](../../../functional_block_controller_microcontroller_attiny2313/example/example_0001/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/adp160/README.md) | U3 · ADP160-3.3<br>Output bypass C3 · Output bypass C4 | [B3](../../../functional_block_power_supply_linear_regulator_adp160/example/example_0003/README.md) |
| [Motion sensor](../../../../navigation/functional_block/sensor/motion/adxl362/README.md) | U1 · ADXL362<br>Local bypass C1 (inferred) | [B4](../../../functional_block_sensor_motion_adxl362/example/example_0002/README.md), [B11](../../../functional_block_power_supply_bypass/example/example_1455/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | R4 · 10k | [B5](../../../functional_block_analog_rail_bias/example/example_2213/README.md) |
| [Power · JST](../../../../navigation/functional_block/connector/power/jst/2_mm/README.md) | JP2 · 2 pads · 2 mm | [B6](../../../functional_block_connector_battery/example/example_0080/README.md) |
| [Power header](../../../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | JP5 · 2 pads · 2.54 mm | [B7](../../../functional_block_connector_header/example/example_3029/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | JP3 · 3 pads · 2.54 mm | [B8](../../../functional_block_connector_header/example/example_3030/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | JP7 · 5 pads · 2.54 mm | [B9](../../../functional_block_connector_header/example/example_3031/README.md) |
| [Uart](../../../../navigation/functional_block/connector/uart/README.md) | JP1 · FTDI_DEVICE | [B10](../../../functional_block_connector_uart/example/example_0042/README.md) |
| [V_BATT rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C2 · 1uF | [B12](../../../functional_block_power_supply_bypass/example/example_1456/README.md) |
| [Isp](../../../../navigation/functional_block/programming/isp/README.md) | J1 · PROG_HDR | [B13](../../../functional_block_programming_isp/example/example_0032/README.md) |
| [Reset bias](../../../../navigation/functional_block/programming/reset_bias/README.md) | R3 · 10k | [B14](../../../functional_block_programming_reset_bias/example/example_0182/README.md) |
<!-- pattern-examples:end -->
