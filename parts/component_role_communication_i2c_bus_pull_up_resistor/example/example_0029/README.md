<!-- atlas-category:start -->
# I²C bus pull-up resistor · Adafruit INA219 Cur Power Monitor

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0029 · 0d8736

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_adafruit_adafruit_ina219_current_sensor_pcb_adafruit_ina219_cur_power_monitor_current/README.md) · [Board pattern](../../../board_pattern_sensor_breakout_i2c/example/example_0015/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_ina219_current_sensor_pcb_adafruit_ina219_cur_power_monitor_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R3 | 10K | 1 → SCL, 2 → VCC | Direct pull-up to VCC | [B2](../../../functional_block_communication_i2c_pullups/example/example_0005/README.md) |
| R4 | 10K | 1 → SDA, 2 → VCC | Direct pull-up to VCC | [B2](../../../functional_block_communication_i2c_pullups/example/example_0005/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
