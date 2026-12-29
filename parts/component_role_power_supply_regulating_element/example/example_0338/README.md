<!-- atlas-category:start -->
# Regulating element · Red Bot

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0338 · 6b5ee6

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_red_bot_with_optical_encoder_red_bot_current/README.md) · [Board pattern](../../../board_pattern_controller_robotics/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_red_bot_with_optical_encoder_red_bot_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U3 | MIC5219 5V | 1 → V_IN, 2 → GND, 3 → PROGRAM_ENABLE, 5 → 5V | Primary device in power supply/linear regulator/mic5219 | [B8](../../../functional_block_power_supply_linear_regulator_mic5219/example/example_0007/README.md) |
| U4 | MIC5219 3.3V | 1 → 5V, 2 → GND, 3 → 5V, 5 → 3.3V | Primary device in power supply/linear regulator/mic5219 | [B7](../../../functional_block_power_supply_linear_regulator_mic5219/example/example_0006/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
