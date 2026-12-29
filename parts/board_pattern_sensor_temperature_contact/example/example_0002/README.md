<!-- pattern-examples:start -->
# Adafruit ADT7410 I2 C Temperature Sensor · example_0002

[board_pattern_sensor_temperature_contact](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_adt7410_pcb_adafruit_adt7410_i2_c_temperature_sensor_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2bc9cd)

[<img src="../../../oomp_project_github_adafruit_adafruit_adt7410_pcb_adafruit_adt7410_i2_c_temperature_sensor_current/oomp_normalized/presentation/module_square.svg" width="540" alt="2bc9cd modules">](../../../oomp_project_github_adafruit_adafruit_adt7410_pcb_adafruit_adt7410_i2_c_temperature_sensor_current/README.md#inside-the-board)

Source · adafruit · 2bc9cd · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_adt7410_pcb_adafruit_adt7410_i2_c_temperature_sensor_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R1 · 10K | [B1](../../../functional_block_communication_i2c_pullups/example/example_0009/README.md) |
| [Environmental sensor](../../../../navigation/functional_block/sensor/environmental/adt7410/README.md) | U1 · ADT7410<br>Local bypass C1 | [B2](../../../functional_block_sensor_environmental_adt7410/example/example_0001/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 4 × 10K | [B3](../../../functional_block_analog_rail_bias/example/example_0131/README.md), [B4](../../../functional_block_analog_rail_bias/example/example_0132/README.md), [B5](../../../functional_block_analog_rail_bias/example/example_0133/README.md), [B6](../../../functional_block_analog_rail_bias/example/example_0134/README.md) |
| [I²C header](../../../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | JP1 · 8 pads · 2.54 mm | [B7](../../../functional_block_connector_header/example/example_0228/README.md) |
| [VDD rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C2 · 10uF | [B8](../../../functional_block_power_supply_bypass/example/example_0243/README.md) |
<!-- pattern-examples:end -->
