<!-- atlas-category:start -->
# I²C bus pull-up resistor · UDB5

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0467 · f9d0af

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_udb5_udb5_current/README.md) · [Board pattern](../../../board_pattern_controller_autopilot/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_udb5_udb5_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R13 | 4.7k | 1 → SCL1, 2 → 3.3V | Direct pull-up to 3.3V | [B5](../../../functional_block_communication_i2c_pullups/example/example_0342/README.md) |
| R14 | 4.7k | 1 → SDA1, 2 → 3.3V | Direct pull-up to 3.3V | [B5](../../../functional_block_communication_i2c_pullups/example/example_0342/README.md) |
| R7 | 4.7k | 1 → SCL2, 2 → 3.3V | Direct pull-up to 3.3V | [B5](../../../functional_block_communication_i2c_pullups/example/example_0342/README.md) |
| R9 | 4.7k | 1 → SDA2, 2 → 3.3V | Direct pull-up to 3.3V | [B5](../../../functional_block_communication_i2c_pullups/example/example_0342/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
