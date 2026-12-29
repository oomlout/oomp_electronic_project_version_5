<!-- pattern-examples:start -->
# Qwiic PIR · example_0005

[board_pattern_sensor_motion_presence](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_qwiic_pir_qwiic_pir_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f3fad8)

[<img src="../../../oomp_project_github_sparkfun_qwiic_pir_qwiic_pir_current/oomp_normalized/presentation/module_square.svg" width="540" alt="f3fad8 modules">](../../../oomp_project_github_sparkfun_qwiic_pir_qwiic_pir_current/README.md#inside-the-board)

Source · sparkfun · f3fad8 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_qwiic_pir_qwiic_pir_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Motion sensor](../../../../navigation/functional_block/sensor/motion/pir/README.md) | U1 · EKMC4607112k | [B1](../../../functional_block_sensor_motion_pir/example/example_0002/README.md) |
| [Output pullup](../../../../navigation/functional_block/configuration/output_pullup/README.md) | R11 · 10k | [B2](../../../functional_block_configuration_output_pullup/example/example_0012/README.md) |
| [I²C · JST](../../../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | J2 · 4 pads · 1 mm | [B3](../../../functional_block_connector_i2c_qwiic/example/example_0189/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R1 · 2.2k | [B4](../../../functional_block_communication_i2c_pullups/example/example_0134/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D1 · RED | [B5](../../../functional_block_indicator_status_power/example/example_0352/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/attiny84/README.md) | U4 · ATTINY84-ARDUINO<br>Local bypass C2 (inferred) | [B6](../../../functional_block_controller_microcontroller_attiny84/example/example_0013/README.md), [B9](../../../functional_block_power_supply_bypass/example/example_1051/README.md) |
| [Address](../../../../navigation/functional_block/configuration/address/README.md) | ADR0 · JUMPER-SMT_2_NC_TRACE_SILK | [B7](../../../functional_block_configuration_address/example/example_0264/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/README.md) | J5 · 1 pads | [B8](../../../functional_block_connector_header/example/example_2484/README.md) |
| [Isp](../../../../navigation/functional_block/programming/isp/README.md) | J7 · ISP | [B10](../../../functional_block_programming_isp/example/example_0031/README.md) |
| [Reset bias](../../../../navigation/functional_block/programming/reset_bias/README.md) | R3 · 10k | [B11](../../../functional_block_programming_reset_bias/example/example_0095/README.md) |
| [Transient suppression](../../../../navigation/functional_block/protection/transient_suppression/README.md) | D2 · 24V | [B12](../../../functional_block_protection_transient_suppression/example/example_0117/README.md) |
<!-- pattern-examples:end -->
