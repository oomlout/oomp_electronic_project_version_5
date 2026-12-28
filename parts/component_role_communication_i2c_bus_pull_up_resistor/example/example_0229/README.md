<!-- atlas-category:start -->
# I²C bus pull-up resistor · cryptoshield

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0229 · 7a87b0

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_crypto_shield_cryptoshield_current/README.md) · [Board pattern](../../../board_pattern_security_shield_i2c/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_crypto_shield_cryptoshield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R4 | 10K | 1 → 3.3V, 2 → SDA | Direct pull-up to 3.3V | [B2](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0091/README.md) |
| R5 | 10K | 1 → 3.3V, 2 → SCL | Direct pull-up to 3.3V | [B3](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0092/README.md) |
| R6 | 10K | 1 → VCCIO, 2 → SDA_IN | Direct pull-up to VCCIO | [B9](../../../functional_block_analog_resistor/example/example_0870/README.md) |
| R7 | 10K | 1 → VCCIO, 2 → SCL_IN | Direct pull-up to VCCIO | [B10](../../../functional_block_analog_resistor/example/example_0871/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
