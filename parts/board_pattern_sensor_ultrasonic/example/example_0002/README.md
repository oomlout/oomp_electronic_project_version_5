<!-- pattern-examples:start -->
# Zio Ultrasonic Distance Sensor · example_0002

[board_pattern_sensor_ultrasonic](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_zio_qwiic_ultrasonic_distance_sensor_zio_ultrasonic_distance_sensor_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=15a576)

[<img src="../../../oomp_project_github_sparkfun_zio_qwiic_ultrasonic_distance_sensor_zio_ultrasonic_distance_sensor_current/oomp_normalized/presentation/module_square.svg" width="540" alt="15a576 modules">](../../../oomp_project_github_sparkfun_zio_qwiic_ultrasonic_distance_sensor_zio_ultrasonic_distance_sensor_current/README.md#inside-the-board)

Source · sparkfun · 15a576 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_zio_qwiic_ultrasonic_distance_sensor_zio_ultrasonic_distance_sensor_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/stm8l051/README.md) | U2 · STM8L051 | [B1](../../../functional_block_controller_microcontroller_stm8l051/example/example_0001/README.md) |
| [Reset](../../../../navigation/functional_block/programming/reset/README.md) | R19 · 10K ±1% | [B2](../../../functional_block_programming_reset/example/example_0111/README.md) |
| [Ultrasonic](../../../../navigation/functional_block/drive/ultrasonic/README.md) | U5 · UT3232G-S16-RSOIC-16<br>Local bypass C10 | [B3](../../../functional_block_drive_ultrasonic/example/example_0001/README.md) |
| [Ultrasonic sensor](../../../../navigation/functional_block/sensor/ultrasonic/receiver/README.md) | U4 · TCT40-16R | [B4](../../../functional_block_sensor_ultrasonic_receiver/example/example_0001/README.md) |
| [Amplifier](../../../../navigation/functional_block/analog/amplifier/lmv324/README.md) | U1 · LMV324 | [B5](../../../functional_block_analog_amplifier_lmv324/example/example_0001/README.md) |
| [Reference filter](../../../../navigation/functional_block/analog/reference_filter/README.md) | R12 · 10K ±1% | [B6](../../../functional_block_analog_reference_filter/example/example_0008/README.md) |
| [RC filter](../../../../navigation/functional_block/analog/rc_filter/README.md) | R10 · 100K ±1% | [B7](../../../functional_block_analog_rc_filter/example/example_0004/README.md) |
| [Low side transistor](../../../../navigation/functional_block/drive/low_side_transistor/README.md) | Q1 · 847 | [B8](../../../functional_block_drive_low_side_transistor/example/example_0008/README.md) |
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/README.md) | J2 · 6 pads | [B9](../../../functional_block_connector_i2c_jst_sh/example/example_0001/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R22 · 4.7K ±1% | [B10](../../../functional_block_communication_i2c_pullups/example/example_0116/README.md) |
| [Ultrasonic sensor](../../../../navigation/functional_block/sensor/ultrasonic/transmitter/README.md) | U3 · TCT40-16T | [B11](../../../functional_block_sensor_ultrasonic_transmitter/example/example_0001/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | J1 · 4 pads · 2.54 mm | [B12](../../../functional_block_connector_header/example/example_1455/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/README.md) | J5 · 4 pads | [B13](../../../functional_block_connector_header/example/example_1456/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | ADDR_RST0 · TEST_POINT35MIL | [B14](../../../functional_block_test_contact/example/example_0560/README.md) |
<!-- pattern-examples:end -->
