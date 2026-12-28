<!-- atlas-category:start -->
# Regulating element · EL Sequencer

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0295 · 5cf2a6

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_el_sequencer_el_sequencer_current/README.md) · [Board pattern](../../../board_pattern_lighting/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_el_sequencer_el_sequencer_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U1 | LM317 | 1 → Net-(RA0-1), 3 → RAW, 4 → INV | Primary device in power supply/linear regulator/lm317 | [B1](../../../functional_block_power_supply_linear_regulator_lm317/example/example_0001/README.md) |
| U2 | MIC5219-3.3 | 1 → RAW, 2 → GND, 3 → RAW, 5 → VCC | Primary device in power supply/linear regulator/mic521933 | [B13](../../../functional_block_power_supply_linear_regulator_mic521933/example/example_0002/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
