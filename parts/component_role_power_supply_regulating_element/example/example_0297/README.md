<!-- atlas-category:start -->
# Regulating element · gator bit

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0297 · 5d778d

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_gator_bit_gator_bit_current/README.md) · [Board pattern](../../../board_pattern_adapter/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_gator_bit_gator_bit_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U1 | TPS63070 | P$1 → Net-(U1-EN), P$2 → Net-(U1-PG), P$3 → Net-(U1-VAUX), P$4 → GND, P$5 → Net-(U1-FB), P$6 → GND, P$7 → 5V, P$9 → Net-(L1-2), P$10 → GND, P$11 → Net-(L1-1), P$12 → VIN, P$14 → Net-(U1-EN), P$15 → GND | Primary device in power supply/switching converter/buck boost/tps63070 | [B2](../../../functional_block_power_supply_switching_converter_buck_boost_tps63070/example/example_0001/README.md) |
| U4 | ADJ REG 1.5A | 1 → Net-(U4-ADJ), 2 → 3.3V, 3 → 5V, 4 → 3.3V | Primary device in power supply/linear regulator/lm317 | [B1](../../../functional_block_power_supply_linear_regulator_lm317/example/example_0002/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
