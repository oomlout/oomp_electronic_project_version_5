<!-- atlas-category:start -->
# I²C bus pull-up resistor · Pi Block

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0185 · 63581b

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_edison_pi_block_pi_block_current/README.md) · [Board pattern](../../../board_pattern_adapter/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_edison_pi_block_pi_block_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R4 | DNP | 1 → GP19_I2C_1_SCL, 2 → 1.8V | Direct pull-up to 1.8V | [B5](../../../functional_block_communication_i2c_pullups/example/example_0197/README.md) |
| R5 | DNP | 1 → GP20_I2C_1_SDA, 2 → 1.8V | Direct pull-up to 1.8V | [B5](../../../functional_block_communication_i2c_pullups/example/example_0197/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
