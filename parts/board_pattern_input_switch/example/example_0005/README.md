<!-- pattern-examples:start -->
# Qwiic Navigation Switch · example_0005

[board_pattern_input_switch](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_spark_fun_qwiic_navigation_switch_qwiic_navigation_switch_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a5b736)

[<img src="../../../oomp_project_github_sparkfun_spark_fun_qwiic_navigation_switch_qwiic_navigation_switch_current/oomp_normalized/presentation/module_square.svg" width="540" alt="a5b736 modules">](../../../oomp_project_github_sparkfun_spark_fun_qwiic_navigation_switch_qwiic_navigation_switch_current/README.md#inside-the-board)

Source · sparkfun · a5b736 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_spark_fun_qwiic_navigation_switch_qwiic_navigation_switch_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Joystick](../../../../navigation/functional_block/input/joystick/README.md) | SW2 · Nav Switch | [B1](../../../functional_block_input_joystick/example/example_0015/README.md) |
| [Rgb](../../../../navigation/functional_block/indicator/rgb/README.md) | D2 · LED_RGB | [B2](../../../functional_block_indicator_rgb/example/example_0006/README.md) |
| [I²C · JST](../../../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | J1 · 4 pads · 1 mm | [B3](../../../functional_block_connector_i2c_qwiic/example/example_0128/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R13 · 2.2k | [B4](../../../functional_block_communication_i2c_pullups/example/example_0314/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D1 · Red | [B5](../../../functional_block_indicator_status_power/example/example_0335/README.md) |
| [Address bias](../../../../navigation/functional_block/configuration/address_bias/README.md) | 3 × 10k | [B6](../../../functional_block_configuration_address_bias/example/example_0093/README.md), [B7](../../../functional_block_configuration_address_bias/example/example_0094/README.md), [B8](../../../functional_block_configuration_address_bias/example/example_0095/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | R4 · 10k | [B9](../../../functional_block_analog_rail_bias/example/example_1919/README.md) |
| [Io expander](../../../../navigation/functional_block/communication/io_expander/pca9554/README.md) | U4 · PCA9554PW<br>Local bypass C1 (inferred) | [B10](../../../functional_block_communication_io_expander_pca9554/example/example_0001/README.md), [B15](../../../functional_block_power_supply_bypass/example/example_1074/README.md) |
| [Address](../../../../navigation/functional_block/configuration/address/README.md) | A0 · A1 + 1 more | [B11](../../../functional_block_configuration_address/example/example_0249/README.md), [B12](../../../functional_block_configuration_address/example/example_0250/README.md), [B13](../../../functional_block_configuration_address/example/example_0251/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | J2 · 4 pads · 2.54 mm | [B14](../../../functional_block_connector_header/example/example_2762/README.md) |
<!-- pattern-examples:end -->
