<!-- atlas-category:start -->
# Output bypass capacitor · Lily Pad Li Power

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0581 · eefb8e

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_sparkfun_lily_pad_li_power_lily_pad_li_power_current/README.md) · [Board pattern](../../../board_pattern_power_converter_boost/example/example_0009/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_lily_pad_li_power_lily_pad_li_power_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C10 | 47uF | A → Net-(C10-+), C → GND | Recorded association with U1 at OUT on Net-(C10-+) | [B1](../../../functional_block_power_supply_switching_converter_boost_ncp1400/example/example_0002/README.md) |
| C2 | 0.1uF | 1 → Net-(C10-+), 2 → GND | Recorded association with U1 at OUT on Net-(C10-+) | [B1](../../../functional_block_power_supply_switching_converter_boost_ncp1400/example/example_0002/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
