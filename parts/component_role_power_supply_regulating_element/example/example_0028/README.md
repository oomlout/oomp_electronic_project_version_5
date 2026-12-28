<!-- atlas-category:start -->
# Regulating element · Raspi Robot Board

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0028 · 089c8d

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_raspi_robot_raspi_robot_board_current/README.md) · [Board pattern](../../../board_pattern_driver/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_raspi_robot_raspi_robot_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC2 | LM2940CT-5.0 | IN → VIN, GND → GND, OUT → VCC | Primary device in power supply/linear regulator/lm2940 | [B1](../../../functional_block_power_supply_linear_regulator_lm2940/example/example_0001/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
