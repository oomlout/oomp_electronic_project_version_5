<!-- atlas-category:start -->
# Output bypass capacitor · MM Qwiic Carrier Single

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0077 · 1ca519

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_sparkfun_micro_mod_qwiic_carrier_mm_qwiic_carrier_single_current/README.md) · [Board pattern](../../../board_pattern_carrier_micromod/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_micro_mod_qwiic_carrier_mm_qwiic_carrier_single_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C10 | 1.0uF | 1 → N$1, 2 → GND | Recorded association with U5 at OUT on N$1 | [B4](../../../functional_block_power_supply_linear_regulator_ap7361c/example/example_0002/README.md) |
| C11 | 0.22uF | 1 → N$1, 2 → GND | Recorded association with U5 at OUT on N$1 | [B4](../../../functional_block_power_supply_linear_regulator_ap7361c/example/example_0002/README.md) |
| C9 | 10uF | 1 → N$1, 2 → GND | Recorded association with U5 at OUT on N$1 | [B4](../../../functional_block_power_supply_linear_regulator_ap7361c/example/example_0002/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
