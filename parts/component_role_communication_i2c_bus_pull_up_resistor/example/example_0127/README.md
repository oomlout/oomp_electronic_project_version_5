<!-- atlas-category:start -->
# I²C bus pull-up resistor · Adafruit Metro M7 i MX RT1011 with Air Lift

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0127 · 44a5cf

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_adafruit_adafruit_metro_m7_with_air_lift_pcb_adafruit_metro_m7_i_mx_rt1011_with_air_lift_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_arduino/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_metro_m7_with_air_lift_pcb_adafruit_metro_m7_i_mx_rt1011_with_air_lift_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R10 | 10K | 1 → 3.3V, 2 → SCL | Direct pull-up to 3.3V | [B4](../../../functional_block_communication_i2c_pullups/example/example_0022/README.md) |
| R13 | 10K | 1 → 3.3V, 2 → SDA | Direct pull-up to 3.3V | [B4](../../../functional_block_communication_i2c_pullups/example/example_0022/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
