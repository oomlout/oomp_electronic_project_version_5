<!-- atlas-category:start -->
# I²C bus pull-up resistor · I2 C Breakout Block

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0065 · 239f55

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_edison_i2_c_breakout_block_i2_c_breakout_block_current/README.md) · [Board pattern](../../../board_pattern_interface_i2c/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_edison_i2_c_breakout_block_i2_c_breakout_block_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 10K | 1 → HV_SDA, 2 → VOUT | Direct pull-up to VOUT | [B2](../../../functional_block_level_translation_integrated_pca9306/example/example_0003/README.md) |
| R2 | 10K | 1 → HV_SCL, 2 → VOUT | Direct pull-up to VOUT | [B2](../../../functional_block_level_translation_integrated_pca9306/example/example_0003/README.md) |
| R4 | DNP | 1 → GP19_I2C_1_SCL, 2 → 1.8V | Direct pull-up to 1.8V | [B2](../../../functional_block_level_translation_integrated_pca9306/example/example_0003/README.md) |
| R5 | DNP | 1 → GP20_I2C_1_SDA, 2 → 1.8V | Direct pull-up to 1.8V | [B2](../../../functional_block_level_translation_integrated_pca9306/example/example_0003/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
