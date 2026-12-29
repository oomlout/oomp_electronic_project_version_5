<!-- pattern-examples:start -->
# Qwiic Quad Relay · example_0006

[board_pattern_drive_relay](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_qwiic_quad_relay_qwiic_quad_relay_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=449dd6)

[<img src="../../../oomp_project_github_sparkfun_qwiic_quad_relay_qwiic_quad_relay_current/oomp_normalized/presentation/module_square.svg" width="540" alt="449dd6 modules">](../../../oomp_project_github_sparkfun_qwiic_quad_relay_qwiic_quad_relay_current/README.md#inside-the-board)

Source · sparkfun · 449dd6 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_qwiic_quad_relay_qwiic_quad_relay_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Switching converter](../../../../navigation/functional_block/power_supply/switching_converter/lmr14010a/README.md) | U1 · LMR14010A<br>Input bypass C1 | [B1](../../../functional_block_power_supply_switching_converter_lmr14010a/example/example_0001/README.md) |
| [Optocoupler](../../../../navigation/functional_block/interface/optocoupler/README.md) | U2 · DUAL-OPTOISOLATOR_SOIC8 | [B2](../../../functional_block_interface_optocoupler/example/example_0001/README.md) |
| [Spdt](../../../../navigation/functional_block/relay/spdt/README.md) | 4 × RELAY-SPDT-JZC-11F | [B3](../../../functional_block_relay_spdt/example/example_0001/README.md), [B4](../../../functional_block_relay_spdt/example/example_0002/README.md), [B5](../../../functional_block_relay_spdt/example/example_0003/README.md), [B6](../../../functional_block_relay_spdt/example/example_0004/README.md) |
| [I²C · JST](../../../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | J2 · 4 pads · 1 mm | [B7](../../../functional_block_connector_i2c_qwiic/example/example_0073/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D11 · RED | [B8](../../../functional_block_indicator_status_power/example/example_0206/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/attiny84/README.md) | U4 · ATTINY84-ARDUINO<br>Local bypass C5 (inferred) | [B9](../../../functional_block_controller_microcontroller_attiny84/example/example_0014/README.md), [B17](../../../functional_block_power_supply_bypass/example/example_1051/README.md) |
| [Address](../../../../navigation/functional_block/configuration/address/README.md) | ADR0 · JUMPER-SMT_2_NO_SILK | [B10](../../../functional_block_configuration_address/example/example_0177/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | BYP0 · JUMPER-SMT_2_NO_SILK | [B11](../../../functional_block_configuration_strap/example/example_0636/README.md) |
| [Barrel](../../../../navigation/functional_block/connector/power/barrel/README.md) | J4 · POWER_JACK | [B12](../../../functional_block_connector_power_barrel/example/example_0010/README.md) |
| [Terminal](../../../../navigation/functional_block/connector/terminal/README.md) | 4 × CONN_03-SCREW-5MM | [B13](../../../functional_block_connector_terminal/example/example_0186/README.md), [B14](../../../functional_block_connector_terminal/example/example_0187/README.md), [B15](../../../functional_block_connector_terminal/example/example_0188/README.md), [B16](../../../functional_block_connector_terminal/example/example_0189/README.md) |
| [Debug port](../../../../navigation/functional_block/programming/debug_port/README.md) | J9 · AVR_SPI_PROG_3X2TESTPOINTS | [B18](../../../functional_block_programming_debug_port/example/example_0025/README.md) |
| [Reset bias](../../../../navigation/functional_block/programming/reset_bias/README.md) | R17 · 10k | [B19](../../../functional_block_programming_reset_bias/example/example_0104/README.md) |
<!-- pattern-examples:end -->
