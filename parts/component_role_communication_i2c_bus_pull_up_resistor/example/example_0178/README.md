<!-- atlas-category:start -->
# I²C bus pull-up resistor · cryptocape

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0178 · 5ced6c

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_crypto_cape_cryptocape_current/README.md) · [Board pattern](../../../board_pattern_shield_security/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_crypto_cape_cryptocape_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R10 | 4.7k | 1 → I2C2_SDA, 2 → Net-(R10-Pad2) | Optional via SJ1 to 3.3V. Jumper state unknown | [B1](../../../functional_block_communication_i2c_pullups/example/example_0193/README.md) |
| R11 | 4.7k | 1 → I2C2_SCL, 2 → Net-(R11-Pad2) | Optional via SJ1 to 3.3V. Jumper state unknown | [B1](../../../functional_block_communication_i2c_pullups/example/example_0193/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
