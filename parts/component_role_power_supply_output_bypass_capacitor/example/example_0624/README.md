<!-- atlas-category:start -->
# Output bypass capacitor · Dual Port Logging Shield

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0624 · fb2b56

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_sparkfun_thing_plus_dual_port_logging_shield_dual_port_logging_shield_current/README.md) · [Board pattern](../../../board_pattern_shield_data_logger/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_thing_plus_dual_port_logging_shield_dual_port_logging_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 0.1uF | 1 → VCC_1, 2 → GND | Recorded association with U1 at OUT on VCC_1 | [B7](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0157/README.md) |
| C7 | 2.2uF | 1 → VCC_1, 2 → GND | Recorded association with U1 at OUT on VCC_1 | [B7](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0157/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
