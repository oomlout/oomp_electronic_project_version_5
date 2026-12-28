<!-- atlas-category:start -->
# I²C bus pull-up resistor · n RF9160 Thing Plus

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0375 · c3fda1

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_n_rf9160_thing_plus_n_rf9160_thing_plus_current/README.md) · [Board pattern](../../../board_pattern_radio_cellular/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_n_rf9160_thing_plus_n_rf9160_thing_plus_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R17 | 10k | 1 → P0.26/SDA, 2 → +3V3 | Direct pull-up to +3V3 | [B8](../../../functional_block_communication_i2c_pullups/example/example_0297/README.md) |
| R18 | 10k | 1 → P0.27/SCL, 2 → +3V3 | Direct pull-up to +3V3 | [B8](../../../functional_block_communication_i2c_pullups/example/example_0297/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
