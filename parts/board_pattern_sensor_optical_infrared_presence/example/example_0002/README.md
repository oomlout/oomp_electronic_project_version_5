<!-- pattern-examples:start -->
# AK9753 Human Movement Sensor · example_0002

[board_pattern_sensor_optical_infrared_presence](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_qwiic_human_presence_sensor_breakout_ak9753_ak9753_human_movement_sensor_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4dc2d)

[<img src="../../../oomp_project_github_sparkfun_qwiic_human_presence_sensor_breakout_ak9753_ak9753_human_movement_sensor_current/oomp_normalized/presentation/module_square.svg" width="540" alt="f4dc2d modules">](../../../oomp_project_github_sparkfun_qwiic_human_presence_sensor_breakout_ak9753_ak9753_human_movement_sensor_current/README.md#inside-the-board)

Source · sparkfun · f4dc2d · partial

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_qwiic_human_presence_sensor_breakout_ak9753_ak9753_human_movement_sensor_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Qwiic · I²C](../../../../navigation/functional_block/connector/i2c/qwiic/README.md) | J2 · QWIIC_CONNECTORJS-1MM | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0192/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R4 · 4.7k | [B2](../../../functional_block_communication_i2c_pullups/example/example_0335/README.md) |
| [Optical sensor](../../../../navigation/functional_block/sensor/optical/ak9753/README.md) | U2 · AK9753<br>Local bypass C1 · Local bypass C4 | [B3](../../../functional_block_sensor_optical_ak9753/example/example_0001/README.md) |
| [Address bias](../../../../navigation/functional_block/configuration/address_bias/README.md) | 2 × 10k | [B4](../../../functional_block_configuration_address_bias/example/example_0103/README.md), [B5](../../../functional_block_configuration_address_bias/example/example_0104/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | R6 · 330 | [B6](../../../functional_block_analog_rail_bias/example/example_2084/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | R2 · 10k | [B7](../../../functional_block_analog_resistor/example/example_1337/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | JP8 · JUMPER-SMT_2_NC_TRACE_SILK | [B8](../../../functional_block_configuration_strap/example/example_1116/README.md) |
| [Address](../../../../navigation/functional_block/configuration/address/README.md) | 2 × JUMPER-SMT_2_NO_SILK | [B9](../../../functional_block_configuration_address/example/example_0269/README.md), [B10](../../../functional_block_configuration_address/example/example_0268/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/README.md) | J5 · 1 pads | [B11](../../../functional_block_connector_header/example/example_2931/README.md) |
<!-- pattern-examples:end -->
