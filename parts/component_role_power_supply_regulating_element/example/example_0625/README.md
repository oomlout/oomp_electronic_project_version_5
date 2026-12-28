<!-- atlas-category:start -->
# Regulating element · Ice Tube Clock

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0625 · c3db2e

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_adafruit_ice_tube_clock_ice_tube_clock_current/README.md) · [Board pattern](../../../board_pattern_display_vfd/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_ice_tube_clock_ice_tube_clock_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC3 | 7805T | 1 → +9V, 2 → GND, 3 → Net-(IC3-VO) | Primary device in power supply/linear regulator/lm7805 | [B5](../../../functional_block_power_supply_linear_regulator_lm7805/example/example_0003/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
