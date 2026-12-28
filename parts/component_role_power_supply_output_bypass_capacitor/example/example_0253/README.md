<!-- atlas-category:start -->
# Output bypass capacitor · Li Power Boost Converter

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0253 · 69fea7

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_sparkfun_li_power_boost_converter_li_power_boost_converter_current/README.md) · [Board pattern](../../../board_pattern_power_converter_boost/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_li_power_boost_converter_li_power_boost_converter_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C3 | 22uF | 1 → VCC, 2 → GND | Recorded association with U1 at VOUT on VCC | [B1](../../../functional_block_power_supply_switching_converter_boost_tps61200/example/example_0002/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
