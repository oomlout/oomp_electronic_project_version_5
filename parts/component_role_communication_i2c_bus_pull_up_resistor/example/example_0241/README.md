<!-- atlas-category:start -->
# I²C bus pull-up resistor · Red Board Edge

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0241 · 80114c

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_red_board_edge_red_board_edge_current/README.md) · [Board pattern](../../../board_pattern_unclassified_pcb_only/example/example_0018/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_red_board_edge_red_board_edge_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R10 | 4.7KOHM | 1 → /HI_SDA, 2 → 5V | Direct pull-up to 5V | [B46](../../../functional_block_communication_i2c_pullup/example/example_0007/README.md) |
| R7 | 4.7KOHM | 1 → /SCL, 2 → 3.3V | Direct pull-up to 3.3V | [B51](../../../functional_block_communication_i2c_pullup/example/example_0008/README.md) |
| R8 | 4.7KOHM | 1 → /SDA, 2 → 3.3V | Direct pull-up to 3.3V | [B52](../../../functional_block_communication_i2c_pullup/example/example_0009/README.md) |
| R9 | 4.7KOHM | 1 → /HI_SCL, 2 → 5V | Direct pull-up to 5V | [B53](../../../functional_block_communication_i2c_pullup/example/example_0010/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
