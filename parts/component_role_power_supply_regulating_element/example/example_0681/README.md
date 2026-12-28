<!-- atlas-category:start -->
# Regulating element · The Flying Jalapeno

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0681 · d8718e

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_the_flying_jalapeno_the_flying_jalapeno_current/README.md) · [Board pattern](../../../board_pattern_controller_test_fixture/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_the_flying_jalapeno_the_flying_jalapeno_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U2 | LM1117 | 1 → Net-(U2-ADJ), 2 → VCC, 3 → RAW, 4 → VCC | Primary device in power supply/linear regulator | [B8](../../../functional_block_power_supply_linear_regulator/example/example_0110/README.md) |
| U3 | LM1117 | 1 → Net-(U3-ADJ), 2 → Net-(C5-+), 3 → RAW, 4 → Net-(C5-+) | Primary device in power supply/linear regulator | [B9](../../../functional_block_power_supply_linear_regulator/example/example_0112/README.md) |
| U4 | LM1117 | 1 → Net-(U4-ADJ), 2 → VREG2OUT, 3 → RAW, 4 → VREG2OUT | Primary device in power supply/linear regulator | [B10](../../../functional_block_power_supply_linear_regulator/example/example_0111/README.md) |
| U6 | 3.3V MIC5205 | 1 → RAW, 2 → GND, 3 → RAW, 4 → Net-(U6-BP), 5 → 3.3V | Primary device in power supply/linear regulator/mic5205 | [B11](../../../functional_block_power_supply_linear_regulator_mic5205/example/example_0017/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
