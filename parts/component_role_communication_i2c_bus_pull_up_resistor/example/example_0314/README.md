<!-- atlas-category:start -->
# I²C bus pull-up resistor · Red VThing Plus

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0314 · a80b4f

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_red_v_thing_plus_red_vthing_plus_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout/example/example_0017/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_red_v_thing_plus_red_vthing_plus_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R10 | 4.7k | 1 → SDA, 2 → N$6 | Optional via I2C0 to 3.3V. Jumper state unknown | [B6](../../../functional_block_communication_i2c_pullups/example/example_0262/README.md) |
| R9 | 4.7k | 1 → SCL, 2 → N$5 | Optional via I2C0 to 3.3V. Jumper state unknown | [B6](../../../functional_block_communication_i2c_pullups/example/example_0262/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
