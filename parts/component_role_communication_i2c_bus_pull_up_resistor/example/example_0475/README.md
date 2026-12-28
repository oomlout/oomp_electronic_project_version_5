<!-- atlas-category:start -->
# I²C bus pull-up resistor · SparkFun Portability Shield

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0475 · fe42b9

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_portability_shield_spark_fun_portability_shield_current/README.md) · [Board pattern](../../../board_pattern_shield_display/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_portability_shield_spark_fun_portability_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R15 | 2.2k | 1 → Net-(JP4-B), 2 → SCL | Optional via JP4 to 3.3V_P. Jumper state unknown | [B2](../../../functional_block_communication_i2c_pullups/example/example_0346/README.md) |
| R16 | 2.2k | 1 → Net-(JP4-A), 2 → SDA | Optional via JP4 to 3.3V_P. Jumper state unknown | [B2](../../../functional_block_communication_i2c_pullups/example/example_0346/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
