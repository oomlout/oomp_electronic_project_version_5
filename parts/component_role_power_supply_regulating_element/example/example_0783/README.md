<!-- atlas-category:start -->
# Regulating element · Lilypad Power Supply

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0783 · f4f58b

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_lily_pad_power_supply_lilypad_power_supply_current/README.md) · [Board pattern](../../../board_pattern_power_converter_boost/example/example_0010/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_lily_pad_power_supply_lilypad_power_supply_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U1 | NCP1402-5V | 1 → 5V, 2 → 5V, 4 → GND, 5 → Net-(L1-1) | Primary device in power supply/switching converter/boost/ncp1402 | [B1](../../../functional_block_power_supply_switching_converter_boost_ncp1402/example/example_0002/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
