<!-- atlas-category:start -->
# Regulating element · Pi Block

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0310 · 63581b

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_edison_pi_block_pi_block_current/README.md) · [Board pattern](../../../board_pattern_adapter/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_edison_pi_block_pi_block_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U4 | TPS62065 | 1 → GND, 2 → Net-(L1-1), 3 → GND, 4 → Net-(U4-FB), 5 → 5V, 6 → GND, 7 → 5V, 8 → 5V, PAD → GND | Primary device in power supply/switching converter/buck/tps62065 | [B1](../../../functional_block_power_supply_switching_converter_buck_tps62065/example/example_0002/README.md) |
| U5 | MIC5219 3.3V | 1 → VSYS, 2 → GND, 3 → VSYS, 5 → 3.3V_LOCAL | Primary device in power supply/linear regulator/mic5219 | [B6](../../../functional_block_power_supply_linear_regulator_mic5219/example/example_0005/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
