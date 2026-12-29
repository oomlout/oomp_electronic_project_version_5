<!-- pattern-examples:start -->
# Adafruit INA219 Cur Power Monitor · example_0001

[board_pattern_sensor_current](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_ina219_current_sensor_pcb_adafruit_ina219_cur_power_monitor_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d8736)

[<img src="../../../oomp_project_github_adafruit_adafruit_ina219_current_sensor_pcb_adafruit_ina219_cur_power_monitor_current/oomp_normalized/presentation/module_square.svg" width="540" alt="0d8736 modules">](../../../oomp_project_github_adafruit_adafruit_ina219_current_sensor_pcb_adafruit_ina219_cur_power_monitor_current/README.md#inside-the-board)

Source · adafruit · 0d8736 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_ina219_current_sensor_pcb_adafruit_ina219_cur_power_monitor_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Current sensor](../../../../navigation/functional_block/sensor/current/shunt/README.md) | R5 · 0.1/1% (PT2512FK-070R1L) | [B1](../../../functional_block_sensor_current_shunt/example/example_0001/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R3 · 10K | [B2](../../../functional_block_communication_i2c_pullups/example/example_0005/README.md) |
| [Current sensor](../../../../navigation/functional_block/sensor/current/ina219/README.md) | U1 · INA219BIDCNT | [B3](../../../functional_block_sensor_current_ina219/example/example_0001/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2 × 10K | [B4](../../../functional_block_analog_rail_bias/example/example_0034/README.md), [B5](../../../functional_block_analog_rail_bias/example/example_0035/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | 2 × SOLDERJUMPERREFLOW_NOPASTE | [B6](../../../functional_block_configuration_strap/example/example_0011/README.md), [B7](../../../functional_block_configuration_strap/example/example_0012/README.md) |
| [I²C header](../../../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | JP1 · 6 pads · 2.54 mm | [B8](../../../functional_block_connector_header/example/example_0068/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/3_5_mm/README.md) | J1 · 2 pads · 3.5 mm | [B9](../../../functional_block_connector_header/example/example_0069/README.md) |
| [VCC rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C1 · 0.1µF | [B10](../../../functional_block_power_supply_bypass/example/example_0050/README.md) |
<!-- pattern-examples:end -->
