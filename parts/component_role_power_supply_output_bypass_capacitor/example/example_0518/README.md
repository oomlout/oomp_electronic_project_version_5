<!-- atlas-category:start -->
# Output bypass capacitor · The Flying Jalapeno

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0518 · d8718e

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_sparkfun_the_flying_jalapeno_the_flying_jalapeno_current/README.md) · [Board pattern](../../../board_pattern_controller_test_fixture/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_the_flying_jalapeno_the_flying_jalapeno_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C12 | 10uF | A → 3.3V, K → GND | Recorded association with U6 at OUT on 3.3V | [B11](../../../functional_block_power_supply_linear_regulator_mic5205/example/example_0017/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
