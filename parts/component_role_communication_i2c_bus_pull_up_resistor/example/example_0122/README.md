<!-- atlas-category:start -->
# I²C bus pull-up resistor · Spark Fun SX1509 Breakout

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0122 · 4153c5

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_sx1509_io_expander_spark_fun_sx1509_breakout_current/README.md) · [Board pattern](../../../board_pattern_interface_io_expander/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_sx1509_io_expander_spark_fun_sx1509_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R2 | 10K | 1 → SCL, 2 → Net-(R2-Pad2) | Optional via SJ1 to 3.3V. Jumper state unknown | [B2](../../../functional_block_communication_i2c_pullups/example/example_0171/README.md) |
| R4 | 10K | 1 → SDA, 2 → Net-(R4-Pad2) | Optional via SJ1 to 3.3V. Jumper state unknown | [B2](../../../functional_block_communication_i2c_pullups/example/example_0171/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
