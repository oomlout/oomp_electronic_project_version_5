<!-- atlas-category:start -->
# Regulating element · MicroSD Breakout

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0659 · cf81ae

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_adafruit_micro_sd_breakout_board_microsd_current/README.md) · [Board pattern](../../../board_pattern_storage_sd_card/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_micro_sd_breakout_board_microsd_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC2 | LP298XS | 1 → VCC, 2 → GND, 3 → VCC, 5 → +3V3 | Primary device in power supply/linear regulator/lp298 | [B2](../../../functional_block_power_supply_linear_regulator_lp298/example/example_0002/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
