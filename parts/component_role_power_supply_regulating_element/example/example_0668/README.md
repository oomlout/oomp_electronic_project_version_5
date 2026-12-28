<!-- atlas-category:start -->
# Regulating element · Spectacle LED Control Board

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0668 · d4099b

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_spectacle_led_output_board_spectacle_led_control_board_current/README.md) · [Board pattern](../../../board_pattern_lighting_controller/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spectacle_led_output_board_spectacle_led_control_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U2 | 3.3V | 1 → VIN, 2 → GND, 3 → VIN, 5 → 3.3V | Primary device in power supply/linear regulator/ap2112k | [B6](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0141/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
