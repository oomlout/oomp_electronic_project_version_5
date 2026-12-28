<!-- atlas-category:start -->
# I²C bus pull-up resistor · Spark Fun XRP Controller

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0466 · f97338

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_xrp_controller_spark_fun_xrp_controller_current/README.md) · [Board pattern](../../../board_pattern_controller_robotics/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_xrp_controller_spark_fun_xrp_controller_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R14 | 2.2k | 1 → GPIO38/SDA1, 2 → Net-(JP5-C) | Optional via JP5 to 3.3V. Jumper state unknown | [B6](../../../functional_block_communication_i2c_pullups/example/example_0341/README.md) |
| R15 | 2.2k | 1 → Net-(JP5-A), 2 → GPIO39/SCL1 | Optional via JP5 to 3.3V. Jumper state unknown | [B6](../../../functional_block_communication_i2c_pullups/example/example_0341/README.md) |
| R16 | 2.2k | 1 → GPIO4/SDA0, 2 → Net-(JP6-C) | Optional via JP6 to 3.3V. Jumper state unknown | [B5](../../../functional_block_communication_i2c_pullups/example/example_0340/README.md) |
| R17 | 2.2k | 1 → Net-(JP6-A), 2 → GPIO5/SCL0 | Optional via JP6 to 3.3V. Jumper state unknown | [B5](../../../functional_block_communication_i2c_pullups/example/example_0340/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
