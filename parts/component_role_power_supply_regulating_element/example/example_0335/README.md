<!-- atlas-category:start -->
# Regulating element · Big Easy Driver

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0335 · 6aaae5

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_big_easy_driver_big_easy_driver_current/README.md) · [Board pattern](../../../board_pattern_driver_stepper/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_big_easy_driver_big_easy_driver_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC2 | LM317L | IN → V+, ADJ → N$6, OUT → 5V_ALT, OUT@1 → 5V_ALT | Primary device in power supply/linear regulator | [B1](../../../functional_block_power_supply_linear_regulator/example/example_0079/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
