<!-- atlas-category:start -->
# I²C bus pull-up resistor · Qwiic Navigation Switch

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0309 · a5b736

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_qwiic_navigation_switch_qwiic_navigation_switch_current/README.md) · [Board pattern](../../../board_pattern_input_switch/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_qwiic_navigation_switch_qwiic_navigation_switch_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R13 | 2.2k | 1 → Net-(JP6-A), 2 → SDA | Optional via JP6 to 3.3V. Jumper state unknown | [B4](../../../functional_block_communication_i2c_pullups/example/example_0314/README.md) |
| R7 | 2.2k | 1 → Net-(JP6-B), 2 → SCL | Optional via JP6 to 3.3V. Jumper state unknown | [B4](../../../functional_block_communication_i2c_pullups/example/example_0314/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
