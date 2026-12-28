<!-- atlas-category:start -->
# Output bypass capacitor · Logomatic

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0208 · 510205

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_sparkfun_logomatic_logomatic_current/README.md) · [Board pattern](../../../board_pattern_data_logger_storage/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_logomatic_logomatic_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C12 | 0.1uF | 1 → VCC, 2 → GND | Recorded association with U2 at OUT on VCC | [B9](../../../functional_block_power_supply_linear_regulator/example/example_0066/README.md) |
| C6 | 10uF | A → VCC, C → GND | Recorded association with U2 at OUT on VCC | [B9](../../../functional_block_power_supply_linear_regulator/example/example_0066/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
